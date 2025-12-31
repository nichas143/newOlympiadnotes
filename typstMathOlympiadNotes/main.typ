#import "@preview/theorion:0.3.3": *
// #import cosmos.fancy: *
// #import cosmos.rainbow: *
#import cosmos.clouds: *
#show: show-theorion

#import "local/packages/evan.typ"
#import "conf.typ": conf
#set math.equation(numbering: "...(1)")
// #set page(
//   fill: rgb("#b8b5ad")
// )
// 
// 
#show: conf.with(
  title: [
    Mathematical Olympiad Notes.
  ],
  authors: (
    (
      name: "Sachin Gadkar",
      affiliation: "Academy of Mathematical Olympiad",
      email: "sachin.gadkar@gmail.com",
    ),
    
  ),
  abstract: [
    This document contains notes on the Mathematical Olympiad, covering various topics and techniques used in problem-solving. It is intended for students preparing for competitive mathematics examinations
  ],
  
)

#include "advanced/chapters/probability.typ"
