# Xylolabs/KORMo-Web-11B-MLX-4bit

## Resumen

KORMo-Web-11B-MLX-4bit es una cuantizacion en 4 bits para MLX del modelo KORMo-VL/KORMo-Web-11B, un decoder de estilo Llama de 10,76 mil millones de parametros desarrollado originalmente por KORMo-VL. Esta version, publicada por Xylolabs, conserva unicamente los pesos de lenguaje (text-only) y los convierte al formato MLX para su ejecucion en `mlx-lm` sobre hardware de Apple Silicon. El modelo base esta orientado a tareas de vision-lenguaje, pero esta cuantizacion elimina la torre de vision y se centra en generacion de texto conversacional en coreano e ingles.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo de ~10,8B parametros en equipos Apple con memoria unificada limitada (el repositorio ocupa 6,6 GB), manteniendo una fidelidad respecto al BF16 original medida con divergencia KL y acuerdo top-1. El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en aplicaciones locales. La cuantizacion 4-bit reporta una KL de 0,048 en WikiText-2 y un acuerdo top-1 del 90,3 %, datos que permiten evaluar el compromiso precision-tamano antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama (derivado de KORMo-VL/KORMo-Web-11B) |
| Parametros totales | 10,76B (segun model card del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (existe tambien una variante 8-bit de Xylolabs) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo base KORMo-VL/KORMo-Web-11B es un decoder transformer de estilo Llama con 10,76B parametros, disenado originalmente para tareas image-text-to-text. Esta cuantizacion de Xylolabs extrae exclusivamente los pesos de lenguaje y los transforma a 4 bits en el formato MLX, eliminando la componente multimodal. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

La innovacion tecnica principal de esta publicacion es el proceso de cuantizacion: Xylolabs reporta metricas de fidelidad frente al BF16 original mediante divergencia KL y acuerdo top-1 en tres dominios (WikiText-2, chat y texto largo). El changelog indica que el 2026-12-02 se reemplazaron los pesos 4-bit, reduciendo la KL de chat de 0,1341 a 0,1016. No se detalla el algoritmo de cuantizacion empleado (por ejemplo, GPTQ, AWQ o cuantizacion simple por grupo), aunque el repositorio de Xylolabs hace referencia a `tensix-bfp-gptq`.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y respuesta a preguntas de proposito general (heredadas del modelo base).
- Generacion de codigo y matematicas: no confirmado explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a coreano e ingles.
- Capacidades de vision: NO disponibles en esta cuantizacion (es text-only, aunque el pipeline tag del repo sea image-text-to-text).
- Modo thinking: no disponible.

## Casos de uso

- Asistente conversacional local en coreano: el modelo puede gestionar dialogos multi-turno en coreano e ingles ejecutandose en un Mac con Apple Silicon mediante `mlx_lm.chat`, sin depender de la nube y con pesos de 6,56 GB.
- Generacion de texto en aplicaciones de escritorio para macOS: al integrarse con `mlx-lm`, permite incorporar un LLM de ~10,8B en apps nativas de Apple sin GPU dedicada.
- Prototipado rapido de chatbots bilingues ko/en: util para evaluar calidad conversacional antes de decidir si se despliega la version BF16 o 8-bit en produccion.
- Procesamiento de texto en entornos con memoria unificada limitada: la cuantizacion 4-bit reduce el peso a 6,56 GB, lo que permite cargar el modelo en equipos de 16 GB de RAM unificada.
- Investigacion sobre cuantizacion: las metricas KL y top-1 publicadas lo convierten en un punto de referencia para comparar tecnicas de cuantizacion 4-bit en MLX.
- Generacion de contenido en ingles para tareas de redaccion y resumen: el acuerdo top-1 del 90,3 % en WikiText-2 sugiere fidelidad suficiente para tareas de generacion general.
- Fine-tuning ligero o LoRA sobre MLX: al estar en formato MLX y bajo Apache 2.0, puede adaptarse a dominios especificos en hardware Apple.

## Benchmarks y rendimiento

Metricas de fidelidad frente al BF16 original publicadas por el autor (no son benchmarks de tareas como MMLU o HumanEval):

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Long-text KL | Long-text top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 6,56 GB | 0,048169 | 90,309 % | 0,101587 | 90,059 % | 0,037632 | 91,113 % |
| Xylolabs MLX 8-bit | 11,43 GB | 0,000651 | 98,740 % | 0,001227 | 98,804 % | 0,000587 | 98,900 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 6,6 GB para los pesos 4-bit; con overhead de contexto y runtime, se recomienda un minimo de 8-10 GB de memoria unificada.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada suficiente; no es compatible con CUDA.
- Cabe en consumer GPU: si, en Macs con 16 GB o mas de memoria unificada; no aplica a GPUs NVIDIA/AMD porque el formato es MLX.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 recomendada en la model card) mediante `mlx_lm.generate` y `mlx_lm.chat`. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su forma actual.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/KORMo-Web-11B-MLX-4bit | 10,76B | no disponible | MLX 4-bit | Apache 2.0 | Text-only, solo Apple Silicon |
| Xylolabs/KORMo-Web-11B-MLX-8bit | 10,76B | no disponible | MLX 8-bit | Apache 2.0 | Mayor fidelidad (KL ~0,0006), 11,43 GB |
| KORMo-VL/KORMo-Web-11B (base) | 10,76B | no disponible | safetensors BF16 | Apache 2.0 | Multimodal (vision + texto), pesos completos |

No se dispone de datos para comparar con modelos de otros autores de tamano similar (por ejemplo, Llama 3.2 11B o Gemma 2 9B) en la informacion proporcionada.

## Limitaciones y advertencias

- Esta cuantizacion es text-only: pierde las capacidades de vision del modelo base KORMo-VL/KORMo-Web-11B, pese a que el pipeline tag del repositorio sea image-text-to-text.
- Solo funciona en hardware Apple Silicon con la libreria MLX; no es portable a CUDA ni a entornos Linux/Windows con GPU.
- Idiomas limitados a coreano e ingles; no hay soporte declarado para espanol.
- La cuantizacion 4-bit introduce degradacion medible: KL de chat de 0,1016 y acuerdo top-1 del 90,06 %, inferior a la variante 8-bit (KL 0,0012, top-1 98,8 %). Para tareas sensibles a precision conviene usar la 8-bit o el BF16.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un riesgo inherente a modelos de ~10,8B en tareas de conocimiento.
- No se especifica la longitud de contexto soportada, lo que limita la planificacion de casos de uso con documentos largos.
- No hay informacion sobre sesgos conocidos ni sobre el dataset de entrenamiento del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo LICENSE y las condiciones del modelo base.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/KORMo-Web-11B-MLX-4bit
- Modelo base: https://huggingface.co/KORMo-VL/KORMo-Web-11B
- Variante 8-bit: https://huggingface.co/Xylolabs/KORMo-Web-11B-MLX-8bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/kormo-web-11b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
