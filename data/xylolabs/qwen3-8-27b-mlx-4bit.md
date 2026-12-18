# Xylolabs/Qwen3.8-27B-MLX-4bit

## Resumen

Xylolabs/Qwen3.8-27B-MLX-4bit es una cuantizacion en 4 bits del modelo Qwen/Qwen3.8-27B, convertida al formato MLX para su uso con la libreria mlx-lm en hardware Apple Silicon. El modelo conserva unicamente la parte de texto: la torre de vision y la capa MTP (multi-token prediction) del modelo original han sido eliminadas durante la conversion, por lo que se trata de un modelo exclusivamente de generacion de texto.

La ficha corresponde a una cuantizacion de terceros (Xylolabs) sobre el modelo base de Qwen. El repositorio ocupa 15,2 GB y se distribuye en formato safetensors compatible con MLX. La relevancia practica de esta variante radica en que permite ejecutar un modelo de clase 27B en equipos con memoria unificada de 16-32 GB, algo inviable con los pesos en BF16, a cambio de una degradacion medible pero moderada en la fidelidad respecto a los pesos originales.

El modelo hereda la licencia Apache 2.0 y el comportamiento conversacional del modelo base, incluyendo un modo de razonamiento activado por defecto (etiquetas think) que puede desactivarse mediante configuracion de la plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura Qwen3.8, segun tags `qwen3_5`/`qwen38`); detalles internos no disponibles |
| Parametros totales | 27B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX); el autor publica tambien variantes de 3, 6 y 8 bits y una referencia GGUF Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, libreria `mlx-lm`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen3.8-27B mas alla de su identificacion como modelo de la familia Qwen3.8. La conversion realizada por Xylolabs elimina dos componentes del modelo original: la torre de vision y la capa MTP, de modo que el resultado es un modelo de texto puro. No se publican datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La innovacion tecnica destacable de esta ficha es el propio proceso de cuantizacion: el autor publica una tabla comparativa de divergencia KL y acuerdo top-1 frente a los pesos BF16 del modelo original, medida sobre WikiText-2, un conjunto de chat y un conjunto held-out. Para la variante de 4 bits, los valores son 0,0244 de KL y 92,25 % de top-1 en WikiText-2, 0,0333 de KL y 93,91 % de top-1 en chat, y 0,0447 de KL y 92,14 % de top-1 en held-out. La variante de 8 bits alcanza 99,1-99,3 % de acuerdo top-1, mientras que la de 3 bits cae a 88-89 %, lo que situa a la de 4 bits como un compromiso intermedio entre tamano y fidelidad.

## Capacidades

- Generacion de texto en modo conversacional y de continuacion de texto.
- Razonamiento con modo de pensamiento (etiquetas think) activado por defecto; puede desactivarse con `--chat-template-config '{"enable_thinking": false}'` en `mlx_lm.generate`.
- Capacidad de codigo y matematicas: no hay documentacion especifica en la informacion disponible, aunque el modelo base pertenece a la familia Qwen, orientada a tareas de codigo y razonamiento.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas del repositorio esta vacio).
- Vision: no soportada; la torre de vision fue eliminada en la conversion.
- Audio: no soportado.

## Casos de uso

- Asistente conversacional local en Mac: con 15,1 GB de pesos, el modelo cabe en equipos Apple Silicon con 16 GB o mas de memoria unificada, permitiendo ejecutar un modelo de clase 27B sin GPU dedicada mediante `mlx_lm.chat`.
- Generacion de codigo en un entorno de desarrollo local: el modelo puede usarse como asistente de programacion integrado en el IDE o en scripts de terminal a traves de `mlx_lm.generate`, aprovechando el modo de razonamiento para tareas de depuracion y explicacion de codigo.
- Procesamiento por lotes de texto en local: la API de `mlx_lm.generate` permite ejecutar tareas de resumen, clasificacion o extraccion sobre colecciones de documentos sin enviar datos a servicios externos.
- Prototipado de aplicaciones de IA en Apple Silicon: al ser compatible con la libreria `mlx-lm`, sirve como banco de pruebas para pipelines de generacion de texto antes de desplegar en infraestructura mayor.
- Investigacion sobre cuantizacion: la publicacion de metricas de divergencia KL y acuerdo top-1 frente a BF16 convierte este repositorio en una referencia util para estudiar el impacto de la cuantizacion de 4 bits en modelos de 27B.
- Evaluacion comparativa de formatos: al existir variantes MLX de 3, 4, 6 y 8 bits y una referencia GGUF Q4_K_M del mismo autor, el modelo permite comparar fidelidad y tamano entre formatos en un mismo hardware.
- Uso en entornos con requisitos de privacidad: la ejecucion totalmente local con pesos Apache 2.0 facilita despliegues donde los datos no pueden salir del equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica unicamente metricas de fidelidad de la cuantizacion frente a los pesos BF16 del modelo original:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 15,133 GB | 0,024419 | 92,245 % | 0,033275 | 93,908 % | 0,044713 | 92,137 % |
| Xylolabs MLX 8-bit | 28,580 GB | 0,000384 | 99,186 % | 0,001776 | 99,294 % | 0,000244 | 99,078 % |
| Xylolabs MLX 6-bit | 21,856 GB | 0,001938 | 97,304 % | 0,005080 | 97,804 % | 0,003460 | 97,755 % |
| Xylolabs GGUF Q4_K_M (referencia) | 16,564 GB | 0,007451 | 96,123 % | 0,014151 | 96,510 % | 0,018714 | 95,804 % |
| Xylolabs MLX 3-bit | 13,401 GB | 0,071032 | 88,755 % | 0,134871 | 88,892 % | 0,124342 | 88,147 % |

En esta tabla, la variante de 4 bits ocupa 15,133 GB y logra entre un 92,1 % y un 93,9 % de acuerdo top-1 con BF16, por debajo de la referencia GGUF Q4_K_M (95,8-96,5 %) a pesar de ocupar menos espacio. La variante de 3 bits reduce el tamano a 13,4 GB pero baja el acuerdo top-1 por debajo del 89 %.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: los pesos de la variante de 4 bits ocupan 15,133 GB; con la cache KV y el overhead de `mlx-lm`, se recomienda un minimo de 18-20 GB de memoria unificada.
- GPU recomendadas: hardware Apple Silicon con memoria unificada (M1/M2/M3/M4 en configuraciones de 24 GB o 32 GB); no es compatible con GPUs NVIDIA o AMD, ya que MLX requiere Apple Silicon.
- Cabe en GPU de consumo: si, en Mac con 24 GB o mas de memoria unificada; en configuraciones de 16 GB es posible pero con poco margen para contexto largo.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 indicada por el autor), con los comandos `mlx_lm.generate` y `mlx_lm.chat`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante MLX; para GGUF existe la referencia Q4_K_M del mismo autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Tamano | Licencia | Notas |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-MLX-4bit | 27B (no verificado) | No disponible | MLX safetensors | 15,133 GB | Apache 2.0 | 92,1-93,9 % top-1 frente a BF16 |
| Xylolabs/Qwen3.8-27B-MLX-8bit | 27B (no verificado) | No disponible | MLX safetensors | 28,580 GB | Apache 2.0 | 99,1-99,3 % top-1 frente a BF16 |
| Xylolabs/Qwen3.8-27B-GGUF (Q4_K_M) | 27B (no verificado) | No disponible | GGUF | 16,564 GB | Apache 2.0 | 95,8-96,5 % top-1; compatible con llama.cpp |
| Xylolabs/Qwen3.8-27B-MLX-3bit | 27B (no verificado) | No disponible | MLX safetensors | 13,401 GB | Apache 2.0 | 88,1-88,9 % top-1; para memoria muy limitada |

La comparativa se limita a las variantes del mismo autor y modelo base, ya que la informacion disponible no incluye otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce una degradacion medible: el acuerdo top-1 con los pesos BF16 se situa en torno al 92-94 %, inferior al 95,8-96,5 % de la referencia GGUF Q4_K_M. Para tareas sensibles a la fidelidad exacta, la variante de 8 bits o los pesos BF16 son preferibles.
- El modelo es solo de texto: la torre de vision y la capa MTP fueron eliminadas en la conversion, por lo que no admite entrada de imagenes ni decodificacion especulativa con MTP.
- El modo de pensamiento esta activado por defecto, lo que incrementa la latencia y el consumo de tokens si no se desactiva explicitamente.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos de esta variante; se heredan los del modelo base Qwen3.8-27B, no documentados en la informacion proporcionada.
- La longitud de contexto no esta especificada en el repositorio; debe consultarse la model card del modelo base antes de desplegar cargas con contextos largos.
- El recuento de parametros de 27B procede del nombre del modelo y no ha sido verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Restriccion de plataforma: al estar en formato MLX, solo funciona en Apple Silicon; no es desplegable en GPUs NVIDIA/AMD ni en servidores x86 convencionales.
- La licencia Apache 2.0 permite uso comercial, pero el autor indica que la conversion y cuantizacion son propias y remite al archivo NOTICE para avisos adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-6bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-3bit
- Variante GGUF: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF
- Repositorio del autor (herramientas de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
- MLX: https://github.com/ml-explore/mlx
- Benchmarks completos: BENCHMARKS.md dentro del repositorio de Hugging Face
