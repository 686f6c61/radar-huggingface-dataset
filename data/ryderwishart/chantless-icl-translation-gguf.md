# ryderwishart/chantless-icl-translation-gguf

## Resumen

Chantless ICL Translation GGUFs es una familia de modelos cuantizados de forma selectiva, publicada por ryderwishart, orientada a traducción few-shot mediante in-context learning (ICL) hacia lenguas de bajos recursos y escrituras no latinas. No se trata de un modelo entrenado desde cero ni de un fine-tune: parte de los pesos de Qwen/Qwen3.8-27B y Qwen/Qwen3-4B y aplica una cuantización de precisión mixta guiada por un análisis funcional por capas, manteniendo en alta precisión las capas de atención responsables de la inducción en contexto y comprimiendo agresivamente las FFN asociadas a conocimiento memorizado.

El problema que aborda es concreto: la cuantización uniforme (Q4_K_M, Q3_K, Q2_K) degrada de forma silenciosa los circuitos de atención que sostienen el aprendizaje en contexto, lo que provoca pérdida de etiquetas de formato, filtraciones hacia inglés u otras lenguas de altos recursos y colapso en escrituras raras cuando el modelo debe traducir a idiomas que no ha visto en preentrenamiento. La propuesta es conservar precisión en esas capas críticas y rebajar el resto, sin reentrenar ningún peso.

El resultado son ficheros GGUF listos para usar en llama.cpp, Ollama y LM Studio (el de 27B) o en un fork parcheado de llama.cpp (los de 4B), con licencia Apache-2.0 y recetas auditables en forma de máscaras JSON de 6 a 28 KB. La relevancia actual está en que permite despliegue totalmente offline en hardware de consumo (una GPU de 24 GB o un Mac de 24–32 GB) para flujos de traducción de lenguas minoritarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Qwen3); el autor menciona arquitecturas híbridas Full-Attention / Gated-DeltaNet como objeto de estudio, sin detallar la configuración exacta de cada base |
| Parametros totales | 27.320.697.856 (según safetensors del modelo base; el repositorio incluye variantes de 27B y 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Precisión mixta por capas: Q6_K / Q4_K en atención, Q2_K / IQ1_S en FFN y capas de baja sensibilidad; Wanda FFN width slicing en 4B; embeddings y vocabulario intactos (vocab_k: null) |
| Idiomas soportados | No disponible como lista cerrada; diseñado para traducción few-shot a lenguas de bajos recursos y escrituras no latinas (siríaco, ortografías de África Occidental en árabe, limbu) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con máscaras JSON chantless.mask/v3 e imatrices GGUF auxiliares) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de los modelos Qwen3 en versión densa: Qwen3.8-27B y Qwen3-4B. Sobre esos pesos no se aplica ningún entrenamiento ni ajuste fino; el trabajo consiste en una cuantización funcional guiada por capas. El autor ejecuta lo que describe como una "resonancia magnética funcional" por capa usando Chantless, calibrada estrictamente con versos paralelos de eBible en lenguas no vistas y con cifrados de sustitución de caracteres aleatorios por prompt, de modo que el modelo no pueda memorizar y se aísle la inducción puramente en contexto.

Con esa señal se asigna precisión alta (Q6_K / Q4_K) a las capas de atención que sostienen el ICL y precisión baja (Q2_K / IQ1_S) a las FFN de conocimiento memorizado y a capas de baja sensibilidad. En el 4B se añade recorte de ancho de FFN mediante Wanda (14 o 15 FFN estrechadas según variante), lo que exige un llama.cpp parcheado (commit afe77e18). Los embeddings y el vocabulario se mantienen íntegros para no podar escrituras raras. Cada modelo queda especificado por una máscara JSON de 6–28 KB y una imatrix de importancia ICL, lo que permite auditar el mapa de precisión capa por capa o reconstruir el modelo de forma determinista desde los pesos upstream.

## Capacidades

- Traducción few-shot mediante in-context learning: infiere vocabulario, morfología, ortografía y estilo a partir de unos pocos pares paralelos incluidos en el prompt.
- Traducción hacia lenguas no vistas en preentrenamiento y escrituras no latinas (siríaco, susu en escritura árabe, limbu, entre otras).
- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Mantenimiento de etiquetas de formato estructurado, como `<translation>`, con alta tasa de validez (90/100 frente a 17/100 en Q3_K uniforme para el 4B).
- Robustez ante cifrados de sustitución de caracteres por prompt, usados como prueba de inducción en contexto pura.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking explícito.

## Casos de uso

- Traducción bíblica a lenguas minoritarias: un pipeline RAG recupera versos ya traducidos como contexto few-shot y el modelo redacta borradores de versos nuevos de forma offline para revisión del traductor nativo; el 27B en 14.84 GB encaja en una GPU de 24 GB.
- Herramientas de memoria de traducción locales: integración del GGUF en un editor con recuperación de segmentos paralelos previos, aprovechando que el modelo conserva las capas de atención de inducción en contexto tras la cuantización.
- Trabajo de campo sin conectividad: despliegue en un Mac de 24–32 GB con Ollama o LM Studio para equipos de traducción en zonas sin acceso a la nube, con privacidad total del corpus.
- Evaluación de cuantización específica de tarea: uso de las máscaras JSON e imatrices incluidas para reproducir el mapa de precisión o comparar el efecto de distintas asignaciones por capa en una tarea concreta.
- Investigación sobre localización del ICL: estudiar dónde reside la inducción en contexto en arquitecturas densas frente a híbridas Full-Attention / Gated-DeltaNet usando los resultados de resonancia por capa publicados.
- Prototipado rápido en hardware modesto: el 4B de 2.10 GB a 171.4 tok/s en RTX 4090 sirve para iterar sobre prompts few-shot y paneles multiescritura antes de pasar al 27B.
- Pruebas de robustez ante escrituras raras: validar el comportamiento del modelo con cifrados por prompt y paneles multilingües dispersos, como los benchmarks incluidos en el repositorio.

## Benchmarks y rendimiento

Resultados publicados por el autor (chrF++ sobre conjuntos retenidos):

| Benchmark | Chantless 27B (14.8 GB) | Uniform Q4_K_M | CodingMask 27B (k94) |
|---|---:|---:|---:|
| Cifrados por prompt (cipher_canary_24) | 48.79 | 44.89 | 47.07 |
| Panel disperso de 8 lenguas (daniel_24) | 25.42 | 23.44 | 23.47 |
| Panel multiescritura de 5 lenguas (panel_100_aqu2727) | 41.72 | 41.01 | 41.23 |
| Siríaco (aii) dentro del panel | 50.47 | 47.69 | No disponible |
| Susu en escritura árabe (sus) dentro del panel | 40.50 | 39.69 | No disponible |

| Benchmark | Chantless 4B (2.10 GB) | BF16 4B (8.05 GB) | Uniform Q3_K (2.08 GB) |
|---|---:|---:|---:|
| Cifrados por prompt | 47.40 | 45.67 | No disponible |
| Panel disperso de 8 lenguas | 20.94 | 20.44 | No disponible |
| Panel multiescritura de 5 lenguas | 36.07 | 34.86 | No disponible |
| Siríaco (aii) | 39.41 | 36.09 | No disponible |
| Etiquetas `<translation>` válidas | 90/100 | No disponible | 17/100 |

Rendimiento declarado: 38.7 tok/s para el 27B frente a 35.5 tok/s de Q4_K_M uniforme en RTX 4090; 171.4 tok/s para el 4B de 2.10 GB en la misma GPU. El 4B de 1.80 GB supera a BF16 en +2.15 en el panel disperso de 8 lenguas y alcanza 95/100 etiquetas válidas.

## Requisitos de hardware

- VRAM estimada: 14.84 GB para el 27B principal; 2.10 GB y 1.80 GB para las variantes 4B; existen máscaras para 27B de 10.4 GB, 8.1 GB y 6.9 GB y para 4B de 2.4 GB, 2.1 GB, 1.8 GB y 1.5 GB, aunque no se detalla su calidad.
- GPU recomendadas: una GPU de 24 GB (por ejemplo RTX 4090) para el 27B; el 4B cabe en GPUs de consumo de gama media y baja.
- Apple Silicon: Mac de 24–32 GB para el 27B.
- Despliegue: llama.cpp, Ollama y LM Studio para el 27B (widths=0, drops=0). Los GGUF de 4B requieren el llama.cpp parcheado por Chantless en el commit afe77e18.
- Throughput declarado en RTX 4090: 38.7 tok/s (27B) y 171.4 tok/s (4B de 2.10 GB). No se publican datos de latencia por petición ni de throughput en lote.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Contexto | Licencia | Notas |
|---|---|---:|---|---|---|
| Chantless ICL 27B | 27.3B | 14.84 GB | No disponible | Apache-2.0 | Cuantización funcional por capas; stock llama.cpp |
| Qwen3.8-27B Q4_K_M uniforme | 27.3B | 17.11 GB | No disponible | Apache-2.0 (base) | Referencia de cuantización uniforme; peor en los tres benchmarks retenidos |
| CodingMask 27B (k94) | 27.3B | No disponible | No disponible | No disponible | Misma imatrix ICL, cuantización orientada a código; queda por debajo del Chantless en los tres benchmarks |
| Chantless ICL 4B | ~4B | 2.10 GB | No disponible | Apache-2.0 | Supera al BF16 de 8.05 GB en los tres benchmarks retenidos |
| Qwen3-4B BF16 | ~4B | 8.05 GB | No disponible | Apache-2.0 (base) | Referencia sin cuantizar |

## Limitaciones y advertencias

- Los benchmarks son internos del autor, con conjuntos propios (cipher_canary_24, daniel_24, panel_100_aqu2727) y métrica chrF++; no hay validación independiente publicada.
- El modelo está especializado en traducción few-shot por ICL; su rendimiento en tareas generales de texto no se documenta y puede degradarse por la compresión agresiva de FFN.
- Los GGUF de 4B dependen de un fork parcheado de llama.cpp (afe77e18); no funcionan en runtimes estándar sin ese parche.
- La cuantización mixta con precisión tan baja (Q2_K, IQ1_S) en algunas capas puede introducir artefactos no medidos en tareas fuera del dominio de traducción evaluado.
- No se publica lista de idiomas soportados ni longitud de contexto; el comportamiento en lenguas de altos recursos no está caracterizado.
- Riesgo de alucinación y de filtración hacia inglés u otras lenguas de altos recursos en escrituras raras, mitigado pero no eliminado según los propios resultados.
- Las máscaras de menor tamaño (27B de 6.9 GB, 4B de 1.5 GB) se incluyen sin resultados de calidad asociados en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de los modelos base Qwen3 y de los datos eBible empleados en la calibración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryderwishart/chantless-icl-translation-gguf
- Repositorio Chantless: https://github.com/DeusExperiments/chantless
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
