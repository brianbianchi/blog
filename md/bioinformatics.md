# Bioinformatics Notes

Bioinformatics, often used interchangeably with computational biology, is a subfield of biology that studies living systems with computation instead of lab experiments. It overlaps with systems biology, mathematical biology, and biostatistics. Experimental work is often called **wet lab**, and computational work is called **dry lab**.

## Central Dogma

The central dogma describes how genetic information flows in every cellular organism on Earth:

```
DNA --(transcription)--> mRNA --(translation)--> Protein
```

| Step | Input                   | Output  | Name          |
| ---- | ----------------------- | ------- | ------------- |
| 1    | Gene (segment of DNA)   | mRNA    | Transcription |
| 2    | mRNA (a "transcript")   | Protein | Translation   |

Proteins do the actual work of the cell, including signaling, stimulus response, metabolism, regulation, and structure.

Using DNA to make a product (mRNA or protein) is called **gene expression**. Different expression patterns can signal biological differences between cells, such as a gene expressed at a higher or lower level in cancerous cells than in healthy ones.

## Cell Biology Basics

The cell is the smallest independently functioning unit of life. It handles growth, metabolism, and reproduction, and it can be a standalone organism (bacteria) or a building block of a multicellular one (humans).

### Prokaryotic vs. Eukaryotic

|                           | Prokaryotic                   | Eukaryotic              |
| ------------------------- | ----------------------------- | ----------------------- |
| Nucleus                   | No                            | Yes                     |
| Membrane-bound organelles | No                            | Yes                     |
| DNA                       | Free-floating, often circular | Enclosed in nucleus     |
| Size                      | Smaller                       | Larger                  |
| Examples                  | Bacteria, archaea             | Protists, yeast, humans |

### Key Organelles

| Organelle    | Function                                                                                                                      |
| ------------ | ----------------------------------------------------------------------------------------------------------------------------- |
| Nucleus      | Holds DNA/chromosomes; site of transcription. Eukaryotes only.                                                                |
| Nucleolus    | Combines ribosomal RNA and proteins into ribosomal subunits.                                                                  |
| Ribosome     | Site of translation (protein assembly). Found in both prokaryotes and eukaryotes.                                             |
| Rough ER     | Lined with ribosomes; handles protein processing and folding.                                                                 |
| Smooth ER    | Not lined with ribosomes; handles lipid synthesis.                                                                            |
| Golgi body   | Modifies and packages proteins and lipids.                                                                                    |
| Mitochondria | Generates ATP via cellular respiration (including the Krebs/citric acid cycle). Has its own DNA and replicates independently. |

### Plant vs. Animal Cells

|                 | Plant | Animal |
| --------------- | ----- | ------ |
| Cell wall       | Yes   | No     |
| Central vacuole | Large | No     |
| Chloroplasts    | Yes   | No     |
| Centrosomes     | No    | Yes    |
| Lysosomes       | No    | Yes    |

### Cellular Processes

| Term       | Definition                                                                           |
| ---------- | ------------------------------------------------------------------------------------ |
| Metabolism | All chemical reactions in the cell, including converting nutrients into energy (ATP). |
| Catabolism | Breaking down molecules to release energy.                                           |
| Anabolism  | Using energy to build molecules.                                                     |
| Cell cycle | The stages a cell goes through between divisions.                                    |
| Mitosis    | Cell division producing two identical cells, each with 2 copies of every chromosome. |
| Meiosis    | Cell division producing gametes (egg/sperm), each with 1 copy of every chromosome.   |

## Gene Expression & Regulation

### Stability

| Molecule | Stability                                          |
| -------- | -------------------------------------------------- |
| DNA      | Stable, persists                                   |
| mRNA     | Short-lived. Produced, used, then degraded         |
| Protein  | Short-lived, but usually longer-lived than mRNA    |

Production and degradation of both mRNA and protein are modeled as random (stochastic) processes.

### One Gene, Many Proteins

A useful simplification is 1 gene → 1 mRNA → 1 protein, but it is not literally true. The same gene can produce multiple protein variants (**isoforms**, usually similar function) via:

- Different splicing of the mRNA (**alternative splicing**)
- Different transcription start/stop sites
- Extra processing after translation

Because of this simplification, biologists are often loose with naming. For example, "p53" can refer to the protein, the gene, or the mRNA, and context makes clear which. (Technically, the gene is `TP53`.)

### Gene Regulation

Some proteins (**transcription factors**) bind DNA near another gene (or their own) and make transcription easier or harder. This is **gene regulation**.

- These interactions form large, complex **gene regulatory networks** (genes regulating genes regulating genes).
- Faulty regulation can cause disease, such as cancer.
- Gene expression and regulation, scaled to networks of hundreds or thousands of genes, explain much of a cell's complexity.

## DNA Structure

- A **nucleic acid**, which is a chain of nucleotides.
- Double-stranded.
- Four bases (**A**denine, **T**hymine, **C**ytosine, and **G**uanine).

### Base Pairing

| Base | Pairs with |
| ---- | ---------- |
| A    | T          |
| T    | A          |
| C    | G          |
| G    | C          |

Each pair across the two strands is called a **base pair**. One strand implies the other, so a DNA sequence is normally written as just one strand's letters.

## Transcription

RNA polymerase binds DNA, unzips it, and reads one strand, building a complementary strand of mRNA base by base:

| DNA base read | mRNA base added |
| ------------- | --------------- |
| G             | C               |
| C             | G               |
| T             | A               |
| A             | U               |

Copying a complementary sequence also copies the information encoded in it.

### mRNA vs. DNA

|              | DNA         | mRNA             |
| ------------ | ----------- | ---------------- |
| Strands      | Double      | Single (usually) |
| Bases        | A, T, C, G  | A, U, C, G       |
| Made of      | Nucleotides | Nucleotides      |

## Translation

mRNA attaches to a ribosome. Its sequence is read in triplets called **codons**. Each codon specifies one amino acid or a start or stop signal.

A one-letter change in a codon can leave the amino acid the same (a **synonymous** change) or swap it for a *different* one (a **missense** change), which may make the protein more or less functional. A one-letter DNA difference between two people can therefore matter a great deal or not at all, depending on where it falls.

The amino acids are strung together, then folded and processed into the final 3D protein structure. [This animation](https://www.youtube.com/watch?v=gG7uCskUOrA) shows the process.

## Proteins

Proteins are chains of amino acids folded into a 3D structure. They catalyze metabolic reactions, provide structural support, carry signals, and regulate cellular processes, including gene expression (as transcription factors).

## Epigenetics

Epigenetics explains how cells with identical DNA, such as liver, brain, and skin cells, end up biologically different.

- In eukaryotes, DNA is packaged into **chromosomes** (23 pairs in humans).
- DNA can be wrapped tightly or loosely around **histone** proteins.

| Wrapping | Accessibility                | Result                            |
| -------- | ---------------------------- | --------------------------------- |
| Loose    | Accessible to RNA polymerase | Gene can be transcribed/expressed |
| Tight    | Inaccessible                 | Gene is silenced                  |

- Different cell types have different epigenetic regulation profiles → different genes expressed → different proteins → different biological roles, despite (nearly) identical DNA.
- The process of turning generic embryonic stem cells into specialized cell types is **cell differentiation** (also called cell fate determination). Its exact mechanism is not fully understood.

## Statistics

Statistics uses probability theory to put a number on coincidences.

### The Coin Problem

Is a coin fair (50/50) or biased toward one side? Flip it and count heads:

| Flips | Chance a fair coin lands all heads or all tails |
| ----- | ----------------------------------------------- |
| 3     | 25%                                             |
| 5     | 6.25%                                           |
| 10    | ~0.2%                                           |
| 20    | ~0.0002%                                        |
| 1,000 | ~10^-301                                        |

No row ever reaches 0%. A fair coin *can* land heads 1,000 times in a row. It would only take an extreme coincidence. Absolute certainty that a coin is biased is impossible. What statistics offers instead is the size of the coincidence.

### Worked Example

1. Assume nothing unusual is going on, meaning the coin is fair. This is the **null hypothesis**.
2. Run the experiment. Flip the coin 5 times, and suppose it lands heads every time.
3. Ask how likely a result at least this extreme would be by chance alone if the coin is fair.

```
P(5 heads) = 0.5 × 0.5 × 0.5 × 0.5 × 0.5 = 0.5^5 = 0.03125
P(5 heads or 5 tails) = 0.5^5 × 2 = 0.0625
```

The ×2 counts the other extreme, since 5 tails would be just as surprising.

So a fair coin produces a result this lopsided 6.25% of the time. Whether the coin is biased is still unknown, but the coincidence now has a number.

### Terms

| Term                   | Definition                                                                                   | Coin example         |
| ---------------------- | -------------------------------------------------------------------------------------------- | -------------------- |
| Null hypothesis        | The assumption that nothing unusual is going on.                                             | The coin is fair.    |
| Alternative hypothesis | Any hypothesis other than the null.                                                          | The coin is biased.  |
| p-value                | Probability of a result at least as extreme as the observed one, assuming the null is true. | 0.0625 (5/5 heads)   |

A smaller p-value means the null hypothesis needs a bigger coincidence to explain the result.

### Applied to Gene Expression

The same reasoning applies to gene expression. Consider a dataset of lung tissue samples from patients with idiopathic pulmonary fibrosis (IPF) vs. healthy controls, with expression measurements for ~18,000 genes.

Every gene's expression varies randomly across samples. Suppose one gene's measurements look lower in IPF samples than in controls:

- **Null hypothesis**: both groups come from the same underlying distribution, and the gap is random variation.
- **Alternative hypothesis**: there is a real difference in expression between conditions.
- **p-value**: the probability of a gap at least this large between the groups if the null were true.

Repeating the test for every gene gives each one a p-value, a measure of how much of a coincidence its difference would be.
