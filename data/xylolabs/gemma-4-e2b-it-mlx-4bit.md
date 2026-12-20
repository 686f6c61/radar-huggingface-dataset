# Xylolabs/gemma-4-E2B-it-MLX-4bit

## Resumen

`Xylolabs/gemma-4-E2B-it-MLX-4bit` es una cuantización a 4 bits del modelo multimodal `google/gemma-4-E2B-it`, publicada por Xylolabs en formato MLX y pensada para su ejecución en Apple silicon mediante la librería `mlx-lm`. El modelo base es un modelo de imagen y texto a texto ("image-text-to-text") de la familia Gemma 4, en su variante instruct (it), con una ventana de contexto de 32K tokens según la tabla de recomendación de hardware de la model card.

La relevancia de esta ficha radica en que ofrece una versión comprimida (3,16 GB de pesos) del modelo base, orientada a equipos con memoria unificada limitada. La model card reporta métricas de degradación frente a la referencia BF16 (KL de WikiText-2 de 0,064860 y top-1 del 89,93%), lo que permite evaluar el compromiso entre tamaño y fidelidad de la cuantización.

El repositorio tiene 228 descargas y 0 likes en el momento de la consulta, con licencia Apache 2.0 (la misma que el modelo base, según indica el autor). No se dispone de información sobre el número de parámetros del modelo base ni sobre los datos de entrenamiento originales en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Gemma 4; la model card no detalla la arquitectura) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 32K tokens (según tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit (MLX); el autor publica también variantes 8-bit y 3-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`, `mlx-lm`) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base `google/gemma-4-E2B-it` ni su proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se documenta es el proceso de cuantización: Xylolabs ha generado pesos MLX a 4 bits (por debajo de 4,5 bpw, según la tabla de precisión) con un tamaño de 3,160 GB. El changelog indica que el 1 de diciembre de 2026 se reemplazaron los pesos de 4 bits por una build de 3,16 GB, lo que redujo la KL de WikiText-2 de 0,6616 a 0,0645.

La model card incluye una evaluación comparativa frente a la referencia BF16 con métricas de divergencia KL y acuerdo top-1 en WikiText-2, en un conjunto de chat y en un conjunto held-out, además de una comprobación de respuestas ("Answer check") de 6/7. No se mencionan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en modo chat (`mlx_lm.chat`).
- Procesamiento de imagen y texto a texto (pipeline `image-text-to-text`), lo que implica capacidades multimodales de entrada.
- Instrucciones en formato instruct (variante `-it` del modelo base).
- Ejecución local en Apple silicon mediante MLX y `mlx-lm`.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, audio ni multilingüismo explícito.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse con `mlx_lm.chat` sobre memoria unificada de Apple silicon, gestionando conversaciones multi-turno con hasta 32K tokens de contexto según la tabla del autor.
- Análisis de imágenes en el dispositivo: al ser un modelo image-text-to-text, puede describir o responder preguntas sobre imágenes sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Prototipado rápido de aplicaciones multimodales: la cuantización de 3,16 GB permite iterar en equipos de desarrollo con memoria limitada antes de pasar a la versión 8-bit o al modelo BF16.
- Evaluación de compromiso precisión/memoria: los datos de KL y top-1 publicados permiten comparar la variante 4-bit con las de 3-bit y 8-bit para elegir la configuración adecuada en un pipeline concreto.
- Generación de texto en aplicaciones de escritorio para macOS: la integración con `mlx-lm` facilita incrustar el modelo en herramientas locales de macOS sin dependencias de servidores externos.
- Experimentación académica con modelos cuantizados: el repositorio incluye CSV de precisión por tamaño (`accuracy-by-size.csv`) y un `BENCHMARKS.md`, útiles para estudiar el efecto de la cuantización en modelos multimodales.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización frente a la referencia BF16 (no benchmarks estándar como MMLU o HumanEval):

| Variante | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 3,160 | 0,064860 | 89,93% | 0,056787 | 92,69% | 0,062832 | 91,54% | 6/7 |
| Xylolabs MLX 8-bit | 4,918 | 0,008656 | 96,49% | 0,010666 | 97,23% | 0,007009 | 97,31% | no disponible |
| Xylolabs MLX 3-bit | 2,017 | 0,489960 | 73,08% | 0,423991 | 79,16% | 0,451081 | 77,40% | 6/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 3,2 GB de pesos en 4-bit; la model card recomienda esta variante para configuraciones con memoria limitada.
- Hardware recomendado por el autor: Apple silicon con memoria unificada de 128 GB, 256 GB o 512 GB (tabla "Which file for your hardware"), con contexto de 32K.
- GPU compatibles: el formato MLX está orientado a Apple silicon; no se documenta soporte para GPU NVIDIA ni CUDA en la información disponible.
- Opciones de despliegue: `mlx-lm` (comandos `mlx_lm.generate` y `mlx_lm.chat`) sobre MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KL WikiText-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs MLX 4-bit (este) | no disponible | 32K | 0,064860 (top-1 89,93%) | Apache 2.0 | Hugging Face, 3,16 GB |
| Xylolabs MLX 8-bit | no disponible | no disponible | 0,008656 (top-1 96,49%) | Apache 2.0 | Hugging Face, 4,92 GB |
| Xylolabs MLX 3-bit | no disponible | no disponible | 0,489960 (top-1 73,08%) | Apache 2.0 | Hugging Face, 2,02 GB |
| google/gemma-4-E2B-it (BF16) | no disponible | no disponible | referencia | Apache 2.0 | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce degradación medible: KL de WikiText-2 de 0,064860 y top-1 del 89,93% frente a la referencia BF16, con un "Answer check" de 6/7.
- La variante 3-bit del mismo autor muestra una degradación mucho mayor (KL 0,489960, top-1 73,08%), lo que sugiere que bajar de 4 bits no es recomendable para tareas sensibles a la precisión.
- El formato MLX limita el despliegue a Apple silicon y a la librería `mlx-lm`; no hay soporte documentado para CUDA, vLLM, llama.cpp u Ollama.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos específicos de alucinación en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero la model card remite a la licencia de `google/gemma-4-E2B-it` y a un archivo `NOTICE` con los cambios; conviene revisar ambos antes de producción.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño del modelo base a partir del tamaño del repo.
- El repositorio tiene pocas descargas (228) y 0 likes, por lo que el soporte comunitario es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-8bit
- Variante 3-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-3bit
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e2b-it-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Archivos de benchmarks del repo: `BENCHMARKS.md` y `accuracy-by-size.csv` (en el repositorio de Hugging Face)
