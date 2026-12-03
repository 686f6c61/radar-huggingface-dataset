# Xylolabs/Spark-X2.6-4B-Base-MLX-4bit

## Resumen

Spark-X2.6-4B-Base-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo base XHToken/Spark-X2.6-4B-Base, publicada por Xylolabs. El modelo original es un transformer denso de 4.112.079.360 parametros (aproximadamente 4,1 mil millones) orientado a generacion de texto y conversacion. Esta version cuantizada esta pensada especificamente para ejecutarse en Apple Silicon mediante el framework MLX, reduciendo el peso del repositorio a 2,4 GB frente a los 4,37 GB de la variante de 8 bits.

La relevancia de esta ficha radica en que es una de las primeras cuantizaciones publicadas de este modelo base, con una metodologia de calibracion basada en OBS (Optimal Brain Surgeon) con mezcla de precision 4/6/8 bits por capa y escalas en BF16. El autor reporta metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que permite evaluar la perdida de calidad de forma cuantitativa antes de desplegar el modelo.

No se dispone de informacion publica sobre la composicion del dataset de entrenamiento del modelo base, sus resultados en benchmarks estandar ni su soporte multilingue. La model card se limita a documentar el proceso de cuantizacion y los requisitos de hardware en equipos Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (detalles no disponibles) |
| Parametros totales | 4.112.079.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit con mezcla 4/6/8 bits (OBS, affine g=64, escalas BF16); existe variante 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, libreria `mlx`) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base XHToken/Spark-X2.6-4B-Base mas alla de su naturaleza de modelo de generacion de texto. El tag `spark2_5` sugiere una familia o generacion interna del autor original, pero no se aportan detalles sobre numero de capas, dimension oculta, tipo de atencion ni funcion de activacion. Tampoco se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

La innovacion tecnica documentada en esta ficha corresponde al proceso de cuantizacion: Xylolabs aplica un metodo OBS (Optimal Brain Surgeon) con calibracion de Hessiano, asignando precision mixta de 4, 6 y 8 bits por capa, con grupos de cuantizacion de tamano 64 y normas, escalas y sesgos en BF16. El resultado se evalua frente a la referencia BF16 en WikiText-2 y en prosa reservada, midiendo divergencia KL media y acuerdo top-1. La variante de 8 bits usa cuantizacion affine pura de 8 bits con el mismo tamano de grupo.

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`).
- Modo conversacional segun el tag `conversational` del repositorio.
- Ejecucion nativa en Apple Silicon mediante MLX (`mlx_lm.generate`).
- Contexto de hasta 32K tokens segun la tabla de hardware del autor.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta capacidad de vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Prototipado local en Mac: desarrolladores que quieran probar un modelo de 4B en un MacBook Air de 16 GB pueden lanzarlo con `mlx_lm.generate` y un contexto de 32K, sin necesidad de GPU dedicada.
- Generacion de texto asistida en aplicaciones de escritorio: integracion en apps macOS nativas mediante MLX para autocompletado, redaccion o resumenes, aprovechando el bajo consumo energetico de Apple Silicon.
- Fine-tuning ligero sobre la variante 8-bit: usar la version de 8 bits (4,37 GB) como referencia de calidad y la de 4 bits para iteracion rapida en experimentos de ajuste.
- Evaluacion de tecnicas de cuantizacion: el par 4-bit/8-bit con metricas KL y top-1 publicadas sirve como caso de estudio reproducible para investigar el impacto de la precision mixta OBS.
- Despliegue en entornos con memoria unificada limitada: Mac mini de 16 GB puede servir como nodo de inferencia para tareas de generacion de texto de baja concurrencia.
- Base para modelos derivados: al ser un modelo base con licencia Apache 2.0, puede servir como punto de partida para ajuste supervisado en dominios concretos antes de cuantizar de nuevo.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (affine g=64, BF16) | 4,37 GB | 0,001580 | 98,32% | 0,000673 | 98,87% |
| MLX 4-bit OBS (4/6/8 bits mixto, g=64, BF16) | 2,40 GB | 0,039792 | 89,26% | 0,029558 | 90,62% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 2,4 GB de pesos en disco; en ejecucion se necesita ademas memoria para el contexto KV y el runtime de MLX.
- Equipos Apple soportados segun el autor: MacBook Air y Mac mini desde 16 GB de memoria unificada, con contexto de 32K.
- Tambien validado en MacBook Pro y Mac mini de 24, 36 y 48 GB, MacBook Pro y Mac Studio de 64 GB, Mac Studio de 128 GB y Mac Studio Ultra de 256 GB.
- No cabe en GPUs consumer convencionales con CUDA porque el formato es MLX; para NVIDIA habria que reconvertir a otro formato (no disponible en este repositorio).
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|
| Spark-X2.6-4B-Base-MLX-4bit (este) | 4,11B | 32K | Apache 2.0 | MLX safetensors | Cuantizacion OBS 4/6/8 bits, solo Apple Silicon |
| Spark-X2.6-4B-Base-MLX-8bit (mismo autor) | 4,11B | 32K | Apache 2.0 | MLX safetensors | Mayor fidelidad (98,3% top-1 en WikiText-2), 4,37 GB |
| XHToken/Spark-X2.6-4B-Base (modelo base) | 4,11B | no disponible | Apache 2.0 | safetensors | Referencia BF16, sin cuantizar |
| Alternativas de ~4B en MLX | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion de 4 bits introduce una perdida medible: acuerdo top-1 del 89,26% en WikiText-2 y 90,62% en prosa reservada frente al BF16, con KL de 0,0398 y 0,0296 respectivamente. Para tareas sensibles a la fidelidad conviene usar la variante de 8 bits.
- No hay informacion sobre sesgos del modelo base ni sobre su comportamiento en dominios sensibles.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de veracidad.
- Cobertura idiomatica desconocida; no se garantiza un rendimiento adecuado en castellano.
- El modelo es un modelo base, no un modelo instruido: no se espera que siga instrucciones de forma fiable sin ajuste adicional.
- Restriccion de plataforma: los pesos estan en formato MLX y solo se ejecutan en Apple Silicon; no son directamente utilizables en CUDA.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema muy limitado, sin validacion independiente de las metricas reportadas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-MLX-4bit
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Variante 8-bit: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-MLX-8bit
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
