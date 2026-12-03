Title: Flip Feng Shui at USENIX Security '16
Date: 2016-08-10 12:00
Category: Blog
Tags: security,hardware,rowhammer
Slug: flip-feng-shui-at-usenix-security-16
Added: December 2026
Summary: Our paper on Flip Feng Shui, which combines Rowhammer with memory deduplication, at USENIX Security '16.

Our paper [Flip Feng Shui: Hammering a Needle in the Software
Stack](https://www.usenix.org/conference/usenixsecurity16/technical-sessions/presentation/razavi)
was presented at USENIX Security '16 in Austin. It is joint work with
Kaveh Razavi, Erik Bosman, Bart Preneel, Cristiano Giuffrida, and
Herbert Bos.

Flip Feng Shui combines Rowhammer with memory deduplication to flip
bits in another virtual machine's memory, at a place the attacker
picks.

After the disclosure (NCSC FS-2016-05), many cloud vendors disabled
memory deduplication and GnuPG deployed extra security options. I also
presented the work at Black Hat Europe '16 and POC '16.

Talk recordings:

- [USENIX Security '16](https://www.youtube.com/watch?v=LxPeVOVgcHY)
- [Black Hat Europe '16](https://www.youtube.com/watch?v=0Nrpc1IOarI), as "Flip Feng Shui: Rowhammering the VM's Isolation"

More on the [VUSec project
page](https://www.vusec.net/projects/flip-feng-shui/).
