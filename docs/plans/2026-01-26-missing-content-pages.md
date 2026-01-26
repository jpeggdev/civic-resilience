# Civic Resilience Site - Missing Content Pages Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Add ~15 new pages to the civic-resilience-site to fill content gaps from the civic-resilience-guide source material.

**Architecture:** Create new Astro pages following existing patterns (BaseLayout, Callout component, consistent styling). Each page pulls content from the corresponding guide chapter markdown files.

**Tech Stack:** Astro 5.x, Tailwind CSS 4.x, existing components (BaseLayout, Callout, Card)

---

## Task Overview

| # | Page | Source Chapter | Priority |
|---|------|----------------|----------|
| 1 | `/situation/assessment/` | 01-situation-assessment.md | Critical |
| 2 | `/take-action/what-not-to-do/` | 03-escalation-triggers.md | Critical |
| 3 | `/take-action/nonviolent-methods/` | 02-nonviolent-resistance.md | Critical |
| 4 | `/protect-democracy/institutional-resistance/` | 04-institutional-legal-pathways.md | Critical |
| 5 | Expand `/protect-democracy/elections/` | 06-election-protection.md | Critical |
| 6 | `/take-action/why-nonviolence-works/` | 02-nonviolent-resistance.md | High |
| 7 | `/take-action/coalition-building/` | 02-nonviolent-resistance.md | High |
| 8 | `/community/legal-observers/` | 05-community-protection.md | High |
| 9 | `/know-your-rights/resources/` | 05-community-protection.md | High |
| 10 | `/support/whistleblowers/` | 04-institutional-legal-pathways.md | High |
| 11 | Expand `/know-your-rights/at-home/` | 05-community-protection.md | Medium |
| 12 | Expand `/protect-democracy/legal-pathways/` | 04-institutional-legal-pathways.md | Medium |
| 13 | Expand `/community/rapid-response/` | 05-community-protection.md | Medium |
| 14 | `/support/mental-health/` | 05-community-protection.md | Medium |
| 15 | Update navigation to include new pages | N/A | Final |

---

## Task 1: Create Situation Assessment Page

**Files:**
- Create: `src/pages/situation/assessment/index.astro`

**Step 1: Create the situation assessment page**

Create a comprehensive page covering the current situation from Chapter 01, including:
- Executive summary of Operation Metro Surge
- Verified facts section
- Disputed claims section
- Timeline of events
- Key actors and institutions
- Current legal status
- Multiple perspectives

**Step 2: Verify the page builds**

Run: `npm run build`
Expected: Build succeeds with no errors

**Step 3: Commit**

```bash
git add src/pages/situation/assessment/
git commit -m "feat: add situation assessment page with Operation Metro Surge details"
```

---

## Task 2: Create "What NOT to Do" Page

**Files:**
- Create: `src/pages/take-action/what-not-to-do/index.astro`

**Step 1: Create the escalation triggers page**

Create a page covering Chapter 03 content:
- How authoritarian governments manufacture pretexts
- Agent provocateurs - identification and counter-tactics
- Behaviors that give authorities a pretext (physical, verbal, social media, organizational)
- De-escalation techniques
- What costs movements their moral authority
- Legal lines not to cross
- Meeting emotional needs without violence
- Summary checklists (before/during/after actions)

**Step 2: Verify the page builds**

Run: `npm run build`
Expected: Build succeeds with no errors

**Step 3: Commit**

```bash
git add src/pages/take-action/what-not-to-do/
git commit -m "feat: add escalation triggers page - what NOT to do"
```

---

## Task 3: Create Nonviolent Methods Page

**Files:**
- Create: `src/pages/take-action/nonviolent-methods/index.astro`

**Step 1: Create the 198 methods page**

Create a page covering Gene Sharp's 198 methods from Chapter 02:
- Category 1: Nonviolent Protest and Persuasion (54 methods)
- Category 2: Noncooperation (103 methods)
- Category 3: Nonviolent Intervention (41 methods)
- Digital-era additions
- Organize as categorized lists with explanations

**Step 2: Verify the page builds**

Run: `npm run build`
Expected: Build succeeds with no errors

**Step 3: Commit**

```bash
git add src/pages/take-action/nonviolent-methods/
git commit -m "feat: add Gene Sharp's 198 methods of nonviolent action page"
```

---

## Task 4: Create Institutional Resistance Page

**Files:**
- Create: `src/pages/protect-democracy/institutional-resistance/index.astro`

**Step 1: Create the institutional resistance page**

Create a page covering Chapter 04 institutional content:
- The Tenth Amendment and anti-commandeering doctrine
- Key Supreme Court cases (New York v. United States, Printz v. United States, Murphy v. NCAA)
- Madison's blueprint for state resistance
- Sanctuary policies and legal basis
- State Attorneys General powers
- Congressional oversight tools
- Military oath and unlawful orders
- Law enforcement legal obligations
- Historical examples (Saturday Night Massacre, Pentagon Papers)
- Inspectors General and oversight infrastructure

**Step 2: Verify the page builds**

Run: `npm run build`
Expected: Build succeeds with no errors

**Step 3: Commit**

```bash
git add src/pages/protect-democracy/institutional-resistance/
git commit -m "feat: add institutional resistance page with anti-commandeering doctrine"
```

---

## Task 5: Expand Elections Page

**Files:**
- Modify: `src/pages/protect-democracy/elections/index.astro`

**Step 1: Read and expand the elections page**

Add substantial content from Chapter 06:
- Constitutional framework for elections (all relevant amendments)
- "Can Elections Be Cancelled?" section with clear answer and explanation
- Historical precedents (Civil War, Spanish Flu, WWII, COVID)
- What happens if a president refuses to leave office
- Electoral Count Reform Act of 2022 details
- Threats to watch for (foreign interference, domestic disinformation, election subversion)
- State-by-state election office contacts table
- Emergency hotlines section

**Step 2: Verify the page builds**

Run: `npm run build`
Expected: Build succeeds with no errors

**Step 3: Commit**

```bash
git add src/pages/protect-democracy/elections/
git commit -m "feat: expand elections page with constitutional framework and safeguards"
```

---

## Task 6: Create "Why Nonviolence Works" Page

**Files:**
- Create: `src/pages/take-action/why-nonviolence-works/index.astro`

**Step 1: Create the research page**

Create a page covering the research foundation from Chapter 02:
- Erica Chenoweth's landmark research (53% vs 26% success rates)
- The 3.5% Rule
- Why nonviolence is more effective (5 reasons)
- Security force defections (46x more likely)
- Historical case studies (Civil Rights, Solidarity, Velvet Revolution, Philippines, Serbia)
- Key takeaways

**Step 2: Verify the page builds**

Run: `npm run build`
Expected: Build succeeds with no errors

**Step 3: Commit**

```bash
git add src/pages/take-action/why-nonviolence-works/
git commit -m "feat: add research page on why nonviolence works"
```

---

## Task 7: Create Coalition Building Page

**Files:**
- Create: `src/pages/take-action/coalition-building/index.astro`

**Step 1: Create the coalition building page**

Create a page covering Chapter 02 coalition content:
- Why diversity is essential (5 reasons)
- Strategies for coalition building
- Historical examples (Civil Rights, Anti-Apartheid, Rainbow Coalition)
- Challenges to anticipate
- The "Pillars of Support" strategy
- Communication strategies
- Branding and symbols

**Step 2: Verify the page builds**

Run: `npm run build`
Expected: Build succeeds with no errors

**Step 3: Commit**

```bash
git add src/pages/take-action/coalition-building/
git commit -m "feat: add coalition building strategies page"
```

---

## Task 8: Create Legal Observers Page

**Files:**
- Create: `src/pages/community/legal-observers/index.astro`

**Step 1: Create the legal observer page**

Create a page covering Chapter 05 legal observer content:
- What legal observers do
- National Lawyers Guild program details
- How to become a legal observer (4 steps)
- Safety guidelines
- Immigration-specific observation
- Training resources

**Step 2: Verify the page builds**

Run: `npm run build`
Expected: Build succeeds with no errors

**Step 3: Commit**

```bash
git add src/pages/community/legal-observers/
git commit -m "feat: add legal observers program page"
```

---

## Task 9: Create Know Your Rights Resources Page

**Files:**
- Create: `src/pages/know-your-rights/resources/index.astro`

**Step 1: Create the resources page**

Create a comprehensive resources page from Chapter 05:
- Red Cards section with links (ILRC, ACLU, UFW, NILC)
- Know Your Rights video resources
- Regional rapid response hotlines table
- Bond fund resources
- Family preparedness checklist
- Key organizations and hotlines

**Step 2: Verify the page builds**

Run: `npm run build`
Expected: Build succeeds with no errors

**Step 3: Commit**

```bash
git add src/pages/know-your-rights/resources/
git commit -m "feat: add Know Your Rights resources page with Red Cards and hotlines"
```

---

## Task 10: Create Whistleblowers Page

**Files:**
- Create: `src/pages/support/whistleblowers/index.astro`

**Step 1: Create the whistleblower protections page**

Create a page covering Chapter 04 whistleblower content:
- The Whistleblower Protection Act
- Who is protected
- What disclosures are protected
- Enforcement through Office of Special Counsel
- Guidance for potential whistleblowers
- Inspectors General and oversight infrastructure
- 2025 IG crisis information
- Resources and reporting channels

**Step 2: Verify the page builds**

Run: `npm run build`
Expected: Build succeeds with no errors

**Step 3: Commit**

```bash
git add src/pages/support/whistleblowers/
git commit -m "feat: add whistleblower protections page"
```

---

## Task 11: Expand At-Home Rights Page

**Files:**
- Modify: `src/pages/know-your-rights/at-home/index.astro`

**Step 1: Read and expand the at-home page**

Add content from Chapter 05:
- Detailed Fourth Amendment protections
- Administrative vs judicial warrant comparison (visual table)
- Step-by-step what to do when agents arrive
- Specific phrases to use
- What NOT to do
- Family preparedness section

**Step 2: Verify the page builds**

Run: `npm run build`
Expected: Build succeeds with no errors

**Step 3: Commit**

```bash
git add src/pages/know-your-rights/at-home/
git commit -m "feat: expand at-home rights with Fourth Amendment details"
```

---

## Task 12: Expand Legal Pathways Page

**Files:**
- Modify: `src/pages/protect-democracy/legal-pathways/index.astro`

**Step 1: Read and expand the legal pathways page**

Add content from Chapter 04:
- Court injunctions and legal challenges
- Types of injunctions (preliminary, permanent, universal)
- Supreme Court's 2025 decision on nationwide injunctions
- Class actions as alternative strategy
- How legal challenges work (4-step process)
- Legal defense organizations with descriptions (ACLU, Brennan Center, Democracy Forward, NLG)
- How to support legal challenges

**Step 2: Verify the page builds**

Run: `npm run build`
Expected: Build succeeds with no errors

**Step 3: Commit**

```bash
git add src/pages/protect-democracy/legal-pathways/
git commit -m "feat: expand legal pathways with court challenges and organizations"
```

---

## Task 13: Expand Rapid Response Page

**Files:**
- Modify: `src/pages/community/rapid-response/index.astro`

**Step 1: Read and expand the rapid response page**

Add content from Chapter 05:
- How rapid response networks work (4 core components)
- Regional rapid response hotlines table
- Evolved network models for 2025-2026
- How to set up a local rapid response network (detailed guide)
- Planning phase steps
- Essential components (hotline, verification, communication, responder teams)
- Training topics
- Operational protocols
- Sustainability tips

**Step 2: Verify the page builds**

Run: `npm run build`
Expected: Build succeeds with no errors

**Step 3: Commit**

```bash
git add src/pages/community/rapid-response/
git commit -m "feat: expand rapid response with network setup guide"
```

---

## Task 14: Create Mental Health Support Page

**Files:**
- Create: `src/pages/support/mental-health/index.astro`

**Step 1: Create the mental health page**

Create a page covering Chapter 05 mental health content:
- Understanding the mental health impact
- Common effects (adults and children)
- Mixed-status family impacts
- Barriers to care
- Crisis support hotlines (988, Crisis Text Line, SAMHSA)
- Immigrant-specific resources
- What mental health providers should know
- Community-based support strategies
- Self-care strategies

**Step 2: Verify the page builds**

Run: `npm run build`
Expected: Build succeeds with no errors

**Step 3: Commit**

```bash
git add src/pages/support/mental-health/
git commit -m "feat: add mental health support resources page"
```

---

## Task 15: Update Navigation

**Files:**
- Modify: `src/components/Header.astro`
- Modify: `src/pages/take-action/index.astro`
- Modify: `src/pages/protect-democracy/index.astro`
- Modify: `src/pages/community/index.astro`
- Modify: `src/pages/know-your-rights/index.astro`
- Modify: `src/pages/support/index.astro`
- Modify: `src/pages/situation/index.astro`

**Step 1: Update section index pages**

Add cards/links to the new pages in each section's index page:
- Take Action: Add cards for "What NOT to Do", "Nonviolent Methods", "Why Nonviolence Works", "Coalition Building"
- Protect Democracy: Add cards for "Institutional Resistance"
- Community: Add card for "Legal Observers"
- Know Your Rights: Add card for "Resources"
- Support: Add cards for "Whistleblowers", "Mental Health"
- Situation: Add card/link for "Assessment"

**Step 2: Verify all pages build**

Run: `npm run build`
Expected: Build succeeds with no errors

**Step 3: Commit**

```bash
git add src/components/Header.astro src/pages/
git commit -m "feat: update navigation with links to all new pages"
```

---

## Final Verification

After all tasks complete:

1. Run full build: `npm run build`
2. Run dev server and test all new pages: `npm run dev`
3. Verify all internal links work
4. Check mobile responsiveness on key pages

---

## Reference: Page Template Pattern

All new pages should follow this structure (based on existing pages):

```astro
---
import BaseLayout from '../../layouts/BaseLayout.astro';
import Callout from '../../components/Callout.astro';
---

<BaseLayout title="Page Title" description="Meta description for SEO.">
  <!-- Page Header -->
  <section class="bg-primary text-white py-12">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <nav class="text-sm mb-4">
        <a href="/" class="text-gray-300 hover:text-white hover:no-underline">Home</a>
        <span class="mx-2 text-gray-400">/</span>
        <a href="/section/" class="text-gray-300 hover:text-white hover:no-underline">Section</a>
        <span class="mx-2 text-gray-400">/</span>
        <span>Page Title</span>
      </nav>
      <h1 class="text-3xl md:text-4xl font-bold text-white mb-4">Page Title</h1>
      <p class="text-xl text-gray-200 max-w-3xl">
        Brief description of the page content.
      </p>
    </div>
  </section>

  <!-- Content sections follow... -->
</BaseLayout>
```

Use consistent section patterns:
- `<section class="py-12">` for regular sections
- `<section class="bg-surface py-12">` for alternating background
- `max-w-3xl` for prose content
- `max-w-7xl` for wider layouts with cards/grids

---

## Notes

- Import paths vary by page depth (../../ vs ../../../)
- Use Callout component for important notices (types: info, warning, success, danger)
- External links: `target="_blank" rel="noopener"`
- Maintain consistent heading hierarchy (h1 in header, h2 for sections, h3 for subsections)
- Keep content accessible - use semantic HTML, descriptive link text
