# Xylolabs/gemma-4-26B-A4B-it-NVFP4

## Resumen

`Xylolabs/gemma-4-26B-A4B-it-NVFP4` es una cuantizacion en NVFP4 del modelo multimodal `google/gemma-4-26B-A4B-it` de Google, publicada por Xylolabs. El modelo base es un transformer con arquitectura Mixture of Experts (MoE) de 26B parametros totales y 4B activos, segun se deduce de la nomenclatura `26B-A4B`, con capacidad de procesamiento de imagen y texto (`image-text-to-text`).

La cuantizacion se ha realizado con `compressed-tensors` en formato `nvfp4-pack-quantized` con grupos de 16 en FP4 E2M1, aplicando OBS/GPTQ sobre las 30 capas del decoder. Los tensores de vision y multimodalidad, el `embed_tokens`/`lm_head` atado y los routers permanecen en BF16. El resultado ocupa 16.423 GB en dos shards, lo que reduce significativamente el peso frente al checkpoint BF16 original.

Su relevancia actual es acotada: el propio autor advierte de que esta build puede perder mucha precision en vLLM y SGLang porque algunas capas se guardaron con escalas separadas que vLLM fusiona, y recomienda usar el modelo original o sus archivos GGUF hasta que publique una version corregida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun nomenclatura A4B |
| Parametros totales | 26B (segun nombre del modelo; no verificado) |
| Parametros activos | 4B (segun nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (`nvfp4-pack-quantized`, group-16 FP4 E2M1); vision, multimodal, embed/lm_head y routers en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (2 shards, 16.423 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con Mixture of Experts de 26B parametros totales y 4B activos, con soporte multimodal de imagen y texto. Esta build concreta es una cuantizacion post-entrenamiento: se aplico OBS/GPTQ sobre las 30 capas del decoder con cuantizacion NVFP4 en grupos de 16 (FP4 E2M1), manteniendo en BF16 los tensores de vision, los tensores multimodales, el `embed_tokens`/`lm_head` atado y los routers. El checkpoint se genero a partir de la revision `4d7ae4984b7db7de8f8457170b3f1a419ee76d52` del modelo upstream.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la propia cuantizacion NVFP4.

## Capacidades

- Generacion de texto y procesamiento de imagen y texto (`image-text-to-text`).
- Conversacion multi-turno (tag `conversational`).
- Razonamiento y generacion de codigo: no disponible de forma explicita en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

- Clasificacion y descripcion de imagenes en pipelines de vision: el modelo acepta entrada de imagen y texto, por lo que puede usarse para generar descripciones o responder preguntas sobre imagenes en un servicio interno.
- Asistente conversacional multimodal: su tag `conversational` y su pipeline `image-text-to-text` permiten gestionar dialogos donde el usuario adjunta imagenes, aunque la longitud de contexto no esta documentada.
- Prototipado en GPU NVIDIA con FP4: la cuantizacion NVFP4 esta pensada para hardware NVIDIA con soporte FP4, lo que permite desplegar el modelo en menos memoria que el checkpoint BF16.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas de KL y top-1 frente a BF16, por lo que el modelo sirve como referencia para estudiar el impacto de NVFP4 en un MoE multimodal.
- Investigacion academica sobre cuantizacion post-entrenamiento: al estar disponible en `compressed-tensors`, es util para reproducir experimentos de OBS/GPTQ sobre un MoE de 26B.
- Despliegue en entornos con restricciones de memoria: los 16.423 GB en dos shards reducen el footprint frente al BF16, aunque el autor recomienda usar GGUF o el modelo original para produccion.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos en NVIDIA H200 con PyTorch y `transformers 5.27.0` en modo W4A16 frente a BF16:

| Metrica | Valor |
|---|---|
| Tamano | 16.423 GB |
| WikiText-2 KL | 0.655534 |
| WikiText-2 top-1 | 72.27% |
| Chat KL | 0.359575 |
| Chat top-1 | 84.17% |
| Held-out KL | 0.771440 |
| Held-out top-1 | 75.63% |
| Answer check | 40/40 (0 lost) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor remite a `BENCHMARKS.md` y `accuracy-by-size.csv` para resultados completos W4A4 y comparativas con baselines.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 16.423 GB en dos shards; el autor no publica una cifra de VRAM de inferencia. La cuantizacion NVFP4 requiere GPU NVIDIA con soporte FP4 para aprovechar el formato.
- GPU recomendadas: el autor midio en NVIDIA H200. No se detallan otras GPU recomendadas.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` (libreria declarada). El autor advierte de problemas de precision en vLLM y SGLang con esta build.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-it-NVFP4 | 26B totales / 4B activos (segun nombre) | no disponible | NVFP4 | apache-2.0 | Advertencia de precision en vLLM/SGLang |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos (segun nombre) | no disponible | BF16 | apache-2.0 | Checkpoint original recomendado por el autor |
| Xylolabs/gemma-4-26B-A4B-it-GGUF | 26B totales / 4B activos (segun nombre) | no disponible | GGUF | apache-2.0 | Alternativa recomendada por el autor |

No se dispone de informacion sobre otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de precision en vLLM y SGLang: el autor advierte explicitamente de que esta build puede perder mucha precision en esos motores porque algunas capas se guardaron con escalas separadas que vLLM fusiona. Recomienda usar el modelo original o los GGUF hasta que publique una build corregida.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible.
- Limitaciones de contexto o idioma: no disponible; la longitud de contexto y los idiomas soportados no estan documentados.
- Restricciones de licencia: apache-2.0, sin restricciones adicionales documentadas en la informacion disponible.
- Caveat para produccion: el propio autor desaconseja esta build para produccion en vLLM/SGLang y sugiere el modelo original o los GGUF.
- Los parametros totales y activos se infieren de la nomenclatura del modelo y no estan verificados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- GGUF alternativo: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-GGUF
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-NVFP4/blob/main/accuracy-by-size.csv
