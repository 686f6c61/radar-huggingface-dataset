# Xylolabs/Nanbeige4.3-3B-MLX-6bit

## Resumen

Nanbeige4.3-3B-MLX-6bit es una cuantizacion en 6 bits para el framework MLX del modelo Nanbeige4.3-3B, un modelo de lenguaje compacto de tipo agente desarrollado por Nanbeige. Esta version concreta ha sido convertida y cuantizada por Xylolabs mediante cuantizacion con optimizacion de sesgo (OBS, algo que en la model card se menciona como "quantized with OBS"), pensada para ejecutarse en `mlx-lm` sobre Apple Silicon y en MLX CUDA.

El modelo original Nanbeige4.3-3B se presenta como un modelo compacto orientado a tareas de agente con una arquitectura Looped Transformer de 3B parametros no de embedding, entrenado mediante destilacion on-policy (OPD) a partir del modelo mayor Nanbeige4.3-33B. La cuantizacion a 6 bits reduce el repo a 3,4 GB, lo que permite ejecutar el modelo en equipos con recursos limitados manteniendo una fidelidad respecto a BF16 alta: KL media de 0,023394 y una concordancia top-1 media de entorno al 94,7% segun los datos publicados por Xylolabs.

Su relevancia ahora reside en que ofrece un formato de pesos optimizado para inferencia local en macOS/Apple Silicon (via MLX) con un compromiso equilibrado entre tamano (3,39 GB) y degradacion de precision, complementando las variantes GGUF y NVFP4 que el mismo autor distribuye.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con arquitectura Looped Transformer (segun model card del modelo base) |
| Parametros totales | 3B parametros no de embedding (el recuento de parametros del modelo cuantizado no esta verificado en la ficha) |
| Parametros activos | No disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 6 bits (MLX 6-bit, cuantizado con OBS). Variantes adicionales del autor: MLX 8-bit, MLX 4-bit, GGUF y NVFP4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura Looped Transformer con 3B parametros no de embedding. Este diseno reutiliza bloques de capas en bucle para aumentar la profundidad efectiva sin incrementar el numero de parametros. Segun la model card, el modelo se entreno partiendo de Nanbeige4.2-3B e incorpora una fase de destilacion on-policy (OPD) desde Nanbeige4.3-33B situada entre el SFT y el RL. La destilacion combina alineamiento denso a nivel de token con ponderacion de recompensa a nivel de respuesta, centrando la curacion de datos en turnos criticos, dificiles y propensos a errores donde el modelo profesor destaca y el estudiante aun falla.

La version cuantizada que ocupa esta ficha fue generada por Xylolabs a partir de la revision upstream 3c941ac5 del modelo base, cuyos pesos, tokenizer y ficheros de configuracion son identicos byte a byte a la revision e46ac262 empleada en la calibracion. La conversion a MLX y la cuantizacion a 6 bits se realizaron con el propio framework MLX y cuantizacion OBS. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron fases especificas de RLHF o DPO mas alla de lo indicado.

## Capacidades

- Generacion de texto y razonamiento en el marco de tareas de agente, segun la model card del modelo base.
- Programacion y generacion de codigo, dentro del ambito de los benchmarks de codigo citados (41 benchmarks en total).
- Uso de herramientas (tool use), uno de los ejes declarados del modelo.
- Trabajo de oficina profesional y deep research, segun la descripcion del modelo base.
- Modo Non-Thinking rapido para flujos locales, mencionado explicitamente en la model card.
- Capacidad de generalizar entre distintos agent harnesses, segun la model card.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en macOS con Apple Silicon: la cuantizacion MLX 6-bit de 3,39 GB se integra directamente con `mlx-lm`, lo que permite generar texto en portatiles y equipos de sobremesa Apple con memoria unificada moderada sin salir del ecosistema MLX.
- Agentes de codigo en local: dado que el modelo base esta orientado a tool use y agent harnesses, esta variante permite ejecutar flujos de agente con llamadas a herramientas en una maquina personal, manteniendo la fidelidad top-1 de entorno al 96,18% en el benchmark de chat respecto a BF16.
- Asistentes conversacionales de bajo coste: el modo Non-Thinking del modelo base permite respuestas rapidas en conversaciones multi-turno cuando no se requiere razonamiento profundo, con un modelo de 3B cuantizado a 6 bits.
- Pipelines de automatizacion de oficina: tareas de redaccion, resumen y manejo de documentos en entornos donde no es viable desplegar modelos de mayor tamano, aprovechando la licencia Apache 2.0 para uso comercial.
- Experimentacion academica y prototipado: el repo de 3,4 GB y la licencia permisiva facilitan la evaluacion comparativa frente a BF16 usando las metricas KL y top-1 publicadas por el autor.
- Despliegue en entornos con poca VRAM via MLX CUDA: la model card indica que la calibracion se midio en NVIDIA H200 con MLX CUDA, por lo que esta variante puede ejecutarse tambien en hardware NVIDIA usando el backend CUDA de MLX.
- Investigacion sobre cuantizacion: al publicarse KL, top-1 y accuracy CSV comparando 4, 6 y 8 bits, este modelo sirve como caso de estudio para medir el impacto de la cuantizacion OBS en un modelo Looped Transformer de 3B.

## Benchmarks y rendimiento

Los unicos datos de benchmarks disponibles corresponden a las metricas de fidelidad de la cuantizacion respecto a BF16, medidas en NVIDIA H200 con MLX CUDA (`mlx 0.32.5`, `mlx-lm`) sobre WikiText-2, chat y texto held-out. No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la informacion proporcionada.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | KL media | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Xylolabs MLX 8-bit | 4,40 GB | 0,008645 | 97,07% | 0,002017 | 97,74% | 0,006929 | 97,12% | 0,005864 | 25/33 + 6/7 |
| Xylolabs MLX 6-bit | 3,39 GB | 0,027166 | 94,32% | 0,012319 | 96,18% | 0,030699 | 93,68% | 0,023394 | 24/33 + 5/7 |
| Xylolabs MLX 4-bit | 2,49 GB | 0,178019 | 84,17% | 0,106447 | 87,32% | 0,204412 | 82,04% | 0,162959 | 26/33 + 6/7 |

Los datos muestran que la cuantizacion a 6 bits conserva una concordancia top-1 superior al 93% en los tres conjuntos evaluados con un KL medio de 0,023394, mientras que la variante de 4 bits degrada la concordancia por debajo del 88% y multiplica el KL medio por siete respecto a la de 6 bits.

## Requisitos de hardware

- Tamano del repo: 3,4 GB; el fichero de la cuantizacion a 6 bits ocupa 3,39 GB, lo que da una estimacion de memoria para pesos en torno a 3,4 GB, mas el overhead de la ventana de contexto y estados intermedios.
- No esta disponible el calculo de VRAM para contexto largo, al no conocerse la longitud de contexto soportada.
- GPU recomendadas: la calibracion y las pruebas se realizaron en NVIDIA H200 con MLX CUDA; este modelo esta pensado principalmente para Apple Silicon via MLX, y tambien puede ejecutarse en GPU NVIDIA con el backend CUDA de MLX.
- Cabe en equipos consumer con memoria unificada Apple de 8 GB en adelante de forma holgada (3,4 GB de pesos), aunque el margen para contexto y estados KV dependera de la longitud de secuencia.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), con soporte de MLX en Apple Silicon y MLX CUDA. No se indican despliegues alternativos (vLLM, llama.cpp, Ollama, TGI) para este formato MLX concreto; el autor distribuye tambien una variante GGUF utilizable en llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Xylolabs Nanbeige4.3-3B MLX 6-bit | 3B no de embedding | 3,39 GB | No disponible | Apache 2.0 | MLX (`mlx-lm`) | KL media 0,023394; top-1 ~94,7% |
| Xylolabs Nanbeige4.3-3B MLX 8-bit | 3B no de embedding | 4,40 GB | No disponible | Apache 2.0 | MLX (`mlx-lm`) | KL media 0,005864; top-1 ~97,3% |
| Xylolabs Nanbeige4.3-3B MLX 4-bit | 3B no de embedding | 2,49 GB | No disponible | Apache 2.0 | MLX (`mlx-lm`) | KL media 0,162959; top-1 ~84,5% |
| Nanbeige Nanbeige4.3-3B (base) | 3B no de embedding | No disponible | No disponible | Apache 2.0 | Hugging Face | Modelo original en BF16/upstream |
| Nanbeige Nanbeige4.3-33B | 33B | No disponible | No disponible | No disponible | Hugging Face | Modelo profesor de la destilacion OPD |

No se dispone de datos de rendimiento de capacidades (MMLU, HumanEval, etc.) para comparar frente a modelos de otros fabricantes de tamano similar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; no se documentan sesgos especificos del modelo base ni de la cuantizacion.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; se trata de un modelo de 3B destilado, por lo que conviene verificar sus salidas en contextos criticos.
- Limitaciones de idioma: no se especifica la lista de idiomas soportados; no se garantiza cobertura multilingue amplia.
- Limitacion de contexto: no se documenta la longitud de contexto en la ficha; el margen de memoria depende de ella.
- Degradacion por cuantizacion: frente a BF16, la variante de 6 bits pierde un 2,93 puntos de top-1 en WikiText-2 y un 6,32% en held-out respecto a la de 8 bits, con un KL medio de 0,023394; en tareas sensibles a matices puede ser preferible la variante de 8 bits.
- Restricciones de licencia: Apache 2.0, permite uso comercial; se recomienda revisar `LICENSE` y `NOTICE` en el repositorio de Xylolabs.
- Caveat de formato: este repo contiene pesos en formato MLX, no safetensors estandar ni GGUF; para llama.cpp/Ollama debe usarse la variante GGUF del mismo autor.
- El alcance del recuento de parametros del modelo cuantizado no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-6bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Revision upstream 3c941ac5: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/3c941ac514081ebd081626c3cdb8b5c8b89eb6ac
- Modelo profesor Nanbeige4.3-33B: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Variante GGUF: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-NVFP4
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/nanbeige4.3-3b-mlx-6bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Organizacion Nanbeige en Hugging Face: https://huggingface.co/Nanbeige
- Organizacion Nanbeige en ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub de Nanbeige: https://github.com/Nanbeige/
- Discord de Nanbeige: https://discord.gg/H6pNjbt8Ad
- Benchmark details (relativo al repo): BENCHMARKS.md
- Accuracy CSV (relativo al repo): accuracy-by-size.csv
