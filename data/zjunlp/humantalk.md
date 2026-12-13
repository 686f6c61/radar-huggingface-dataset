# zjunlp/HumanTalk

## Resumen

HumanTalk es un modelo de lenguaje de 12B parámetros especializado en la reescritura y pulido de texto en chino. Lo desarrolla el grupo zjunlp (Zhejiang University NLP) como un ajuste fino supervisado y con DPO sobre google/gemma-4-12B-it. Su propósito es convertir texto chino con "sabor a IA" —traducciones literales, frases largas apiladas, documentación técnica excesivamente comprimida— en chino natural y legible, preservando estrictamente el significado original, las cifras, la terminología técnica, los bloques de código y la estructura Markdown.

El modelo es relevante porque resuelve un problema muy concreto del ecosistema chino: la baja legibilidad del texto generado o traducido por máquinas, sin recurrir a servicios en la nube. Se ejecuta íntegramente en local, y el autor indica que funciona en un MacBook con 16 GB de memoria usando cuantizaciones GGUF de hasta 7,4 GB. Ofrece versiones Q4_K_M, Q6_K, Q8_0 y bf16, y es compatible con transformers, vLLM, llama.cpp y Ollama, además de exponer una API compatible con OpenAI y poder integrarse como Skill en Claude Code o Codex.

La ficha se basa en la model card y los metadatos publicados en Hugging Face. El modelo está licenciado bajo Apache 2.0, soporta únicamente chino y su pipeline es text-generation con capacidad image-text-to-text heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (gemma4_unified, ajuste fino del base google/gemma-4-12B-it) |
| Parámetros totales | 11.959.730.176 (~12B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M, Q6_K, Q8_0, bf16 (GGUF); safetensors en bf16 |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

HumanTalk parte de google/gemma-4-12B-it, un transformer denso de aproximadamente 12B parámetros, y se entrena mediante un ajuste fino con LoRA seguido de optimización por preferencias (DPO), según indican las etiquetas del repositorio. El dataset de entrenamiento es zjunlp/HumanTalk-data, publicado junto al modelo. La model card describe el objetivo de entrenamiento como una tarea de reescritura con restricciones estrictas: conservar el significado, los números, los términos profesionales, los bloques de código y la estructura Markdown del original, modificando únicamente lo necesario para mejorar la legibilidad.

El autor no detalla el número de tokens de entrenamiento ni la composición exacta del dataset en la información disponible. La evaluación publicada se realizó sobre 100 borradores no vistos durante el entrenamiento, distribuidos en cinco escenarios: artículos académicos (25), documentación técnica (25), material didáctico (15), copy de producto (15) y blogs académicos (20). El juicio se hizo con Claude Sonnet 5.5 como evaluador ciego, comparando dos reescrituras sin acceso al original ni al nombre del modelo, con puntuaciones relativas de −2 a +2 en tres dimensiones: carga de lectura, organización de la información y coherencia gramatical.

## Capacidades

- Reescritura y pulido de texto en chino: convierte texto con estilo "de IA" en chino natural, corrigiendo traducciones literales, frases largas y falta de conectores.
- Preservación de contenido: mantiene el significado, las cifras, la terminología técnica, los bloques de código y la estructura Markdown del original.
- Procesamiento de documentos largos: la interfaz de línea de comandos y la web permiten dividir textos largos en fragmentos mediante un conmutador configurable.
- Entrada multimodal: hereda del modelo base la capacidad image-text-to-text, aunque la model card no documenta su uso en la tarea de pulido.
- Integración como herramienta: puede instalarse como Skill en Claude Code y Codex.
- Servicio local con API compatible con OpenAI: permite integrarlo en pipelines existentes sin depender de la nube.
- Interfaz web local: carga de archivos .docx, PDF, .txt y .md, visualización en streaming de las modificaciones y conservación del historial de pulido.
- No se documentan capacidades de tool calling, razonamiento multi-paso ni agentes autónomos más allá de la integración como Skill.

## Casos de uso

- Pulido de artículos académicos: investigadores y estudiantes de posgrado pueden pasar un borrador en chino por `humantalk polish draft.md -o polished.md` para mejorar la legibilidad sin alterar cifras ni terminología, algo crítico en publicaciones revisadas por pares.
- Documentación técnica: los equipos de ingeniería pueden integrar el modelo en su pipeline de documentación para reescribir manuales y guías generadas automáticamente, conservando bloques de código y estructura Markdown.
- Traducción y localización: los equipos de localización pueden usar el modelo como paso posterior a una traducción automática para eliminar el estilo de traducción literal y obtener chino natural, manteniendo los términos técnicos intactos.
- Copy de producto y marketing: los equipos de contenido pueden pulir textos de producto generados por IA para que suenen humanos, con una interfaz web que muestra las modificaciones en streaming.
- Edición de blogs académicos: los divulgadores pueden reescribir entradas técnicas densas para hacerlas más legibles manteniendo la precisión de los datos.
- Procesamiento por lotes en local: mediante la API compatible con OpenAI y el servidor local (`humantalk serve`), se pueden procesar lotes de documentos en máquinas con 16 GB de memoria, sin enviar contenido sensible a servicios externos.
- Integración en asistentes de código: instalado como Skill en Claude Code o Codex, el modelo puede pulir automáticamente la documentación y los comentarios generados durante el desarrollo.

## Benchmarks y rendimiento

La model card reporta una evaluación de legibilidad con juicio ciego de Claude Sonnet 5.5 sobre 100 borradores no vistos. HumanTalk, con un prompt breve, supera en legibilidad a Claude Opus 5.5, GPT-6.1 Sol y DeepSeek Flash usando el mismo prompt. Frente al prompt nature-polishing de Yuan1z0825/nature-skills, HumanTalk sigue por delante de Claude Opus 5.5 y DeepSeek Flash, y ligeramente por delante de GPT-6.1 Sol. No se publican cifras numéricas de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

| Evaluación | Resultado reportado |
|---|---|
| Legibilidad frente a Claude Opus 5.5 (mismo prompt) | HumanTalk por delante |
| Legibilidad frente a GPT-6.1 Sol (mismo prompt) | HumanTalk por delante |
| Legibilidad frente a DeepSeek Flash (mismo prompt) | HumanTalk por delante |
| Legibilidad frente a nature-polishing (Claude Opus 5.5, DeepSeek Flash) | HumanTalk por delante |
| Legibilidad frente a nature-polishing (GPT-6.1 Sol) | HumanTalk ligeramente por delante |
| MMLU / HumanEval / GSM8K | no disponible |

## Requisitos de hardware

- VRAM estimada: la versión GGUF Q4_K_M ocupa 7,4 GB; Q6_K y Q8_0 requieren más memoria; bf16 necesita aproximadamente 24 GB (12B parámetros a 2 bytes por parámetro, más overhead).
- El autor indica que funciona en un MacBook con 16 GB de memoria usando las cuantizaciones GGUF.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, una RTX 4090 (24 GB) puede ejecutar bf16 y cuantizaciones altas, y GPUs de 8-12 GB pueden ejecutar Q4_K_M.
- Cabe en GPU de consumo: sí, con cuantizaciones GGUF en GPUs de 8 GB o más; en Apple Silicon con memoria unificada de 16 GB.
- Opciones de despliegue: transformers, vLLM, llama.cpp, Ollama, servidor local con API compatible con OpenAI (`humantalk serve`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| HumanTalk (zjunlp) | ~12B | no disponible | zh | Apache 2.0 | Pulido y reescritura de chino |
| google/gemma-4-12B-it | ~12B | no disponible | multilingüe | no disponible | Modelo base generalista |
| Claude Opus 5.5 | no disponible | no disponible | multilingüe | propietaria | Modelo generalista cerrado |
| GPT-6.1 Sol | no disponible | no disponible | multilingüe | propietaria | Modelo generalista cerrado |
| DeepSeek Flash | no disponible | no disponible | multilingüe | no disponible | Modelo generalista |

La comparativa se limita a los modelos citados en la evaluación del autor; no se dispone de datos de parámetros, contexto ni licencia de los modelos cerrados. No se han identificado otros modelos abiertos especializados en pulido de chino en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta chino; no está entrenado para otros idiomas.
- Riesgo de alucinación: aunque el entrenamiento impone preservar el significado y las cifras, no hay garantía formal de fidelidad; se recomienda revisión humana en contextos críticos.
- La evaluación se basa en un juez automático (Claude Sonnet 5.5) sobre 100 muestras, lo que introduce sesgos del evaluador y un tamaño de muestra limitado.
- No se documentan sesgos específicos del modelo; al derivar de gemma-4-12B-it, puede heredar los sesgos del modelo base.
- La longitud de contexto no está especificada; los textos largos requieren fragmentación manual, con el riesgo de perder coherencia entre fragmentos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base gemma-4-12B-it, que pueden imponer restricciones adicionales.
- El modelo está orientado a reescritura, no a generación libre ni a razonamiento general; su uso fuera de la tarea de pulido puede dar resultados pobres.
- La capacidad image-text-to-text heredada no está documentada ni validada para la tarea principal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zjunlp/HumanTalk
- Dataset: https://huggingface.co/datasets/zjunlp/HumanTalk-data
- Repositorio GitHub: https://github.com/zjunlp/HumanTalk
- Guía de uso: https://github.com/zjunlp/HumanTalk/blob/main/docs/USAGE.md
- Evaluación: https://github.com/zjunlp/HumanTalk/blob/main/eval/README.md
- Salidas de evaluación: https://github.com/zjunlp/HumanTalk/blob/main/eval/outputs.jsonl
- AGENTS.md: https://huggingface.co/zjunlp/HumanTalk/blob/main/AGENTS.md
- README en inglés: https://huggingface.co/zjunlp/HumanTalk/blob/main/README_en.md
- Licencia: https://huggingface.co/zjunlp/HumanTalk/blob/main/LICENSE
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Prompt nature-polishing referenciado: https://github.com/Yuan1z0825/nature-skills
