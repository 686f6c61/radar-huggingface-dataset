# Xylolabs/Qwen3-8B-Base-MLX-4bit

## Resumen

Qwen3-8B-Base-MLX-4bit es una cuantizacion a 4 bits del modelo base Qwen/Qwen3-8B-Base, publicada por Xylolabs en formato MLX para su ejecucion en Apple Silicon. El modelo conserva la arquitectura y el conocimiento del Qwen3-8B-Base original, pero reduce el peso de los archivos a 5,0 GB, lo que permite desplegarlo en equipos con memoria unificada de Apple sin necesidad de GPUs dedicadas. Se distribuye bajo licencia Apache-2.0, la misma que el modelo original.

La ficha tecnica disponible es breve: el autor documenta el proceso de cuantizacion, los comandos de ejecucion con `mlx-lm` y una tabla de fidelidad frente a la referencia en BF16 medida con divergencia KL y acuerdo top-1 sobre WikiText-2 y un conjunto held-out. No se publican datos sobre el entrenamiento del modelo base ni sobre capacidades especificas mas alla de la generacion de texto, ya que se trata de un modelo base sin ajuste instructivo.

Su relevancia practica radica en que ofrece una alternativa ligera para inferencia local en macOS con MLX, con una perdida de fidelidad documentada y medible (KL de 0,024 en WikiText-2 y 92,37 % de acuerdo top-1) frente a la version de 8 bits del mismo autor, que ocupa 8,70 GB y alcanza un 95,69 % de acuerdo top-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), cuantizada a 4 bits en formato MLX |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit (MLX); el autor publica tambien una variante 8-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (libreria `mlx`, pesos cuantizados MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento a 4 bits del Qwen3-8B-Base original, realizada por Xylolabs con su herramienta Tensix BFP-GPTQ (segun los enlaces del repositorio). No se ha reentrenado: los pesos derivan directamente del modelo base de Qwen y la model card indica que los cambios respecto al original se listan en el archivo `NOTICE`. La cuantizacion reduce el tamano del repositorio a 5,0 GB, frente a los 8,70 GB de la variante de 8 bits del mismo autor.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO, ya que la model card de esta cuantizacion no los detalla. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio esquema de cuantizacion MLX. La model card incluye graficas de divergencia KL media y acuerdo top-1 por tamano de archivo, asi como un CSV completo de precision por tamano (`accuracy-by-size.csv`) y un `BENCHMARKS.md` con la comparativa completa.

## Capacidades

- Generacion de texto autoregresiva, al ser un modelo base sin ajuste instructivo.
- Razonamiento y conocimiento general heredados del Qwen3-8B-Base original.
- Generacion de codigo y matematicas en la medida en que lo soporte el modelo base (no se documentan evaluaciones especificas en esta ficha).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible (modelo base, sin plantilla de chat documentada).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Ejecucion nativa en Apple Silicon mediante MLX y `mlx-lm`.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el modelo ocupa 5,0 GB y puede ejecutarse con `mlx_lm.generate` en equipos Apple Silicon con 128 GB, 256 GB o 512 GB de memoria unificada, segun la tabla del autor, con contexto de hasta 32K tokens.
- Prototipado y experimentacion en macOS: permite probar prompts y flujos de generacion de texto sin depender de GPUs NVIDIA ni de servicios en la nube, usando la libreria `mlx-lm`.
- Completado de texto y generacion de continuaciones: al ser un modelo base, encaja en tareas de autocompletado y continuacion de documentos, como muestra el ejemplo de la model card (`"A heat pump works by"`).
- Evaluacion de cuantizacion: util como referencia para comparar fidelidad frente a BF16 y frente a la variante 8-bit del mismo autor, con metricas KL y top-1 ya publicadas.
- Fine-tuning ligero sobre base cuantizada: puede servir como punto de partida para adaptaciones en entornos Apple Silicon, siempre que se valide la perdida de precision introducida por la cuantizacion.
- Despliegue en pipelines de generacion de texto con requisitos de memoria reducidos: al ocupar 5,0 GB, deja margen de memoria para el contexto de 32K y para otras cargas en el mismo equipo.
- Comparativa de esquemas de cuantizacion en investigacion: las graficas y CSV publicados por el autor permiten analizar el compromiso entre tamano de archivo y fidelidad.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente a la referencia en BF16 (divergencia KL y acuerdo top-1) sobre WikiText-2 y un conjunto held-out:

| Modelo | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 5,00 GB | 0,024076 | 92,37 % | 0,015168 | 94,29 % |
| Xylolabs MLX 8-bit | 8,703049 GB | 0,002972 | 95,691 % | 0,001163 | 97,725 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 5,0 GB de pesos en 4 bits; la model card recomienda equipos Apple Silicon con 128 GB, 256 GB o 512 GB de memoria unificada para contexto de 32K.
- GPU recomendadas: Apple Silicon con memoria unificada; no se documentan requisitos para GPUs NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon; no se especifican modelos concretos de GPU NVIDIA.
- Opciones de despliegue: `mlx-lm` sobre MLX (comando `mlx_lm.generate`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Tamano |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-Base-MLX-4bit | No disponible | 32K | MLX 4-bit | Apache-2.0 | 5,00 GB |
| Xylolabs/Qwen3-8B-Base-MLX-8bit | No disponible | No disponible | MLX 8-bit | Apache-2.0 | 8,703049 GB |
| Qwen/Qwen3-8B-Base | No disponible | No disponible | BF16 (referencia) | Apache-2.0 | No disponible |

La comparativa se limita a las variantes del mismo autor y al modelo base original, ya que la informacion proporcionada no incluye otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Es un modelo base, no ajustado para instrucciones: no se debe esperar un comportamiento de chat ni de seguimiento de ordenes sin un ajuste posterior.
- La cuantizacion a 4 bits introduce perdida de fidelidad medible: 0,024076 de KL en WikiText-2 y 92,37 % de acuerdo top-1 frente a BF16, inferior a la variante 8-bit (0,002972 de KL y 95,691 % de top-1).
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos en la informacion disponible.
- No se detallan los idiomas soportados; no se puede confirmar cobertura multilingue.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se deben respetar las condiciones de la licencia y las notas del archivo `NOTICE` del autor.
- El recuento de parametros del repositorio no esta verificado y no debe inferirse del tamano de los pesos.
- El despliegue esta orientado a MLX y Apple Silicon; no se documentan formatos alternativos (GGUF, safetensors sin cuantizar, etc.) para otras plataformas.
- No se documentan plantillas de chat, tool calling ni modo thinking, por lo que su uso en pipelines de agentes requeriria validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-8bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-8b-base-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Herramienta de cuantizacion Tensix BFP-GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-4bit/blob/main/accuracy-by-size.csv
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-4bit/blob/main/BENCHMARKS.md
