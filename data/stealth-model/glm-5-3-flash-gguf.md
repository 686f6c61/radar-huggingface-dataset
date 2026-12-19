# stealth-model/GLM-5.3-Flash-GGUF

## Resumen

GLM-5.3-Flash-GGUF es una cuantización en formato GGUF del modelo base zai-org/GLM-5.3-Flash, publicada por stealth-model bajo licencia MIT. El modelo original, desarrollado por Z.ai (Zhipu AI), fue filtrado inicialmente bajo el nombre en clave "Ox Alpha" antes de que Z.ai confirmara su identidad y liberara los pesos abiertos. Se trata de un modelo de generación de texto con capacidad de entrada de imagen (multimodal), con aproximadamente 320.759 millones de parámetros totales según los metadatos del Hub.

Esta publicación ofrece dos cuantizaciones principales para llama.cpp: Q5_K_XL (240 GB en 6 partes, calidad casi completa) e IQ2_XXS (102 GB en 4 partes, la más pequeña recomendada), junto con cuatro variantes del proyector multimodal (mmproj) en F16, Q8_0, Q6_K y Q4_K. El modelo está orientado a despliegue local en máquinas de gran memoria (256 GB o más para Q5_K_XL; 128 GB para IQ2_XXS), lo que lo convierte en una opción relevante para quienes necesitan un modelo de escala muy grande sin depender de infraestructura en la nube.

La relevancia actual radica en que combina pesos abiertos con licencia MIT, soporte de llama.cpp y entrada de imagen, algo poco común en modelos de esta escala. La cuantización IQ2_XXS permite ejecutarlo en equipos como un Mac de 128 GB, DGX Spark o Strix Halo, o en una GPU de 32 GB con 96 GB de RAM del sistema mediante `--n-cpu-moe`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base GLM-5.3-Flash; arquitectura tipo transformer con capas de expertos, inferida por el uso de `--n-cpu-moe` en llama.cpp) |
| Parametros totales | 320.759.404.382 (≈320,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_XL (240 GB), IQ2_XXS (102 GB); mmproj en F16, Q8_0, Q6_K y Q4_K |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), con partes divididas en ficheros de 00001-of-0000N |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base GLM-5.3-Flash en la documentación proporcionada. La referencia al parámetro `--n-cpu-moe` en las instrucciones de llama.cpp indica que el modelo emplea una arquitectura de mezcla de expertos (MoE), lo que permite mantener las capas de expertos en RAM del sistema cuando el modelo excede la memoria de la GPU. El recuento total de parámetros (≈320,8 mil millones) corresponde a los metadatos del Hub, pero no se especifica cuántos parámetros están activos por token.

Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona que el modelo fue seguido bajo el nombre en clave "Ox Alpha" hasta que Z.ai reveló su identidad como GLM-5.3-Flash y liberó los pesos. La cuantización fue realizada por stealth-model con el método imatrix (indicado en los tags), que emplea una matriz de importancia para preservar la calidad en cuantizaciones agresivas como IQ2_XXS.

## Capacidades

- Generación de texto conversacional (tag `conversational`).
- Entrada de imagen: el modelo soporta input visual mediante los ficheros mmproj (proyector multimodal) en cuatro precisiones.
- Razonamiento y composición de escenas visuales: según StealthMark, obtiene 77,7 en la tarea "Beach" y 76,6 en "Selfie", lo que sugiere capacidad para describir o componer escenas complejas.
- Capacidades multimodales evaluadas por StealthMark: Visual Intelligence de 59,4 y General Intelligence de 41,7.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento (thinking mode): no disponible en la información proporcionada.
- Compatible con endpoints (`endpoints_compatible` en los tags) y con llama.cpp mediante `--jinja`.

## Casos de uso

- **Análisis de imágenes en local con privacidad total**: el modelo acepta entrada de imagen vía mmproj y puede ejecutarse completamente en hardware propio (por ejemplo, un Mac de 128 GB con IQ2_XXS), lo que lo hace adecuado para procesar documentos, capturas o fotografías confidenciales sin enviar datos a servicios externos.
- **Generación de descripciones y composición de escenas visuales**: con una puntuación de 77,7 en la tarea "Beach" de StealthMark, el modelo es adecuado para tareas de descripción detallada de escenas, generación de prompts visuales o asistencia en creación de contenido gráfico.
- **Asistente conversacional de gran escala en estaciones de trabajo**: el formato GGUF con llama-server permite desplegar un asistente conversacional con 320.000 millones de parámetros en máquinas de 128-256 GB de memoria, útil para equipos de investigación que necesitan un modelo de frontera sin conexión a internet.
- **Evaluación comparativa de modelos locales**: al estar disponible en GGUF y con resultados publicados en StealthMark, sirve como referencia para comparar el rendimiento de modelos locales frente a alternativas como Qwen3.8-27B en tareas de inteligencia visual y general.
- **Prototipado de pipelines multimodales con llama.cpp**: los desarrolladores pueden integrar el modelo en aplicaciones que combinen texto e imagen usando la API de llama-server con `--jinja`, aprovechando la compatibilidad con endpoints para conectar clientes existentes.
- **Investigación sobre cuantización extrema**: la disponibilidad de IQ2_XXS (102 GB) y Q5_K_XL (240 GB) del mismo modelo permite estudiar el impacto de la cuantización en la calidad de un modelo de 320.000 millones de parámetros, usando imatrix para preservar el rendimiento.
- **Despliegue en hardware heterogéneo (GPU + RAM del sistema)**: con `--n-cpu-moe`, el modelo puede ejecutarse en configuraciones como una GPU de 32 GB con 96 GB de RAM, lo que facilita el uso en estaciones de trabajo con memoria mixta.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a StealthMark 1.8.10 para Ox Alpha (GLM-5.3-Flash):

| Benchmark | Resultado |
|---|---|
| StealthMark (puntuación global) | 48,1 |
| General Intelligence | 41,7 |
| Visual Intelligence | 59,4 |
| Beach | 77,7 |
| Selfie | 76,6 |
| Ground Truth | 63,8 |
| Raccoon | 55,1 |
| Mona Lisa | 49,5 |
| Foresight | 47,0 |
| Newton's Mirror | 27,6 |
| Latch | 3,6 (ejecución parcial, 4 de 5 niveles) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM/RAM estimada para inferencia**:
  - Q5_K_XL: 240 GB en 6 partes; requiere máquinas con 256 GB o más de memoria combinada (calidad casi completa).
  - IQ2_XXS: 102 GB en 4 partes; la cuantización más pequeña recomendada, para máquinas de 128 GB.
  - Proyector multimodal (mmproj): entre 0,34 GB (Q4_K) y 1,1 GB (F16).
- **GPU recomendadas**: no se especifican modelos concretos de GPU en la documentación. El modelo está pensado para hardware de gran memoria; con IQ2_XXS cabe en un Mac de 128 GB, DGX Spark, Strix Halo, o una GPU de 32 GB con 96 GB de RAM del sistema.
- **¿Cabe en consumer GPU?**: no en su totalidad. La cuantización más pequeña (102 GB) excede la VRAM de cualquier GPU de consumo; solo es viable con descarga de expertos a RAM del sistema (`--n-cpu-moe`) en configuraciones como GPU de 32 GB + 96 GB de RAM.
- **Opciones de despliegue**: llama.cpp (llama-server con `--jinja`), descarga vía `hf download`; compatible con endpoints (`endpoints_compatible`). No se mencionan vLLM, Ollama ni TGI en la información disponible.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

La model card enlaza una comparación con Qwen3.8-27B, descrito como "el mejor modelo local en StealthMark":

| Modelo | Parámetros | Contexto | Rendimiento (StealthMark) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash (Ox Alpha) | ≈320,8 mil millones | no disponible | 48,1 global; 59,4 visual | MIT | GGUF en HF (esta repo) |
| Qwen3.8-27B | 27 mil millones (según nombre) | no disponible | "el mejor modelo local en StealthMark" (puntuación no disponible) | no disponible | no disponible |

No se dispone de datos de otros modelos comparables (parámetros, contexto, licencia) en la información proporcionada.

## Limitaciones y advertencias

- **Tamaño extremadamente grande**: incluso la cuantización más pequeña (IQ2_XXS, 102 GB) requiere hardware de 128 GB o más; no es viable en equipos de consumo convencionales sin descarga de expertos a RAM.
- **Pérdida de calidad por cuantización**: IQ2_XXS es una cuantización agresiva de 2 bits; aunque se usa imatrix para mitigar la pérdida, el rendimiento puede degradarse respecto a Q5_K_XL o al modelo original en precisión completa.
- **Riesgo de alucinación**: no se han publicado evaluaciones de fiabilidad factual ni tasas de alucinación; como todo modelo generativo de gran escala, puede producir contenido incorrecto con aparente confianza.
- **Idiomas no documentados**: no se especifican los idiomas soportados, por lo que no se garantiza un rendimiento adecuado fuera de los idiomas de entrenamiento (no disponibles).
- **Contexto no documentado**: se desconoce la longitud máxima de contexto, lo que limita la planificación de aplicaciones con entradas largas.
- **Licencia MIT**: permite uso comercial y modificación, pero se recomienda revisar el fichero de licencia incluido en el repositorio y las condiciones del modelo base zai-org/GLM-5.3-Flash.
- **Resultados de benchmark parciales**: la tarea "Latch" solo se ejecutó en 4 de 5 niveles (puntuación 3,6), por lo que ese dato no es representativo de una evaluación completa.
- **Dependencia de llama.cpp**: el formato GGUF y el uso de `--jinja` y `--n-cpu-moe` implican que el despliegue está ligado al ecosistema llama.cpp; no se documentan alternativas como vLLM o TGI.
- **Modelo "stealth"**: la identidad del modelo estuvo oculta bajo el nombre "Ox Alpha" hasta su revelación; se recomienda verificar la procedencia y reproducibilidad de los pesos cuantizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stealth-model/GLM-5.3-Flash-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Model card de Ox Alpha: https://huggingface.co/stealth-model/ox-alpha
- StealthMark (jugar contra GLM-5.3-Flash): https://stealthmark.ai/models/glm-5.3-flash
- Leaderboard de StealthMark: https://huggingface.co/spaces/stealth-model/stealthmark
- Comparativa con Qwen3.8-27B: https://stealthmodels.com/compare/glm-5.3-flash-vs-qwen3.8-27b
- Sitio de Stealth Models: https://stealthmodels.com/
