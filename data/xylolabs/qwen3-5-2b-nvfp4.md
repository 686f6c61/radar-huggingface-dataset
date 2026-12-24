# Xylolabs/Qwen3.5-2B-NVFP4

## Resumen

Xylolabs/Qwen3.5-2B-NVFP4 es una version cuantizada en NVFP4 del modelo Qwen/Qwen3.5-2B, publicada por Xylolabs el 8 de diciembre de 2026 sobre la revision fijada 15852e8c1636 del modelo original. La cuantizacion se ha realizado con ModelOpt (OBS/GPTQ) en grupos de 16 pesos, dejando los pesos de vision y el proyector en precision BF16. El resultado ocupa 2,57 GB en disco, con un regimen efectivo W4A16 (pesos de 4 bits y activaciones de 16 bits) al aplicarse los escalados que emplea vLLM.

El modelo conserva la modalidad image-text-to-text del modelo base, por lo que mantiene capacidad de procesar imagenes junto a texto, aunque no se detalla en la ficha que tareas visuales especificas cubre. La relevancia de esta publicacion radica en que permite desplegar un modelo multimodal de 2B parametros en GPUs NVIDIA con soporte NVFP4 nativo (H200, DGX Spark), reduciendo el peso en memoria a cambio de una perdida de calidad medida en KL divergence de 0,03165 de media y una concordancia top-1 del 91,18% frente a BF16.

La ficha se centra en los datos proporcionados por Xylolabs; la informacion arquitectonica y de entrenamiento del modelo base Qwen3.5-2B no esta detallada en la informacion disponible y se indica explicitamente en cada campo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-2B; cuantizacion NVFP4 W4A16 con ModelOpt OBS/GPTQ en grupos de 16 pesos; pesos de vision y proyector en BF16) |
| Parametros totales | no disponible (nombre del modelo sugiere 2B; recuento sin verificar) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 32768 tokens (valor usado en el comando de vLLM recomendado por el autor) |
| Tipos de cuantizacion | NVFP4 (W4A16) mediante ModelOpt; el autor indica que en pruebas tambien se evaluo con activaciones de 4 bits (W4A4), sin publicar como variante |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (heredada de la revision fijada del modelo base) |
| Formato de pesos | safetensors (libreria transformers; tag nvfp4 y modelopt) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base Qwen/Qwen3.5-2B (tipo de transformer, atencion, datos de entrenamiento o si hubo RLHF/DPO). Lo unico documentado es el proceso de cuantizacion: se ha aplicado cuantizacion NVFP4 con ModelOpt usando GPTQ basado en observacion (OBS) en grupos de 16 pesos, manteniendo los pesos de vision y el proyector en BF16. La revision del 22 de diciembre de 2026 reemplazo los pesos para que las capas que vLLM fusiona compartan una unica escala y para eliminar las escalas de activacion de los ficheros.

No se describe ninguna innovacion tecnica adicional ni datos del proceso de entrenamiento del modelo base. La cuantizacion esta orientada a GPU NVIDIA con aceleracion NVFP4 y se sirve mediante vLLM con el backend modelopt_fp4.

## Capacidades

- Generacion de texto y conversacion (pipeline text-generation, tag conversational).
- Procesamiento image-text-to-text: el modelo base es multimodal; los pesos de vision y el proyector se conservan en BF16 durante la cuantizacion.
- Razonamiento y generacion de codigo: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Despliegue multimodal en GPU NVIDIA con soporte NVFP4 (H200, DGX Spark): el modelo se sirve con `vllm serve ... --quantization modelopt_fp4 --max-model-len 32768`, reduciendo el peso en disco a 2,57 GB frente al BF16 completo, lo que permite mayor numero de instancias concurrentes por GPU.
- Asistentes conversacionales con contexto de hasta 32768 tokens: la ventana de 32K y la modalidad conversacional permiten mantener hilos largos; es adecuado para prototipos rapidos por su tamano reducido.
- Analisis de imagenes en entornos con GPU de generacion Blackwell: la conservacion de pesos de vision y proyector en BF16 evita la degradacion de la componente visual, util para tareas de descripcion y OCR asistido.
- Servicios de inferencia en produccion con requisitos de baja latencia en H200: al usar NVFP4 nativo en vLLM 0.35.0 se obtiene un modelo ligero con calidad controlada (top-1 del 91,18% frente a BF16).
- Evaluacion comparativa de tecnicas de cuantizacion: el autor publica BENCHMARKS.md y accuracy-by-size.csv con KL divergence y perplejidad, utiles para decidir el trade-off tamano/calidad.
- Experimentacion en DGX Spark: segun el autor, la perplejidad en DGX Spark es identica a la de H200 (20,1 en WikiText-2 y 25,1 en held-out), lo que facilita reproducir resultados entre estaciones de trabajo.

## Benchmarks y rendimiento

Datos publicados por Xylolabs frente a BF16, usando los escalados de peso que aplica vLLM:

| Metrica | NVFP4 (W4A16) | BF16 |
|---|---:|---:|
| Tamano | 2,57 GB | no disponible |
| WikiText-2 KL | 0,02650 | referencia |
| Chat KL | 0,03332 | referencia |
| Held-out KL | 0,03512 | referencia |
| Mean KL | 0,03165 | referencia |
| Top-1 agreement | 91,18% | 100% |
| Answers (6/7) | 6/7 | 6/7 |
| Perplejidad WikiText-2 (H200) | 20,1 | 19,2 |
| Perplejidad held-out (H200) | 25,1 | 24,2 |
| Perplejidad WikiText-2 (DGX Spark) | 20,1 | 19,3 |
| Perplejidad held-out (DGX Spark) | 25,1 | 24,2 |

Las metricas de KL se midieron sobre 80 ventanas de WikiText-2, 39 de chat y 40 ventanas held-out de 512 tokens. Con activaciones de 4 bits (W4A4) en DGX Spark, la perplejidad sube a 21,5 y 27,3 respectivamente.

No se han publicado resultados de benchmarks en la informacion disponible (no hay datos de MMLU, HumanEval, GSM8K ni similares).

## Requisitos de hardware

- VRAM estimada: pesos de 2,57 GB; con overhead de activaciones, KV cache y runtime de vLLM se requiere aproximadamente 4-6 GB de VRAM para contexto moderado, y mas para 32768 tokens (no disponible cifra exacta del autor).
- GPUs recomendadas: NVIDIA H200 (validado por el autor en vLLM 0.35.0) y NVIDIA DGX Spark (validado en benchmarks); requiere soporte NVFP4 (generacion Blackwell).
- GPUs consumer: no disponible si cabe en RTX 4090 u otras; NVFP4 no es nativo en arquitecturas anteriores a Blackwell, aunque existen emulaciones no documentadas aqui.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (vLLM 0.35.0 en adelante); llama.cpp, Ollama y TGI no estan documentados en la informacion disponible para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-NVFP4 | no disponible (nombre: 2B) | 32768 | NVFP4 W4A16 (2,57 GB) | apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen3.5-2B (base) | no disponible | no disponible | BF16 (tamano no disponible) | apache-2.0 | Hugging Face |
| Qwen3.5-2B cuantizado en otras precisiones | no disponible | no disponible | otros (autor menciona "Other quants") | apache-2.0 | BENCHMARKS.md del autor |

No se dispone de otros modelos comparables con datos en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad cuantificada: KL media de 0,03165 frente a BF16 y concordancia top-1 del 91,18%; la perplejidad aumenta de 19,2 a 20,1 en WikiText-2 y de 24,2 a 25,1 en held-out.
- La variante con activaciones de 4 bits (W4A4) degrada la perplejidad a 21,5 y 27,3; no se distribuye como variante, pero conviene no activarla sin reevaluar.
- Requiere hardware NVIDIA con soporte NVFP4 (Blackwell); no funciona en arquitecturas anteriores sin emulacion cuya calidad no esta documentada.
- La licencia apache-2.0 se hereda de la revision fijada del upstream; no se enumeran restricciones adicionales, pero debe verificarse el termino de la model card de Qwen/Qwen3.5-2B.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingue sin verificacion.
- Riesgo de alucinacion y sesgos: no documentados; presente en modelos de 2B en produccion.
- Los pesos se actualizaron el 22 de diciembre de 2026 (escalas compartidas en capas fusionadas por vLLM y sin escalas de activacion); fijar la revision al desplegar.
- El recuento de parametros no esta verificado; la cita 2B procede del nombre y del modelo base, no de un conteo oficial.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Revision fijada del base: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.5-2b-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del autor: [BENCHMARKS.md](https://huggingface.co/Xylolabs/Qwen3.5-2B-NVFP4/blob/main/BENCHMARKS.md)
- Datos de precision por tamano: [accuracy-by-size.csv](https://huggingface.co/Xylolabs/Qwen3.5-2B-NVFP4/blob/main/accuracy-by-size.csv)
