# Xylolabs/Ling-3.2-air-NVFP4

## Resumen

Ling-3.2-air-NVFP4 es una cuantizacion NVFP4 (FP4 de 4 bits con escalas de grupo) del modelo multimodal inclusionAI/Ling-3.2-air, publicada por Xylolabs el 12 de diciembre de 2026. El modelo base es un transformer MoE con vision encoder, orientado a tareas de imagen-texto-a-texto y generacion de texto conversacional, con arquitectura `bailing_moe_v3_vl` y capa MTP (multi-token prediction).

La cuantizacion afecta solo a los expertos MoE enrutados (capas 2 a 41 y capa MTP 42) en formato group-16 FP4, mientras que las capas densas 0 y 1, la atencion, los expertos compartidos, los routers, el encoder de vision, los embeddings y el `lm_head` se mantienen en BF16. El repositorio ocupa 77,9 GB repartidos en 17 shards safetensors y se distribuye bajo licencia MIT.

Su relevancia radica en que permite desplegar un modelo MoE multimodal de gran tamano en hardware Blackwell con soporte nativo de FP4 via `compressed-tensors` y vLLM, reduciendo el footprint de memoria respecto a la version BF16 sin cuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`bailing_moe_v3_vl`) con encoder de vision y capa MTP |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 group-16 en expertos MoE enrutados; BF16 en el resto de componentes |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (17 shards, 77,89 GB), `compressed-tensors` |

## Arquitectura y entrenamiento

El modelo base Ling-3.2-air emplea una arquitectura Mixture-of-Experts multimodal (`bailing_moe_v3_vl`) que combina un transformer con expertos enrutados y un encoder de vision, mas una capa de multi-token prediction (MTP) en la capa 42. La cuantizacion de Xylolabs aplica FP4 con escalas de grupo de 16 elementos a los expertos enrutados de las capas 2 a 41 y a la capa MTP, dejando en BF16 las capas densas iniciales, la atencion, los routers, los expertos compartidos, el encoder de vision, los embeddings y la cabeza de salida.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO. La model card indica que los resultados de precision de esta cuantizacion se publicaran mas adelante y remite a `BENCHMARKS.md` para detalles de calibracion y a `MANIFEST` para los hashes de los ficheros.

## Capacidades

- Generacion de texto conversacional multirramo.
- Comprension de imagenes y generacion de texto a partir de imagen (pipeline `image-text-to-text`).
- Razonamiento multimodal combinando entrada visual y textual.
- Prediccion multi-token mediante la capa MTP incluida en la arquitectura.
- Despliegue con vLLM usando `--trust-remote-code`.
- Capacidades de tool calling, agentes y multilingues: no detalladas en la informacion disponible.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir capturas de pantalla o imagenes adjuntas junto con texto para resolver incidencias, aunque la longitud de contexto no esta documentada.
- Descripcion y etiquetado de imagenes a escala: el pipeline `image-text-to-text` permite generar descripciones y metadatos a partir de lotes de imagenes.
- Asistentes de codigo con entrada visual: puede procesar diagramas, capturas de errores o interfaces para generar codigo o explicaciones, sirviendose del soporte de vLLM para despliegue en servidor.
- Generacion de texto conversacional en produccion: adecuado como backend de chat con el `lm_head` y los embeddings en BF16 para preservar la calidad de decodificacion.
- Analisis de documentos escaneados: combinacion de OCR implicita con razonamiento textual sobre el contenido extraido.
- Despliegue en hardware Blackwell: el formato NVFP4 aprovecha las unidades FP4 nativas para servir el modelo con menor consumo de VRAM que la version BF16.
- Investigacion sobre cuantizacion: util como referencia para evaluar el impacto de FP4 group-16 en expertos MoE frente al modelo base sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las puntuaciones de precision se publicaran proximamente y remite a `BENCHMARKS.md` para los detalles de calibracion.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 77,89 GB en 17 shards; la inferencia requiere al menos esa cantidad en memoria, mas overhead de activaciones y cache KV.
- GPU recomendadas: hardware con soporte nativo de NVFP4 (familia NVIDIA Blackwell, como B200). No se garantiza el funcionamiento en GPU sin soporte FP4.
- GPU de consumo: no cabe en GPU consumer de gama alta (RTX 4090 con 24 GB) por el tamano de pesos.
- Opciones de despliegue: vLLM (`vllm serve Xylolabs/Ling-3.2-air-NVFP4 --trust-remote-code`), con run guide en modelzoo.xylolabs.com. Existe una version GGUF alternativa en Xylolabs/Ling-3.2-air-GGUF para otros runtimes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ling-3.2-air-NVFP4 | no disponible | no disponible | MIT | safetensors NVFP4 | Cuantizacion FP4 de expertos MoE, requiere Blackwell |
| inclusionAI/Ling-3.2-air | no disponible | no disponible | MIT | safetensors BF16 | Modelo base sin cuantizar, referencia de calidad |
| Xylolabs/Ling-3.2-air-GGUF | no disponible | no disponible | MIT | GGUF | Version GGUF para llama.cpp y similares |

No se dispone de datos para comparar metricas de rendimiento entre estas variantes.

## Limitaciones y advertencias

- La cuantizacion FP4 en expertos MoE puede degradar la precision respecto al modelo base BF16; los resultados de evaluacion no estan publicados todavia.
- Requiere hardware con soporte NVFP4 (Blackwell); no es portable a GPU anteriores sin conversion.
- Requiere `--trust-remote-code` en vLLM por el codigo personalizado del modelo.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos y limitaciones idiomaticas no documentados.
- Licencia MIT permite uso comercial sin restricciones, pero el autor no proporciona garantias sobre el comportamiento en produccion.
- No se documentan la longitud de contexto ni los idiomas soportados, lo que dificulta dimensionar despliegues.

## Enlaces

- [Hugging Face: Xylolabs/Ling-3.2-air-NVFP4](https://huggingface.co/Xylolabs/Ling-3.2-air-NVFP4)
- [Modelo base: inclusionAI/Ling-3.2-air](https://huggingface.co/inclusionAI/Ling-3.2-air)
- [Version GGUF: Xylolabs/Ling-3.2-air-GGUF](https://huggingface.co/Xylolabs/Ling-3.2-air-GGUF)
- [Run guide de Model Zoo](https://modelzoo.xylolabs.com/m/ling-3.2-air-nvfp4/)
- [Repositorio vLLM](https://github.com/vllm-project/vllm)
- [Repositorio tensix-bfp-gptq de Xylolabs](https://github.com/XylolabsInc/tensix-bfp-gptq)
