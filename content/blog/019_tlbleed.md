Title: TLBleed at USENIX Security and Black Hat USA
Date: 2018-08-16 12:00
Category: Blog
Tags: security,hardware,side-channels
Slug: tlbleed-at-usenix-security-and-black-hat-usa
Added: December 2026
Summary: Our paper on TLBleed, a side channel through the TLB, at USENIX Security '18 and Black Hat USA '18.

Our paper [Translation Leak-aside Buffer: Defeating Cache Side-channel
Protections with TLB
Attacks](https://www.usenix.org/conference/usenixsecurity18/presentation/gras),
known as TLBleed, was presented at USENIX Security '18 in Baltimore.
It is joint work with Kaveh Razavi, Herbert Bos, and Cristiano
Giuffrida. The week before, I presented it at Black Hat USA '18 as
"TLBleed: When Protecting Your CPU Caches is Not Enough".

TLBleed is a side channel through the TLB, which hyperthreads share.
It leaks information from a thread running on the same core even when
cache side-channel protections are in place.

The disclosure prompted OpenBSD to disable SMT by default.

Talk recordings:

- [USENIX Security '18](https://www.youtube.com/watch?v=LFvd0UaxL-0)
- [Black Hat USA '18](https://www.youtube.com/watch?v=ZBq7VMIkgPk)
- [hardwear.io '18](https://www.youtube.com/watch?v=PQzbtrxaYWQ), with Kaveh Razavi
- [NLUUG, November 2018](https://www.youtube.com/watch?v=d63I7fHdI_U)

There are also two short teaser videos: [one from
VUSec](https://www.youtube.com/watch?v=jYt8GMyHv_s) and [one for USENIX
Security](https://www.youtube.com/watch?v=wlfwgOxcFZM).

More on the [VUSec project
page](https://www.vusec.net/projects/tlbleed/).
