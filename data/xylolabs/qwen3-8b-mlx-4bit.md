# Xylolabs/Qwen3-8B-MLX-4bit

## Resumen

Xylolabs/Qwen3-8B-MLX-4bit es una cuantizacion en 4 bits del modelo Qwen3-8B de Alibaba Qwen, convertida al formato MLX para su ejecucion en hardware de Apple Silicon a traves de la libreria `mlx-lm`. El modelo base Qwen3-8B es un transformer denso de 8.000 millones de parametros con modo de razonamiento (etiquetas think) activado por defecto y soporte multilingue. La version cuantizada reduce el peso del repositorio a 4,7 GB, lo que permite ejecutar el modelo en equipos con memoria unificada moderada (Mac con 8-16 GB de RAM).

El interes de esta ficha radica en que ofrece una alternativa de despliegue local en macOS con una perdida de calidad medible y documentada: el autor publica metricas de divergencia KL y coincidencia top-1 frente al modelo en BF16, lo que permite evaluar el compromiso entre tamano y fidelidad numerica. Es relevante para desarrolladores que quieran integrar un modelo de 8B con capacidades de razonamiento y generacion de codigo en portatiles Apple sin depender de GPU dedicadas ni de servicios en la nube.

La licencia Apache 2.0 del modelo base se mantiene en la cuantizacion, lo que facilita su uso comercial y su redistribucion con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-8B) |
| Parametros totales | 8.000 millones (modelo base; no verificado en el recuento del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit (MLX); el autor publica variantes de 3, 6 y 8 bits |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repositorio | 4,7 GB |
| Libreria de inferencia | mlx-lm (version recomendada 0.32.2) |
| Modelo base | Qwen/Qwen3-8B |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen3-8B original, un transformer denso de 8.000 millones de parametros. La cuantizacion se ha realizado con el pipeline de Xylolabs (repositorio `tensix-bfp-gptq`), que convierte los pesos a MLX y los comprime a 4 bits. No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento del modelo base, el numero de tokens utilizados ni si hubo fases de RLHF o DPO.

La innovacion tecnica destacable de esta ficha es la publicacion de metricas de fidelidad frente al modelo en BF16: divergencia KL y coincidencia top-1 en tres conjuntos de evaluacion (WikiText-2, chat y held-out). Para la cuantizacion de 4 bits, los valores son 0,0514 de KL y 89,49 % de top-1 en WikiText-2; 0,0357 de KL y 93,13 % de top-1 en chat; y 0,0411 de KL y 91,87 % de top-1 en held-out. El autor compara estos resultados con sus variantes de 3, 6 y 8 bits, mostrando que la de 8 bits alcanza 98,82 % de top-1 en WikiText-2 con 8,7 GB de peso.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Modo de razonamiento activado por defecto (etiquetas think); puede desactivarse con `--chat-template-config '{"enable_thinking": false}'` en `mlx_lm.generate`.
- Generacion de codigo y matematicas: capacidades heredadas del Qwen3-8B base, aunque no se documentan benchmarks en la informacion disponible.
- Soporte multilingue: no confirmado en la informacion proporcionada (el campo de idiomas aparece como no disponible).
- Tool calling y function calling: no documentado en la model card de esta cuantizacion.
- Capacidades de agente y razonamiento multi-paso: no documentadas explicitamente en la informacion proporcionada.
- Ejecucion local en Apple Silicon mediante MLX, con comandos `mlx_lm.generate` y `mlx_lm.chat`.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede ejecutarse con `mlx_lm.chat` en un Mac con memoria unificada suficiente (el repo pesa 4,7 GB), ofreciendo conversaciones multi-turno sin conexion a internet y con el modo de razonamiento activado por defecto para respuestas mas elaboradas.
- Generacion de codigo en el portatil del desarrollador: al heredar las capacidades del Qwen3-8B y caber en 4,7 GB, permite autocompletado y explicacion de codigo en entornos locales sin GPU dedicada, integrable en editores mediante llamadas a `mlx_lm.generate`.
- Prototipado de pipelines de razonamiento: el modo think por defecto hace al modelo adecuado para tareas que requieren cadena de pensamiento (resolucion de problemas, analisis de texto), y puede desactivarse cuando se prioriza latencia.
- Evaluacion de cuantizaciones: las metricas KL y top-1 publicadas por el autor permiten usar esta ficha como referencia para comparar el impacto de la cuantizacion de 4 bits frente a 6 y 8 bits en tareas de generacion.
- Educacion e investigacion en IA local: al ser Apache 2.0 y ejecutarse en Apple Silicon, es util en aulas y laboratorios sin infraestructura de GPU para experimentar con modelos de 8B.
- Despliegue en aplicaciones de escritorio para macOS: la integracion con `mlx-lm` facilita embeber el modelo en apps nativas de Apple que necesiten generacion de texto sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica unicamente metricas de fidelidad de la cuantizacion frente al modelo en BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 4,72 GB | 0,051408 | 89,49 % | 0,035699 | 93,13 % | 0,041108 | 91,87 % |
| Xylolabs MLX 8-bit | 8,70 GB | 0,000602 | 98,82 % | 0,000565 | 99,10 % | 0,000502 | 99,06 % |
| Xylolabs MLX 6-bit | 6,66 GB | 0,002370 | 97,91 % | no disponible | no disponible | 0,001966 | 98,27 % |
| Xylolabs MLX 3-bit | 4,42 GB | 0,115225 | 86,42 % | no disponible | no disponible | 0,096281 | 87,94 % |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repositorio ocupa 4,7 GB en disco; en Apple Silicon se carga en memoria unificada, por lo que se recomienda un minimo de 8 GB de RAM unificada y 16 GB para trabajar con comodidad.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4 y variantes Pro/Max/Ultra); no es compatible con CUDA ni con GPUs NVIDIA/AMD en su formato MLX.
- Cabe en consumer GPU: si, en equipos Mac con memoria unificada de 8 GB o superior; no aplica a GPUs dedicadas convencionales.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 recomendada por el autor); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-MLX-4bit | 8B (denso) | no disponible | 89,49 % top-1 en WikiText-2 frente a BF16 | Apache 2.0 | Hugging Face, formato MLX |
| Xylolabs/Qwen3-8B-MLX-8bit | 8B (denso) | no disponible | 98,82 % top-1 en WikiText-2 frente a BF16 | Apache 2.0 | Hugging Face, formato MLX |
| Xylolabs/Qwen3-8B-MLX-6bit | 8B (denso) | no disponible | 97,91 % top-1 en WikiText-2 frente a BF16 | Apache 2.0 | Hugging Face, formato MLX |
| Xylolabs/Qwen3-8B-MLX-3bit | 8B (denso) | no disponible | 86,42 % top-1 en WikiText-2 frente a BF16 | Apache 2.0 | Hugging Face, formato MLX |
| Qwen/Qwen3-8B (BF16) | 8B (denso) | no disponible | referencia BF16 | Apache 2.0 | Hugging Face, safetensors |

No se dispone de datos comparativos con modelos de otros autores (Llama, Mistral, Gemma) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 4 bits introduce una perdida de fidelidad medible: 89,49 % de coincidencia top-1 en WikiText-2 frente al BF16, lo que implica que aproximadamente 1 de cada 10 tokens predichos difiere del modelo original en ese conjunto.
- El modelo esta restringido al ecosistema MLX y Apple Silicon; no puede ejecutarse en GPUs NVIDIA ni con frameworks como vLLM o llama.cpp sin reconversion.
- El modo de razonamiento esta activado por defecto, lo que aumenta la latencia y el consumo de tokens; debe desactivarse explicitamente si no se necesita.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni limitaciones de contexto o idioma en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial y redistribucion con atribucion; el autor incluye un archivo NOTICE con detalles de la conversion.
- El recuento de parametros del repositorio no esta verificado; el tamano de 8B procede del modelo base y no debe inferirse de los pesos cuantizados.
- El modelo tiene un numero bajo de descargas (279) y cero likes en el momento de la consulta, por lo que su adopcion en produccion es limitada y no hay validacion comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-3bit
- Libreria MLX: https://github.com/ml-explore/mlx
- Repositorio de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-4bit/blob/main/accuracy-by-size.csv
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-4bit/blob/main/BENCHMARKS.md
