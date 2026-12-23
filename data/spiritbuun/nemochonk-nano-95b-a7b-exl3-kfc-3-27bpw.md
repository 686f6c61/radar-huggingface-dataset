# spiritbuun/NemoChonk-Nano-95B-A7B-EXL3-KFC-3.27bpw

## Resumen

NemoChonk-Nano-95B-A7B-EXL3-KFC-3.27bpw es una cuantizacion EXL3 de alta fidelidad del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo MoE multimodal de Mistral con 95.200 millones de parametros totales y 6.700 millones activos, ventana de contexto de 1M tokens, Lightning Indexer y torre de vision Pixtral. La cuantizacion la publica el usuario spiritbuun bajo la tecnica EXL3-KFC (Kronecker-Fisher Calibrated EXL3), que combina Block-LDLQ bidireccional con Fisher de Kronecker, asignacion global optima de bits fraccionarios por experto (K en {1.5, 2.0, 2.5, 3.0, 3.5, 4.0}), calibracion KL con Split-LR y una capa MTP especulativa destilada por KL de 6 epocas.

El checkpoint ocupa 36,25 GiB de pesos de texto (38,92 GB), con un tronco GPU de 34,75 GiB, y anade una torre de vision EXL3 a 6,0 bpw (1,19 GiB) y una capa MTP EXL3 a K=2,0 (0,84 GiB) embebidas en el propio repositorio, sin necesidad de sidecars GGUF separados. Segun la model card, este tier de 3,27 bpw fisicos reduce la KLD un 24% frente a jakeatx ATX-AI4 3.56 con 5,4 GB menos de disco, y supera a Unsloth UD-Q3_K_XL (49,9 GB) con 11,0 GB menos.

Su relevancia actual radica en que permite ejecutar un MoE de 95B con vision y contexto de hasta 1M tokens en una GPU de 48 GB o en un par de GPU de 24 GB, manteniendo una fidelidad cercana a la perdida (0,17% de flips confiados, KLD mediana de 0,00300).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Mistral NemoChonk) con Lightning Indexer y capa MTP |
| Parametros totales | 95.200 millones (95,2B) |
| Parametros activos | 6.700 millones (6,7B) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | EXL3-KFC con K mixto por experto (1.5, 2.0, 2.5, 3.0, 3.5, 4.0), mul1; 3,2708 bpw fisicos de texto; vision a 6,0 bpw; MTP a K=2,0 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | safetensors con layout nativo Mistral (params.json, tekken.json, consolidated.safetensors.index.json, model-mtp-exl3.safetensors, model-vision-exl3.safetensors) |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de Mistral con 95,2B parametros totales y 6,7B activos, disenado para contexto de 1M tokens mediante un Lightning Indexer que opera mas alla de los 2.048 tokens iniciales. Incluye una torre de vision Pixtral para entrada image-text-to-text y una capa de prediccion multi-token (MTP) para decodificacion especulativa. La cuantizacion EXL3-KFC aplica Block-LDLQ bidireccional con informacion de Fisher de Kronecker, cosecha de subespacios nulos de neuronas muertas, asignacion global de bits fraccionarios por experto (con recuentos exactos: 3.142 expertos a 1,5; 3.569 a 2,0; 4.431 a 2,5; 4.870 a 3,0; 4.325 a 3,5; 8.335 a 4,0), calibracion KL con Split-LR Zero-Byte y pulido por replay. La torre de vision se cuantiza de forma uniforme a K=6 (6,0 bpw) con convolucion de patch y merger en BF16 (min_cos = 0,9985). La capa MTP se destila por KL durante 6 epocas a K=2,0.

Los embeddings de tokens se mantienen en BF16 (1,50 GiB), igual que el Lightning Indexer, los RMSNorm y los pesos de hiper-conexion. La evaluacion se realizo sobre un conjunto held-out de 31 modelos y 9 familias (sealed_140, 286.720 tokens en 7 dominios, mas sealed_long_8k tras 2.048 tokens), con activaciones FP16 y sin suelo Q8_1 MMQ en las lineas base GGUF.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text) con torre de vision Pixtral embebida.
- Contexto largo de hasta 1M tokens gracias al Lightning Indexer.
- Decodificacion especulativa mediante capa MTP embebida (flag `--spec-type mtp` en buun-llama-cpp).
- Soporte de cuantizacion mixta por experto con bits fraccionarios (1.5, 2.5, 3.5) y mul1.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede procesar hasta 1M tokens de contexto combinando texto y vision, lo que permite ingerir informes, contratos o articulos cientificos completos con figuras en una sola pasada.
- Atencion al cliente multimodal: gestiona conversaciones multi-turno con contexto largo y entradas de imagen (capturas, fotos de producto) gracias a la torre Pixtral y al Lightning Indexer.
- Generacion de codigo asistida en pipelines de CI/CD: el MoE de 6,7B activos ofrece un coste de inferencia bajo por token, adecuado para revisiones automaticas de codigo en entornos con GPU de 48 GB.
- Despliegue en estaciones de trabajo con doble GPU de 24 GB: el tronco de 34,75 GiB y el total de 38,28 GiB permiten ejecutar el modelo en configuraciones de consumo profesional sin perder contexto largo.
- Evaluacion comparativa de cuantizaciones: al ser un tier near-lossless (0,17% de flips confiados), sirve como referencia para medir el impacto de cuantizaciones mas agresivas del mismo modelo base.
- Investigacion sobre decodificacion especulativa: la capa MTP destilada por KL permite estudiar el trade-off entre velocidad y calidad en modelos MoE con contexto de 1M.
- Procesamiento de imagenes medicas o tecnicas con texto asociado: la torre de vision a 6,0 bpw con min_cos de 0,9985 mantiene fidelidad suficiente para tareas de descripcion y extraccion de informacion.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). En su lugar reporta metricas de fidelidad de cuantizacion frente al modelo base:

| Metrica | Valor (tier 3,27 bpw) |
|---|---|
| KLD mediana | 0,00300 |
| KLD media | 0,01177 |
| Flips confiados | 0,17% |
| KLD mediana en long 8k | 0,00232 |
| Tamano de texto | 36,25 GiB (38,92 GB) |
| Tronco GPU | 34,75 GiB |
| Disco total | 38,28 GiB |

Comparativas declaradas en la model card: supera a jakeatx ATX-AI4 3.56 (44,3 GB) con 5,4 GB menos y 24% menos KLD; a kindlingai EXLR8 k3 (43,9 GB) con 4,9 GB menos; y a Unsloth UD-Q3_K_XL (49,9 GB) con 11,0 GB menos.

## Requisitos de hardware

- VRAM estimada para inferencia: tronco GPU de 34,75 GiB mas embeddings BF16 de 1,50 GiB; total en disco de 38,28 GiB incluyendo MTP y vision.
- GPU recomendadas: 48 GB (A6000, L40S, RTX 6000 Ada) o configuracion de doble GPU de 24 GB (RTX 4090, RTX 3090).
- No cabe en una unica GPU de consumo de 24 GB en este tier; los tiers 1,84 bpw y 2,09 bpw si estan disenados para una sola GPU de 24 GB.
- Opciones de despliegue: buun-llama-cpp (con MTP embebido via `--spec-type mtp`, 0 MiB extra de VRAM si se desactiva), llamAmpere y REXL3. ExLlamaV3 estandar no carga este checkpoint por usar layout nativo Mistral con K mixto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-EXL3-KFC-3.27bpw | 95,2B totales / 6,7B activos | 1M | 38,28 GiB total | mistral-5-ecosystem-open-weight-license | KLD mediana 0,00300, 0,17% flips |
| NemoChonk-Nano-95B-A7B-EXL3-KFC-2.63bpw | 95,2B / 6,7B | 1M | 31,15 GiB total | mistral-5-ecosystem-open-weight-license | KLD mediana 0,00531, 0,45% flips, para RTX 5090 |
| NemoChonk-Nano-95B-A7B-EXL3-KFC-2.09bpw | 95,2B / 6,7B | 1M | 25,14 GiB total | mistral-5-ecosystem-open-weight-license | KLD mediana 0,01147, 1,21% flips, para GPU 24 GB |
| jakeatx ATX-AI4 3.56 | 95,2B / 6,7B | 1M | 44,3 GB | misma licencia base | 24% mas KLD que el tier 3,27 bpw |
| Unsloth UD-Q3_K_XL | 95,2B / 6,7B | 1M | 49,9 GB | misma licencia base | 11,0 GB mayor que el tier 3,27 bpw |

## Limitaciones y advertencias

- La licencia mistral-5-ecosystem-open-weight-license impone restricciones de uso comercial que deben revisarse en el archivo LICENSE.md antes de produccion.
- ExLlamaV3 estandar no puede cargar este checkpoint: requiere motores especificos (buun-llama-cpp, llamAmpere o REXL3) que soporten layout nativo Mistral, K mixto por experto y bits fraccionarios.
- La cuantizacion introduce un 0,17% de flips confiados y una KLD mediana de 0,00300 frente al modelo base; no es identico al BF16 original.
- Los idiomas soportados no estan documentados en la informacion disponible; no se puede asumir cobertura multilingue sin verificar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del rendimiento real.
- La capa MTP y la torre de vision anaden 2,03 GiB al despliegue; si se desactivan se liberan esos recursos, pero se pierde decodificacion especulativa y capacidad multimodal.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K), solo metricas de fidelidad de cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/spiritbuun/NemoChonk-Nano-95B-A7B-EXL3-KFC-3.27bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Tier 1,84 bpw: https://huggingface.co/spiritbuun/NemoChonk-Nano-95B-A7B-EXL3-KFC-1.84bpw
- Tier 2,09 bpw: https://huggingface.co/spiritbuun/NemoChonk-Nano-95B-A7B-EXL3-KFC-2.09bpw
- Tier 2,63 bpw: https://huggingface.co/spiritbuun/NemoChonk-Nano-95B-A7B-EXL3-KFC-2.63bpw
- Motor buun-llama-cpp: https://github.com/spiritbuun/buun-llama-cpp
- Motor llamAmpere: https://github.com/JakeATX/llamAmpere
- Motor REXL3: https://github.com/REXL3/REXL3
