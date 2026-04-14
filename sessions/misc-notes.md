---
title: >-
  I had this Java code: /** * Generates code from your model files on save. * *
  Se
updated: 2026-01-09 20:06:03Z
created: 2026-01-07 12:39:41Z
latitude: 48.11726600
longitude: -1.67779260
altitude: 0.0000
---

I had this Java code: /** * Generates code from your model files on save. * * See https://www.eclipse.org/Xtext/documentation/303_runtime_concepts.html#code-generation */ @SuppressWarnings("all") public class FmlGenerator extends AbstractGenerator { @Override public void doGenerate(final Resource resource, final IFileSystemAccess2 fsa, final IGeneratorContext context) { } } and in Java 11 it has been migrated as follows: public class FmlGenerator extends AbstractGenerator { @Override public void doGenerate(Resource resource, IFileSystemAccess2 fsa, IGeneratorContext context) { } } why final has disappeared? why @SuppressWarnings("all") is no longer here? Is it a correct migration?

https://github.com/FAMILIAR-project/familiar-language/commit/e397412e01621cd2f57702a2ee974e6bb8e69e10#diff-931d1524e573aadce9573f5721839dd57779f4f7f2e3ce64aeba3874151363dfL11

final disappeared because it’s redundant in Java 8+
✔ @SuppressWarnings("all") disappeared because it’s bad practice today

https://chatgpt.com/c/695e52d9-93fc-8328-ac90-4f57c4d32365

impressive for generating test cases with some FM knowledge (eg about dead features and false optionals)

out of the scope, but related: 

https://chatgpt.com/share/e/69615cbb-830c-800a-929b-ccc93af318b5 
quite promising, but wrong with false optional
closed for FAMILIAR but many errors (syntax)