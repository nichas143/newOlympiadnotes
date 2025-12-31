#import "@preview/theorion:0.3.3": *
// #import cosmos.fancy: *
// #import cosmos.rainbow: *
#import cosmos.clouds: *
#show: show-theorion


= Probability

== Basic Introduction
We start with basic building blocks needed to understand Probability#footnote[Lecture notes are from  #link("https://www.youtube.com/watch?v=KbB0FjPg0mw&list=PL2SOU6wwxB0uwwH80KTQ6ht66KWxbzTIo")[Harvard Course Stat101]]
#definition[
  A sample space is the set of all possible outcomes of an experiment. 
] <def:samplespace>


#definition[
  An event is a subset of the sample space.
]

Naive definition of Probability
#definition[
 $ P(A) = text("# outcomes in favour of event A")/text("# total possible outcomes") $
]

#important-box[
  Above definition assumes, 
- all outcomes are equally likely
- finite sample space.
]

#caution-box[
  If there are 10 identical balls and we want to work to find out Probability of some event with respect to these balls, then its important to note that nature considers them distuiguisable and labelled and hence in Probability we should solve taking them as distinct#footnote[You can find a claim in the #link("https://www.youtube.com/watch?v=FJd_1H3rZGg&t=397")[lecture]]
]
So the naive definition is application only if the experiment is constructed to make each outcome _equally likely_. 

#important-box[
  In case of two identical coins#footnote[lecture has discussion in this at #link("https://www.youtube.com/watch?v=FJd_1H3rZGg&t=1632")[time]] tossed simultaneously, we may take there to be only three distinct outcomes of $ {(H,H),(H,T),(T,T)} $ but we have to consider this experiment to be as such the same coin is tossed twice, so that we know which is first and second outcome, so we actually have $ {(H,H),(H,T),(T,H), (T,T)} $
]


== Non-naive Probability


#axiom(title:"Probability")[
A probability space consists of $S$ and $P$ where $S$ is a sample space and $P$ is a probability function which takes input any event $A subset.eq S$  and returns $P(A) in [0,1]$ as output such that 
+ $P(phi.alt) = 0, P(S) = 1$ (not minimal, only one of them is enough in the axiom)
+ $P(union_(n=1)^infinity A_n )  = sum_(n=1)^infinity P(A_n)$ where all $A_i$ are disjoint events. 
] <axiom:prob>

We now study the Birthday problem. 

#problem[
In a party, there are $k$ people, what is the probability#footnote[We assume feb 29 is excluded] that $2$ have the same Birthday. 
]







#solution[
  We assume, 365 days are equally likely to have a birthday. 
  If $k>365$, then the $P(A)=1$. (using pigeon-hole principle) 

  For $k <= 365,$ So we calculate the complement of _no match_. 
  $ P(text("no match")) = (365 dot 364 dot 363 dots.h.c  (365-k+1)  )/(n^k)$ 

  For $k=23$ we get $ P(A) = cases( 50.7% "if" k=23, 97% "if" k=50, 99.999% "if" k=100   ) $
  // Probability that at least two people share a birthday is #(birthday_prob(50)):4f
  
]

== Properties 
+ $P(A^c) = 1-P(A)$
  
  #proof[
    $1=P(S) = P(A union A^c) = P(A) + P(A^c)$
    $=> P(A^c)=1-P(A)$ Using @axiom:prob

  ]
+ If $A subset.eq B$ then $P(A) <= P(B)$ 
  
  #proof[
    $B = A union (B inter A^c )$, is disjoint
    $ P(B) = P(A)  + P(B inter A^c) >= P(A) $ 
  ]

+ $P(A union B) = P(A) + P(B) - P(A inter B)$ 

  #proof[ We have, 
     $ P(A union B) = P(A union (A^c inter B))  $ <prop3:1>
     
     $ P((A^c inter B ) union (A inter B)) = P(B) $ <prop3:2>

  From @prop3:1 and @prop3:2 we get, 

  $ P(A union B) = P(A) + P( A^c inter B) $ <prop3:3>
  and 
  $ P(A^c inter B) + P(A inter B) = P(B) $ <prop3:4>
 
 adding @prop3:3 and @prop3:4 we get above. 

  ]

== Independent Events 
#definition[
  Two events A,B are independent#footnote[$P(A B)$ notation is used for $P(A inter B)$ ] if $ P(A inter B) = P(A) P(B) $
]

#definition[
 Three events $A,B$ and $C$ are independent if $P(A  B) = P(A) P(B)$, $P(B C) = P(B) P(C)$, $P(C A) = P(C) P(A)$ and $P(A B C) = P(A) P(B) P(C)$
] <def:independence2>
#important-box[
  Note two events are independent and they are disjoint events are completely different from each other. 
]


#problem(title:"Newton Peyps Problem(1693)")[
  If the die is fair, then which of the following is most likely?
  + at least one $6$ with 6 dice. 
  + at least two 6's with 12 dice. 
  + at least three 6's with 18 dics.
]
#solution[
  First case is the the correct answer using @def:independence2 $=1-(5/6)^6 approx 0.619$\
  Second case we get $=1-(5/6)^12-binom(12,1)(1/6)(5/6)^(11) approx 0.597$\
  Similarly the other cases. 
]

== Conditional Probability
How should you update your beliefs/probabilities/uncertainties based on new evidence. 
"Conditioning is the soul of Statistics"

#definition[
  $P(A|B) = P(A inter B)/P(B)$  if $P(B) > 0 $
]
/ Intuition 1 (Pebble world):: $P(A|B) = $ get rid of $A^c$ and now  is $A$ relevant, and then re-normalise by dividing by $P(B)$ (you can check by taking $A=B$ that the normalization works! This is to make $B$ is universal set.)

/ Intuition 2 (Frequentist world):: repeat experiement many#footnote[ what big is many? ] times. Once $B$ occurs that becomes the universal set, with respect to see frequency of occurence of $A$. 

=== Results 
#theorem[
  $ P(A inter B) = P(A|B) P(B) = P(B|A) P(A) $

]

#theorem(title:"Generalizing")[
  $P(A_1 A_2 ... A_n) = P(A_1) P(A_2|A_1 P(A_3|A_1 A_2)) dots.c P(A_n | A_1 A_2 dots.c A_(n-1))$
]

#theorem(title:"Bayes theorem")[
  $ P(A|B) = (P(A inter B))/(P(B)) = (P(B|A) P(A))/(P(B)) $
]

#note-box[
  + Thinking conditionally is a condition for thinking 
  + How to solve a problem
    + Try simple & extreme cases
    + Try to break the problem into simpler problems.
]

Breaking a problem into simpler pieces. 
#theorem(title:"Total Probability")[
  $ P(B)  &= sum_(i=1)^n P(A_i inter B)\ 
          &= sum_(i=1)^n P(B|A_i) P(A_i) $
  
]

#problem[
  On choosing two random cards of a standard deck of cards. Find $P(#text("both aces | have ace"))$, $P(#text("both aces | have ace of spades"))$
]


= Review Important Structures

== Theorems
#theorion-restate(filter: it => it.outlined and it.identifier == "theorem", render: it => it.render) 