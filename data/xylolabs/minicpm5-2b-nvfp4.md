# Xylolabs/MiniCPM5-2B-NVFP4

## Resumen

MiniCPM5-2B-NVFP4 es una cuantización en formato NVFP4 (FP4 de 4 bits con escalas de bloque) del modelo base openbmb/MiniCPM5-2B, publicada por Xylolabs. Se trata de un checkpoint de generación de texto en formato safetensors, cuantizado con OBS/GPTQ en grupos de 16 pesos y empaquetado como pesos ModelOpt NVFP4 para su uso con vLLM. El modelo base pertenece a la familia MiniCPM5 de OpenBMB, orientada a modelos compactos de propósito general con arquitectura tipo Llama.

La relevancia de esta ficha radica en que demuestra una vía de compresión agresiva a 4 bits (tamaño de repo de 2,2 GB, checkpoint de 2,185 GB) manteniendo una fidelidad medible frente al modelo en BF16, con métricas de divergencia KL y acuerdo top-1 publicadas. La cuantización está pensada para inferencia eficiente en GPUs NVIDIA: W4A16 funciona en Hopper con activaciones BF16, mientras que la aceleración nativa W4A4 requiere Blackwell.

El modelo está licenciado bajo Apache 2.0, lo que permite uso comercial sin restricciones adicionales más allá de las obligaciones de atribución de la propia licencia. No obstante, la información disponible sobre el modelo base (idiomas, contexto, datos de entrenamiento) es limitada en esta ficha, por lo que varios campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según tag `llama`); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; el nombre sugiere ~2B) |
| Parametros activos | No aplica (no es MoE, según la información disponible) |
| Longitud de contexto | No disponible (el ejemplo de vLLM usa `--max-model-len 1024`) |
| Tipos de cuantizacion | NVFP4 (FP4 de 4 bits) con escalas de bloque; W4A16 y W4A4; cuantización OBS/GPTQ en grupos de 16 pesos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (ModelOpt NVFP4) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización del modelo openbmb/MiniCPM5-2B fijado en la revisión `42433e90dad9`. La cuantización se realizó con OBS/GPTQ en grupos de 16 pesos, generando pesos ModelOpt NVFP4. Las proyecciones fusionadas por vLLM comparten sus escalas FP4 globales. El formato soporta dos modos: W4A16 (pesos en FP4, activaciones en BF16) y W4A4 (pesos y activaciones en FP4, este último con escalas de entrada calibradas y aceleración nativa solo en Blackwell).

No se dispone en la información proporcionada de detalles sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) ni sobre innovaciones arquitectónicas específicas más allá de la propia cuantización. El autor indica que el checkpoint generó texto coherente en dos prompts greedy, con 8 y 3 tokens coincidentes antes de divergir respecto a BF16.

## Capacidades

- Generación de texto conversacional (tag `conversational`).
- Generación de texto general (pipeline `text-generation`).
- Inferencia cuantizada en 4 bits con vLLM mediante `--quantization modelopt_fp4`.
- Compatibilidad con text-generation-inference y endpoints compatibles (tags `text-generation-inference`, `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, modo thinking): no disponible.

## Casos de uso

- Despliegue de bajo consumo de memoria en GPUs Hopper: el checkpoint W4A16 ocupa 2,185 GB y permite servir el modelo con vLLM usando activaciones BF16, reduciendo el footprint de memoria frente a un checkpoint BF16 equivalente.
- Inferencia acelerada en Blackwell: el modo W4A4 aprovecha la aceleración nativa FP4 de las GPUs Blackwell para maximizar throughput en tareas de generación de texto.
- Experimentación con cuantización de 4 bits: útil para investigadores que evalúan el impacto de NVFP4 frente a GGUF Q4_K_M; el autor reporta 29/40 en respuestas greedy con KL medio 0,049674 frente a 28/40 y KL 0,078209 de llama.cpp Q4_K_M.
- Servicio de chat conversacional con ventana corta: el ejemplo de vLLM usa `--max-model-len 1024`, adecuado para asistentes de conversación de contexto limitado.
- Prototipado de pipelines de generación de texto en entornos con VRAM restringida: al ser un modelo de ~2B en 4 bits, cabe en GPUs de gama media con presupuesto de memoria reducido.
- Evaluación comparativa de fidelidad de cuantización: las métricas de KL y top-1 sobre WikiText-2, chat y texto held-out permiten reproducir y comparar esquemas de cuantización en un modelo pequeño.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad frente al modelo en BF16 (no benchmarks estándar como MMLU o HumanEval):

| Cuantización | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Mean KL | Respuestas greedy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4-W4A16 | 2.185 GB | 0.036070 | 90.57% | 0.058705 | 90.27% | 0.054247 | 88.82% | 0.049674 | 23/33 + 6/7 |
| Xylolabs NVFP4-W4A4 | 2.185 GB | 0.127233 | 82.08% | 0.172782 | 82.77% | 0.167827 | 79.66% | 0.155947 | 26/33 + 7/7 |

El autor indica que W4A16 obtuvo 29/40 con KL medio 0,049674, frente a llama.cpp Q4_K_M con 28/40 y KL medio 0,078209. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 2,185 GB en disco; la VRAM real de inferencia depende de la longitud de contexto y del modo (W4A16 o W4A4), no disponible con precisión.
- GPU recomendadas: NVIDIA Hopper para W4A16 (probado con `HummingNvFp4LinearKernel` en vLLM 0.34.0); NVIDIA Blackwell para aceleración nativa W4A4.
- Cabe en GPU consumer: no confirmado en la información disponible; el tamaño reducido sugiere que podría caber en GPUs de gama media, pero no hay datos verificados.
- Opciones de despliegue: vLLM (`vllm serve Xylolabs/MiniCPM5-2B-NVFP4 --quantization modelopt_fp4 --max-model-len 1024`), text-generation-inference y endpoints compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/MiniCPM5-2B-NVFP4 | No disponible (~2B) | No disponible | NVFP4 (safetensors) | Apache 2.0 | Cuantización 4 bits para vLLM; KL medio 0,049674 (W4A16) |
| openbmb/MiniCPM5-2B | No disponible (~2B) | No disponible | BF16 (safetensors) | Apache 2.0 | Modelo base sin cuantizar |
| llama.cpp Q4_K_M (del mismo base) | No disponible (~2B) | No disponible | GGUF Q4_K_M | Apache 2.0 | 28/40 greedy, KL medio 0,078209 según el autor |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce divergencia respecto a BF16: en dos prompts greedy, solo 8 y 3 tokens coincidieron antes de divergir.
- El modo W4A4 tiene mayor degradación que W4A16 (KL medio 0,155947 frente a 0,049674) y requiere Blackwell para aceleración nativa.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación del modelo base en la documentación disponible.
- La longitud de contexto no está documentada; el ejemplo de uso limita a 1024 tokens.
- El recuento de parámetros del repo no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- Licencia Apache 2.0: permite uso comercial con obligaciones de atribución; los avisos incluidos acreditan al modelo upstream y a Xylolabs.
- El checkpoint está fijado a una revisión concreta del modelo base (`42433e90dad9`); cambios posteriores en el upstream no se reflejan.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-NVFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Revisión fijada del modelo base: https://huggingface.co/openbmb/MiniCPM5-2B/tree/42433e90dad95123ab87729fd7011e7110629556
- Model card upstream: https://huggingface.co/openbmb/MiniCPM5-2B/blob/42433e90dad95123ab87729fd7011e7110629556/README.md
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/minicpm5-2b-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de cuantización (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
