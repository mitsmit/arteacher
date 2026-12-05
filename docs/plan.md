# Painting Tutor plan (short)

Full plan: https://claude.ai/artifact/ENc7vqu8oLqU1gbnKxYGrY

## Image sources
Core: Art Institute of Chicago (CC0, API), The Met (CC0, API; use the v1.1 search, since v1 search was retired on 2026-10-01), National Gallery of Art (CC0, open data on GitHub + IIIF). Add Yale Center for British Art for Turner and Constable. Use Wikimedia Commons for famous works held by museums without open APIs (Tate, National Gallery London, MoMA, Musée d'Orsay), storing the licence per image. Fetch images server-side and cache them.

## Stack
Expo + Expo Router (one TypeScript codebase for web, iOS, Android); canvas on web and React Native Skia on phones for image analysis; Supabase for data, images and auth; Claude API (claude-opus-5-5, image input, structured JSON output) to write lessons, generated in bulk with the Batches API and reviewed by a teacher.

## Lesson framework (10 lenses)
Overview, Composition, Value, Colour, Light and shadow, Edges, Brushwork, Mood, Technique, Paint it (size and start-small advice, surface, paint list, ordered steps, region mixes).

## Build order
1. Prototype (this repo)
2. Expo app scaffold; move analysis code into a shared TypeScript package
3. Import scripts for NGA, AIC, The Met, Yale
4. Lesson generation pipeline with teacher review
5. Student progress and compare-your-painting feature
6. Release web first, then iOS and Android
