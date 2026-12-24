# Xylolabs/Ora-BF16-MLX-3bit

## Resumen

Ora-BF16-MLX-3bit es una cuantizacion a 3 bits del modelo Amazon-FAR/Ora-BF16, un modelo vision-language-action (VLA) de 9.000 millones de parametros disenado para razonar en lenguaje natural y controlar dos brazos roboticos a 30 Hz. La cuantizacion la ha realizado Xylolabs mediante cuantizacion afina de MLX con `group_size=64`, manteniendo intactos los 333 tensores del codificador de vision y los ficheros del tokenizador de acciones de Ora.

El modelo base parte de Qwen3.5-9B como backbone y combina comprension de imagen, generacion de texto y prediccion de acciones roboticas en un unico checkpoint. Esta variante esta pensada para Apple Silicon: el repositorio ocupa 4,845 GB en pesos cuantizados, frente a los 10,460 GB de la variante de 8 bits, lo que permite ejecutar inferencia VLA en equipos con memoria unificada limitada.

Su relevancia ahora reside en que acerca un modelo VLA de 9B a portatiles y estaciones Apple Silicon sin salir del ecosistema MLX, a costa de una perdida de fidelidad medible frente a BF16: la concordancia Top-1 cae al 80,76% en el punto de 3 bits, segun la propia tabla de exactitud del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language-action basada en Qwen3.5-9B (vision encoder + LLM + tokenizer de acciones) |
| Parametros totales | 9B (segun la model card del modelo base Ora-BF16) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit affine MLX con `group_size=64`; 333 tensores del vision encoder y tokenizador de acciones sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), con ficheros `MANIFEST`, `BENCHMARKS.md` y `accuracy-by-size.csv` en el repo |

## Arquitectura y entrenamiento

Ora-BF16 es un modelo VLA de 9B construido sobre Qwen3.5-9B, exportado en BF16 sin cuantizar por el equipo Amazon FAR. Incorpora un procesador de camara, un tokenizador de texto y un tokenizador de acciones, y genera comandos para controlar dos brazos roboticos a 30 Hz simultaneamente con razonamiento en lenguaje natural. Los detalles de arquitectura fina (atencion, atencion lineal, decodificacion especulativa) no estan publicados.

Sobre el modelo base, Xylolabs aplica cuantizacion afina a 3 bits en MLX con `group_size=64`, dejando sin tocar 333 tensores del codificador de vision y los ficheros del tokenizador de acciones para preservar la percepcion visual y el espacio de acciones. No se documenta si el modelo base fue entrenado con RLHF, DPO u otro metodo de alineacion; la model card indica que el paper, el codigo de entrenamiento y la infraestructura de RL estan pendientes de publicacion.

## Capacidades

- Comprension de imagen y texto (`image-text-to-text`) con generacion de respuesta conversacional.
- Prediccion de acciones roboticas de dos brazos a 30 Hz, con un tokenizador de acciones especifico.
- Razonamiento en lenguaje natural coherente con la accion generada.
- Pipeline conversacional multi-turno (etiqueta `conversational` en el repo).
- Integracion en MLX para Apple Silicon (`mlx_vlm.generate`).
- Capacidades multilingues: no disponibles.
- Soporte de tool calling, function calling o agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Control de manipulado robotico de doble brazo en prototipos academicos: el modelo genera acciones a 30 Hz a partir de la camara, lo que permite prototipar tareas de pick-and-place en un simulador o banco de pruebas con un solo checkpoint.
- Evaluacion de politicas VLA en portatil Apple Silicon: al ocupar 4,845 GB, se puede cargar en M4 Max o M3 Ultra con memoria unificada para iterar sobre prompts e imagenes sin depender de un cluster.
- Investigacion en robtica con presupuesto de memoria reducido: la variante de 3 bits sirve para ajustar el pipeline de inferencia antes de pasar a las variantes de 6 u 8 bits.
- Teleoperacion asistida y generacion de trayectorias candidatas: el modelo produce una accion explicita acompanada de texto que un humano operador puede auditar.
- Prototipado de asistentes que ven y actuan: el pipeline `image-text-to-text` permite construir demos de un agente que describe una escena y propone la siguiente accion.
- Punto de partida para destilacion o fine-tuning de un VLA mas pequeno: la cuantizacion permite ejecutar inferencias comparativas para generar etiquetas o evaluar la degradacion frente a BF16.
- Benchmark de cuantizacion: util para estudiar la relacion tamano-precision en modelos VLA comparando las cuatro variantes MLX publicadas (8, 6, 4 y 3 bits).

## Benchmarks y rendimiento

La model card publica metricas de divergencia KL y concordancia Top-1 frente a BF16 en PyTorch, medidas sobre WikiText-2 (80x512), chat nativo (39x512) y held-out (40x512):

| Modelo | Bits | Size | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Ora-BF16-MLX-8bit | 8 | 10,460 GB | 0,000582 | 0,000499 | 0,000474 | 0,000518 | 98,64% |
| Ora-BF16-MLX-6bit | 6 | 8,214 GB | 0,003531 | 0,003115 | 0,003082 | 0,003243 | 97,06% |
| Ora-BF16-MLX-4bit | 4 | 5,968 GB | 0,044688 | 0,040213 | 0,035504 | 0,040135 | 89,75% |
| Ora-BF16-MLX-3bit | 3 | 4,845 GB | 0,173720 | 0,162653 | 0,151198 | 0,162524 | 80,76% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, tasas de exito en tareas roboticas) en la informacion disponible.

## Requisitos de hardware

- Pesos en disco: 4,845 GB en el repo, segun la tabla del autor.
- Memoria unificada recomendada en Apple Silicon: al menos 8 GB libres para cargar pesos, mas el margen para KV cache y procesamiento de imagenes; no se ha publicado una cifra oficial.
- GPUs recomendadas: hardware Apple Silicon con Metal (serie M). No es un formato para CUDA; para GPUs NVIDIA existen las variantes GGUF y NVFP4 publicadas por el mismo autor.
- Cabe en GPU de consumo: si, en Macs con memoria unificada de 16 GB o superior. En NVIDIA conviene usar las variantes GGUF o NVFP4, no este repositorio MLX.
- Despliegue: `mlx_vlm` (`python -m mlx_vlm.generate --model Xylolabs/Ora-BF16-MLX-3bit`). No se documenta soporte en vLLM, TGI, Ollama o llama.cpp para este repo MLX concreto.
- Latencia y throughput: no disponible. La model card del modelo base indica 30 Hz para control de brazos en BF16, pero no se publica la tasa de esta variante cuantizada en Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Mean KL vs BF16 | Top-1 | Licencia | Disponibilidad |
|---|---|---|---:|---:|---:|---|---|
| Ora-BF16-MLX-3bit | 9B | MLX 3-bit | 4,845 GB | 0,162524 | 80,76% | Apache 2.0 | Repo MLX |
| Ora-BF16-MLX-4bit | 9B | MLX 4-bit | 5,968 GB | 0,040135 | 89,75% | Apache 2.0 | Repo MLX |
| Ora-BF16-MLX-6bit | 9B | MLX 6-bit | 8,214 GB | 0,003243 | 97,06% | Apache 2.0 | Repo MLX |
| Ora-BF16-MLX-8bit | 9B | MLX 8-bit | 10,460 GB | 0,000518 | 98,64% | Apache 2.0 | Repo MLX |
| Ora-BF16 (base) | 9B | BF16 | no disponible | referencia | 100% | Apache 2.0 | Repo Amazon-FAR |

No se dispone en la informacion proporcionada de comparaciones con otros modelos VLA (por ejemplo, pi0, OpenVLA) en parametros, contexto o rendimiento, por lo que esa comparativa queda como no disponible.

## Limitaciones y advertencias

- Degradacion frente a BF16: la variante de 3 bits cae a un 80,76% de concordancia Top-1 y a un KL medio de 0,162524, ordenes de magnitud peor que la de 8 bits (98,64% y 0,000518). Es la variante mas agresiva de la familia MLX.
- Riesgo de alucinacion incrementado sobre BF16: una divergencia KL tan alta en distribuciones de tokens sugiere una generacion menos fiel linguisticamente y, probablemente, acciones mas imprecisas.
- Es un checkpoint para Apple Silicon: usar `mlx_vlm` en entornos NVIDIA, CUDA o Linux no es el camino recomendado; hay variantes GGUF y NVFP4 para esos casos.
- No se documenta el contexto maximo ni los idiomas soportados, por lo que no se puede asumir un rango de contexto largo en produccion ni cobertura multilingue.
- La model card del modelo base indica que el paper, el codigo de entrenamiento y la infraestructura de RL estan pendientes de publicacion: la reproducibilidad completa del entrenamiento no esta disponible.
- La licencia es Apache 2.0 pero conviene revisar `NOTICE` y `LICENSE` del repo, dado que las modificaciones de cuantizacion las realiza Xylolabs sobre un modelo de Amazon FAR.
- Uso en robtica real: no se publican tasas de exito en tareas fisicas para esta variante; para controlar hardware real probablemente conviene la 6 u 8 bits por fidelidad.
- Descargas y validacion de la comunidad: 41 descargas y 0 likes en el momento de la ficha; el modelo esta recien publicado y poco validado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ora-BF16-MLX-3bit
- Modelo base (BF16): https://huggingface.co/Amazon-FAR/Ora-BF16
- Revision upstream concreta: https://huggingface.co/Amazon-FAR/Ora-BF16/tree/88b958391af7f29bcbbd166727d104d45391b713
- Repositorio GitHub upstream: https://github.com/amazon-far/Ora
- README GitHub (uso): https://github.com/amazon-far/Ora#usage
- Web del proyecto: https://ora-omni.github.io
- Coleccion de checkpoints: https://huggingface.co/collections/Amazon-FAR/ora-6b20afcb4bc1fc17457e350c
- Demo en Spaces: https://huggingface.co/spaces/Amazon-FAR/Ora
- Variantes MLX alternativas: https://huggingface.co/Xylolabs/Ora-BF16-MLX-8bit · https://huggingface.co/Xylolabs/Ora-BF16-MLX-6bit · https://huggingface.co/Xylolabs/Ora-BF16-MLX-4bit
- Otras variantes de formato: https://huggingface.co/Xylolabs/Ora-BF16-GGUF · https://huggingface.co/Xylolabs/Ora-BF16-NVFP4
- Backbone: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
