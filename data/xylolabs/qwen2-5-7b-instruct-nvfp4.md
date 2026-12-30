# Xylolabs/Qwen2.5-7B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-NVFP4 es una version cuantizada en formato NVFP4 del modelo instructivo Qwen/Qwen2.5-7B-Instruct (revision `a09a35458c`), publicada por Xylolabs. La cuantizacion se ha realizado con ModelOpt y OBS/GPTQ sobre las 28 capas del decodificador, con grupo de 16 en FP4 E2M1 y esquema W4A16; los embeddings, las normas y la `lm_head` se mantienen en BF16. El resultado ocupa 5,85 GB de pesos, frente a los aproximadamente 15 GB del checkpoint BF16, lo que permite servir el modelo en una GPU de 12 GB de VRAM.

El modelo base Qwen2.5-7B-Instruct es un transformer denso de 7.000 millones de parametros desarrollado por Qwen (Alibaba), orientado a generacion de texto y conversacion multi-turno, con soporte de tool calling y una ventana de contexto configurable hasta 32.768 tokens en esta variante. Esta publicacion es relevante porque demuestra que la cuantizacion NVFP4 con GPTQ conserva una fidelidad muy alta frente al BF16: un KL medio de 0,0393 y una coincidencia top-1 del 92,26 % sobre ventanas de 512 tokens.

El repositorio tiene 790 descargas y 0 likes en el momento de redactar esta ficha, con dos revisiones de pesos publicadas (la ultima actualizacion fue el 28 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Qwen2 (28 capas de decodificador); no MoE |
| Parametros totales | 7B (modelo base Qwen2.5-7B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 32.768 tokens (configurado con `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4: FP4 E2M1 con grupo de 16, W4A16; embeddings, normas y `lm_head` en BF16 |
| Idiomas soportados | No disponible en la ficha de esta cuantizacion (heredado del modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (dos shards, 5,85 GB en total) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-7B-Instruct: un transformer denso con 28 capas de decodificador, mecanismo de atencion con RoPE y tokenizacion heredada de la familia Qwen2.5. Esta variante no modifica la topologia del modelo; lo que cambia es la representacion numerica de los pesos. La cuantizacion emplea ModelOpt de NVIDIA con el esquema NVFP4 (FP4 E2M1 agrupado en bloques de 16, con activaciones en 16 bits) y optimizacion OBS/GPTQ para minimizar el error de las columnas, aplicada a todas las capas del decodificador. Los embeddings, las capas de normalizacion y la `lm_head` permanecen en BF16.

No hay informacion sobre el entrenamiento original del modelo base en la ficha de esta cuantizacion; se remite a la model card de Qwen/Qwen2.5-7B-Instruct. La ficha de Xylolabs documenta el proceso de cuantizacion, no el entrenamiento. La release del 22 de diciembre de 2026 reemplazo los dos shards para que las capas que vLLM fusiona compartan una unica escala; los usuarios con descargas anteriores deben actualizar el modelo.

## Capacidades

- Generacion de texto y conversacion multi-turno en un formato instructivo.
- Tool calling y function calling, heredados del Qwen2.5-7B-Instruct original.
- Razonamiento de multiples pasos y construccion de agentes (la model card incluye un ejemplo de uso con agentes de codigo que lanzan el modelo en vLLM).
- Capacidades multilingues: no disponibles de forma explicita en esta cuantizacion; consultar la model card de Qwen para los idiomas del modelo base.
- Generacion de codigo y matematicas: no se documentan en esta ficha; las capacidades son las del modelo base.
- Modo thinking y capacidades de vision o audio: no disponibles en esta publicacion.
- Uso en modo servidor con vLLM y TGI (la etiqueta `endpoints_compatible` esta presente).

## Casos de uso

- Despliegue local en GPU de 12 GB: el servidor puede arrancar con `vllm serve` indicando `--quantization modelopt_fp4 --max-model-len 32768 --gpu-memory-utilization 0.8`, lo que permite tener un modelo de 7B en una RTX 4090 o en un DGX Spark sin penalizacion perceptible de calidad (perplejidad 10,4 frente a 10,3 del BF16).
- Servicio de chat con contexto largo: la ventana de 32.768 tokens admite conversaciones multi-turno extensas o ficheros largos sin fragmentacion; el cache de KV para 32K ocupa 1,9 GB.
- Integracion en pipelines de CI/CD con tool calling: al formar parte del ecosistema vLLM, se puede conectar a endpoints compatibles con OpenAI para automatizar tareas de analisis de codigo y resumen de errores en cada commit.
- Agentes de codigo: la model card sugiere explicitamente un prompt para que un agente de programacion arranque el modelo en vLLM, lo que encaja con tareas de edicion asistida y exploracion de repositorios.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv`, por lo que sirve como referencia para medir la perdida de calidad de NVFP4 frente a otros esquemas.
- Prototipado de asistentes conversacionales en entornos con memoria compartida GPU/CPU (DGX Spark), donde el flag `--gpu-memory-utilization 0.8` reserva memoria para la CPU.
- Investigacion sobre cuantizacion NVFP4: el modelo permite reproducir las metricas de KL y top-1 publicadas con las escalas que aplica vLLM.

## Benchmarks y rendimiento

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 5,85 GB | 0,03596 | 0,05890 | 0,02305 | 0,03930 | 92,26 % |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad Held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 10,4 | 10,4 |
| BF16, NVIDIA DGX Spark | - | 10,0 | 10,3 |

Las metricas se han calculado sobre 80 ventanas de WikiText-2, 39 ventanas de chat y 40 ventanas held-out de 512 tokens, usando las escalas de peso que aplica vLLM. No hay resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- Peso de los shards: 5,85 GB en safetensors.
- Cache de KV para 32K de contexto: 1,9 GB.
- VRAM estimada total: 12 GB recomendados, segun la propia model card, incluyendo buffers de vLLM.
- GPU recomendadas: NVIDIA DGX Spark (probada), cualquier GPU NVIDIA con soporte para NVFP4; la ficha no detalla el conjunto exacto de modelos.
- Cabe en consumer GPU: si, en GPUs con al menos 12 GB de VRAM (por ejemplo, RTX 4090 o RTX 3090); no se garantiza en GPUs de 8 GB.
- Despliegue: vLLM 0.35.0rc1.dev1031 o posterior con `--quantization modelopt_fp4`. No se menciona soporte de llama.cpp, Ollama ni TGI en la ficha.
- Latencia y throughput: no disponibles; la ficha solo documenta el arranque en DGX Spark.
- Nota: en hardware con memoria compartida entre CPU y GPU (DGX Spark), usar `--gpu-memory-utilization 0.8`; en GPUs dedicadas el flag es opcional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y tamano | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-NVFP4 | 7B | 32.768 | NVFP4, 5,85 GB | apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen2.5-7B-Instruct (BF16) | 7B | hasta 128K segun el modelo base | BF16, aproximadamente 15 GB | apache-2.0 | Hugging Face |
| Otras cuantizaciones de Qwen2.5-7B-Instruct (INT8, GPTQ, AWQ) | 7B | segun configuracion | diversos (4-8 bits) | segun autor | Hugging Face, vLLM, llama.cpp |

No hay otros modelos NVFP4 comparables documentados en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una perdida medible frente al BF16: perplejidad 10,4 frente a 10,3 en held-out y KL medio de 0,0393; el top-1 agreement es del 92,26 %, por lo que aproximadamente un 7,7 % de las predicciones top-1 difieren.
- El uso de `--max-model-len 32768` reduce la ventana del modelo base; no se documenta si la cuantizacion afecta a contextos mas largos.
- No hay informacion sobre sesgos del modelo ni sobre comportamiento en idiomas distintos del ingles; la ficha no lista idiomas soportados.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es el comportamiento esperado de un modelo de 7B sin datos especificos.
- Licencia: apache-2.0, por tanto uso comercial permitido, aunque se deben conservar `LICENSE` y `NOTICE` del repositorio.
- Los dos shards se reemplazaron el 22 de diciembre de 2026 para que las capas que vLLM fusiona compartan escala; las descargas anteriores a esa fecha deben actualizarse.
- El modelo esta pensado para servirse en vLLM con `modelopt_fp4`; no se documenta compatibilidad con llama.cpp, Ollama u otros motores.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de pesos ni la VRAM; la cifra de 5,85 GB proviene directamente de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
