Title: ASLR on the Line at NDSS '17
Date: 2017-02-27 12:00
Category: Blog
Tags: security,hardware,side-channels
Slug: aslr-on-the-line-at-ndss-17
Added: December 2026
Summary: Our paper on AnC, a cache side channel on the MMU that breaks ASLR from JavaScript, at NDSS '17.

Our paper [ASLR on the Line: Practical Cache Attacks on the
MMU](https://www.ndss-symposium.org/ndss2017/ndss-2017-programme/aslrcache-practical-cache-attacks-mmu/)
was presented at NDSS '17 in San Diego. It is joint work with Kaveh
Razavi, Erik Bosman, Herbert Bos, and Cristiano Giuffrida.

The attack, AnC, uses the traces that the MMU's page-table walks leave
in the CPU cache to derandomize ASLR from JavaScript in a browser.

The disclosure led to CVE-2017-5925 (Intel), CVE-2017-5926 (AMD),
CVE-2017-5927 (ARM) and CVE-2017-5928 (browsers), and prompted Apple
to deploy security measures in Safari. I also presented the work at
Summercon '17 and POC '17.

Talk recording: [NDSS '17](https://www.youtube.com/watch?v=oX9IJBL0iC4).

More on the [VUSec project page](https://www.vusec.net/projects/anc/).
