# Xylolabs/Cosmos3-Nano-Text-GGUF

## Resumen

Cosmos3-Nano-Text-GGUF es una cuantización en formato GGUF del modelo de lenguaje de NVIDIA Cosmos3-Nano, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base es un transformer de 8.190.735.360 parámetros (aproximadamente 8,19 mil millones) que Xylolabs ha obtenido extrayendo la torre de texto del modelo multimodal original, cuyo punto de partida es Qwen3-VL-8B. Esta ficha cubre exclusivamente la variante de texto cuantizada, no las capacidades visuales del modelo original.

La relevancia de esta publicación radica en que permite ejecutar un modelo de 8B con ventana de contexto de hasta 256K tokens en hardware de consumo, gracias a cuantizaciones que van desde 8,71 GB (Q8_0) hasta 4,56 GB (IQ4_XS). El modelo soporta inglés y coreano, e incluye una matriz de importancia (imatrix) para la cuantización IQ4_XS.

La licencia es OpenMDW-1.1, heredada del modelo base, con la salvedad de que el modelo original parte de Qwen3-VL-8B bajo Apache License 2.0, por lo que conviene revisar ambas licencias antes de un uso comercial. El repositorio acumula más de 10.000 descargas, lo que indica una adopción notable pese a tener un solo "like".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (torre de texto extraida de un modelo multimodal basado en Qwen3-VL-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 256K tokens segun hardware; 64K en RTX 4090/3090/5090, 128K en 48 GB, 256K en 80 GB o mas |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, IQ4_XS (esta ultima con importance matrix) |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | OpenMDW-1.1 (modelo base); componentes derivados de Qwen3-VL-8B bajo Apache 2.0 |
| Formato de pesos | GGUF (un archivo por cuantizacion) |
| Tamano de archivos | Q8_0: 8,71 GB; Q6_K: 6,73 GB; Q5_K_M: 5,85 GB; IQ4_XS: 4,56 GB |
| Libreria | llama.cpp (commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior) |
| Matriz de importancia | Cosmos3-Nano-Text.imatrix (10,70 MB) |

## Arquitectura y entrenamiento

El modelo base Cosmos3-Nano es un modelo multimodal de NVIDIA del que Xylolabs ha extraido la torre de texto, la ha convertido a GGUF y la ha cuantizado. Segun la model card, el modelo original parte de Qwen3-VL-8B, lo que sitúa la arquitectura del componente de texto en la familia Qwen3, un transformer decoder-only de aproximadamente 8B parámetros. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada.

La innovación técnica destacable de esta publicación es el proceso de cuantización: se ha generado una importance matrix (imatrix) propia de 10,70 MB que se emplea en los niveles cuantizados, en particular en IQ4_XS. La model card reporta métricas de fidelidad frente a BF16 en texto inglés y coreano, con divergencia KL media y acuerdo top-1, lo que permite elegir el nivel de cuantización en función del compromiso entre tamaño y precisión. Cada archivo GGUF contiene el modelo de lenguaje completo junto con el tokenizer y la plantilla de chat originales.

## Capacidades

- Generación de texto conversacional en inglés y coreano.
- Razonamiento y respuesta multi-turno gracias a la plantilla de chat incluida.
- Procesamiento de contexto largo: hasta 256K tokens en hardware de gama alta, 64K en GPUs de 24 GB.
- Ejecución local en CPU, CUDA y Metal mediante llama.cpp.
- Compatibilidad con `llama-cli` y `llama-server` (este último expone una API compatible con endpoints).
- Soporte de plantilla Jinja (`--jinja`) para el formateo de conversaciones.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido para esta variante de texto.

## Casos de uso

- Asistente conversacional local en inglés o coreano: el modelo puede gestionar diálogos multi-turno con contexto de hasta 64K tokens en una RTX 4090, lo que permite mantener conversaciones largas con historial extenso sin recortes agresivos.
- Procesamiento de documentos largos en local: con 256K tokens de contexto en una H100 o en un Mac Studio con memoria unificada, se pueden resumir o analizar informes, contratos o transcripciones completas en una sola pasada.
- Despliegue en estaciones de trabajo sin GPU dedicada: la cuantización IQ4_XS (4,56 GB) permite ejecutar el modelo en CPU con llama.cpp, adecuado para prototipos y entornos de desarrollo con recursos limitados.
- Servicio de inferencia ligero con `llama-server`: al exponer una API compatible con endpoints, puede integrarse como backend de texto en aplicaciones web o pipelines internos sin depender de servicios en la nube.
- Traducción y generación bilingüe inglés-coreano: el soporte declarado de ambos idiomas lo hace útil para tareas de traducción, localización o atención al cliente en mercados de habla coreana.
- Inferencia en hardware Apple Silicon: las builds para Metal permiten ejecutar el modelo en Mac Studio con memoria unificada, útil para equipos de investigación que trabajan en macOS.
- Evaluación y experimentación con cuantizaciones: la disponibilidad de cuatro niveles con métricas KL y top-1 publicadas facilita comparar el impacto de la cuantización en tareas propias antes de fijar un nivel para producción.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí incluye métricas de fidelidad de la cuantización frente a BF16 en texto inglés y coreano:

| Cuantizacion | Tamano | KL media vs BF16 | Mismo top-1 vs BF16 |
|---|---|---|---|
| Q8_0 | 8,71 GB | 0,0013 | 97,84% |
| Q6_K | 6,73 GB | 0,0044 | 96,10% |
| Q5_K_M | 5,85 GB | 0,0090 | 94,79% |
| IQ4_XS | 4,56 GB | 0,0222 | 92,26% |

No se han publicado resultados de benchmarks de capacidad (razonamiento, código, matemáticas) en la información disponible. La model card menciona la existencia de un archivo BENCHMARKS.md y de resultados de velocidad medidos (actualización del 2026-12-04), pero su contenido no se detalla en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: desde 4,56 GB (IQ4_XS) hasta 8,71 GB (Q8_0) solo para los pesos; hay que añadir la memoria de la caché KV, que crece con el contexto.
- GPU de consumo: cabe en RTX 4090, RTX 3090 y RTX 5090 (24-32 GB), donde la model card indica contexto de 64K con Q8_0.
- GPU profesionales: RTX 6000 Ada (48 GB) o dos GPUs de 24 GB permiten 128K de contexto; H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), H200 (141 GB), B200 (192 GB) y B300 (288 GB) permiten 256K.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y Mac Studio M5 Ultra (256-512 GB) soportan 256K de contexto.
- Opciones de despliegue: llama.cpp (compilación con `-DGGML_CUDA=ON` para NVIDIA, soporte Metal en macOS), mediante `llama-cli` o `llama-server`. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: la model card indica que se añadieron resultados de velocidad medidos el 2026-12-04, pero no se incluyen cifras concretas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Cosmos3-Nano-Text-GGUF (este) | 8,19B | Hasta 256K segun hardware | OpenMDW-1.1 | GGUF | Torre de texto extraida de un modelo multimodal basado en Qwen3-VL-8B; idiomas en/ko |
| Qwen3-VL-8B (modelo de partida) | ~8B | No disponible en la informacion | Apache 2.0 | Safetensors | Modelo multimodal completo; esta variante solo conserva el texto |
| nvidia/Cosmos3-Nano (modelo base) | No disponible en la informacion | No disponible en la informacion | OpenMDW-1.1 | No disponible en la informacion | Modelo multimodal original del que se extrae la torre de texto |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada, por lo que la comparativa se limita a parámetros, contexto, licencia y formato.

## Limitaciones y advertencias

- Esta variante solo contiene la torre de texto: no conserva las capacidades multimodales (visión) del modelo Cosmos3-Nano original.
- Solo se declaran los idiomas inglés y coreano; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación inherente a los modelos de lenguaje de 8B; no hay datos publicados sobre su tasa de alucinación.
- No se documentan sesgos conocidos en la información disponible; conviene evaluar el modelo en el dominio de aplicación antes de producción.
- La licencia OpenMDW-1.1 debe revisarse con detalle para uso comercial, y además el modelo parte de Qwen3-VL-8B bajo Apache 2.0, por lo que aplican ambas licencias.
- Requiere una versión concreta de llama.cpp (commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior); versiones anteriores pueden no cargar los archivos correctamente.
- El contexto máximo de 256K depende del hardware; en GPUs de 24 GB queda limitado a 64K según la model card.
- La cuantización IQ4_XS presenta una divergencia KL de 0,0222 y un 92,26% de acuerdo top-1 frente a BF16, lo que puede degradar tareas sensibles a la precisión.
- No se documentan capacidades de tool calling ni de agentes para esta variante, lo que limita su uso en pipelines que dependan de function calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-GGUF
- Modelo base en Hugging Face: https://huggingface.co/nvidia/Cosmos3-Nano
- Licencia en el repositorio: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-GGUF/blob/main/LICENSE
- llama.cpp (commit de referencia): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio: ./BENCHMARKS.md (referenciado en la model card, no enlazado externamente)
