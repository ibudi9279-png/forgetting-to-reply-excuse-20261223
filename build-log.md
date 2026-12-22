# Build log

Bounty: Funniest One-Line Excuse for Forgetting to Reply (gate: UTF-8 text,
1-200 characters, not only whitespace; judge weighs humor, originality,
clarity). Target from loss analysis: 80-125 bytes, confession over defence,
one exact domestic detail, a consequence that already happened, a second
actor who already reacted, closing of at most six words.

## Candidates drafted (bytes)

- 111 Sorry, I replied out loud in the shower, the shampoo bottle nodded twice, and I took that as your read receipt. <- chosen
- 102 Sorry, I read it at 9:14, answered the kettle out loud, and it's been carrying our chat since Tuesday.
- 99 Sorry, I typed your reply into the microwave, hit 1:30, and ate the evidence with reheated lasagna.
- 98 Sorry, I folded your text into the laundry; my reply is now inside a fitted sheet nobody can find.
- 104 I read it, said 'on it' to the kettle, and the kettle has been carrying this conversation since Tuesday.
- 97 Sorry, I rehearsed my reply to Mum in the kitchen, she said 'lovely, send that,' and I never did.
- 106 Sorry, I read it at 9:14, put my phone in my apron, washed the apron, and my reply now smells of lavender.
- 100 Sorry, I drafted it in my notes app, then a grocery list buried it under fourteen eggs and bin bags.
- 99 Sorry, I nodded at the fridge when your text came; the fridge has been holding my reply ever since.
- 87 Sorry, I answered the showerhead, it rained applause, and I stupidly took that as sent.

Stock first ideas (replied in my head, phone died, fell asleep) were
discarded unseen. The shampoo line won: it confesses, the bottle is a
second actor that already reacted (nodded twice, exact count), and the
closing twist (took that as your read receipt, six words) is a
consequence that already happened, with no explanation clause.

## Tests

- Two local runs to separate output dirs, byte-identical, 111 bytes,
  no trailing newline, gate passes.
- Negative test: the guard rejects blank, multi-line, and over-200
  character text.
