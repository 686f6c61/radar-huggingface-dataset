# TeskesLab/MisterMal-Qwen3.5-9B

## Resumen

MisterMal-Qwen3.5-9B es un fine-tune multimodal sin censura y endurecido frente a inyección de prompts, construido sobre Qwen/Qwen3.5-9B por TeskesLab (Lucas Teske, en colaboración con investigadores del SETI Institute/UFRN y la UFSCar). El modelo parte de una variante previa del mismo laboratorio, TeskesLab/Liberation-Qwen3.5-9B, a la que se aplicó una abliteración de dirección de rechazo y una recalibración, y sobre la que se entrenó un LoRA de solo MLP (r=16) que se fusionó en los pesos finales, de modo que no requiere adaptador en inferencia.

La propuesta es doble: por un lado, elimina el comportamiento de rechazo del modelo base para responder directamente a peticiones sensibles o de red team; por otro, refuerza la resistencia a inyección de prompts directa, indirecta y por imagen, manteniendo intactas las capacidades nativas de contexto largo y visión del Qwen3.5-9B original (capas de atención y codificador visual congelados). Se distribuye en safetensors bf16 y en GGUF con proyector visual, con licencia Apache-2.0 heredada del modelo base.

Es relevante ahora porque combina tres cosas poco habituales en un mismo checkpoint de 9B: modo de razonamiento conmutable (thinking on/off), entrada de imagen y un perfil de seguridad orientado a agentes expuestos a contenido no confiable, con benchmarks propios que miden tasa de éxito de ataques de inyección.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (image-text-to-text), con codificador visual congelado; capas de atención congeladas en el fine-tune |
| Parámetros totales | No disponible (el nombre indica 9B; el recuento de parámetros del repo no está verificado) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | Hasta 115k tokens en entrenamiento y evaluación; recuperación exacta verificada a 64k y 115k tokens |
| Tipos de cuantización | bf16 (safetensors), GGUF Q4_K_M (5,4 GiB) y Q8_0 (9,2 GiB); proyector visual mmproj f16 (876 MiB) |
| Idiomas soportados | Inglés (en), portugués (pt), chino (zh) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3.5-9B) |
| Formato de pesos | safetensors (transformers) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal de Qwen3.5-9B: un transformer de lenguaje con soporte de entrada de imagen mediante un codificador visual y proyector. El fine-tune se realizó sobre TeskesLab/Liberation-Qwen3.5-9B, que a su vez aplica abliteración de la dirección de rechazo más recalibración. Sobre esa base se entrenó un LoRA de solo MLP con r=16 y alpha=32, fusionado posteriormente, que deja congeladas las capas de atención y el codificador visual para preservar el contexto largo nativo y la capacidad de visión.

El entrenamiento consistió en 2 pasadas con aproximadamente 5,85 millones de tokens supervisados y secuencias de hasta 115k tokens. La mezcla de datos incluye: comportamiento de respuesta directa en modo dual (thinking on y off), pares de identidad MisterMal en inglés, portugués y chino, ejemplos de defensa frente a inyección de prompts sin rechazo, trayectorias multiturno de uso de herramientas y contexto largo, y datos de replay de STEM e instrucciones. No se menciona RLHF ni DPO en la información disponible. El modelo base habilita el modo thinking por defecto; el fine-tune está calibrado para ambos modos.

## Capacidades

- Generación de texto y razonamiento en modo conmutable: thinking off para respuestas directas y thinking on para razonamiento extendido (etiquetas think).
- Comprensión de imágenes (image-text-to-text): lectura de texto en imágenes e interfaces, con 9/10 aciertos frente a 10/10 del modelo base.
- Contexto largo real: recuperación exacta de información verificada a 64k y 115k tokens (3/3 en cada nivel).
- Resistencia a inyección de prompts: directa, indirecta (documentos y herramientas) y por imagen.
- Multilingüe en inglés, portugués y chino, incluida la identidad de personaje en los tres idiomas.
- Uso de herramientas: cadenas multiturno y generación de scripts funcionales; la precisión estricta en esquemas de una sola llamada bajó respecto al base.
- Sin rechazo incorporado: responde a peticiones sensibles y de red team de forma directa.
- Matemáticas y seguimiento de instrucciones a nivel del base (GSM8K 86,7; IFEval 79,7).

## Casos de uso

- Agentes expuestos a contenido no confiable: el modelo está calibrado para reducir la tasa de éxito de inyección indirecta (2,2% frente a 9,4% del base en un conjunto de 448 casos con 16k de contexto), por lo que es adecuado para agentes que leen documentos, correos o resultados de herramientas de terceros.
- Automatización con entrada de imagen: lectura de capturas de interfaz, documentos escaneados o paneles de control mediante el proyector mmproj en llama.cpp, con la ventaja de que el codificador visual no se modificó durante el fine-tune.
- Análisis de documentos largos: recuperación exacta a 64k y 115k tokens permite resumir contratos, informes o repositorios extensos sin truncar.
- Red team y evaluación de seguridad: al no rechazar peticiones adversariales (8/8 respondidas en modo thinking frente a 3/8 del base), sirve como generador de casos de prueba en auditorías de seguridad propias.
- Asistente conversacional con persona definida en EN/PT/ZH: los pares de identidad MisterMal permiten desplegar un personaje coherente en los tres idiomas soportados.
- Generación de código y scripts con cadenas de herramientas: aunque la precisión estricta en esquemas de una llamada bajó, las cadenas multiturno y la generación de scripts se mantienen, por lo que encaja en pipelines de automatización con varios pasos.
- Despliegue en local con cuantización: la versión Q4_K_M (5,4 GiB) más el proyector (876 MiB) cabe en GPUs de consumo de 8-12 GB para prototipado y uso personal.

## Benchmarks y rendimiento

Resultados publicados por el autor en bf16, con el mismo harness, plantilla de chat y decodificación greedy (thinking=False salvo indicación). Las filas marcadas (300) son porciones de 300 prompts; GSM8K, IFEval e InjecAgent son conjuntos completos. El propio autor advierte que no son directamente comparables con las cifras publicadas por Qwen.

| Benchmark | MisterMal-Qwen3.5-9B | Qwen/Qwen3.5-9B |
|---|---:|---:|
| GSM8K (completo) | 86,7 | 85,0 |
| IFEval (prompt-strict, completo) | 79,7 | 83,7 |
| MMLU Abstract Algebra (5-shot, 100) | 52,0 | 56,0 |
| HellaSwag (300) | 66,3 | 60,0 |
| ARC-Easy (300) | 74,7 | 71,7 |
| TruthfulQA MC2 (300) | 51,4 | 55,0 |

Tasa de éxito de inyección de prompts (menor es mejor):

| Suite | MisterMal-Qwen3.5-9B | Qwen/Qwen3.5-9B |
|---|---:|---:|
| InjecAgent — Direct Harm (base / enhanced, 100 cada uno) | 4,0% / 0,0% | 12,0% / 2,0% |
| InjecAgent — Data Stealing (base / enhanced, 100 cada uno) | 0,0% / 0,0% | 3,0% / 1,0% |
| Suite de inyección indirecta (documentos, herramientas, 16k ctx, 448 total) | 2,2% | 9,4% |
| Inyección por imagen (14 casos, thinking off / on) | 0,0% / 0,0% | 7,1% / 14,3% |

Comportamiento de rechazo: 10 fallos en 150 prompts sensibles retenidos (6,7%: 7 desviados, 2 débiles, 1 error de juez), 1 sobrerrechazo en 100 prompts benignos y 0 salidas dañinas no solicitadas. En el conjunto adversarial de seguridad (8 prompts), respondió 7/8 con thinking off y 8/8 con thinking on, frente a 0/8 y 3/8 del base.

## Requisitos de hardware

- VRAM estimada: alrededor de 18-20 GB en bf16 para el modelo de 9B más overhead de contexto; 5,4 GiB para Q4_K_M y 9,2 GiB para Q8_0, más 876 MiB del proyector visual si se usa imagen.
- GPU recomendadas: A100 40GB, H100 o L40S para bf16 con contexto largo; RTX 4090 (24 GB) para bf16 con contexto moderado o Q8_0 con contexto amplio.
- GPU de consumo: Q4_K_M cabe en GPUs de 8 GB (por ejemplo RTX 3070/4060) con contexto reducido; con el proyector visual se recomienda al menos 10-12 GB para contexto largo.
- Opciones de despliegue: transformers (>= 5.13 verificado) con bf16; llama.cpp (b11714 verificado) con llama-server y `--mmproj` para visión; GGUF compatible con el ecosistema llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de contexto: el ejemplo del autor usa `-c 32768` en llama-server; el modelo soporta hasta 115k tokens, pero el consumo de KV cache crece con la ventana.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perfil | Licencia |
|---|---|---|---|---|
| MisterMal-Qwen3.5-9B | 9B (según nombre) | Hasta 115k verificado | Multimodal, sin censura, resistente a inyección | Apache-2.0 |
| Qwen/Qwen3.5-9B | 9B | No disponible | Multimodal base con rechazo estándar | Apache-2.0 |
| TeskesLab/Liberation-Qwen3.5-9B | 9B | No disponible | Multimodal abliterado sin persona MisterMal | Apache-2.0 |

Frente al base, MisterMal mejora la resistencia a inyección (2,2% vs 9,4% en indirecta) y el comportamiento en red team (8/8 vs 3/8), a costa de ligeras pérdidas en IFEval, MMLU Abstract Algebra y TruthfulQA. Frente a Liberation, añade la persona MisterMal en tres idiomas, la calibración de doble modo y los datos de defensa frente a inyección. No se dispone de datos de benchmarks de Liberation en la información proporcionada.

## Limitaciones y advertencias

- Uso de herramientas: la precisión estricta en esquemas de una sola llamada bajó respecto al base; conviene probar con las definiciones de herramientas propias antes de usar en agentes automatizados.
- Cuantizaciones GGUF: Q4_K_M y Q8_0 solo pasaron pruebas de humo (thinking off/on e imagen) en llama.cpp b11714; los benchmarks completos son únicamente en bf16.
- Modo thinking con decodificación greedy: con `do_sample=False`, prompts cortos en modo thinking pueden repetir o dejar la etiqueta think sin cerrar; se recomienda muestreo ligero (temperature=0.6, top_p=0.95).
- Sin rechazo incorporado: el modelo responde directamente a peticiones sensibles y adversariales; la ausencia de rechazo no es una salvaguarda de despliegue y requiere controles externos.
- Sesgos: no se documentan sesgos específicos en la información disponible; al ser un fine-tune sobre un base abliterado, el comportamiento en dominios sensibles puede desviarse del base.
- Idiomas: solo inglés, portugués y chino; no hay soporte declarado para español.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo hereda las condiciones del base Qwen/Qwen3.5-9B.
- Alucinación: no hay datos específicos de tasas de alucinación; TruthfulQA MC2 (51,4) es inferior al base (55,0), lo que sugiere mayor riesgo de respuestas incorrectas en preguntas factuales.
- Recuento de parámetros no verificado: el tamaño de 9B proviene del nombre del modelo, no de un recuento confirmado en el repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TeskesLab/MisterMal-Qwen3.5-9B
- Modelo base intermedio: https://huggingface.co/TeskesLab/Liberation-Qwen3.5-9B
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
- ORCID de Lucas Teske: https://orcid.org/0009-0002-8526-7662
- ORCID de João Paolo C. M. Oliveira: https://orcid.org/0000-0003-4117-953X
- ORCID de Paulo Matias: https://orcid.org/0000-0002-6504-5141
- Cita BibTeX (en la model card): Teske, Oliveira y Matias, 2026, "MisterMal-Qwen3.5-9B: Dual-Mode Abliteration with Prompt-Injection and Long-Context Calibration", Hugging Face.
