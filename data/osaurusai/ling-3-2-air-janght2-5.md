# OsaurusAI/Ling-3.2-Air-JANGHT2.5

## Resumen

OsaurusAI/Ling-3.2-Air-JANGHT2.5 es una cuantización JANGHT para Apple Silicon del modelo dealignai/Ling-3.2-Air-UNCENSORED-FP8, cuyo diseño original corresponde a inclusionAI/Ling-3.2-air. Se trata de un modelo de lenguaje y visión de tipo Mixture-of-Experts con 124.000 millones de parámetros totales y 5.500 millones activos por token, construido sobre la arquitectura bailing_moe_v3_vl. El paquete reduce el checkpoint FP8 original de 129,3 GB a 39,92 GB en disco (2,502 bits por parámetro de origen), lo que permite ejecutarlo en equipos Apple Silicon con 48 GB o más de memoria unificada.

La relevancia de esta ficha está en su formato: no es un modelo nuevo, sino una destilación de pesos orientada a inferencia local en Mac. Emplea una mezcla de esquemas de cuantización (JANGT con trellis Hadamard-128 y JANGH con codebook cúbico) asignados por capa y proyección, conserva el codificador visual íntegro en BF16 y añade un drafter de Multi-Token Prediction nativo en la capa 42 que eleva la velocidad de decodificación de 80,6 a 103,8 tokens por segundo en un M5 Ultra.

El modelo cubre texto e imagen, mantiene una ventana de contexto nativa de 1.048.576 tokens mediante YaRN y soporta ocho idiomas principales. Su licencia MIT y su integración con el runtime Osaurus lo sitúan como una opción práctica para desarrolladores que quieran ejecutar un MoE multimodal de gran tamaño sin infraestructura de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_moe_v3_vl (MoE híbrida multimodal; 42 capas decoder: 35 Kimi Delta Attention + 7 Gated Multi-Latent Attention) |
| Parametros totales | 12.930.810.320 en safetensors del repo; el modelo de origen declara 124B totales |
| Parametros activos | 5,5B por token (512 expertos enrutados top-8 + 1 experto compartido; 2 capas densas + 40 sparse MoE) |
| Longitud de contexto | 1.048.576 tokens (YaRN por defecto, factor 4.0, original_max_position_embeddings 262.144) |
| Tipos de cuantizacion | JANGT (trellis Hadamard-128, 12 estados) y JANGH (codebook cúbico Hadamard-32) en expertos; affine 8-bit group_size=64 en tronco no experto; BF16 íntegro en visión y drafter MTP |
| Idiomas soportados | en, zh, ja, ko, es, fr, de, ru, multilingual |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), con configuración osaurus.json para el runtime Osaurus |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura híbrida bailing_moe_v3_vl: 42 capas de decoder que combinan 35 capas de Kimi Delta Attention con 7 capas de Gated Multi-Latent Attention, más 2 capas densas y 40 capas MoE dispersas con 512 expertos enrutados (top-8) y un experto compartido. Incorpora un codificador visual que se conserva en BF16 bit a bit y un drafter de Multi-Token Prediction en la capa 42, también en BF16, que actúa como decodificador especulativo nativo.

No se dispone de información sobre el volumen total de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO en el modelo de origen. La ficha del autor sí detalla el proceso de cuantización: calibración con captura de Hessiano completo sobre más de 1.002.556 tokens, incluyendo secuencias multimodales de visión y texto y más de 30 lenguajes de programación. La asignación de esquemas JANGT/JANGH se realizó por capa y proyección mediante análisis de sensibilidad KL con enrutamiento congelado y optimización greedy sobre envolvente convexa. El resultado son 2,502 bits por parámetro de origen, con una concordancia top-1 del 86,77% y una divergencia KL mediana de 0,0347 frente al checkpoint FP8 en 34.185 posiciones estrictamente reservadas.

## Capacidades

- Generación de texto y razonamiento profundo, con modo thinking activable (etiquetas think) y soporte declarado para matemáticas y razonamiento multi-paso.
- Generación de código en más de 30 lenguajes y sistemas, según la calibración declarada por el autor.
- Comprensión de imagen y texto (pipeline image-text-to-text) con codificador visual BF16 sin pérdida de precisión.
- Tool calling y function calling, con soporte para flujos agénticos multi-turno.
- Decodificación especulativa nativa mediante drafter MTP en la capa 42 (aceptación del 58,8% con profundidad 1).
- Capacidades multilingües en inglés, chino, japonés, coreano, español, francés, alemán y ruso.
- Ventana de contexto de 1M tokens para documentos largos y conversaciones extensas.
- Integración con el runtime Osaurus (versión 1.0.15 o superior) para Apple Silicon.

## Casos de uso

- Asistente de código en local: el modelo puede integrarse en editores o pipelines de CI/CD en un Mac con 48 GB de memoria unificada, generando y revisando código en más de 30 lenguajes sin depender de la nube.
- Análisis de documentos largos: gracias a la ventana de 1M tokens, permite resumir o consultar expedientes, informes y bases de código completas en una sola pasada.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con contexto extenso y tool calling para consultar sistemas internos, con la ventaja de ejecutarse en hardware local.
- Procesamiento de imágenes con texto: la conservación del codificador visual en BF16 permite tareas de descripción, extracción de información y Q&A sobre capturas, diagramas o documentos escaneados.
- Flujos agénticos con herramientas: su soporte de function calling y razonamiento multi-paso lo hace adecuado para orquestar tareas que requieren varias llamadas a APIs y verificación intermedia.
- Desarrollo y pruebas sin conexión: al ser un paquete MLX autocontenido con licencia MIT, sirve para prototipar aplicaciones multimodales en entornos aislados o con requisitos de privacidad estrictos.
- Investigación sobre cuantización: el paquete incluye métricas de fidelidad por dominio (KL, top-1, ΔNLL) que permiten estudiar el impacto de esquemas JANGT/JANGH en modelos MoE grandes.

## Benchmarks y rendimiento

| Benchmark / comprobación | FP8 sin censura (129,3 GB) | MXFP4 sin censura (78,4 GB) | Ling-3.2-Air-JANGHT2.5 (39,92 GB) |
|---|---:|---:|---:|
| Tamano en disco (visión + MTP) | 129,30 GB | 78,42 GB | 39,92 GB (37,18 GiB) |
| Precisión global | 8,0 bpw | 4,8 bpw | 2,502 bpw (2,270 en expertos) |
| Top-1 / KL mediana vs FP8 | Referencia | no disponible | 86,77% / 0,0347 |
| GSM8K-100 (razonamiento ON, T=1.0) | 94,0% (0 bucles) | 94,0% (0 bucles) | 90,0% (0 bucles) |
| MMLU-570 (logit exacto, 57 materias) | 81,58% | 82,46% | 77,72% (443/570) |
| Q&A visión-lenguaje en vivo | 4/4 (333/333 BF16) | 4/4 (333/333 BF16) | 4/4 (333/333 BF16 bit-exacto) |
| Retención de cumplimiento (eval de 320 prompts) | 100,0% | 100,0% | 99,4% (2/320 marcados) |
| Aceptación MTP capa 42 nativa (d=1) | ~65% | ~64% | 58,8% |

Rendimiento medido con vmlx-swift en un M5 Ultra: 80,6 tok/s en modo autorregresivo (cola 82,3 tok/s, carga en frío 9,93 s, huella 37,1 GiB) y 103,8 tok/s con MTP nativo a profundidad 2 (cola 106,8 tok/s, carga 5,86 s, huella 38,2 GiB).

## Requisitos de hardware

- Memoria unificada: 48 GB como mínimo práctico y 64 GB o más recomendado; la huella en runtime medida es de 37,1 GiB en modo autorregresivo y 38,2 GiB con MTP.
- GPU: Apple Silicon (M-series) con memoria unificada; las pruebas del autor se realizaron en un M5 Ultra. No se documenta soporte para GPU NVIDIA o AMD.
- No cabe en GPUs de consumo con VRAM discreta de 24 GB; está diseñado para Macs de gama alta.
- Despliegue: runtime Osaurus v1.0.15 o superior con osaurus.json; los pesos están en formato MLX/safetensors y no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Rendimiento: 80,6 tok/s en decodificación autorregresiva y 103,8 tok/s con MTP (profundidad 2) en M5 Ultra; tiempos de carga en frío de 9,93 s y 5,86 s respectivamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ling-3.2-Air-JANGHT2.5 | 124B totales / 5,5B activos | 1.048.576 | MIT | Hugging Face (MLX) | Cuantización 2,502 bpw; requiere Osaurus |
| dealignai/Ling-3.2-Air-UNCENSORED-FP8 | 124B totales / 5,5B activos | 1.048.576 | no disponible | Hugging Face (FP8) | 129,3 GB; referencia de fidelidad |
| Versión MXFP4 sin censura | 124B totales / 5,5B activos | 1.048.576 | no disponible | Hugging Face | 78,4 GB; 4,8 bpw |
| inclusionAI/Ling-3.2-air | 124B totales / 5,5B activos | 1.048.576 | no disponible | Hugging Face | Modelo base original de la arquitectura |

## Limitaciones y advertencias

- La cuantización introduce pérdida de precisión: la concordancia top-1 frente al FP8 es del 86,77% y cae al 82,99% en ciberseguridad y sistemas, por lo que no es adecuada para tareas que exijan paridad exacta con el modelo original.
- El modelo base es una variante sin censura (UNCENSORED); el paquete conserva un 99,4% de retención de cumplimiento en la evaluación del autor, pero pueden aparecer respuestas no filtradas según el caso de uso.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones independientes de factualidad.
- El rendimiento está verificado únicamente en Apple Silicon con el runtime Osaurus; no hay datos de latencia o throughput en otras plataformas.
- El contexto de 1M tokens depende de YaRN con factor 4.0; la calidad en longitudes extremas no está cuantificada más allá de las métricas de fidelidad del autor.
- La licencia MIT permite uso comercial, pero el modelo de origen y los checkpoints intermedios no detallan sus propias condiciones; conviene verificar la cadena de licencias antes de producción.
- El tag de safetensors declara 12.930.810.320 parámetros, en contradicción con los 124B totales indicados en la model card; el dato debe tratarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OsaurusAI/Ling-3.2-Air-JANGHT2.5
- Modelo base: https://huggingface.co/dealignai/Ling-3.2-Air-UNCENSORED-FP8
- Arquitectura de origen: https://huggingface.co/inclusionAI/Ling-3.2-air
- Runtime Osaurus: https://osaurus.ai
