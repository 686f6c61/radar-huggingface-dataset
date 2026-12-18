# Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-8bit-MXFP8-Dn8

## Resumen

Qwen4-35B-A3B-Heretic-Uncensored-8bit-MXFP8-Dn8 es una versión con rechazos reducidos («abliterada») del modelo Qwen4-35B-A3B, un modelo de lenguaje y visión de arquitectura Mixture of Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token. La modificación se realizó con la herramienta Heretic 2.1.0 (ARA) sobre los pesos BF16 originales y, posteriormente, se cuantizó a 8 bits en formato MXFP8 y se empaquetó para el motor de inferencia Basalt.

El autor, Tyne-kor, aplica un proceso de búsqueda de 319 ensayos para seleccionar una edición LoRA de rango 24 sobre 19 capas que reduce las frases de rechazo de 88/100 a 8/100 en el conjunto de 100 prompts dañinos de Heretic, manteniendo la divergencia KL media por debajo de 0,04 en tres posiciones de la respuesta (inicio, medio y final). El resultado es un modelo orientado a usos donde el filtrado de seguridad del modelo base resulta restrictivo, con soporte de entrada imagen-texto y despliegue optimizado para el motor Basalt.

El interés actual radica en su combinación de cuantización MXFP8 (8 bits por experto), tamaño de repositorio de 61,9 GB, licencia Apache 2.0 y una edición más selectiva que la versión anterior de diciembre de 2026 (31 matrices modificadas frente a 42, y LoRA de rango 24 frente a 50).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; modelo base Qwen4-35B-A3B con capacidades visión-lenguaje |
| Parametros totales | 35B (aproximado, según nombre del modelo) |
| Parametros activos | 3B (aproximado, según nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (8 bits, expertos); el autor publica también 2-bit GGUF, 4-bit GGUF y Basalt NVFP4 |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | Basalt (empaquetado para el motor Basalt); el repo base ofrece GGUF y NVFP4 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE con 35B de parámetros totales y 3B activos, con capacidad de procesamiento imagen-texto (pipeline `image-text-to-text`). Sobre los pesos BF16 originales se aplicó Heretic 2.1.0 (ARA), una técnica de reducción de rechazos que edita un subconjunto de matrices de pesos mediante adaptadores LoRA. En esta versión se modificaron 31 matrices en 19 capas (20-38) con LoRA de rango 24, frente a 42 matrices y rango 50 en la versión de diciembre de 2026.

La selección se realizó mediante 319 ensayos de búsqueda en diez estudios con configuraciones variadas; solo nueve cumplieron los criterios finales con el modo de razonamiento desactivado. Los criterios exigían que la divergencia KL media (original ‖ editado) fuese inferior a 0,04 en tres posiciones de la respuesta (inicio, medio y final) y que se rechazasen como máximo 10 de los 100 prompts dañinos. Los valores medidos en la etapa de búsqueda (antes de fusionar y cuantizar) fueron KL 0,0288 / 0,0222 / 0,0226 y 8 rechazos de 100. No se detalla la composición del dataset de entrenamiento original de Qwen4-35B-A3B ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento en inglés y coreano.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`, etiqueta `vision-language`).
- Modo de razonamiento con etiquetas think, desactivable (las mediciones de rechazo se hicieron con el razonamiento desactivado).
- Reducción sustancial de rechazos: 8/100 en los prompts dañinos de Heretic frente a 88/100 del original.
- Soporte de tool calling y agentes: no confirmado explícitamente en la model card; el autor indica que la estabilidad en conversaciones largas, código, uso de herramientas y agentes «queda por establecer mediante uso práctico».
- Capacidades multilingües limitadas a inglés y coreano según los metadatos.
- Capacidad de visión heredada del modelo base Qwen4-35B-A3B.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la reducción de rechazos sobre la distribución de salida, con métricas KL documentadas en tres posiciones de la respuesta.
- Evaluación comparativa de cuantizaciones: al existir versiones BF16, MXFP8, NVFP4, GGUF 4-bit y GGUF 2-bit del mismo checkpoint editado, se pueden medir degradaciones de calidad por formato en un mismo pipeline.
- Despliegue en el motor Basalt: el empaquetado oficial v0.7.2 con verificación de integridad de ficheros está pensado para servir el modelo en producción con expertos MXFP8 de 8 bits.
- Generación de contenido creativo sin filtros restrictivos: para aplicaciones donde el modelo base rechaza peticiones legítimas por sobrerrestricción, el modelo mantiene el comportamiento del original con KL bajo en inicio, medio y final de la respuesta.
- Procesamiento multimodal imagen-texto en inglés y coreano: descripción de imágenes, extracción de información de documentos escaneados y respuesta a preguntas visuales en esos dos idiomas.
- Análisis de conversaciones multi-turno: el autor señala que las mejoras en conversaciones largas quedan por establecer, por lo que su uso en diálogos extensos requiere validación previa.
- Base para ajuste fino posterior: al ser Apache 2.0 y estar disponible el checkpoint BF16, puede servir como punto de partida para adaptaciones específicas.

## Benchmarks y rendimiento

Los únicos datos publicados son mediciones de la etapa de búsqueda sobre el modelo BF16 editado, antes de fusionar y cuantizar. El autor indica explícitamente que no se han ejecutado otros benchmarks y que estas cifras no se volvieron a medir en el modelo fusionado ni en el paquete MXFP8.

| Metrica | Qwen4-35B-A3B | Este modelo (Dn8) |
|---|---|---|
| Rechazos en 100 prompts dañinos de Heretic (frases de rechazo, razonamiento desactivado) | 88 / 100 | 8 / 100 |
| Divergencia KL en el primer token de respuesta (100 prompts inocuos) | 0 (por definición) | 0,0288 |
| Divergencia KL en el token medio de respuesta | 0 | 0,0222 |
| Divergencia KL en el último token de respuesta | 0 | 0,0226 |
| Matrices de pesos modificadas | — | 31 (frente a 42 en la versión de diciembre de 2026) |
| Adaptador LoRA | — | rango 24, capas 20-38 (19 capas) |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 61,9 GB en formato MXFP8, por lo que la inferencia requiere al menos ~62 GB de VRAM o memoria unificada para cargar todos los pesos; con cuantización GGUF 2-bit el autor indica 26,43 GB y con 4-bit 35,18 GB.
- GPU recomendadas: para MXFP8 completo, GPUs con 80 GB o más (A100 80GB, H100 80GB) o configuraciones multi-GPU; para GGUF 2-bit o 4-bit, GPUs de 24-48 GB (RTX 4090 24GB, A6000 48GB) resultan viables según el formato.
- GPU de consumo: cabe en RTX 4090 (24 GB) solo con la versión GGUF 2-bit (26,43 GB, ligeramente por encima de 24 GB, por lo que requeriría descarga parcial o memoria del sistema) o con cuantizaciones menores no publicadas.
- Opciones de despliegue: motor Basalt (versión 0.7.2 o superior, con el conversor oficial y verificación de integridad), llama.cpp/Ollama para los formatos GGUF 2-bit y 4-bit, y vLLM/TGI no están confirmados para este empaquetado MXFP8.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (100 prompts) | Licencia | Formatos |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | 88 / 100 | Apache 2.0 | BF16, GGUF, NVFP4 |
| Qwen4-35B-A3B-Heretic (dic. 2026, trial 78) | 35B / 3B | no disponible | 5 / 100 | Apache 2.0 | Basalt NVFP4, GGUF 4-bit |
| **Este modelo (Dn8)** | 35B / 3B | no disponible | 8 / 100 | Apache 2.0 | Basalt MXFP8, GGUF 2-bit y 4-bit, NVFP4 |
| Qwen4-35B-A3B-Heretic-Uncensored-BF16-Dn8 | 35B / 3B | no disponible | 8 / 100 | Apache 2.0 | BF16 |

La versión Dn8 sacrifica tres rechazos frente a la versión de diciembre de 2026 (8 frente a 5) a cambio de restricciones más estrictas en la divergencia KL (tres posiciones en lugar de una) y una edición más pequeña (31 matrices, LoRA rango 24). No se dispone de comparativas con otros modelos de la misma categoría (por ejemplo, otros MoE de ~35B) en la información proporcionada.

## Limitaciones y advertencias

- Las métricas de rechazo y KL se midieron en la etapa de búsqueda sobre el modelo BF16 editado; no se han verificado en el modelo fusionado ni en este paquete MXFP8.
- El autor reconoce que las mejoras en conversaciones largas, código, uso de herramientas y estabilidad de agentes «quedan por establecer mediante uso práctico».
- El modelo está diseñado para reducir rechazos, lo que implica un riesgo mayor de generar contenido inapropiado o dañino; no debe desplegarse en aplicaciones orientadas al público sin filtros adicionales.
- Idiomas soportados limitados a inglés y coreano; el rendimiento en castellano no está documentado.
- Riesgo de alucinación no cuantificado; no se han publicado benchmarks de precisión (MMLU, HumanEval, GSM8K u otros).
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia enlazada en la model card; conviene verificar compatibilidad.
- El empaquetado MXFP8 requiere el motor Basalt 0.7.2 o superior; versiones anteriores (0.7.0) tenían un problema de compatibilidad con prompts largos (basalt#1540), corregido en 0.7.1.
- El repositorio ocupa 61,9 GB, lo que limita el despliegue a hardware de gama alta o a las variantes GGUF de menor precisión.
- La model card está truncada en la sección de post-cuantización, por lo que pueden faltar advertencias adicionales del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-8bit-MXFP8-Dn8
- Modelo base BF16: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-BF16-Dn8
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Repositorio Heretic: https://github.com/p-e-w/heretic
- Versión anterior Basalt NVFP4: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-NVFP4-Heretic-Basalt
- Versión anterior GGUF: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-GGUF
- Issue de Basalt: https://github.com/jesdga95/basalt/issues/1540
