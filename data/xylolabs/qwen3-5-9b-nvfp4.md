# Xylolabs/Qwen3.5-9B-NVFP4

## Resumen

Qwen3.5-9B-NVFP4 es una cuantización en formato NVFP4 (FP4 con escalas de bloque, generada con NVIDIA ModelOpt) del modelo multimodal Qwen3.5-9B de Qwen. El repositorio lo publica Xylolabs como proyecto comunitario independiente y mantiene el codigo del encoder de vision y del modulo MTP en la precision original del modelo base. El modelo resuelve el problema de servir un modelo de 9.000 millones de parametros con entrada de texto e imagen en GPUs con 16 GB de VRAM, reduciendo los pesos a 9,4 GB.

La cuantizacion aplica pesos de 4 bits con activaciones de 16 bits (W4A16) y ocupa 9,36 GB en disco, frente a los aproximadamente 18 GB de la version BF16. Esta pensada para desplegarse en vLLM con el plugin de cuantizacion `modelopt_fp4`, con una longitud de contexto configurada de 32.768 tokens. El modelo base Qwen3.5-9B esta bajo licencia Apache 2.0, por lo que la cuantizacion hereda los mismos terminos.

Su relevancia actual reside en que permite ejecutar un modelo multimodal de 9B en tarjetas de gama consumer o en plataformas compactas como la NVIDIA DGX Spark, con una perdida de calidad medida en KL de 0,02257 y una concordancia top-1 del 93,39% frente a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3.5 multimodal con encoder de vision y modulo MTP; tipo exacto de transformer no detallado) |
| Parametros totales | 9B segun el nombre del modelo base (recuento no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 32.768 tokens (configuracion de ejemplo en vLLM; el maximo nativo del modelo base no se indica) |
| Tipos de cuantizacion | NVFP4 (W4A16, pesos de 4 bits con escalas de bloque ModelOpt); encoder de vision y MTP en precision original |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato ModelOpt FP4) |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura interna detallada ni sobre los datos de entrenamiento del modelo original en la informacion proporcionada; el registro apenas apunta al modelo base Qwen/Qwen3.5-9B (revision `c20223623576`) y señala que existe un modulo MTP (multi-token prediction) y un encoder de vision. Se desconoce el numero de tokens de preentrenamiento, la composicion del dataset y si hubo etapas de RLHF o DPO.

La intervencion de Xylolabs es exclusivamente de cuantizacion: genera pesos NVFP4 con NVIDIA ModelOpt para las capas de lenguaje, dejando el encoder de vision y el modulo MTP en la precision del modelo original. Las escalas de los pesos se aplican en vLLM, y en la version del 23 de diciembre de 2026 las capas que vLLM fusiona comparten una unica escala. La evaluacion de calidad reportada compara contra BF16 con KL divergence y concordancia top-1 sobre 80 ventanas de WikiText-2, 39 de chat y 40 ventanas reservadas de 512 tokens.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas no especificados.
- Entrada multimodal de imagen y texto (`image-text-to-text`): descripcion de imagenes, preguntas visuales y tareas de vision-lenguaje.
- Razonamiento y respuesta conversacional multi-turno.
- Generacion de codigo y tareas de instruccion general (capacidades heredadas del modelo base Qwen3.5-9B, aunque no se detallan en la informacion proporcionada).
- Modo de prediccion multi-token (MTP) presente en el modelo base.
- Soporte de `endpoints_compatible` para despliegue como endpoint.
- Tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente con imagenes adjuntas: el modelo acepta texto e imagen y, con 32.768 tokens de contexto configurados en vLLM, puede gestionar conversaciones multi-turno con historial largo en una GPU de 16 GB.
- Analisis visual de baja latencia en servidores modestos: para describir capturas de pantalla, tickets o documentos escaneados en entornos donde no cabe un modelo multimodal BF16 de 9B.
- Asistencia de codigo en IDE local: la cuantizacion NVFP4 reduce el peso a 9,4 GB, lo que permite servir el modelo en una workstation con GPU consumer de 16 GB y respuesta por streaming.
- Generacion aumentada por recuperacion (RAG) multimodal: los 32.768 tokens de contexto permiten insertar varios documentos o imagenes recuperados junto con la pregunta.
- Prototipado de agentes sobre NVIDIA DGX Spark o GPUs Ampere/Ada: la model card documenta un despliegue funcional en DGX Spark con vLLM 0.35.0rc1.dev499.
- Evaluacion de calidad de cuantizaciones en pipelines internos: sirve como referencia W4A16 para comparar formatos (GGUF, MLX 8/6/4/3 bits, Tenstorrent-Tensix) con metricas KL y perplejidad.
- Chat multimodal en entornos de demostracion o pruebas academicas: ideal para equipos que necesitan probar Qwen3.5-9B sin presupuesto de memoria para BF16.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Metrica (NVFP4 W4A16 vs BF16) | Valor |
|---|---:|
| Tamaño del archivo | 9,36 GB |
| WikiText-2 KL | 0,02733 |
| Chat KL | 0,01666 |
| Held-out KL | 0,02373 |
| Mean KL | 0,02257 |
| Concordancia top-1 | 93,39% |

| Servido en vLLM (DGX Spark) | Escalas aplicadas | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4 | Solo pesos | 11,9 | 15,0 |
| BF16 | - | 11,6 | 14,8 |

Ademas, la model card reporta que, con activaciones tambien en 4 bits, la perplejidad sube a 12,2 y 15,5. En tareas de imagen: 20 de 20 pares de formas correctos y 10 de 20 numeros, frente a 20 y 9 en BF16; en 7 de 43 preguntas sobre imagenes el modelo alcanzo el limite de longitud sin respuesta final, frente a 2 de 43 en BF16.

No hay por tanto resultados en MMLU, HumanEval, GSM8K u otros benchmarks estandar publicados en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: 9,4 GB de pesos mas 1,1 GB de cache de KV para contexto de 32K, mas los buffers de vLLM; la model card recomienda planificar una GPU de 16 GB.
- GPU recomendadas: NVIDIA DGX Spark (validado), GPUs con soporte NVFP4 (Blackwell) o, con fallback de kernels, Ampere/Ada; la compatibilidad exacta por microarquitectura no se detalla.
- Cabe en GPU consumer de 16 GB (p. ej. RTX 4080/5080 con 16 GB) siempre que vLLM pueda ejecutar los kernels NVFP4 o emularlos; no garantizado en GPUs sin soporte.
- Opciones de despliegue: vLLM (`--quantization modelopt_fp4`), documentado en la model card con el comando `vllm serve Xylolabs/Qwen3.5-9B-NVFP4 --quantization modelopt_fp4 --max-model-len 32768 --gpu-memory-utilization 0.8` y probado con vLLM 0.35.0rc1.dev499. Para otros entornos existen formatos GGUF, MLX (8/6/4/3 bits) y Tenstorrent-Tensix.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/licencia | Rendimiento vs BF16 |
|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-NVFP4 | 9B | 32.768 (configurado) | NVFP4 / Apache 2.0 | KL 0,02257, top-1 93,39% |
| Qwen/Qwen3.5-9B (base BF16) | 9B | No disponible | BF16 / Apache 2.0 | Referencia |
| Xylolabs/Qwen3.5-9B-GGUF | 9B | No disponible | GGUF / Apache 2.0 | No disponible |
| Xylolabs/Qwen3.5-9B-MLX-4bit | 9B | No disponible | MLX / Apache 2.0 | No disponible |

Los formatos alternativos del mismo autor (GGUF y variantes MLX de 8, 6, 4 y 3 bits) permiten comparar tamanos y calidad; los datos brutos se encuentran en el archivo BENCHMARKS.md del repositorio.

## Limitaciones y advertencias

- La cuantizacion NVFP4 degrada modestamente la precision: perplejidad 11,9 frente a 11,6 en WikiText-2 y 15,0 frente a 14,8 en datos reservados.
- En preguntas visuales, el modelo cuantizado alcanzo el limite de longitud sin respuesta final en 7 de 43 casos, frente a 2 de 43 en BF16; conviene ajustar el maximo de tokens generados.
- Si las activaciones tambien se cuantizan a 4 bits, la perplejidad empeora aun mas (12,2 y 15,5).
- La model card indica un cambio el 23-12-2026 que reemplazo ambos shards de pesos; descargar de nuevo si la copia local es anterior.
- Requiere un runtime que soporte NVFP4 (vLLM con `modelopt_fp4`); no es un GGUF y no funciona en llama.cpp ni Ollama sin conversion.
- Los idiomas soportados no se especifican; el modelo base Qwen3.5-9B no documenta en esta informacion sus idiomas.
- Licencia Apache 2.0 con LLM sujeta al LICENSE y NOTICE del repositorio; proyecto comunitario no afiliado a Qwen ni a Tenstorrent.
- Riesgo de alucinacion: no hay datos especificos en la informacion proporcionada; aplica el comportamiento del modelo base.
- El recuento de descargas es bajo (393), por lo que la validacion comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/qwen3.5-9b-nvfp4/
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Formatos alternativos: https://huggingface.co/Xylolabs/Qwen3.5-9B-GGUF, https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-8bit, https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-6bit, https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-4bit, https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-3bit, https://huggingface.co/Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix
- Benchmarks detallados: https://huggingface.co/Xylolabs/Qwen3.5-9B-NVFP4/blob/main/BENCHMARKS.md y https://huggingface.co/Xylolabs/Qwen3.5-9B-NVFP4/blob/main/accuracy-by-size.csv
