#!/usr/bin/env python3
"""
tex2typ.py - Convert markdown files with LaTeX math to Typst format
"""

import os
import re
import sys
import argparse

# LaTeX to Typst conversion mappings
TEX_TO_TYPST = {
    # Trig functions
    r'\\cos': 'cos',
    r'\\sin': 'sin',
    r'\\tan': 'tan',
    r'\\cot': 'cot',
    r'\\sec': 'sec',
    r'\\cosec': 'csc',
    r'\\csc': 'csc',
    
    # Operator names
    r'\\operatorname\{cosec\}': 'csc',
    r'\\operatorname\{csc\}': 'csc',
    r'\\operatorname\{sec\}': 'sec',
    r'\\operatorname\{cot\}': 'cot',
    r'\\operatorname\{tan\}': 'tan',
    r'\\operatorname\{sin\}': 'sin',
    r'\\operatorname\{cos\}': 'cos',
    
    # Math formatting
    r'\\mathbf\{': 'bold(',
    
    # Greek letters
    r'\\alpha': 'alpha',
    r'\\beta': 'beta',
    r'\\gamma': 'gamma',
    r'\\delta': 'delta',
    r'\\theta': 'theta',
    r'\\phi': 'phi',
    r'\\pi': 'pi',
    
    # Special formatting
    r'\\mathrm\{~A\}': 'A',
    r'\\circ': ' degree',  # Note the space before degree
    r'^\\circ': ' degree',
    r'^{\\circ}': ' degree',
    r'\\degree': ' degree',
    
    # Math functions
    r'\\sqrt': 'sqrt',
    
    # Other symbols
    r'\\cdot': 'dot',
    r'\\times': 'times',
    r'\\ldots': '...',
    r'\\pm': 'plus.minus',
    r'\\mp': 'minus.plus',
    r'\\left': '',
    r'\\right': ''
}

def convert_fraction(match):
    """Convert LaTeX fraction to Typst fraction"""
    numerator = match.group(1)
    denominator = match.group(2)
    return f"frac({numerator}, {denominator})"

def convert_superscript(match):
    """Convert LaTeX superscript to Typst superscript"""
    content = match.group(1)
    
    # Special handling for degrees
    if content == '\\circ' or content == 'circ' or content == '\\deg' or content == 'deg':
        return ' degree'
        
    # For complex expressions, use parentheses
    if len(content) > 1:
        return f"^({content})"
    return f"^{content}"

def convert_subscript(match):
    """Convert LaTeX subscript to Typst subscript"""
    content = match.group(1)
    # For complex expressions, use parentheses
    if len(content) > 1:
        return f"_({content})"
    return f"_{content}"

def convert_latex_math(latex_math):
    """Convert LaTeX math to Typst math"""
    # Process math in steps to avoid regex conflicts
    
    # Replace special operators first
    latex_math = re.sub(r'\\operatorname\{cosec\}', 'csc', latex_math)
    latex_math = re.sub(r'\\operatorname\{csc\}', 'csc', latex_math)
    latex_math = re.sub(r'\\operatorname\{sec\}', 'sec', latex_math)
    latex_math = re.sub(r'\\operatorname\{cot\}', 'cot', latex_math)
    latex_math = re.sub(r'\\operatorname\{tan\}', 'tan', latex_math)
    latex_math = re.sub(r'\\operatorname\{sin\}', 'sin', latex_math)
    latex_math = re.sub(r'\\operatorname\{cos\}', 'cos', latex_math)
    
    # Handle degree symbols specially
    latex_math = latex_math.replace('45^{\\circ}', '45 degree')
    latex_math = latex_math.replace('45^\\circ', '45 degree')
    latex_math = re.sub(r'(\d+)\\degree', r'\1 degree', latex_math)
    latex_math = re.sub(r'(\d+)\\circ', r'\1 degree', latex_math)
    
    # Handle sqrt with braces
    latex_math = re.sub(r'\\sqrt\{([^{}]+)\}', r'sqrt(\1)', latex_math)
    
    # 1. Handle fractions - use a more comprehensive pattern
    latex_math = re.sub(r'\\frac\{([^{}]+)\}\{([^{}]+)\}', convert_fraction, latex_math)
    
    # Also catch any remaining \frac patterns that might have been missed
    while '\frac{' in latex_math:
        latex_math = re.sub(r'\\frac\{([^{}]+)\}\{([^{}]+)\}', convert_fraction, latex_math)
        
    # Handle escaped backslash fractions like \frac
    latex_math = re.sub(r'\\frac\{([^{}]+)\}\{([^{}]+)\}', convert_fraction, latex_math)
    
    # Final brute-force approach to catch any remaining fractions
    latex_math = latex_math.replace('\\frac{', 'frac(').replace('}{', ', ').replace('}', ')')
    
    # 2. Handle superscripts with braces
    latex_math = re.sub(r'\^\{([^{}]+)\}', convert_superscript, latex_math)
    
    # 3. Handle subscripts with braces
    latex_math = re.sub(r'_\{([^{}]+)\}', convert_subscript, latex_math)
    
    # 4. Handle other LaTeX commands
    for tex_pattern, typst_replacement in TEX_TO_TYPST.items():
        latex_math = re.sub(tex_pattern, typst_replacement, latex_math)
    
    # 5. Handle \mathrm{} and \mathbf{} commands
    latex_math = re.sub(r'\\mathrm\{([^{}]+)\}', r'\1', latex_math)
    
    # Handle \mathbf{} for bold text in Typst
    # First, simple replacements for common cases
    latex_math = latex_math.replace('\mathbf{A}', 'bold(A)')
    latex_math = latex_math.replace('\mathbf{B}', 'bold(B)')
    latex_math = latex_math.replace('\mathbf{C}', 'bold(C)')
    latex_math = latex_math.replace('\mathbf{x}', 'bold(x)')
    latex_math = latex_math.replace('\mathbf{y}', 'bold(y)')
    latex_math = latex_math.replace('\mathbf{z}', 'bold(z)')
    
    # Then, general pattern for all remaining \mathbf occurrences, with backtracking to ensure all are caught
    prev_latex_math = ""
    while prev_latex_math != latex_math:
        prev_latex_math = latex_math
        latex_math = re.sub(r'\\mathbf\{([^{}]+)\}', r'bold(\1)', latex_math)
    
    # Special case fixes
    latex_math = latex_math.replace('\mathrm{~A}', 'A')
    latex_math = latex_math.replace('\mathrm{~A)}', 'A')
    latex_math = latex_math.replace('csc \mathrm{~A)+1', 'csc A+1')
    latex_math = latex_math.replace('csc \mathrm{~A}+1', 'csc A+1')
    
    # Fix any remaining square root issues
    latex_math = re.sub(r'\\sqrt([^{(])', r'sqrt(\1)', latex_math)
    latex_math = latex_math.replace('sqrt()', 'sqrt')
    latex_math = re.sub(r'sqrt\(([^)]+)\)', r'sqrt(\1)', latex_math)
    
    # Make sure all sqrt functions have proper parentheses
    if 'sqrt' in latex_math:
        # First, fix simple sqrt expressions without proper parentheses
        latex_math = re.sub(r'sqrt\s+([^(][^\s\+\-\*\/\)]+)', r'sqrt(\1)', latex_math)
        # Ensure complex expressions inside sqrt have parentheses
        latex_math = re.sub(r'sqrt\(([^()]+[\+\-][^()]+)\)', r'sqrt((\1))', latex_math)
    
    # Final pass to catch any remaining 'deg' and convert to 'degree'
    latex_math = latex_math.replace(' deg ', ' degree ')
    latex_math = latex_math.replace(' deg=', ' degree=')
    latex_math = latex_math.replace(' deg+', ' degree+')
    latex_math = latex_math.replace(' deg-', ' degree-')
    latex_math = latex_math.replace(' deg)', ' degree)')
    latex_math = latex_math.replace(' deg}', ' degree}')
    latex_math = latex_math.replace(' deg,', ' degree,')
    
    # Fix malformed degree symbols with incorrect parentheses/braces
    latex_math = re.sub(r'(\d+)\^\{ degree\)', r'\1 degree', latex_math)
    latex_math = re.sub(r'(\d+)\^\{ degree\}', r'\1 degree', latex_math)
    latex_math = re.sub(r'(\d+)\^\{degree\)', r'\1 degree', latex_math)
    latex_math = re.sub(r'(\d+)\^\{degree\}', r'\1 degree', latex_math)
    
    return latex_math

def convert_line(line):
    """Convert a Markdown line to Typst"""
    # Skip empty lines
    if not line.strip():
        return line
    
    # Process inline math within the line before handling headers
    # This ensures math expressions in headers are also processed
    line = re.sub(r'\$(.*?)\$', lambda m: f'${convert_latex_math(m.group(1))}$', line)
    
    # Process Markdown headers (ATX style)
    if line.startswith('# '):
        # Convert any remaining \mathbf{} tags in section headers
        header_content = line[2:].strip()
        header_content = re.sub(r'\\mathbf\{([^{}]+)\}', r'bold(\1)', header_content)
        return f'= {header_content}'
    elif line.startswith('## '):
        header_content = line[3:].strip()
        header_content = re.sub(r'\\mathbf\{([^{}]+)\}', r'bold(\1)', header_content)
        return f'== {header_content}'
    elif line.startswith('### '):
        header_content = line[4:].strip()
        header_content = re.sub(r'\\mathbf\{([^{}]+)\}', r'bold(\1)', header_content)
        return f'=== {header_content}'
    
    # Process numbered lists
    numbered_list_match = re.match(r'^(\d+)\. (.*)', line)
    if numbered_list_match:
        return f'+ {numbered_list_match.group(2)}'
    
    return line

def process_math_in_headings(header):
    """Process math expressions in headings, ensuring proper handling of mathbf"""
    # Find all math expressions in the header
    def replace_math(match):
        math_content = match.group(1)
        # First, explicitly handle \mathbf{} before other conversions
        math_content = re.sub(r'\\mathbf\{([^{}]+)\}', r'bold(\1)', math_content)
        
        # Special handling for degree symbols in headings
        math_content = re.sub(r'(\d+)\^{\\circ}', r'\1 degree', math_content)
        math_content = re.sub(r'(\d+)\^\\circ', r'\1 degree', math_content)
        math_content = re.sub(r'(\d+)\\degree', r'\1 degree', math_content)
        math_content = re.sub(r'(\d+)\\circ', r'\1 degree', math_content)
        math_content = re.sub(r'\^{\\circ}', ' degree', math_content)
        math_content = re.sub(r'\^\\circ', ' degree', math_content)
        
        # Then apply regular math conversion
        math_content = convert_latex_math(math_content)
        
        # Additional fixes for common issues in headers
        math_content = re.sub(r'\^\{ deg\)', ' degree', math_content)
        math_content = re.sub(r'\^\{ deg\}', ' degree', math_content)
        math_content = re.sub(r'\^\{ degree\)', ' degree', math_content)
        math_content = re.sub(r'\^\{ degree\}', ' degree', math_content)
        
        # Make sure all 'deg' instances are converted to 'degree'
        math_content = math_content.replace(' deg ', ' degree ')
        math_content = math_content.replace(' deg$', ' degree$')
        math_content = math_content.replace(' deg+', ' degree+')
        math_content = math_content.replace(' deg-', ' degree-')
        math_content = math_content.replace(' deg)', ' degree)')
        math_content = math_content.replace(' deg}', ' degree}')
        math_content = math_content.replace(' deg,', ' degree,')
        
        # Fix malformed degree symbols with incorrect parentheses/braces
        math_content = re.sub(r'(\d+)\^\{ degree\)', r'\1 degree', math_content)
        math_content = re.sub(r'(\d+)\^\{ degree\}', r'\1 degree', math_content)
        math_content = re.sub(r'(\d+)\^\{degree\)', r'\1 degree', math_content)
        math_content = re.sub(r'(\d+)\^\{degree\}', r'\1 degree', math_content)
        
        return f'${math_content}$'
    
    return re.sub(r'\$(.*?)\$', replace_math, header)

def convert_markdown_to_typst(content):
    """Convert Markdown content with LaTeX math to Typst format"""
    lines = content.split('\n')
    typst_lines = [
        "// Generated by tex2typ.py",
        "",
        "#set page(numbering: \"1\")",
        "#set math.equation(numbering: none)",
        "",
        "// Set up two-column layout",
        "#let content = [",
        "",
    ]
    
    # Keep track of list items for proper formatting
    in_list = False
    
    # Process each line
    i = 0
    while i < len(lines):
        # Skip empty lines
        if not lines[i].strip():
            typst_lines.append("")
            i += 1
            continue
        
        # Detect section headings by format like '1 Section Title'
        section_match = re.match(r'^(\d+)\s+(.+)$', lines[i].strip())
        if section_match and len(section_match.group(1)) < 3:  # Simple check to avoid matching numbered items
            section_number, title = section_match.groups()
            # Process math in the section heading with special handling for \mathbf{}
            processed_title = process_math_in_headings(title)
            typst_lines.append(f"\n\n= {processed_title}")
            # Only add enum setting if not already in a list
            # and if the next line is a list item
            next_idx = i + 1
            if next_idx < len(lines) and re.match(r'^\d+\.\s+', lines[next_idx]) and not in_list:
                typst_lines.append("#set enum(numbering: \"1.\", spacing: 0.2cm)")
                in_list = True
            else:
                in_list = False
            i += 1
            continue
        
        # Check if we're entering a list
        if re.match(r'^\d+\.\s+', lines[i]) and not in_list:
            typst_lines.append("#set enum(numbering: \"1.\", spacing: 0.2cm)")
            in_list = True
        
        # Check if we're exiting a list
        if in_list and not re.match(r'^\d+\.\s+', lines[i]) and lines[i].strip():
            in_list = False
            typst_lines.append("")
        
        # Convert the line
        typst_lines.append(convert_line(lines[i]))
        i += 1
    
    # Add the closing bracket for content and the columns layout
    typst_lines.append("\n]")
    typst_lines.append("\n// Apply the two-column layout")
    typst_lines.append("#columns(2, content)")
    
    # Join the typst lines
    return '\n'.join(typst_lines)

def main():
    parser = argparse.ArgumentParser(description='Convert markdown with LaTeX math to Typst format')
    parser.add_argument('input_file', help='Input markdown file')
    parser.add_argument('-o', '--output', help='Output typst file (default: same name with .typ extension)')
    args = parser.parse_args()
    
    try:
        # Check if input file exists
        if not os.path.isfile(args.input_file):
            print(f"Error: Input file '{args.input_file}' not found")
            return 1
        
        # Determine output filename
        if args.output:
            output_file = args.output
        else:
            base_name = os.path.splitext(args.input_file)[0]
            output_file = f"{base_name}.typ"
        
        # Read input file
        with open(args.input_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Convert content
        typst_content = convert_markdown_to_typst(content)
        
        # Write output file
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(typst_content)
        
        print(f"Successfully converted '{args.input_file}' to '{output_file}'")
        return 0
    
    except Exception as e:
        print(f"Error: {e}")
        return 1

if __name__ == "__main__":
    sys.exit(main())
