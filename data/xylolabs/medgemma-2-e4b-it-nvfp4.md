# Xylolabs/medgemma-2-E4B-it-NVFP4

## Resumen

medgemma-2-E4B-it-NVFP4 es una cuantizacion NVFP4 (FP4 E2M1 de grupo 16) del modelo multimodal medico google/medgemma-2-E4B-it, publicada por Xylolabs. El modelo base es un transformer de tipo Gemma 4 con pipeline image-text-to-text, orientado a tareas clinicas y de salud que combinan imagen y texto. Esta version reduce el peso total a 10,20 GB manteniendo en BF16 bit-exacto la torre de vision, la torre de audio, los embeddings multimodales, el embedding de tokens y el lm_head.

La relevancia de esta ficha radica en que demuestra una cuantizacion agresiva a 4 bits con un impacto medido y acotado en calidad: frente al checkpoint BF16 completo, la variante W4A16 obtiene una KL media de 0,035988 y un top-1 medio cercano al 92-94 % en los textos de evaluacion, mientras que una cuantizacion RTN del mismo tamano queda en 0,110356 de KL media. El autor reporta 7/7 respuestas greedy correctas tanto en W4A16 como en W4A4.

El modelo conserva la licencia Health AI Developer Foundations de Google, lo que condiciona su uso comercial. Esta pensado para despliegue en servidores con vLLM mediante la opcion de cuantizacion modelopt_fp4, y no para consumo directo en GPU de gama consumer sin adaptacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Gemma 4 (torre de texto, torre de vision, torre de audio, proyeccion por capa) |
| Parametros totales | 7.996.156.490 (~8,0 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, grupo 16) en capas del decodificador de texto; BF16 bit-exacto en vision, audio, embeddings y lm_head |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (other) |
| Formato de pesos | safetensors (3 shards, 10,20 GB totales) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia Gemma 4 con decodificador de texto de 42 capas, una torre de vision, una torre de audio, embeddings multimodales y una proyeccion por capa (per_layer_model_projection). La cuantizacion afecta exclusivamente al decodificador de texto y a esa proyeccion por capa; los 1.411 tensores restantes (vision, audio, embeddings y lm_head) se conservan en BF16 sin alteracion.

El proceso de cuantizacion, realizado por Xylolabs, combina Full-Hessian Block-OBS, GPTQ intra-bloque de 16 columnas ordenado por activaciones, refit de escalas FP8 E4M3 y descenso por coordenadas con Hessiano completo. La calibracion se hizo con 128 x 1024 tokens limpios bilingues, sin solapamiento de 48 caracteres con los textos de evaluacion BAR. El resultado se almacena en formato ModelOpt group-16 NVFP4 con los tensores weight, weight_scale, weight_scale_2 e input_scale. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si se aplico RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en un modelo multimodal de entrada imagen-texto.
- Procesamiento de imagenes medicas mediante la torre de vision, que se mantiene en BF16.
- Procesamiento de audio mediante la torre de audio, tambien en BF16.
- Razonamiento clinico multimodal sobre entradas que combinan imagen y texto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: el proceso de calibracion emplea tokens bilingues, pero no se detallan los idiomas soportados.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Triage de imagenes medicas en entorno hospitalario: el modelo recibe una radiografia o imagen de diagnostico junto con texto clinico y genera una descripcion estructurada; la torre de vision en BF16 preserva la fidelidad de la representacion visual mientras el decodificador cuantizado reduce el coste de inferencia.
- Asistencia a la documentacion clinica: transcripcion y resumen de notas de consulta con audio de entrada, aprovechando la torre de audio intacta en BF16 y el decodificador NVFP4 para abaratar el coste por token generado.
- Segunda opinion automatizada sobre casos multimodales: el modelo puede procesar pares imagen-informe y generar observaciones de apoyo para el profesional, con la ventaja de que el peso de 10,20 GB permite desplegarlo en un unico servidor con vLLM.
- Despliegue en infraestructura con memoria limitada: al ocupar 10,20 GB de pesos, es viable en GPUs de 16-24 GB de VRAM, lo que facilita su integracion en entornos hospitalarios con hardware moderado.
- Evaluacion comparativa de cuantizaciones: util como referencia para equipos que quieran medir el impacto de NVFP4 frente a BF16 en tareas medicas, dado que el autor publica metricas de KL y top-1 por texto de evaluacion.
- Investigacion en cuantizacion de modelos multimodales: sirve como caso de estudio de una estrategia que cuantiza solo el decodificador y mantiene intactas las torres de modalidad, con datos de ablacion frente a RTN del mismo tamano.

## Benchmarks y rendimiento

Resultados publicados por el autor frente al checkpoint BF16 completo (control self-KL 0,000000), sobre los textos WikiText-2, Chat y Held-out (posiciones 256..510):

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | KL media | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 10,20 GB | 0,043956 | 91,12 % | 0,027556 | 93,99 % | 0,036452 | 92,89 % | 0,035988 | 7/7 |
| Xylolabs NVFP4 (W4A4) | 10,20 GB | 0,128297 | 85,01 % | 0,087171 | 89,20 % | 0,110097 | 87,61 % | 0,108522 | 7/7 |
| RTN NVFP4 mismo tamano (W4A16) | 10,20 GB | 0,133186 | 84,65 % | 0,091330 | 89,03 % | 0,106552 | 87,92 % | 0,110356 | no disponible |
| RTN NVFP4 mismo tamano (W4A4) | 10,20 GB | 0,225871 | 80,13 % | 0,158327 | 85,68 % | 0,187458 | 83,62 % | 0,190552 | no disponible |

El autor reporta ademas una reduccion del 92,25 % en MSE Full-H frente a RTN, una mejora del -67,39 % en KL media W4A16 y del -43,05 % en KL media W4A4 frente a RTN del mismo tamano. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 10,20 GB; con overhead de activaciones y cache KV, se recomienda un minimo de 14-16 GB de VRAM para W4A16.
- GPU recomendadas: NVIDIA A100, H100, L40S y cualquier GPU con soporte de FP4 nativo (arquitectura Blackwell, como B200 o RTX 50xx) para aprovechar el formato NVFP4.
- Cabe en GPU consumer: si, en tarjetas de 16 GB o mas (RTX 4080, RTX 4090, RTX 5080), siempre que el runtime soporte la cuantizacion modelopt_fp4.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (comando indicado por el autor); el autor publica ademas variantes GGUF, MLX en 8, 6, 4 y 3 bits, y Tenstorrent-Tensix.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs medgemma-2-E4B-it-NVFP4 | ~8,0 B | no disponible | NVFP4 (W4A16/W4A4) | health-ai-developer-foundations | Hugging Face, vLLM |
| google/medgemma-2-E4B-it (base) | ~8,0 B | no disponible | BF16 | health-ai-developer-foundations | Hugging Face |
| Xylolabs medgemma-2-E4B-it-GGUF | ~8,0 B | no disponible | GGUF (varias) | health-ai-developer-foundations | Hugging Face |
| Xylolabs medgemma-2-E4B-it-MLX-4bit | ~8,0 B | no disponible | MLX 4 bits | health-ai-developer-foundations | Hugging Face |

No se dispone de datos de benchmarks estandar para comparar rendimiento entre estas variantes; la unica comparacion publicada es la de KL y top-1 frente a BF16 y RTN, recogida en la seccion anterior.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una perdida de fidelidad medible: la KL media W4A16 es de 0,035988 y la W4A4 de 0,108522, frente al control BF16 de 0,000000.
- El modelo base es de dominio medico; no se detallan sesgos conocidos en la informacion proporcionada, pero al tratarse de un modelo clinico debe validarse antes de cualquier uso en decision medica.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; en dominios clinicos este riesgo exige supervision humana.
- Idiomas soportados no disponibles; la calibracion uso tokens bilingues, pero no se especifica que idiomas cubre el modelo.
- La licencia health-ai-developer-foundations impone restricciones de uso comercial; es necesario revisar los terminos enlazados antes de desplegar en produccion.
- El formato NVFP4 requiere runtime compatible (vLLM con modelopt_fp4); fuera de ese ecosistema puede no cargarse correctamente.
- La cuantizacion solo afecta al decodificador de texto; el rendimiento multimodal depende de las torres en BF16, que no se benefician de la reduccion de memoria.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-NVFP4
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Revision upstream: https://huggingface.co/google/medgemma-2-E4B-it/tree/394ee9f08c07a240872abc64a7b63e0bb8cbc13b
- Variante GGUF: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-GGUF
- Variante MLX-8bit: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-8bit
- Variante MLX-6bit: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-6bit
- Variante MLX-4bit: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-3bit
- Variante Tenstorrent-Tensix: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-Tenstorrent-Tensix
- Licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
