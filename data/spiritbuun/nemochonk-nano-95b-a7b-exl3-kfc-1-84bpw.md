# spiritbuun/NemoChonk-Nano-95B-A7B-EXL3-KFC-1.84bpw

## Resumen
NemoChonk-Nano-95B-A7B-EXL3-KFC-1.84bpw es una cuantización EXL3 de alta fidelidad del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario spiritbuun. Se trata de un modelo MoE (mezcla de expertos) de 95,2B parámetros totales con 6,7B activos por token, ventana de contexto de hasta 1M tokens, Lightning Indexer y torre de visión Pixtral, orientado a tareas image-text-to-text, razonamiento y generación de código.

La cuantización emplea la técnica EXL3-KFC (Kronecker-Fisher Calibrated EXL3), que combina Block-LDLQ de dos lados con Kronecker-Fisher, asignación fraccional de bits por experto y calibración KL dual-escala. El resultado es un checkpoint de 1,8391 bpw físicos (1,55 bpw en expertos enrutados) que ocupa 20,38 GiB de texto y cabe en una única GPU de 24 GB manteniendo contexto largo y decodificación especulativa MTP.

Su relevancia radica en que permite ejecutar un modelo de 95B con capacidades multimodales y contexto de hasta 1M en hardware de consumo, con pérdida KL inferior a cuantizaciones competidoras de mayor tamaño (hasta 3,66x menor KLD que Unsloth UD-IQ2_XXS).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Mistral-native) con Lightning Indexer y torre de vision Pixtral |
| Parametros totales | 95,2B (95.192.439.007) |
| Parametros activos | 6,7B (MoE) |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | EXL3-KFC (1,84 bpw fisicos; 1,55 bpw en expertos enrutados); expertos MoE con K mixto (1,5 / 2,5 / 3,0 / 3,5 / 4,0); MTP en K=2,0; torre de vision en K=6,0 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors con layout Mistral-native (params.json, tekken.json, consolidated.safetensors.index.json) + model-mtp-exl3.safetensors + model-vision-exl3.safetensors |

## Arquitectura y entrenamiento
El modelo base es un transformer MoE de Mistral con 95,2B parámetros totales y 6,7B activos, equipado con Lightning Indexer para atención de contexto largo (evaluado en ventanas posteriores a 2048 tokens) y una torre de visión Pixtral. La cuantización EXL3-KFC aplica Block-LDLQ de dos lados con Kronecker-Fisher, recolección de espacios nulos de neuronas muertas, asignación fraccional óptima por experto con K mixto (27.967 expertos en K=1,5; 18 en 2,5; 169 en 3,0; 266 en 3,5; 252 en 4,0) y calibración KL dual-escala Zero-Byte (svh + suh denso + suh caliente-25% MoE + lm_head svh).

Se preservan en BF16 los tok_embeddings (1,50 GiB), los pesos del Lightning Indexer, RMSNorm y hyper-connection. Incluye una capa MTP especulativa destilada por KL durante 6 épocas en K=2,0 (0,84 GiB) y una torre de visión Pixtral cuantizada a 6,0 bpw (1,19 GiB, uniforme K=6 con conv y merger en BF16, min_cos = 0,9985). No se dispone de datos sobre volumen de tokens de entrenamiento ni sobre el proceso de alineación (RLHF/DPO) del modelo base.

## Capacidades
- Generación de texto y razonamiento multi-turno con ventana de hasta 1M tokens.
- Entrada multimodal image-text-to-text mediante torre de visión Pixtral integrada.
- Decodificación especulativa MTP embebida (capa draft K=2,0) para acelerar la inferencia.
- Evaluación en ventanas largas post-2048 mediante Lightning Indexer.
- Capacidades de código y matemáticas propias del modelo base (no se detallan métricas específicas).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso
- Atención al cliente multimodal: el modelo puede procesar imágenes adjuntas (capturas, documentos) junto con texto en conversaciones multi-turno, aprovechando la ventana de hasta 1M tokens para mantener historial extenso.
- Análisis de documentos largos con imágenes: gracias al contexto de 1M y la torre de visión Pixtral, es adecuado para extraer información de informes extensos con gráficos y tablas.
- Inferencia en estación de trabajo con GPU de 24 GB: el tamaño de 20,38 GiB de texto permite desplegar un modelo de 95B en una RTX 4090 o similar, algo inviable con cuantizaciones de mayor bpw.
- Generación de código asistida en local: el modelo base es de propósito general; con MTP activado se reduce la latencia en tareas de autocompletado y generación de código.
- Agentes con memoria extendida: la combinación de contexto de 1M y decodificación especulativa permite mantener sesiones de agente con histórico largo y respuestas rápidas.
- Investigación sobre cuantización: el checkpoint sirve como referencia reproducible para evaluar técnicas EXL3-KFC frente a GGUF/EXL3 estándar en el rango de 20-40 GB.
- Procesamiento por lotes en entornos con VRAM limitada: al caber en 24 GB, permite servir múltiples peticiones cortas con un único modelo de 95B.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí reporta métricas de fidelidad de cuantización (KLD frente al modelo base BF16) en una evaluación held-out de 31 modelos y 9 familias (`sealed_140`, 286.720 tokens en 7 dominios, más `sealed_long_8k`):

| Metrica | 1.84 bpw (este repo) | 2.09 bpw | 2.63 bpw | 3.27 bpw |
|---|---:|---:|---:|---:|
| Med KLD ↓ | 0,02620 | 0,01147 | 0,00531 | 0,00300 |
| Mean KLD ↓ | 0,10449 | 0,04915 | 0,02311 | 0,01177 |
| Conf Flip ↓ | 2,89% | 1,21% | 0,45% | 0,17% |
| Long 8k Med KLD ↓ | 0,02423 | 0,00947 | 0,00411 | 0,00232 |
| Text Size (GiB) | 20,38 | 23,11 | 29,12 | 36,25 |

Comparativas declaradas por el autor para el tier de 1,84 bpw: 1,90x menor KLD que turboderp EXL3 2.12 (-4,2 GB) y WynnD EXL3 1.78-QAD; 3,66x menor que Unsloth UD-IQ2_XXS (-4,9 GB); 1,33x menor que FITQ 2.25 (-8,0 GB). Estos datos provienen únicamente de la model card y no han sido verificados de forma independiente.

## Requisitos de hardware
- VRAM estimada: 18,88 GiB de tronco GPU para el tier de 1,84 bpw (texto total 20,38 GiB); disco total 22,41 GiB incluyendo MTP y visión.
- GPU recomendadas: una única GPU de 24 GB (RTX 4090, RTX 3090, L4/A10 con 24 GB) para el tier de 1,84 bpw con contexto largo y MTP; el tier de 2,09 bpw (21,60 GiB de tronco) es el máximo de calidad para 24 GB; el de 2,63 bpw (27,62 GiB) apunta a 32 GB (RTX 5090); el de 3,27 bpw (34,75 GiB) a 48 GB o doble GPU de 24 GB.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 de 24 GB con el tier de 1,84 bpw.
- Opciones de despliegue: buun-llama-cpp (soporta MTP embebido con `--spec-type mtp`, 0 MiB extra de VRAM si se desactiva), llamAmpere y REXL3. ExLlamaV3 estándar no puede cargar este checkpoint directamente (espera claves HF y expertos con K entero uniforme).
- Latencia y throughput: no disponibles de forma numérica; la MTP especulativa está pensada para reducir la latencia de decodificación, pero no se publican cifras de tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-EXL3-KFC-1.84bpw | 95,2B (6,7B activos) | 1M | 20,38 GiB texto | mistral-5-ecosystem-open-weight | Este checkpoint; KLD med 0,02620 |
| turboderp EXL3 2.12 | 95,2B (base) | 1M | ~24,6 GiB texto | dependiente del base | KLD 1,90x mayor segun el autor |
| Unsloth UD-IQ2_XXS | 95,2B (base) | 1M | ~25,3 GiB texto | dependiente del base | KLD 3,66x mayor segun el autor |
| FITQ 2.25 | 95,2B (base) | 1M | ~28,4 GiB texto | dependiente del base | KLD 1,33x mayor segun el autor |

Los datos comparativos proceden de la model card del autor y no han sido verificados de forma independiente.

## Limitaciones y advertencias
- La cuantización a 1,55 bpw en expertos enrutados introduce degradación medible: 2,89% de confident flips y KLD medio de 0,10449, sensiblemente superior a los tiers de mayor bpw.
- Riesgo de alucinación inherente al modelo base; la cuantización agresiva puede amplificarlo en tareas de razonamiento y código.
- Requiere motores específicos (buun-llama-cpp, llamAmpere, REXL3); ExLlamaV3 estándar no es compatible, lo que limita la portabilidad.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones de uso comercial que deben revisarse en el LICENSE.md antes de producción.
- Idiomas soportados no documentados en la ficha.
- No hay benchmarks estándar publicados; las métricas de calidad son únicamente de fidelidad de cuantización (KLD) frente al base.
- El checkpoint se publicó en diciembre de 2026 y no registra descargas ni likes, por lo que carece de validación comunitaria.
- El uso de contexto de hasta 1M en 24 GB depende de la gestión de caché KV; no se detallan requisitos adicionales de memoria para ventanas máximas.

## Enlaces
- Hugging Face (este checkpoint): https://huggingface.co/spiritbuun/NemoChonk-Nano-95B-A7B-EXL3-KFC-1.84bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Tier 2.09 bpw: https://huggingface.co/spiritbuun/NemoChonk-Nano-95B-A7B-EXL3-KFC-2.09bpw
- Tier 2.63 bpw: https://huggingface.co/spiritbuun/NemoChonk-Nano-95B-A7B-EXL3-KFC-2.63bpw
- Tier 3.27 bpw: https://huggingface.co/spiritbuun/NemoChonk-Nano-95B-A7B-EXL3-KFC-3.27bpw
- Motor buun-llama-cpp: https://github.com/spiritbuun/buun-llama-cpp
- Motor llamAmpere: https://github.com/JakeATX/llamAmpere
- Motor REXL3: https://github.com/REXL3/REXL3
