# Xylolabs/Nanbeige4.3-3B-NVFP4

## Resumen

Nanbeige4.3-3B-NVFP4 es la version cuantizada en NVFP4 del modelo Nanbeige4.3-3B, publicado por Xylolabs a partir del modelo base de Nanbeige. Se trata de un modelo compacto de generacion de texto con 3B de parametros no de embedding, construido sobre una arquitectura Looped Transformer y orientado a tareas agenticas: programacion, uso de herramientas, trabajo de oficina, investigacion profunda y razonamiento.

La relevancia de esta variante concreta esta en la cuantizacion: emplea NVFP4 con cuantizacion de grupo de 16 (FP4 E2M1) generada con `modelopt`, lo que reduce el peso del repositorio a 3,81 GB y permite servir el modelo en vLLM con el backend `modelopt_fp4`. El modelo soporta hasta 524.288 tokens de longitud de contexto, aunque la longitud completa requiere 88 GiB de KV cache.

El modelo base se presenta como un modelo agentico de 3B que supera a todas las lineas base de 4B o menos y compite con modelos de 9B-15B, e incluye un modo Non-Thinking rapido para flujos locales. Xylolabs distribuye tambien variantes GGUF y MLX (8, 6 y 4 bits) del mismo modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (arquitectura del base Nanbeige4.3-3B) |
| Parametros totales | 3B parametros no de embedding (segun la model card del base); cifra exacta total no disponible |
| Parametros activos | no disponible (no consta que sea un modelo MoE) |
| Longitud de contexto | Hasta 524.288 tokens; 32.768 tokens en el comando de ejemplo de vLLM |
| Tipos de cuantizacion | NVFP4 (`modelopt`, grupo 16, FP4 E2M1), W4A16 y W4A4; variantes GGUF y MLX 8/6/4 bits disponibles por separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B se construye sobre Nanbeige4.2-3B y emplea una arquitectura Looped Transformer con 3B de parametros no de embedding. El entrenamiento del base incluye On-Policy Distillation (OPD) desde el modelo mayor Nanbeige4.3-33B, aplicada entre la fase de SFT y la de RL, combinando alineacion densa a nivel de token con ponderacion de recompensa a nivel de respuesta. La model card del base no detalla el numero de tokens de entrenamiento ni la composicion del dataset en la informacion disponible.

Esta variante de Xylolabs no reentrena el modelo: toma la revision upstream `3c941ac5` de Nanbeige/Nanbeige4.3-3B (pesos, tokenizer y config identicos byte a byte a la revision `e46ac262` usada para la calibracion) y la cuantiza a NVFP4 mediante `modelopt`. El repositorio incluye los dos archivos Python de codigo del modelo originales de Nanbeige. En cuanto a precision, la cuantizacion W4A16 alcanza una KL media de 0,103285 frente a BF16 (top-1 medio: 87,23 % en WikiText-2, 89,70 % en chat y 86,32 % en texto reservado), mientras que W4A4 presenta mayor degradacion (KL media de 0,261589).

## Capacidades

- Generacion de texto y razonamiento en modo conversacional.
- Programacion y trabajos de tipo agentico: uso de herramientas, oficina profesional a nivel de trabajador del conocimiento, investigacion profunda.
- Modo Non-Thinking rapido, pensado para flujos locales con baja latencia.
- Encapsulamiento en conversaciones multi-turno con ventanas de contexto muy amplias (hasta 524.288 tokens).
- Generalizacion declarada entre distintos «agent harnesses» (entornos de agentes).
- Compatibilidad con vLLM mediante `--quantization modelopt_fp4 --trust-remote-code`.
- Capacidades de vision, audio o tool calling explicitas: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles en la informacion proporcionada.

## Casos de uso

- Programacion asistida en pipelines de CI/CD: ofrece un perfil agentico de 3B parametros no de embedding con cuantizacion NVFP4 de 3,81 GB, util para inferencia en servidores con GPUs NVIDIA y despliegues automatizados de revision de codigo.
- Investigacion profunda y analisis documental largo: con hasta 524.288 tokens de contexto, puede cargar documentos extensos (expedientes, normativas, informes) en una sola ventana, aunque requiere 88 GiB de KV cache para la longitud maxima.
- Agentes autonomos multi-paso: el diseño Looped Transformer y la destilacion on-policy orientada a entornos reales de agentes permiten encapsularlo en tareas con multiples llamadas a herramientas.
- Atencion al cliente y soporte tecnico automatizado: sus metricas de retencion de calidad tras cuantizacion (KL media 0,10 con W4A16) hacen viable bajar el coste por token manteniendo comportamiento similar a BF16.
- Trabajo de oficina y redaccion profesional: la model card del base menciona tareas de oficina y correo; el modelo lo convierte en candidato para asistentes de escritura en local.
- Despliegue en hardware NVIDIA de ultima generacion: el repositorio se ha validado en NVIDIA H200 y NVIDIA DGX Spark, lo que lo hace adecuado para servidores de inferencia nativa FP4.
- Ejecucion en equipo local o de borde con las variantes GGUF/MLX del mismo base, cuando se requiere una alternativa más ligera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los únicos datos reportados son métricas de fidelidad de la cuantización frente a BF16:

| Build | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Reservado KL | top-1 | KL media | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Xylolabs NVFP4 (W4A16) | 3,81 GB | 0,111586 | 87,23 % | 0,078547 | 89,70 % | 0,119722 | 86,32 % | 0,103285 | 25/33 + 4/7 |
| Xylolabs NVFP4 (W4A4) | 3,81 GB | 0,259470 | 79,30 % | 0,185738 | 83,24 % | 0,339559 | 76,32 % | 0,261589 | 23/33 + 6/7 |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad reservado |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA H200 | solo pesos | 64,3 | 18,1 |
| BF16, NVIDIA H200 | - | 63,4 | 18,0 |
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 64,24 | 18,06 |
| BF16, NVIDIA DGX Spark | - | 63,37 | 18,05 |

Las pruebas se midieron en NVIDIA H200 con PyTorch CUDA y deserializacion empaquetada NVFP4, frente a BF16 sobre WikiText-2, chat y texto reservado.

## Requisitos de hardware

- Pesos en NVFP4: 3,81 GB en disco; la inferencia con KV cache añade memoria adicional según la longitud de contexto (88 GiB para 524.288 tokens).
- GPUs recomendadas: NVIDIA H200 y NVIDIA DGX Spark (ambas validadas en la model card); cualquier GPU NVIDIA Hopper o Blackwell con soporte nativo FP4.
- GPUs de consumo (RTX 4090, etc.): no consta validación en la informacion disponible; el comando de ejemplo apunta a H200.
- Motor de despliegue principal: vLLM 0.35.0 o superior con `--quantization modelopt_fp4 --trust-remote-code --max-model-len 32768`.
- Otras opciones de despliegue: los hermanos GGUF y MLX 8/6/4 bits del mismo base, pensados para entornos alternativos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Nanbeige4.3-3B-NVFP4 | 3B no embedding | Hasta 524.288 tokens | Apache 2.0 | Hugging Face (747 descargas, 1 me gusta) |
| Nanbeige/Nanbeige4.3-3B (base, BF16) | 3B no embedding | Hasta 524.288 tokens | Apache 2.0 | Hugging Face |
| Nanbeige/Nanbeige4.3-33B | 33B (aprox., segun nombre) | no disponible | no disponible | Hugging Face |
| Xylolabs/Nanbeige4.3-3B-GGUF | 3B no embedding | no disponible | Apache 2.0 | Hugging Face |

No se dispone de información de otros modelos comparables de 3B en la búsqueda web realizada.

## Limitaciones y advertencias

- Sesgos: no disponibles en la informacion proporcionada; hay que considerar los sesgos habituales de los modelos de lenguaje.
- Riesgo de alucinación: la información disponible no cuantifica este riesgo; los modelos de 3B parametros tienden a alucinar más que los modelos grandes, y se debería validar en el caso de uso concreto.
- Precisión: cuantización NVFP4 de grupo 16 con `modelopt`. Si bien la versión W4A16 mantiene perplejidades casi IDénticas a BF16 (64,3 frente a 63,4 en WikiText-2), la versión W4A4 degrada notablemente (KL media de 0,261589 frente a 0,103285 en W4A16).
- Longitud de contexto: la ventana máxima de 524.288 tokens exige 88 GiB de KV cache, lo que limita su uso práctico a hardware de gama alta.
- Licencia Apache 2.0: permite uso comercial siempre que se respete la atribución y el NOTICE reproporcionado por Xylolabs y Nanbeige.
- Idiomas: no constan datos de idiomas soportados, por lo que no debe asumirse soporte multilingüe sin verificarlo.
- Registro de código: los dos archivos Python del modelo de Nanbeige están incluidos y requieren `--trust-remote-code` en vLLM, lo que implica ejecutar código no revisado de terceros.
- Registro del modelo: cifra de descargas muy baja (747) y un único me gusta, con actualización reciente (2026-12-27), por lo que conviene validar la calidad en producción antes de adoptarlo.

## Enlaces

- Repo Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-NVFP4
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo base 33B (destilación OPD): https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Variante GGUF: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit
- Guía Model Zoo: https://modelzoo.xylolabs.com/m/nanbeige4.3-3b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Organización Nanbeige en Hugging Face: https://huggingface.co/Nanbeige
- Organización Nanbeige en ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub Nanbeige: https://github.com/Nanbeige/
- Twitter Nanbeige: https://x.com/nanbeige
- Discord Nanbeige: https://discord.gg/H6pNjbt8Ad
- Detalle de benchmarks (en el repo): BENCHMARKS.md
- CSV de precisión (en el repo): accuracy-by-size.csv
- Manifiesto (en el repo): MANIFEST
