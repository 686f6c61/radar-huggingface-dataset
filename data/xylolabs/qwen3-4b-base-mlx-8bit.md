# Xylolabs/Qwen3-4B-Base-MLX-8bit

## Resumen

Qwen3-4B-Base-MLX-8bit es una cuantizacion en 8 bits del modelo base Qwen/Qwen3-4B-Base, publicada por Xylolabs en formato MLX para ejecucion en Apple Silicon. El modelo es un transformer denso de la familia Qwen3, orientado a generacion de texto como base model, sin ajuste de instrucciones. Resuelve el problema de desplegar un modelo de 4B de parametros en entornos MLX con una perdida de precision muy baja respecto a la referencia BF16.

La cuantizacion 8-bit ocupa 4,27 GB en disco (el repositorio completo pesa 4,3 GB) y mantiene una divergencia KL de 0,001638 contra BF16 en WikiText-2, con un 97,18% de acuerdo top-1. La ficha de autor recomienda su uso con `mlx-lm` sobre Apple Silicon con memoria unificada de 128 GB o superior, con contextos declarados de 32K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3; detalles finos de arquitectura no disponibles en la ficha del autor) |
| Parametros totales | No disponible (el identificador indica Qwen3-4B-Base; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K (segun tabla de hardware de la ficha del autor) |
| Tipos de cuantizacion | 8-bit MLX (existe tambien una variante MLX 4-bit publicada por el mismo autor) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (misma que Qwen/Qwen3-4B-Base; los cambios se listan en NOTICE) |
| Formato de pesos | MLX safetensors |

## Arquitectura y entrenamiento

Se trata de una cuantizacion post-entrenamiento del checkpoint base Qwen/Qwen3-4B-Base. La arquitectura del modelo subyacente es un transformer denso de la familia Qwen3, pero la ficha proporcionada no desglosa capas, dimensiones de proyeccion, cabezas de atencion ni la composicion del dataset de entrenamiento original. No hay informacion disponible sobre numero de tokens de preentrenamiento, mezcla de datos ni procesos de RLHF o DPO.

La contribucion tecnica de esta publicacion es la cuantizacion a 8 bits para el stack MLX. El autor reporta, frente a la referencia BF16, una divergencia KL de 0,001638 y un acuerdo top-1 del 97,18% en WikiText-2, y de 0,001325 y 97,52% en un conjunto held-out. Para comparar, su variante MLX 4-bit (2,48 GB) empeora a KL 0,024561 y top-1 91,70% en WikiText-2. No se especifica el metodo de cuantizacion (calibracion, granularidad, tratamiento de embeddings o normas).

## Capacidades

- Generacion de texto autoregresiva, en modo base model: no ha recibido ajuste de instrucciones ni de chat, por lo que no responde de forma fiable a instrucciones conversacionales sin ajuste adicional o prompting cuidadoso.
- Continuacion de texto y completado de documentos, tipico de un checkpoint base.
- Capacidades inferidas de la base Qwen3-4B (razonamiento, codigo y matematicas basicas en modo continuacion): no hay evaluaciones publicadas en la ficha que lo confirmen.
- Soporte de tool calling y function calling: no disponible; al ser un base model no se declara soporte.
- Soporte de agentes y razonamiento multi-paso: no disponible en la ficha.
- Multilingue: no disponible; los idiomas no estan listados.
- Capacidades especiales (vision, audio, modo de razonamiento explicito): no disponibles. La ficha no menciona etiquetas think.
- Compatibilidad de ejecucion: disenado para `mlx-lm` sobre el framework MLX de Apple.

## Casos de uso

- Experimentacion con decodificacion especulativa en Apple Silicon: al ser un base model pequeno en 8-bit y con una fidelidad a BF16 del 97,18% top-1, sirve como modelo borrador (draft) para verificar especulativamente el output de un Qwen3-4B-Base en BF16 sobre MLX.
- Evaluacion de pipelines MLX en prototipado: equipos que desarrollan con `mlx-lm` pueden integrar este checkpoint para medir memoria, latencia y throughput reales de un 4B en 8-bit antes de adoptar el BF16 completo.
- Fine-tuning posterior en Mac: el formato MLX y la licencia Apache-2.0 lo hacen apto como punto de partida para LoRA o QLoRA en Apple Silicon, alineando el modelo base con tareas especificas del proyecto.
- Generacion de texto controlada para prototipos de documentos y completado: al ser base model, encaja en tareas de continuacion de prompts tecnicos (por ejemplo, "A heat pump works by..."), generacion de texto a partir de prefijos formateados o relleno de plantillas auto-regresivas.
- Investigacion comparativa de cuantizacion: disponer de pares 8-bit (4,27 GB) y 4-bit (2,48 GB) del mismo base model permite estudiar el compromiso entre tamano de pesos, KL y top-1 en condiciones controladas sobre MLX.
- Despliegues locales con privacidad en cuentas de desarrollador en Mac: al ejecutarse en MLX en equipos con memoria unificada de 128 GB o superior, permite mantener el procesamiento en local para tareas de continuacion de codigo o texto dentro del entorno de desarrollo.
- Benchmarking educativo: los numeros de KL y top-1 reportados frente a BF16 son un caso de estudio claro sobre el impacto de la cuantizacion 8-bit en un transformer 4B.

## Benchmarks y rendimiento

Metricas de fidelidad reportadas por el autor frente a BF16 en Qwen3-4B-Base:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,27 GB | 0,001638 | 97,18% | 0,001325 | 97,52% |
| Xylolabs MLX 4-bit | 2,48 GB | 0,024561 | 91,70% | 0,019352 | 93,04% |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para este checkpoint ni comparaciones frente a modelos similares.

## Requisitos de hardware

- VRAM estimada: el peso en disco es de 4,27 GB (8-bit); en MLX se consume memoria unificada equivalente mas el espacio para el KV cache, que crece con la longitud de contexto hasta 32K.
- Hardware objetivo del autor: Apple Silicon con memoria unificada de 128 GB, 256 GB o 512 GB (segun su tabla).
- GPU de marca distinta (NVIDIA, AMD) o CPU simple: no se documenta; el formato MLX esta pensado para GPU/ANE de Apple y no es portable directo a CUDA o Vulkan.
- Cabe en consumer GPU: si, en Apple Silicon desde Macs con bastante memoria unificada para admitir 32K, pero no se recomienda en equipos de poca RAM. No se proporciona estimacion de VRAM para GPU NVIDIA.
- Opciones de despliegue: `mlx-lm` (linea de comandos `mlx_lm.generate` segun la ficha); no se menciona su uso con vLLM, llama.cpp, Ollama ni TGI, ya que el formato es MLX.
- Latencia y throughput estimados: no disponibles; la ficha no publica mediciones de tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Base-MLX-8bit | No disponible (familia Qwen3-4B) | 32K | 8-bit MLX | Apache-2.0 | Hugging Face, 277 descargas |
| Xylolabs/Qwen3-4B-Base-MLX-4bit | No disponible (familia Qwen3-4B) | No disponible en la ficha | 4-bit MLX | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Base (BF16) | No disponible en la ficha | No disponible en la ficha | BF16 | Apache-2.0 | Hugging Face |

La comparativa en rendimiento se limita a las metricas de fidelidad a BF16 del propio autor; no hay tablas comparativas frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- Al ser un base model, no mantiene el formato conversacional ni obedece instrucciones de forma consistente; cualquier uso de chat o agentes requiere ajuste previo.
- Riesgo de alucinacion: no se han publicado evaluaciones de factibilidad; al ser un base model sin ajuste de instrucciones, la generacion puede desviarse del prompt con facilidad.
- El idioma soportado no esta listado; no se garantiza un buen rendimiento fuera del idioma o idiomas del Qwen3-4B-Base original.
- Licencia Apache-2.0: permite uso comercial, pero el autor exige mantener el aviso de cambios (NOTICE) y las obligaciones habituales de la licencia.
- Portabilidad limitada: los pesos MLX solo se ejecutan con `mlx-lm` en Apple Silicon; para CUDA, CPU o llama.cpp habra que buscar la version de Qwen o convertirla.
- Cuantizacion 8-bit introduce algo de deriva frente a BF16; en tareas sensibles conviene verificar con el modelo original o con metricas propias, aunque los numeros publicados son buenos (top-1 > 97%).
- El recuento de parametros del repo no esta verificado; el tamano real efectivo debe medirse con la memoria que use `mlx-lm` al cargar.
- Repositorio con 0 likes y 277 descargas: es una publicacion reciente (creada el 2026-12-01) y sin garantias de mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-base-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Framework MLX: https://github.com/ml-explore/mlx
- Repositorio de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-8bit/blob/main/accuracy-by-size.csv
- Tabla de benchmarks del autor: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-8bit/blob/main/BENCHMARKS.md
