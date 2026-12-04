# Xylolabs/Nanbeige4.3-33B-MLX-4bit

## Resumen

Nanbeige4.3-33B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo base Nanbeige/Nanbeige4.3-33B, publicada por Xylolabs para su ejecucion en Apple Silicon. El modelo original es un transformer de tipo llama con 33.118.977.024 parametros (aproximadamente 33,1 B), orientado a generacion de texto y conversacion. Esta version cuantizada reduce el peso del repositorio a 19,1 GB, lo que permite ejecutar el modelo en equipos Mac con memoria unificada desde 36 GB.

La relevancia de esta ficha radica en que es una de las pocas alternativas practicas para correr un modelo de 33 B en hardware de consumo Apple. La cuantizacion emplea una mezcla de precisiones (4, 6 y 8 bits) con calibracion OBS basada en la matriz Hessiana, lo que segun la model card mantiene una divergencia KL media de 0,081926 frente a la referencia BF16 en WikiText-2 y una concordancia top-1 del 88,49 %.

La licencia es Apache 2.0, lo que facilita el uso comercial. No obstante, la informacion publicada es escasa: no se detallan idiomas soportados, datos de entrenamiento del modelo base ni resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Esta ficha se limita a los datos verificables disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo llama (según tag `llama` del repo; detalles del modelo base no disponibles) |
| Parametros totales | 33.118.977.024 (33,1 B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit OBS con mezcla 4/6/8 bits, affine g=64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx` |
| Tamano del repositorio | 19,1 GB |
| Modelo base | Nanbeige/Nanbeige4.3-33B (revision `df919e1e`) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-33B es un transformer autoregresivo de 33,1 B de parametros, etiquetado como `llama` en el repositorio. No se dispone de informacion publicada en la documentacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones arquitectonicas especificas (atencion lineal, decodificacion especulativa, etc.).

La contribucion de esta version es la cuantizacion. Xylolabs aplica un esquema OBS (Optimal Brain Surgeon) con calibracion basada en la matriz Hessiana, asignando precision mixta de 4, 6 y 8 bits con grupos affine de tamano 64. Las normas, escalas y sesgos se mantienen en BF16. La evaluacion de fidelidad se realiza comparando la divergencia KL y la concordancia top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada, con los resultados recogidos en la seccion de benchmarks.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: capacidades propias del modelo base, aunque no se documentan resultados especificos.
- Contexto de hasta 32K tokens segun la tabla de hardware de la model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponibles en la documentacion.

## Casos de uso

- Asistente de escritorio local en Mac: ejecucion mediante `mlx_lm.generate` en un MacBook Pro de 36 GB o superior, sin conexion a servicios externos, para tareas de redaccion y resumen con contexto de 32K tokens.
- Procesamiento de documentos largos: el contexto de 32K permite resumir informes, contratos o articulos extensos en una sola pasada sobre hardware Apple Silicon.
- Prototipado de chatbots conversacionales: el tag `conversational` y el pipeline de generacion de texto permiten desplegar un asistente multi-turno en local para pruebas de producto.
- Desarrollo asistido por IA en entornos sin GPU: al ejecutarse en MLX sobre memoria unificada, sirve para autocompletado y explicacion de codigo en equipos de desarrollo Mac.
- Investigacion y evaluacion de cuantizacion: la publicacion de metricas KL y top-1 frente a BF16 la convierte en una referencia util para estudiar el impacto de la cuantizacion 4-bit en modelos de 33 B.
- Generacion de contenido editorial: redaccion de borradores, reformulacion y traduccion (si el modelo base lo soporta) en flujos de trabajo locales con privacidad de datos.
- Educacion y experimentacion: al ser Apache 2.0 y caber en hardware de consumo, es adecuado para laboratorios docentes que quieran estudiar modelos de 33 B sin infraestructura de datacenter.

## Benchmarks y rendimiento

La model card publica unicamente metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de tareas estandar.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (affine g=64, BF16 normas/escalas/sesgos) | 35,19 GB | 0,008497 | 96,64 % | 0,005817 | 97,31 % |
| MLX 4-bit OBS (mixta 4/6/8 bits, affine g=64, BF16 normas/escalas/sesgos) | 19,13 GB | 0,081926 | 88,49 % | 0,060831 | 90,56 % |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 19,1 GB de pesos en 4-bit; con overhead de contexto de 32K se recomienda un minimo de 36 GB de memoria unificada.
- Equipos compatibles segun la model card: MacBook Pro con 36 GB, MacBook Pro/Mac mini con 48 GB, MacBook Pro/Mac Studio con 64 GB, Mac Studio con 128 GB y Mac Studio Ultra con 256 GB, todos con contexto de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, ya que el formato MLX esta pensado para Apple Silicon; para GPU NVIDIA habria que recurrir a otra cuantizacion del modelo base.
- Cabe en GPU de consumo Apple: si, desde 36 GB de memoria unificada.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate`); vLLM, llama.cpp, Ollama o TGI no son compatibles con este formato segun la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Nanbeige4.3-33B-MLX-4bit (esta ficha) | 33,1 B | 32K | 4-bit OBS mixta MLX | Apache 2.0 | Hugging Face, MLX |
| Nanbeige4.3-33B-MLX-8bit (mismo autor) | 33,1 B | 32K | 8-bit affine MLX | Apache 2.0 | Hugging Face, MLX |
| Nanbeige/Nanbeige4.3-33B (base) | 33,1 B | no disponible | BF16 | Apache 2.0 | Hugging Face |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce degradacion medible: divergencia KL de 0,081926 y concordancia top-1 del 88,49 % frente a BF16 en WikiText-2, lo que puede afectar a tareas sensibles a la precision.
- No se documentan sesgos conocidos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de fidelidad factual.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento adecuado en castellano sin evaluacion previa.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a CUDA ni a CPU generica sin reconversion.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base antes de un uso comercial a gran escala.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.
- No hay informacion sobre tool calling, agentes ni modo thinking, por lo que no debe asumirse su disponibilidad en produccion.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/Nanbeige4.3-33B-MLX-4bit
- Cuantizacion 8-bit del mismo autor: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-MLX-8bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Repositorio del pipeline de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
