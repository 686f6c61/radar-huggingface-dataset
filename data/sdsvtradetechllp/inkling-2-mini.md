# SDSVTradetechllp/Inkling-2-Mini

## Resumen

Inkling 2 Mini es un modelo multimodal de propósito general desarrollado por Thinking Machines Lab, Inc., publicado el 20 de noviembre de 2026 bajo licencia Apache 2.0. Acepta entradas de texto e imagen y genera salidas de texto, y está pensado para desarrolladores que construyen aplicaciones de IA: sistemas agénticos con uso de herramientas, asistentes de código, chatbots y pipelines de generación aumentada por recuperación (RAG).

Técnicamente es un transformer decodificador con capas de mezcla de expertos (MoE) dispersa y una arquitectura "looped": 24 capas de pesos, de las cuales las 12 centrales se ejecutan tres veces con pesos compartidos, lo que da 48 aplicaciones de capa por token. El modelo tiene 26,4B parámetros totales y 3,4B activos por pasada, lo que se traduce en unos 5,4B parámetros activos efectivos por token con las tres pasadas. Su ventana de contexto alcanza 1M tokens.

Su relevancia actual radica en que combina multimodalidad nativa, contexto de un millón de tokens y un tamaño que cabe en hardware local de gama alta (un solo DGX Spark, Apple Silicon con 32 GB o GPUs con 32 GB de VRAM), distribuyéndose en un único checkpoint de unos 20 GB en precisiones mixtas NVFP4 y MXFP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador con MoE dispersa y capas "looped" (24 capas, 12 centrales ejecutadas 3 veces) |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B por pasada; 5,4B activos efectivos por token (3 pasadas) |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | NVFP4 y MXFP8 (checkpoint nativo); versiones GGUF cuantizadas disponibles vía Unsloth y llama.cpp; tag 8-bit/modelopt en el repositorio de terceros |
| Idiomas soportados | Ingles y soporte multilingue general |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers); GGUF para llama.cpp/Ollama |

## Arquitectura y entrenamiento

El modelo es un transformer decodificador de 24 capas con capas de alimentación hacia delante MoE dispersas. En cada capa, cada token se enruta a 8 de 128 expertos. Las 12 capas centrales se ejecutan tres veces con pesos compartidos, de modo que el modelo aplica 48 capas por token a partir de 24 capas de pesos; cada pasada adicional por las capas looped añade aproximadamente 1,0B de parámetros activos efectivos. La atención combina capas locales y globales. Es multimodal de forma nativa: las imágenes se codifican mediante un vision transformer y las entradas de imagen y texto se proyectan a un espacio oculto compartido que procesa conjuntamente el decodificador.

Los datos de entrenamiento incluyen texto, imágenes y vídeo procedentes de fuentes públicas, de terceros, generados internamente y sintéticos o aumentados. El curado de datos incluye limpieza, deduplicación y filtrado para eliminar contenido de baja calidad y avanzar objetivos de seguridad. La model card no detalla el número de tokens de entrenamiento ni si se emplearon RLHF o DPO. El modelo se distribuye como finetune del checkpoint base thinkingmachines/Inkling-2-Mini-Base.

## Capacidades

- Generación de texto conversacional e instrucciones de propósito general.
- Comprensión de imágenes: cualquier imagen de píxeles, con rendimiento óptimo si cada dimensión está entre 40 px y 4096 px.
- Razonamiento multimodal: imagen y texto se procesan conjuntamente en el decodificador.
- Programación en múltiples lenguajes de código.
- Soporte para sistemas agénticos y uso de herramientas (la model card menciona explícitamente "agentic and tool-use systems").
- Integración en sistemas RAG gracias a la ventana de 1M tokens.
- Multilingüe: inglés y soporte multilingüe general.
- Salida exclusivamente de texto.
- Acceso vía API mediante la plataforma Tinker (inferencia y fine-tuning).

## Casos de uso

- Asistentes de código en producción: con 5,4B parámetros activos efectivos y soporte para uso de herramientas, puede integrarse en pipelines de CI/CD para revisión de código, generación de parches y explicación de errores a partir de fragmentos de repositorio que caben en su contexto de 1M tokens.
- Sistemas agénticos multi-paso: la combinación de tool calling y contexto largo permite mantener el estado de una tarea agéntica extensa (historial de llamadas, resultados de herramientas y documentos) sin truncar.
- RAG sobre corpus extensos: la ventana de 1M tokens permite insertar documentos completos o muchos fragmentos recuperados en una sola pasada, reduciendo la pérdida de contexto en la fase de recuperación.
- Atención al cliente automatizada: conversaciones multi-turno con historial largo e imágenes adjuntas (capturas, facturas, productos) procesadas de forma nativa.
- Análisis documental con imágenes: extracción de información de documentos escaneados, gráficos y tablas combinando entrada visual y texto en el mismo espacio oculto.
- Asistentes de accesibilidad: descripción de imágenes y respuesta a preguntas sobre contenido visual en aplicaciones de consumo.
- Fine-tuning por desarrolladores: al publicarse con pesos abiertos y licencia Apache 2.0, permite ajuste fino en dominios verticales mediante Tinker, Miles o SkyRL.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluaciones que compara Inkling 2 Mini con Gemma 4 31B, Muse Glimmer, Qwen3.8-27B y Nemotron 3.5 Super VL, pero los datos extraídos están truncados y no contienen los valores numéricos de las métricas. No se han podido recuperar resultados de benchmarks concretos en la información disponible.

## Requisitos de hardware

- Checkpoint único de aproximadamente 20 GB en precisiones mixtas NVFP4 y MXFP8.
- 1x NVIDIA DGX Spark como plataforma soportada.
- Apple Silicon con 32 GB o más de memoria (MacBook, Mac mini y Mac Studio).
- Otras GPUs y plataformas: se recomienda un mínimo de 32 GB de VRAM.
- Cabe en GPUs de consumo de gama alta con 32 GB o más (por ejemplo, RTX 5090 de 32 GB); no cabe en GPUs de 24 GB con el checkpoint nativo, aunque las versiones GGUF cuantizadas de Unsloth y llama.cpp pueden reducir el requisito.
- Frameworks de despliegue soportados: Hugging Face transformers, SGLang, vLLM, TokenSpeed, NVIDIA NIM y Dynamo, Unsloth (incluidas versiones GGUF cuantizadas), llama.cpp, Llama App, y en Apple Silicon Ollama y Exo Labs.
- Post-entrenamiento soportado con Miles y SkyRL.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling 2 Mini | 26,4B totales / 3,4B activos (5,4B efectivos) | 1M tokens | Apache 2.0 | Multimodal nativo, MoE con capas looped |
| Gemma 4 31B | 31B | No disponible | No disponible | Citado como referencia en las evaluaciones del autor |
| Muse Glimmer | No disponible | No disponible | No disponible | Citado como referencia en las evaluaciones del autor |
| Qwen3.8-27B | 27B | No disponible | No disponible | Citado como referencia en las evaluaciones del autor |
| Nemotron 3.5 Super VL | No disponible | No disponible | No disponible | Citado como referencia en las evaluaciones del autor |

Los modelos de la comparativa aparecen únicamente como referencias en la tabla de evaluaciones de la model card; no se dispone de sus especificaciones ni de los resultados numéricos de la comparación en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; el entrenamiento con datos de internet implica los sesgos habituales de ese origen.
- Riesgo de alucinación: no se cuantifica en la model card; como modelo generativo de texto, es susceptible de producir contenido incorrecto, especialmente en tareas factuales.
- Idiomas: el soporte multilingüe es "general", sin lista de idiomas verificada ni evaluaciones por idioma; el rendimiento fuera del inglés puede degradarse.
- Licencia: Apache 2.0 permite uso comercial, pero el autor remite a una Política de Uso Aceptable que puede imponer restricciones adicionales a nivel de producto.
- Precisión numérica: el checkpoint nativo usa NVFP4 y MXFP8, formatos que requieren hardware y software compatibles; en plataformas sin soporte habrá que recurrir a cuantizaciones GGUF de terceros, con la pérdida de calidad asociada.
- El repositorio analizado (SDSVTradetechllp/Inkling-2-Mini) es un finetune de terceros con 0 descargas y 0 likes, no el checkpoint oficial de Thinking Machines; para producción conviene partir del repositorio oficial.
- El tamaño de 20,2 GB del repositorio de terceros no debe interpretarse como indicador del número de parámetros ni del requisito de VRAM.
- No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni las técnicas de alineación (RLHF/DPO).

## Enlaces

- Repositorio analizado: https://huggingface.co/SDSVTradetechllp/Inkling-2-Mini
- Modelo oficial: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
- Blog de Hugging Face: https://hf.co/blog/inkling2mini
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta de vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- NVIDIA NIM: https://catalog.ngc.nvidia.com/orgs/nim/nvidia/resources/inkling-2-mini-recipe
- NVIDIA Dynamo: https://docs.nvidia.com/dynamo/recipes/inkling-2-mini
- Unsloth: https://unsloth.ai/docs/models/inkling-2-mini
- llama.cpp: https://github.com/ggml-org/llama.cpp
- GGUF cuantizados: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Llama App: https://llama.app/
- Ollama: https://ollama.com/library/inkling-2-mini
- Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
