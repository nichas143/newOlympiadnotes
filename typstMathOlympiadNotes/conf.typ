
#import "local/packages/evan.typ"

#let conf(
  title: none,
  authors: (),
  abstract: [],
  doc,
) = {
  // Set and show rules from before.
  set page(
    paper: "a4",
    header: align(
      right + horizon,
      title
    ),
    columns: 2,
 
  )
  
  set heading(numbering: "1.")

  set par(justify: true)
  set text(
    font: "Libertinus Serif",
    size: 10pt,
  )
  set page(header: [
  Sachin Gadkar.
  #h(1fr)
  AMO
])
  set page(margin: (
  top: 3cm,
  bottom: 2cm,
  x: 1.5cm,
  ))
  set page(footer: context [
  *Mathematical Olympiad*
  #h(1fr)
  #counter(page).display(
    "1/1",
    both: true,
  )
])
  set align(center)
  text(17pt, title)

  let count = authors.len()
  let ncols = calc.min(count, 3)
  grid(
    columns: (1fr,) * ncols,
    row-gutter: 24pt,
    ..authors.map(author => [
      #author.name \
      #author.affiliation \
      #link("mailto:" + author.email)
    ]),
  )

  par(justify: false)[
    *Abstract* \
    #abstract
  ]

  set align(left)
  doc
}

