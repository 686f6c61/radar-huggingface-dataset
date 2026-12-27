# Xylolabs/Llama-3.1-8B-MLX-6bit

## Resumen

Llama-3.1-8B-MLX-6bit es una conversión cuantizada a 6 bits en formato MLX del modelo meta-llama/Llama-3.1-8B (revisión `d04e592bb4f6`), publicada por Xylolabs. El objetivo es ofrecer una versión de 6,90 GB que pueda ejecutarse de forma nativa en Apple Silicon mediante la librería `mlx` y `mlx-lm`, reduciendo el peso del checkpoint original en bfloat16 sin degradar de forma apreciable la distribución de salida respecto a la referencia BF16.

El modelo subyacente es un transformer autorregresivo de Meta con 8.000 millones de parámetros, atención de consultas agrupadas (GQA) y una ventana de contexto de 128.000 tokens, entrenado sobre más de 15 billones de tokens con fecha de corte de conocimiento en diciembre de 2023. La versión de Xylolabs conserva la licencia Llama 3.1 Community License y añade métricas de fidelidad de cuantización medidas como divergencia KL y acuerdo top-1 frente al modelo BF16.

Es relevante ahora porque la cuantización de 6 bits se sitúa en un punto intermedio entre 4 y 8 bits: según los datos del autor, mantiene un 97,12 % de acuerdo top-1 en WikiText-2 con un tamaño de 6,90 GB, frente al 90,68 % del variante de 4 bits (4,64 GB) y el 98,10 % del de 8 bits (8,54 GB). Esto permite desplegar un modelo de 8B con contexto largo en equipos Apple con memoria unificada moderada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con atención de consultas agrupadas (GQA), derivado de Llama 3.1 |
| Parametros totales | 8B (modelo base); el recuento del checkpoint cuantizado no está verificado |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (modelo base) |
| Tipos de cuantizacion | 6 bits; el autor publica también variantes de 3, 4 y 8 bits |
| Idiomas soportados | Inglés, alemán, francés, italiano, portugués, hindi, español y tailandés (según la model card del modelo base); la ficha de HF marca "no disponibles" |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización de 6 bits del Llama 3.1 8B de Meta, un transformer autorregresivo denso con GQA para mejorar la escalabilidad en inferencia. El modelo original se entrenó con más de 15 billones de tokens de una mezcla de datos públicos en línea, con corte de conocimiento en diciembre de 2023, y las versiones instruct se alinearon mediante ajuste supervisado (SFT) y aprendizaje por refuerzo con retroalimentación humana (RLHF).

La aportación de Xylolabs se limita a la conversión y cuantización a MLX, sin reentrenamiento adicional documentado. El autor proporciona métricas de fidelidad frente a la referencia BF16: divergencia KL y acuerdo top-1 sobre WikiText-2, un conjunto de chat y un conjunto held-out, además de una comprobación de respuestas ("Answer check") con 6 aciertos sobre 7. No se detalla en la información disponible la técnica exacta de cuantización empleada (por ejemplo, sensibilidades por capa o ajuste de escalas), aunque el repositorio referenciado en la model card se denomina `tensix-bfp-gptq`.

## Capacidades

- Generación de texto en ocho idiomas: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés.
- Razonamiento de propósito general y conversación multi-turno en estilo asistente (versión instruct del modelo base).
- Generación de código y matemáticas, capacidades derivadas del modelo base Llama 3.1 8B.
- Soporte de contexto largo de hasta 128.000 tokens para resúmenes, análisis de documentos y conversaciones extensas.
- Ejecución nativa en Apple Silicon mediante `mlx` y `mlx-lm`.
- No se documentan en la información disponible capacidades de visión, audio, tool calling, agentes ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar diálogos multi-turno con hasta 128.000 tokens de contexto ejecutándose íntegramente en Apple Silicon con `mlx-lm`, sin depender de servicios en la nube.
- Resumen y análisis de documentos largos: informes, contratos o transcripciones que superen las decenas de miles de tokens caben en la ventana de contexto del modelo, con una huella de 6,90 GB en disco y memoria unificada.
- Generación de código en entornos de desarrollo locales: el modelo base está entrenado en texto y código y puede integrarse en asistentes de editor que requieran privacidad total de los fuentes.
- Prototipado e investigación en MLX: sirve como referencia cuantizada para comparar divergencia KL y acuerdo top-1 frente a BF16 en experimentos de compresión de modelos sobre hardware Apple.
- Traducción y redacción multilingüe: los ocho idiomas soportados permiten tareas de traducción, corrección y generación de contenido en español, francés, alemán, italiano, portugués, hindi, inglés y tailandés.
- Chatbot de atención al cliente autoalojado: al ser un checkpoint de 6,90 GB con licencia comunitaria de Llama 3.1, puede desplegarse en servidores Mac para flujos de soporte con contexto largo sin costes por token.
- Evaluación de calidad de cuantizaciones: el autor publica tablas comparativas entre 3, 4, 6 y 8 bits, lo que permite usar esta versión como punto de referencia en estudios de compromiso entre tamaño y fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad de cuantización frente a la referencia BF16 del modelo base:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 6,90 GB | 0,002927 | 97,12 % | 0,001657 | 97,94 % | 0,002140 | 97,20 % | 6/7 |
| Xylolabs MLX 8-bit | 8,54 GB | 0,000621 | 98,10 % | 0,000415 | 98,69 % | 0,000571 | 98,10 % | No disponible |
| Xylolabs MLX 4-bit | 4,64 GB | 0,038611 | 90,68 % | 0,024559 | 92,86 % | 0,027745 | 90,04 % | No disponible |
| Xylolabs MLX 3-bit | 4,164 GB | 0,129544 | 85,14 % | 0,075244 | 88,33 % | 0,102968 | 83,92 % | 6/7 |

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: el checkpoint ocupa 6,90 GB en disco; con la caché KV para contexto de 128.000 tokens la memoria requerida crece de forma significativa, por lo que se recomienda al menos 16 GB de memoria unificada y 24-32 GB para contexto largo.
- GPU recomendadas: chips de Apple Silicon (series M1, M2, M3 y M4), que son el objetivo de la librería MLX. No hay soporte documentado para GPU NVIDIA o AMD mediante este formato.
- Cabe en equipos de consumo: sí, en Mac con Apple Silicon y memoria unificada suficiente (16 GB o más para prompts cortos; 32 GB o más para contexto extenso).
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate --model Xylolabs/Llama-3.1-8B-MLX-6bit --prompt "Hello"`), servidor de inferencia de `mlx-lm` y la guía del Model Zoo de Xylolabs. La cuantización GGUF de `llama.cpp`, vLLM o TGI no es aplicable a este formato de pesos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Fidelidad (KL WikiText-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs Llama-3.1-8B-MLX-6bit | 8B | 128k | 6,90 GB | 0,002927 | Llama 3.1 Community | Hugging Face, formato MLX |
| Xylolabs Llama-3.1-8B-MLX-8bit | 8B | 128k | 8,54 GB | 0,000621 | Llama 3.1 Community | Hugging Face, formato MLX |
| Xylolabs Llama-3.1-8B-MLX-4bit | 8B | 128k | 4,64 GB | 0,038611 | Llama 3.1 Community | Hugging Face, formato MLX |
| meta-llama/Llama-3.1-8B (BF16) | 8B | 128k | No disponible en la información | Referencia | Llama 3.1 Community | Hugging Face |

La comparativa con cuantizaciones GGUF de terceros (por ejemplo, variantes Q6_K para `llama.cpp`) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce pérdida de calidad: el acuerdo top-1 en WikiText-2 baja al 97,12 % frente al 98,10 % de la variante de 8 bits, con una divergencia KL de 0,002927.
- Riesgo de alucinación inherente al modelo base Llama 3.1 8B; no se documentan mitigaciones específicas en esta conversión.
- Fecha de corte de conocimiento en diciembre de 2023: no conoce eventos posteriores sin contexto adicional.
- Los idiomas soportados proceden de la model card del modelo base; la ficha de Hugging Face del checkpoint cuantizado no los detalla y no se proporcionan evaluaciones multilingües específicas de esta cuantización.
- Licencia Llama 3.1 Community License: permite uso comercial con condiciones (entre ellas, la política de uso aceptable en `USE_POLICY.md` y obligaciones de atribución "Built with Llama"); es necesario revisar el texto completo antes de usarlo en producción.
- El checkpoint está en formato MLX: no puede cargarse con `llama.cpp`, vLLM, TGI ni otras pilas de inferencia fuera del ecosistema Apple/MLX sin una reconversión.
- El recuento de parámetros del repositorio no está verificado y no debe inferirse de él el tamaño de los pesos ni la VRAM.
- La ventana de 128.000 tokens dispara el consumo de memoria de la caché KV; en equipos con menos de 32 GB de memoria unificada conviene limitar la longitud de contexto.
- Artefacto comunitario con 432 descargas y 0 likes: no hay evidencia pública de validación independiente de las métricas del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-6bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Variante de 8 bits: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-8bit
- Variante de 4 bits: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-4bit
- Variante de 3 bits: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-3bit
- Tabla completa de benchmarks del autor: ./BENCHMARKS.md (en el propio repositorio de Hugging Face)
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.1-8b-mlx-6bit/
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Repositorio de Llama 3 de Meta: https://github.com/meta-llama/llama3
- Recetas de Llama: https://github.com/meta-llama/llama-recipes
- Artículo referenciado en las etiquetas (arXiv:2204.05149): https://arxiv.org/abs/2204.05149
