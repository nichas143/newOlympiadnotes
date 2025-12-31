
#let template(title: "", body) = {
  set document(author: "Math Olympiad", title: title)
  set page(numbering: "1", number-align: center)
  set text(font: "New Computer Modern", lang: "en")
  set heading(numbering: "1.")
  set math.equation(numbering: "(1)")
  
  // Set enumeration format
  set enum(numbering: "1.")
  
  // Title
  align(center)[#block(text(weight: 700, 1.75em, title))]
  
  // Main body
  body
}
