# Exercise 11: Accessibility check

Charts before the check: exercises/11-before/. Charts after the fix: charts/.
Tools: WebAIM Contrast Checker for contrast, Datawrapper Colorblind check for Chart 4.
Reference (WCAG): 4.5:1 for text, 3:1 for dots and other parts the reader needs.

## 1. Contrast

| Part | Before | Result | After | Result |
|---|---|---|---|---|
| Other countries, dots (Charts 2, 3) | #BAB0AC: 2.12 | does not pass | #767676: 4.54 | passes |
| Greece, dot (Charts 2, 3) | #F28E2B: 2.41 | does not pass | #D55E00: 3.86 | passes |
| Italy, dot (Charts 2, 3) | #4E79A7: 4.54 | passes | not changed | passes |
| Men, dots and numbers (Chart 4) | #2A9D8F: 3.32 | numbers do not pass | #1F7A6F: 5.15 | passes |
| Women, dots and numbers (Chart 4) | #6A3D9A: 7.64 | passes | #2D0F52: 16.13 | passes |
| Women's dots against men's dots (Chart 4) | about 1.5 | too similar without colour | 3.12 | passes |
| Black number on Croatia (Chart 1) | about 4.3 | does not pass | #597B9D: 4.74 | passes |

## 2. Colour-blind safety
- Chart 1: one colour from light to dark, with the numbers printed on the countries.
- Charts 2 and 3: the country names are next to the dots, so Greece and Italy can be found without colour.
- Chart 4: in the total colour-blindness simulation I found it difficult to tell women from men. In Malta the dots are in the opposite order, so a reader could get it wrong.

## 3. What I changed
1. I made grey, orange and teal darker.
2. In Chart 4 I made the women's colour much darker, so the two dots differ in brightness and not only in colour.
3. I wrote "Malta: women leave later" on Chart 4. Proof after the fix: exercises/11-check-without-colour.png
4. On the map I lightened the colours and hid the number of Slovenia (28.8), because it covered the number of Croatia, which is in the title.

Not changed: the axis numbers of Chart 4 are light grey, but every value is printed next to its dot.

## 4. Alternative text
**Chart 1.** Map of 27 EU countries coloured by the average age of leaving home in 2025. Latest: Croatia 31.5, Greece and Slovakia 30.9, Italy and Spain 30.2. Earliest: Finland 21.3, Denmark 21.8, Estonia and Lithuania 22.7. Slovenia is 28.8.

**Chart 2.** Scatter plot of 27 EU countries in 2025. Where more young people have very high housing costs, they tend to leave home earlier: Croatia 1.5% and 31.5 years, Denmark 22.5% and 21.8 years. Greece is the exception: 25.6% and 30.9 years. Four dots have no name: Poland, Latvia, Luxembourg and Sweden.

**Chart 3.** Scatter plot of 27 EU countries in 2025. Youth unemployment goes from 6.3% (Germany, Malta) to 18.6% (Spain), with no clear link to the leaving age. Spain and Sweden both have about 18%, but the leaving ages are 30.2 and 23.1.

**Chart 4.** Range plot of the leaving age of women and men in 2025. Men leave later in 26 countries. The biggest gap is in Romania: women 25.3, men 29.4. Malta is the only exception: women 27.8, men 27.3.

## 5. Use of AI
Claude suggested the new colours, estimated the two "about" values and drafted the alternative text. I measured the contrast, did the colour-blindness check and changed the charts myself.
