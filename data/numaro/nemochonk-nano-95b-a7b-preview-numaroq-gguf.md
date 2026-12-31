# Numaro/NemoChonk-Nano-95B-A7B-Preview-NumaroQ-GGUF

## Resumen

NumaroQ-GGUF es el conjunto de cuantizaciones GGUF de precisión mixta (de 3 a 1 bit) publicadas por Numaro sobre el modelo base Mistral 5 Nano (`NemoChonk-Nano-95B-A7B-Preview`), un modelo de arquitectura Mixture of Experts con 95.192.439.439 parámetros totales y aproximadamente 7.000 millones de parámetros activos por token. El objetivo del repositorio no es entrenar un modelo nuevo, sino comprimir el original manteniendo la máxima fidelidad posible en `llama.cpp` estándar, sin kernels personalizados ni bifurcaciones del motor.

La propuesta se apoya en una calibración con `imatrix` y en una metodología de cuantización denominada Numaro-Q, con mediciones de divergencia KL frente a logits de referencia oficiales sobre WikiText-2 y código fuente fuera de dominio. Según la model card, el tier IQ3_S ocupa 39,71 GB y reduce la divergencia KL un 52,2 % respecto a Unsloth `UD-IQ3_XXS` y un 46,9 % frente a ISTA-DASLab `IQ3_S` en código, con una tasa de coincidencia Top-1 del 93,30 % / 96,68 %.

Es relevante porque permite ejecutar un modelo MoE de 95.000 millones de parámetros en GPUs de consumo o en nodos con 40-48 GB de VRAM, y porque el repositorio incluye artefactos auxiliares poco habituales: el proyector de visión (`mmproj-Q8_0`) y un borrador especulativo MTP (`mtp-MXFP4`). Con 7.083 descargas y 113 likes a fecha de actualización (30 de diciembre de 2026), se trata de un lanzamiento reciente y activo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) sobre transformer; modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` |
| Parámetros totales | 95.192.439.439 |
| Parámetros activos | A7B (aproximadamente 7.000 millones activos por token, según la nomenclatura del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF de precisión mixta: IQ3_S, IQ2_S y tiers de 1 bit; proyector de visión `mmproj-Q8_0`; borrador especulativo `mtp-MXFP4` |
| Idiomas soportados | No disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (compatible con `llama.cpp`, LM Studio y otros runners GGUF) |
| Tamaño del repositorio | 211,1 GB |
| Pipeline | `text-generation` |
| Calibración | `imatrix`, sin solapamiento con el conjunto de evaluación (0 % de solapamiento declarado) |

## Arquitectura y entrenamiento

El modelo subyacente es un Mixture of Experts de 95.192.439.439 parámetros totales con alrededor de 7.000 millones activos por token, lo que explica la denominación `95B-A7B`. La model card del repositorio cuantizado no detalla el número de tokens de entrenamiento, la composición del dataset ni si el modelo original pasó por RLHF, DPO u otras etapas de alineamiento; toda esa información corresponde al modelo base de Mistral y no está disponible en la información proporcionada.

La contribución técnica del repositorio es el proceso de cuantización: precisión mixta por capas y tensores calibrada con `imatrix` y validada con `llama-perplexity --kl-divergence` contra logits de referencia oficiales. Las referencias declaradas son WikiText-2 (PPL = 5,9706) y código fuente fuera de dominio (PPL = 2,0518), con un 0 % de solapamiento entre calibración y evaluación. El repositorio emplea exclusivamente formatos GGUF estándar de `llama.cpp`, sin kernels propios, y añade dos artefactos de apoyo: un proyector multimodal `mmproj-Q8_0` para visión y un borrador MTP en `MXFP4` para decodificación especulativa, lo que reduce la latencia de generación en modelos MoE de gran tamaño.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a diálogo y asistencia.
- Generación de código (`coding`), con evaluación específica del proceso de cuantización sobre código fuente real fuera de dominio.
- Razonamiento y matemáticas: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: la model card reporta resultados en cada tier y el tier IQ3_S obtiene 8/8 en la prueba de herramientas declarada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita; la puntuación de coherencia (10/10 en IQ3_S) sugiere comportamiento estable en tareas estructuradas.
- Capacidades multilingües: no disponible; no se enumeran idiomas soportados.
- Visión: sí, mediante el proyector `mmproj-Q8_0` incluido en el repositorio.
- Decodificación especulativa: sí, mediante el borrador MTP `mtp-MXFP4`.
- Integración con runners: `llama.cpp`, LM Studio, Ollama y endpoints compatibles.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código en local: el tier IQ3_S (39,71 GB) permite ejecutar un MoE de 95.000 millones de parámetros en una estación de trabajo con una RTX 6000 Ada, RTX 5090 o dos RTX 4090 de 24 GB, manteniendo el 96,68 % de coincidencia Top-1 en código fuera de dominio según las métricas declaradas; es adecuado para autocompletado, refactorización y revisión de código.
- Desarrollo con restricciones de privacidad: al ser GGUF autocontenido y ejecutable con `llama.cpp`, el modelo puede desplegarse en infraestructura on-premise sin dependencia de API externa, algo apropiado para bases de código o documentación sujeta a controles internos.
- Atención al cliente automatizada: con un perfil conversacional y soporte de tool calling (8/8 en la prueba declarada), el modelo puede gestionar diálogos multi-turno que consultan sistemas internos mediante llamadas a funciones.
- Asistentes multimodales con visión: el `mmproj-Q8_0` incluido permite clasificar capturas, extraer información de documentos escaneados o describir imágenes dentro del mismo pipeline GGUF, sin servidor adicional.
- Aplicaciones de bajo coste por petición en servidores modestos: el tier IQ2_S reduce el espacio a aproximadamente 38,33 GB y los tiers de 1 bit permiten despliegues en GPUs de 24 GB, útiles para prototipos o entornos de pruebas donde el coste de VRAM es crítico.
- Generación acelerada con decodificación especulativa: el borrador `mtp-MXFP4` permite reducir la latencia en cargas de trabajo de generación larga, como redacción de informes o resumen de documentos.
- Evaluación de calidad de cuantizaciones: los datos de divergencia KL y coincidencia Top-1 publicados sirven como referencia para comparar otros procesos de cuantización sobre el mismo modelo base.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible corresponden a la evaluación experimentada por el autor del repositorio sobre la calidad de la cuantización, no a benchmarks de capacidad estándar (MMLU, HumanEval, GSM8K, etc.), que no están disponibles.

| Tier | Release | Tamaño | WikiText-2 KLD ↓ | WikiText-2 PPL ↓ | OOD Code KLD ↓ | Same Top-1 (WT2 / Code) | Coh / Tools |
|---|---|---|---|---|---|---|---|
| IQ3_S | Unsloth `UD-IQ3_XXS` | 41,40 GB | 0,05267 | 6,2228 | 0,03594 | 91,23 % / 95,62 % | no disponible |
| IQ3_S | ISTA-DASLab `IQ3_S` | 39,97 GB | 0,05105 | 6,2606 | 0,03677 | 89,53 % / 95,44 % | no disponible |
| IQ3_S | NumaroQ-IQ3_S | 39,71 GB | 0,02439 | 6,0601 | 0,01954 | 93,30 % / 96,68 % | 10/10 · 8/8 |
| IQ2_S | Unsloth `UD-Q2_K_XL` | 38,33 GB | 0,06146 | no disponible | no disponible | no disponible | no disponible |

Referencias oficiales de evaluación declaradas: WikiText-2 PPL = 5,9706 y OOD Code PPL = 2,0518, con 0 % de solapamiento de calibración. El tier NumaroQ-IQ3_S es más pequeño que las dos alternativas comparadas y reduce la KLD un 52,2 % frente a Unsloth y un 46,9 % frente a ISTA-DASLab en código.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 40 GB para el tier IQ3_S (39,71 GB de pesos) y aproximadamente 38,5 GB para IQ2_S (38,33 GB), más la caché KV correspondiente a la longitud de contexto configurada, que no está disponible.
- GPUs recomendadas: A100 80 GB, H100, H200 y L40S de 48 GB para una única GPU; para el tier IQ3_S también resultan viables dos RTX 4090 de 24 GB o una RTX 6000 Ada / RTX 5090 con 32-48 GB de VRAM.
- Paneles de consumo: el tier IQ3_S no cabe en una única GPU de 24 GB; los tiers de 1 bit y el IQ2_S son las opciones destinadas a GPUs de 24 GB (RTX 3090, RTX 4090) o a configuraciones con descarga parcial a RAM.
- Opciones de despliegue: `llama.cpp` (estándar, con `llama-perplexity` y `llama-server`), LM Studio, Ollama y cualquier runner compatible con GGUF; el repositorio no requiere kernels personalizados ni bifurcaciones del motor.
- Latencia y throughput: no disponibles. La model card no publica cifras de tokens por segundo ni de latencia; solo indica que el borrador `mtp-MXFP4` permite decodificación especulativa.
- Almacenamiento: el repositorio completo ocupa 211,1 GB, por lo que conviene descargar únicamente el tier deseado, además del proyector `mmproj-Q8_0` y del borrador MTP si se van a usar visión y especulación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (KLD WT2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NumaroQ-IQ3_S (este repo) | 95,19 B totales / ~7 B activos | no disponible | 0,02439 | Mistral 5 Ecosystem Open Weight | GGUF en Hugging Face |
| Unsloth `UD-IQ3_XXS` | 95,19 B / ~7 B activos | no disponible | 0,05267 | Mistral 5 Ecosystem Open Weight | GGUF en Hugging Face |
| ISTA-DASLab `IQ3_S` | 95,19 B / ~7 B activos | no disponible | 0,05105 | Mistral 5 Ecosystem Open Weight | GGUF en Hugging Face |
| Unsloth `UD-Q2_K_XL` | 95,19 B / ~7 B activos | no disponible | 0,06146 | Mistral 5 Ecosystem Open Weight | GGUF en Hugging Face |

Las tres alternativas comparadas son cuantizaciones del mismo modelo base, por lo que el contexto, los parámetros y la licencia son idénticos; la diferencia se mide en tamaño, divergencia KL y tasa de coincidencia Top-1. No hay datos de comparación con otros modelos de la misma categoría distintos del modelo base.

## Limitaciones y advertencias

- Sesgos: no disponibles en la información proporcionada; al heredar el comportamiento del modelo base, los sesgos del original se trasladan a la versión cuantizada.
- Riesgo de alucinación: no hay evaluación específica publicada. La cuantización a 3 bits y menos degrada la fidelidad de la distribución de salida, aunque los datos del autor muestran una KLD reducida frente a las alternativas.
- Los tiers de 2 y 1 bit pueden degradar de forma notable las capacidades de razonamiento, código y tool calling; la model card solo reporta métricas de coherencia y herramientas para el tier IQ3_S.
- Idiomas y contexto: no disponibles, por lo que no puede garantizarse el comportamiento fuera del inglés ni con ventanas largas hasta que el autor los publique.
- La licencia es `mistral-5-ecosystem-open-weight-license`, no una licencia permisiva estándar; el uso comercial requiere leer y cumplir los términos enlazados en la model card.
- Los benchmar k de calidad de cuantización están generados por el propio autor sobre su conjunto de calibración y evaluación; conviene replicarlos de forma independiente antes de tomarlos como referencia en producción.
- El repositorio completo pesa 211,1 GB; descargar todos los tiers por defecto puede ser inviable en entornos con cuota de disco o ancho de banda limitado.
- El tag `vision` depende de incluir el proyector `mmproj-Q8_0` y de un runner que lo soporte; `llama.cpp` estándar puede requerir una versión reciente.

## Enlaces

- Repositorio Hugging Face: <https://huggingface.co/Numaro/NemoChonk-Nano-95B-A7B-Preview-NumaroQ-GGUF>
- Modelo base: <https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview>
- Licencia del modelo base: <https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE>
- Sitio del autor: <https://numaro.tech>
- Tiers individuales en el repositorio: `NemoChonk-Nano-95B-A7B-Preview-NumaroQ-IQ3_S.gguf`, proyector `mmproj-Q8_0` y borrador `mtp-MXFP4`.
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada.
