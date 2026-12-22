# tbhmohit/disc-tinystories

## Resumen

DiSC (TinyStories-Instruct) es un modelo de investigación desarrollado por Mohit Joshi, Soumyadeep Nag, Vasu Sharma y Amit Sheth, asociado al artículo *Plans, Not Positions: Discrete Step Codes as Compact, Editable Text Latents* (arXiv:2612.34680). No es un modelo de lenguaje convencional: es un sistema de autoencoder de texto con latentes discretos que representa una respuesta como un "gist code" global más un "trace code" discreto por cada frase. Un decoder escribe todas las frases en paralelo a partir de esos códigos, y dos planners generan los códigos a partir del prompt.

El modelo está entrenado desde cero sobre 2.278.231 filas del dataset sintético TinyStoriesInstruct, con tamaños que van de 12 a 89 millones de parámetros según el componente. Emplea masked diffusion con cuantización FSQ (Finite Scalar Quantization) para los latentes discretos, y su interés radica en demostrar que los códigos discretos por paso pueden funcionar como latentes de texto compactos y editables, en lugar de posiciones token a token.

Es relevante ahora como pieza de investigación sobre representaciones latentes discretas y generación paralela, no como modelo listo para producción: sus propios autores advierten que fuera de la tarea sintética no escriben nada útil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder de texto con latentes discretos (gist code + trace codes por frase), decoder de masked diffusion y planners; cuantizacion FSQ |
| Parametros totales | Variable por componente: 12,5M a 88,9M (modelo principal autoencoder: 48,3M; gist encoder: 30,9M; planners: 12,5M-17,2M; NCM generator: 88,9M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en precision simple, single precision) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (config.json + model.safetensors por carpeta; tokenizer.json compartido) |

## Arquitectura y entrenamiento

DiSC separa la generacion en dos etapas. En la etapa 0, un gist encoder y un prompt encoder (30,9M parametros, congelados en los modelos posteriores) producen un codigo global que resume la respuesta. En la etapa 1, un trace encoder y un decoder (48,3M parametros) asignan un codigo discreto por frase; el decoder escribe todas las frases en paralelo mediante masked diffusion, con dos variantes: `local` (cada paso lee su propio trace code) y `shared` (cada paso lee todos los trace codes). La etapa 2 entrena planners que generan los codigos a partir del prompt: uno de gist (17,2M) y uno de trace (12,5M).

Los latentes se cuantizan con FSQ (Finite Scalar Quantization), lo que produce codigos discretos compactos y editables. El entrenamiento se hizo desde cero sobre 2.278.231 filas de TinyStoriesInstruct, una tarea sintetica y estrecha. El repositorio incluye ademas baselines (GPT de 52,5M, masked diffusion estilo LLaDA de 52,5M, decoder plano de 32,4M, autoregresivo de 32,4M), controles (prompt_blind, step_regions, position_chunks), modelos NCM (tokenizer 18,5M, generator 88,9M) y variantes VAE inspiradas en Cola-DLM (52,0M-52,4M). El repo completo ocupa 5,1 GB.

## Capacidades

- Generacion de historias cortas que siguen una instruccion, limitada al dominio de TinyStoriesInstruct.
- Codificacion de una respuesta en latentes discretos (gist code + trace codes) y decodificacion paralela de todas las frases.
- Edicion y manipulacion de los codigos latentes como representacion compacta del texto.
- Generacion desde el prompt solo mediante los planners (gist + trace).
- Capacidad de evaluacion controlada: el modelo reporta precision de restricciones sobre respuestas decodificadas desde la codificacion de la referencia.
- No soporta tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso.
- Multilingue: solo ingles.

## Casos de uso

- Investigacion sobre latentes discretos de texto: el modelo permite estudiar como un gist code global y trace codes por frase capturan el contenido de una respuesta y como se puede decodificar en paralelo, sirviendo de banco de pruebas para comparar con baselines GPT, masked diffusion y VAE incluidos en el repo.
- Edicion controlada de historias: al disponer de codigos por frase, un investigador puede modificar el trace code de una frase concreta y regenerar solo esa parte, lo que resulta util para experimentos de edicion de texto a nivel de paso.
- Evaluacion de generacion paralela frente a autoregresiva: los checkpoints de baseline (GPT 52,5M, autoregresivo 32,4M, masked diffusion 52,5M) permiten medir en igualdad de condiciones el coste y la calidad de la decodificacion paralela frente a la secuencial en una tarea sintetica.
- Estudio de compresion de texto: la tabla de resultados del autor muestra que el gist code solo ocupa 353 bits de entropia y alcanza 33,0 de precision, mientras que gist + 4 slots sube a 2.011 bits y 87,4; es un caso de uso directo para analizar la relacion entre bits y fidelidad de reconstruccion.
- Reproduccion de experimentos del articulo: el repositorio incluye todos los checkpoints detras de cada numero del paper, con seeds 0 y 1, lo que permite reproducir y auditar los resultados publicados.
- Docencia y formacion en arquitecturas de diffusion para texto: los modelos masked diffusion y los controles (prompt_blind, step_regions, position_chunks) sirven para ilustrar ablaciones sobre que informacion necesita realmente el decoder.

## Benchmarks y rendimiento

Precision de restricciones de respuestas decodificadas desde la codificacion de la referencia, 384 filas de desarrollo, seed 0:

| Codigos | Bits con codificacion de entropia | Puntuacion |
|---|---:|---:|
| gist code solo | 353 | 33,0 |
| gist + 1 slot | 759 | 66,1 |
| gist + 2 slots | 1.178 | 78,7 |
| gist + 4 slots | 2.011 | 87,4 |
| gist + 8 slots | 3.677 | 90,8 |

Desde el prompt solo, el sistema obtiene 53,6 y 52,3 en sus dos seeds, con 53 llamadas secuenciales. No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: los componentes individuales son pequenos (12,5M a 88,9M parametros en precision simple), por lo que cada checkpoint cabe holgadamente en menos de 1 GB de VRAM; el repo completo ocupa 5,1 GB en disco.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; no se requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2-4 GB de VRAM para cargar varios componentes a la vez.
- Opciones de despliegue: el modelo se carga con la libreria `disc` instalada desde el repositorio de GitHub (`pip install git+https://github.com/mhtjsh/plans-not-positions`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que la generacion desde el prompt requiere 53 llamadas secuenciales en su configuracion evaluada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiSC (este modelo) | 12,5M-88,9M por componente | No disponible | Latentes discretos FSQ + masked diffusion | MIT | Hugging Face y GitHub |
| Baseline GPT del repo | 52,5M | No disponible | Transformer autoregresivo | MIT | Incluido en el mismo repo |
| Baseline masked diffusion (estilo LLaDA) | 52,5M | No disponible | Masked diffusion | MIT | Incluido en el mismo repo |
| NCM generator del repo | 88,9M | No disponible | Tokenizer + generator NCM | MIT | Incluido en el mismo repo |
| VAE estilo Cola-DLM del repo | 52,0M-52,4M | No disponible | VAE de texto | MIT | Incluido en el mismo repo |

Las alternativas comparables son los propios baselines incluidos en el repositorio del autor, entrenados sobre la misma tarea y con tamanos similares. No se dispone de comparacion con modelos externos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los propios autores advierten que son modelos de investigacion entrenados desde cero sobre una unica tarea sintetica o estrecha: "no escriben nada util fuera de ella".
- Desde el prompt, estan por detras de modelos autoregresivos del mismo tamano; el articulo se centra en el latente leido a partir de respuestas codificadas, no en la generacion libre.
- Solo soportan ingles.
- No hay datos publicados sobre sesgos, tasa de alucinacion ni comportamiento fuera del dominio TinyStoriesInstruct.
- La licencia MIT cubre los pesos, pero los datos de entrenamiento conservan sus propios terminos; las carpetas NCM contienen entrenamiento sobre codigo MIT de NCM.
- No se documenta soporte para despliegue en servidores de inferencia estandar (vLLM, TGI, llama.cpp, Ollama), lo que limita su uso en produccion.
- El repositorio pesa 5,1 GB por incluir decenas de checkpoints; para un uso concreto conviene descargar solo las carpetas necesarias.
- La generacion desde el prompt requiere 53 llamadas secuenciales, lo que implica latencia alta para un modelo de este tamano.

## Enlaces

- Hugging Face: https://huggingface.co/tbhmohit/disc-tinystories
- Articulo (arXiv): https://arxiv.org/abs/2612.34680
- Pagina del proyecto: https://mhtjsh.github.io/plans-not-positions/
- Codigo: https://github.com/mhtjsh/plans-not-positions
- Todos los modelos del autor: https://huggingface.co/tbhmohit
- Dataset: roneneldan/TinyStoriesInstruct
- Codigo de NCM (MIT): https://github.com/HazyResearch/ncm
