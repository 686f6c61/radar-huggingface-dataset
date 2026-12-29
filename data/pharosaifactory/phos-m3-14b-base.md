# PharosAIFactory/Phos-M3-14B-base

## Resumen
Phos-M3-14B-base es un modelo de lenguaje base de ~14.000 millones de parámetros desarrollado por el proyecto Pharos AI Factory (liderado por el ATHENA Research Center junto con NTUA, NCSRD y GRNET). Se obtiene mediante preentrenamiento continuado (CPT) de Ministral-3-14B-Base-2512 sobre aproximadamente 206.500 millones de tokens de texto multilingüe curado, con énfasis especial en griego moderno y griego antiguo.

El modelo utiliza la arquitectura Mistral 3 de tipo decoder-only transformer, conserva el tokenizador original de Ministral 3 sin ampliaciones de vocabulario y extiende el contexto de forma progresiva hasta 256K tokens (16K → 64K → 256K). Su relevancia radica en cubrir una carencia habitual en los modelos abiertos de gran tamaño: el rendimiento sólido en griego y en lenguas europeas menos representadas, manteniendo las capacidades generales en inglés gracias a una fusión SLERP (t = 0.75) con los pesos originales de Ministral-3-14B-Base-2512.

Se distribuye como modelo base (sin ajuste por instrucciones), por lo que no está pensado como asistente conversacional. La versión conversacional equivalente es Phos-M3-14B-SFT-0810. Los pesos se publican con licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura Mistral 3; incluye codificador visual pero no se entrenó) |
| Parametros totales | 13.945.031.680 (~14B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 256K tokens (extensión progresiva 16K → 64K → 256K) |
| Tipos de cuantizacion | No especificado en la informacion disponible (pesos en safetensors; cuantizaciones GGUF/AWQ/GPTQ no publicadas por el autor) |
| Idiomas soportados | Griego moderno (el), griego antiguo (grc), inglés (en) y ~40 lenguas europeas y vecinas: bg, cs, da, de, es, et, fi, fr, ga, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, sk, sl, sv, be, ca, eu, gl, hy, hyw, is, la, mk, nb, nn, ru, sq, sr, tr, uk |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
El modelo es un transformer de tipo decoder-only de la familia Mistral 3, sin mezcla de expertos (denso). El preentrenamiento continuado se realizó solo sobre texto: se entrenó el decoder de texto y se mantuvieron congelados el codificador visual y el proyector visión-lenguaje del modelo base, de modo que las capacidades visuales no se han potenciado en esta versión. El tokenizador es el original de Ministral 3, sin extensión de vocabulario.

El corpus de CPT se seleccionó a partir de más de 3,3 billones de tokens puntuados, de los que se escogieron 214.500 millones (≈206.500 millones consumidos en el entrenamiento). La composición es: monolingüe 55,6%, instrucción 18,3%, datos paralelos 13,4%, multilingüe 9,8%, código 2,0% y matemáticas 0,9%. Las fuentes incluyen FineWeb2 y FinePDFs filtrados por calidad educativa (top 1% en la mayoría de lenguas de la UE, top 5–10% en griego y griego antiguo), EUR-Lex, ParlaMint, OpenGov, MultiUN, Europarl, Wikipedia en griego, corpus legales griegos, libros de texto griegos y conjuntos sintéticos con trazas de razonamiento. Se aplicó redacción de datos personales sobre las fuentes web y PDF.

El entrenamiento se ejecutó con NVIDIA Megatron-Bridge en 32 GPU NVIDIA H200 (4 nodos × 8), con precisión mixta FP8 por bloques en las capas internas del transformer (primera y última capa en BF16), paralelismo de datos, tensor, secuencia y contexto, AdamW con recorte de gradiente y FlashAttention con máscara de atención entre documentos en secuencias empaquetadas. Se siguió un esquema de extensión de contexto en tres etapas (16K/170B tokens, 64K/30B tokens, 256K/6,5B tokens) con tamaño de lote global de ~16,8M tokens. El modelo final se construye promediando varios checkpoints de CPT y fusionando el resultado con Ministral-3-14B-Base-2512 mediante SLERP (t = 0.75) para recuperar parte de las capacidades en inglés que se degradan durante el CPT centrado en griego. No se documenta RLHF ni DPO en esta versión (es un modelo base).

## Capacidades
- Generación de texto en griego moderno, griego antiguo, inglés y ~40 lenguas europeas, con especial énfasis en griego.
- Razonamiento y conocimiento general, reforzados con datos de instrucción, razonamiento y cadenas de pensamiento del corpus de CPT.
- Matemáticas y código en medida limitada (2,0% de código y 0,9% de matemáticas en el corpus).
- Traducción multilingüe, incluida la traducción desde y hacia griego antiguo, apoyada en fuentes paralelas filtradas por par de idiomas.
- Conocimiento específico de historia, cultura, derecho y textos escolares griegos.
- Procesamiento de contexto largo de hasta 256K tokens, útil para documentos completos y PDF largos.
- Funcionalidad de imagen-texto declarada en la pipeline (`image-text-to-text`) y proyector visual presente, pero el codificador visual no fue entrenado en esta versión: las capacidades visuales no están validadas por el autor.
- No dispone de ajuste por instrucciones ni de formato de chat: no es adecuado como asistente conversacional directo.

## Casos de uso
- Procesamiento de documentos griegos largos: el contexto de 256K tokens permite ingerir expedientes, actas parlamentarias o libros completos sin troceado agresivo, lo que resulta adecuado para tareas de resumen extractivo y búsqueda de información en corpus griegos.
- Investigación en humanidades y estudios clásicos: el modelo cubre griego antiguo y dispone de datos de traducción paralela, por lo que sirve como base para fine-tuning en traducción, anotación y análisis de textos clásicos.
- Aplicaciones de travesía (LLM base para fine-tuning de dominio): al ser un modelo base sin sesgos de formato conversacional, es un punto de partida para SFT en dominios legales, educativos o administrativos en griego y otras lenguas europeas.
- Traducción automática multilingüe entre lenguas europeas: los datos paralelos (MultiUN, Europarl, WikiMatrix) favorecen tareas de traducción, y el modelo puede integrarse en pipelines de traducción con fine-tuning supervisado posterior.
- Búsqueda y recuperación aumentada en corpus multilingües: los 256K tokens de contexto permiten concatenar múltiples pasajes recuperados y sintetizar respuestas con citas en griego, inglés y otras lenguas.
- Evaluación comparativa de modelos europeos: para equipos que quieran medir el impacto de CPT en griego frente a Ministral-3-14B-Base-2512, este modelo sirve de referencia reproducible con licencia permisiva.
- Generación de material educativo en griego: los libros de texto y corpus escolares griegos del entrenamiento facilitan tareas de generación de ejercicios y resúmenes pedagógicos, siempre con revisión humana.
- Base para experimentos de razonamiento y matemáticas: aunque el porcentaje de código y matemáticas es bajo, el modelo incluye datos de instrucción y QA con trazas de razonamiento, por lo que es apto como base para fine-tuning en esas áreas.

## Benchmarks y rendimiento
La model card anuncia la evaluación con el Pharos Evaluation Suite (26 benchmarks sobre conocimiento griego, historia y cultura, comprensión multitarea en griego, razonamiento de sentido común, traducción incluido griego antiguo, matemáticas y código), usando un fork de `lm-evaluation-harness` v0.4.11. Sin embargo, la tabla de resultados aparece vacía (marcada con TODO) en la información disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (orientativa, no publicada por el autor):
  - BF16 completo (~14B parámetros + overhead): ~28–30 GB de VRAM.
  - FP8 (~14B parámetros): ~14–16 GB.
  - Cuantización 8 bits: ~16–18 GB.
  - Cuantización 4 bits (GGUF Q4 u similar, si la comunidad las genera): ~8–10 GB.
- GPU recomendadas: H100/H200 para entrenamiento o inferencia a contexto completo; A100 80GB para inferencia BF16 con contexto largo; L40S o RTX 6000 Ada para BF16 con lote pequeño.
- ¿Cabe en consumer GPU?: en FP16/BF16 no en tarjetas de 24 GB; con cuantización 4 bits puede encajar en una RTX 4090 (24 GB) o RTX 5090 (32 GB) para secuencias moderadas. El contexto de 256K exige memoria adicional considerable (la caché KV crece con la longitud).
- Opciones de despliegue: transformers (librería declarada), Megatron-Bridge para entrenamiento/CPT, y en general stacks compatibles con arquitectura Mistral 3 (vLLM, TGI y llama.cpp cuando existan convertidores adecuados; el autor no publica pesos GGUF). No se han publicado instrucciones específicas de despliegue ni cuantizaciones oficiales.
- Latencia y throughput: no disponible (no se publican medidas).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas destacados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phos-M3-14B-base | ~14B | Hasta 256K | Griego (moderno y antiguo), inglés, ~40 europeas | Apache-2.0 | Hugging Face |
| Mistralai/Ministral-3-14B-Base-2512 | ~14B | No disponible en la información | Inglés predeterminado, multilingüe | Apache-2.0 (heredada) | Hugging Face |
| Phos-M3-14B-SFT-0810 | No disponible (derivado de ~14B) | No disponible | Griego y europeas | No disponible en la información | Hugging Face |
| Modelos europeos comparables (p. ej. Mistral base o Llama 3 13B) | 7–14B | 32K–128K típico | Multilingüe europeo genérico | Licencias específicas | No disponible como comparación verificada |

La comparación directa más relevante es frente al modelo base del que parte: Phos-M3-14B-base mantiene el tamaño, la arquitectura y el tokenizador de Ministral-3-14B-Base-2512, amplia el contexto declarado hasta 256K y añade entrenamiento intensivo en griego; como contrapartida, puede haber pérdida de capacidades en inglés (mitigada parcialmente por la fusión SLERP).

## Limitaciones y advertencias
- Es un modelo base sin ajuste por instrucciones ni formato de chat: puede producir continuaciones incoherentes si se usa como asistente conversacional. Para ello se recomienda Phos-M3-14B-SFT-0810 o un fine-tuning específico.
- La model card tiene secciones incompletas (resultados de evaluación y detalles de la fusión marcados con TODO), por lo que los números de benchmarks definitivos no están disponibles.
- Riesgo de alucinación inherente a los modelos de ~14B y a los datos web/PDF utilizados, incluso con filtros de calidad y redacción de PII.
- El codificador visual y el proyector están presentes pero no entrenados: no asuma capacidades de imagen-texto verificadas.
- Los datos de entrenamiento proceden de fuentes con licencias permisivas y se eliminaron partes no comerciales, pero no se descarta ruido residual en corpus legales y web.
- El contexto efectivo de 256K depende de la memoria disponible; sin cuantizaciones específicas ni kernels optimizados, la inferencia a longitudes máximas puede ser inviable en hardware de consumo.
- Licencia Apache-2.0 permite uso comercial sin restricciones, pero al derivar de Ministral-3-14B-Base-2512 conviene revisar la documentación del modelo base por si impone condiciones adicionales.
- No se publican cuantizaciones oficiales (GGUF, AWQ, GPTQ), por lo que la comunidad debe generarlas si necesita despliegue en consumo.

## Enlaces
- Hugging Face: https://huggingface.co/PharosAIFactory/Phos-M3-14B-base
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Base-2512
- Versión conversacional (SFT): https://huggingface.co/PharosAIFactory/Phos-M3-14B-SFT-0810
- Proyecto Pharos AI Factory: https://www.pharos-aifactory.eu/
- Fork de lm-evaluation-harness (evaluación Pharos, v0.4.11): no disponible como enlace directo en la información proporcionada.
- Paper técnico: no disponible.
- Demo: no disponible.
