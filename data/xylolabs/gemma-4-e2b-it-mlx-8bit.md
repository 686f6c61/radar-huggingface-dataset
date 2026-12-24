# Xylolabs/gemma-4-E2B-it-MLX-8bit

## Resumen

Xylolabs/gemma-4-E2B-it-MLX-8bit es una cuantización en 8 bits del modelo google/gemma-4-E2B-it, preparada por Xylolabs para su ejecución con la librería MLX de Apple. El modelo base es un modelo multimodal de Google con arquitectura Gemma 4 orientada a tareas de entrada imagen-texto y salida de texto (pipeline image-text-to-text) y con ventana de contexto de 32K, según la documentación asociada a los pesos. El repo pesa 5.0 GB y la versión cuantizada ocupa 4.918 GB en disco.

La relevancia de esta ficha radica en que ofrece una alternativa cuantizada de 8 bits con pérdida de precisión muy baja: un KL de 0.008656 en WikiText-2 y un 96,49 % de acuerdo top-1 frente a la referencia BF16, lo que la sitúa como la opción de mayor fidelidad de la familia de cuantizaciones de Xylolabs (frente a las variantes de 4 y 3 bits). Está pensada para equipos Apple Silicon con memoria unificada, donde se puede ejecutar con mlx-lm sin depender de CUDA.

La licencia declarada es apache-2.0, misma que la del modelo base, y el formato de pesos es safetensors. No se han publicado datos sobre parámetros totales, idiomas soportados ni benchmarks estándar (MMLU, HumanEval, etc.).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo Gemma 4 (familia google/gemma-4-E2B-it); detalles de arquitectura no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32K |
| Tipos de cuantizacion | 8 bits (weights); variantes del autor en 4 bits y 3 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (misma que el modelo base) |
| Formato de pesos | safetensors (cuantizado, librería mlx) |

## Arquitectura y entrenamiento

El modelo es una cuantización a 8 bits de google/gemma-4-E2B-it, un modelo multimodal de Google de la familia Gemma 4 con pipeline image-text-to-text, capaz de recibir imágenes y texto y generar texto. La model card del modelo cuantizado no describe la arquitectura interna del modelo base (si es transformer denso, MoE o híbrido), ni el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; todos esos datos deben consultarse en la model card de google/gemma-4-E2B-it.

El trabajo de Xylolabs consiste en la cuantización de los pesos a 8 bits para MLX y en la publicación de métricas de fidelidad frente a la referencia BF16. El autor reporta, para esta variante de 8 bits, un KL de 0.008656 y un 96,49 % de acuerdo top-1 en WikiText-2, un KL de 0.010666 y un 97,23 % en Chat, y un KL de 0.007009 y un 97,31 % en un conjunto held-out. Los cambios respecto al modelo base se documentan en un archivo NOTICE del repositorio. No se mencionan innovaciones adicionales como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto conversacional (el pipeline declarado es image-text-to-text y el tag indica "conversational").
- Comprensión de imágenes y texto combinados (entrada multimodal imagen-texto).
- Generación de texto condicionada a contexto largo: la ventana de contexto indicada es de 32K tokens.
- Ejecución local en Apple Silicon mediante mlx-lm, con comandos de generación y chat.
- No disponible: soporte explícito de tool calling o function calling, capacidades de agentes, multilingüismo declarado, modo de razonamiento (thinking) o audio; la información proporcionada no lo confirma.
- No disponible: datos concretos sobre razonamiento, matemáticas o generación de código del modelo base.

## Casos de uso

- Asistente conversacional local en macOS: con 4,9 GB de pesos en 8 bits y una ventana de 32K, el modelo cabe en cualquier Mac con Apple Silicon de 16 GB o más y se puede usar con `mlx_lm.chat` para conversaciones multi-turno sin conexión a la nube.
- Descripción y Q&A sobre imágenes en flujos locales: el pipeline image-text-to-text permite integrar el modelo en aplicaciones de escritorio que reciben una imagen y el usuario formula preguntas sobre ella, procesando ambas modalidades con los mismos pesos.
- Clasificación y extracción de información a partir de documentos escaneados o capturas: la combinación imagen-texto y contexto largo permite pasar una imagen de un formulario o tabla junto con instrucciones y obtener texto estructurado como salida.
- Prototipado de aplicaciones MLX: al estar empaquetado como `mlx-lm`, sirve para validar pipelines de inferencia en Apple Silicon antes de decidir si se necesita una cuantización de 4 bits (3,16 GB) o se mantiene la de 8 bits por fidelidad.
- Evaluación de fidelidad de cuantizaciones: el autor publica KL y acuerdo top-1 frente a BF16, por lo que el modelo es un caso de referencia para equipos que comparan esquemas de cuantización (8, 4 y 3 bits) sobre el mismo modelo base.
- Investigación sobre multimodalidad en dispositivos de consumo: con 4,9 GB de disco y ejecución unificada, permite reproducir experimentos de prompt multimodal en portátiles sin GPU dedicada.
- Servicio de chat offline para entornos con requisitos de privacidad: los pesos se ejecutan íntegramente en la máquina del usuario en Apple Silicon, sin enviar datos a servidores externos.

## Benchmarks y rendimiento

La model card del modelo cuantizado publica métricas de fidelidad frente a la referencia BF16 del modelo base (no benchmarks estándar como MMLU, HumanEval o GSM8K). Los datos disponibles son:

| Variante | Tamaño (GB) | WikiText-2 KL | Top-1 WikiText-2 | Chat KL | Top-1 Chat | Held-out KL | Top-1 Held-out | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4.918 | 0.008656 | 96.49% | 0.010666 | 97.23% | 0.007009 | 97.31% | - |
| Xylolabs MLX 4-bit | 3.160 | 0.064860 | 89.93% | 0.056787 | 92.69% | 0.062832 | 91.54% | 6/7 |
| Xylolabs MLX 3-bit | 2.017 | 0.489960 | 73.08% | 0.423991 | 79.16% | 0.451081 | 77.40% | 6/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Memoria necesaria: los pesos en 8 bits ocupan 4.918 GB en disco; en ejecución hay que añadir el espacio de activaciones y KV cache correspondiente al contexto. Con una ventana de 32K completa, el uso de memoria del KV cache no está cuantificado en la información proporcionada.
- GPU recomendadas: se indica Apple Silicon con memoria unificada de 128 GB, 256 GB o 512 GB en la tabla de hardware del autor; no se proporcionan recomendaciones para GPUs NVIDIA (A100, H100, RTX 4090) porque MLX es un runtime específico de Apple.
- Compatibilidad con GPU de consumo: sí, en Apple Silicon; la tabla del autor cita configuraciones de 128 GB o más de memoria unificada, pero no especifica el mínimo real ni el comportamiento en Mac de 16 o 32 GB.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`, `mlx_lm.chat`) sobre MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI para estos pesos MLX.
- Latencia y throughput: no disponibles en la información proporcionada.
- Alternativas de menor memoria del mismo autor: variante de 4 bits (3,160 GB) y de 3 bits (2,017 GB) para configuraciones con menos memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fidelidad / rendimiento | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-it-MLX-8bit | no disponible | 32K | KL WikiText-2 0.008656, top-1 96.49% frente a BF16 | Apache 2.0 | safetensors MLX, 4.9 GB, Hugging Face |
| Xylolabs/gemma-4-E2B-it-MLX-4bit | no disponible | 32K | KL WikiText-2 0.064860, top-1 89.93% | Apache 2.0 | safetensors MLX, 3.16 GB, Hugging Face |
| Xylolabs/gemma-4-E2B-it-MLX-3bit | no disponible | 32K | KL WikiText-2 0.489960, top-1 73.08% | Apache 2.0 | safetensors MLX, 2.02 GB, Hugging Face |
| google/gemma-4-E2B-it (BF16) | no disponible | no disponible en la información | Referencia BF16 del modelo base | Apache 2.0 | safetensors, Hugging Face |

No se dispone de datos sobre modelos comparables de otros autores (mismo tamaño o misma tarea) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; deben consultarse en la model card de google/gemma-4-E2B-it, ya que la cuantización no elimina los sesgos del modelo base.
- Riesgo de alucinación: no se cuantifica; el modelo base es un modelo generativo y la cuantización a 8 bits conserva el 96-97 % de acuerdo top-1, por lo que introduce una pequeña pérdida de fidelidad adicional.
- Idiomas soportados: no se especifican, por lo que no se puede garantizar cobertura multilingüe.
- Contexto: el autor indica 32K, pero el modelo cuantizado no documenta métricas de rendimiento con contextos largos.
- Licencia: apache-2.0 declarada; no obstante, la model card indica que la licencia es la misma que la de google/gemma-4-E2B-it, por lo que conviene verificar el NOTICE del repositorio y las condiciones del modelo base antes de uso comercial.
- Específico de Apple: los pesos están en formato MLX y requieren MLX/mlx-lm para su ejecución; no se garantiza su uso directo con runtimes CUDA como vLLM o llama.cpp.
- Memoria: la documentación asocia la variante de 8 bits a equipos Apple Silicon de 128 GB o más de memoria unificada; no se indica un mínimo seguro para configuraciones menores ni el impacto del contexto de 32K en memoria.
- Parámetros y arquitectura no verificados: el tamaño del repo (5.0 GB) no debe usarse para inferir número de parámetros ni VRAM, según la propia advertencia de la ficha de Hugging Face.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Variante 4 bits: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-4bit
- Variante 3 bits: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-3bit
- Guía del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/gemma-4-e2b-it-mlx-8bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- MLX: https://github.com/ml-explore/mlx
- Repositorio tensix-bfp-gptq (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo de benchmarks del repositorio: ./BENCHMARKS.md
- Archivo de precisión por tamaño: ./accuracy-by-size.csv
