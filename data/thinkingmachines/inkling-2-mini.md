# thinkingmachines/Inkling-2-Mini

## Resumen

Inkling 2 Mini es un modelo multimodal de propósito general desarrollado por Thinking Machines Lab, Inc., publicado el 20 de noviembre de 2026 bajo licencia Apache 2.0. Acepta entradas de texto e imagen y genera texto, y está orientado a sistemas agénticos, asistentes de código, chatbots y pipelines de generación aumentada por recuperación (RAG). Su relevancia radica en combinar un tamaño contenido (26,4B parámetros totales, 3,4B activos en configuración MoE) con una ventana de contexto de hasta 1M tokens y capacidades nativas de visión.

Arquitectónicamente es un transformer decoder-only con capas de mezcla de expertos dispersa (MoE) y una innovación estructural denominada "looped transformer": las 12 capas centrales se ejecutan tres veces con pesos compartidos, lo que produce 48 aplicaciones de capa por token a partir de 24 capas de pesos. Esto eleva los parámetros activos efectivos a aproximadamente 5,4B por token, manteniendo un coste de memoria de pesos reducido.

El modelo se distribuye como un único checkpoint de unos 20 GB en precisiones mixtas NVFP4 y MXFP8, lo que permite su ejecución en hardware local como una NVIDIA DGX Spark o equipos Apple Silicon con 32 GB o más de memoria unificada. Esta combinación de contexto largo, multimodalidad y requisitos de hardware moderados lo sitúa como una opción atractiva para despliegues en el borde y en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE dispersa y capas centrales en bucle (looped transformer); atención híbrida local/global; vision transformer para imágenes |
| Parametros totales | 26.388.646.440 (26,4B) |
| Parametros activos | 3,4B en configuración MoE; ~5,4B efectivos por token con las tres pasadas de bucle |
| Longitud de contexto | Hasta 1.000.000 tokens |
| Tipos de cuantizacion | NVFP4 y MXFP8 (checkpoint nativo); versiones GGUF cuantizadas disponibles vía Unsloth y llama.cpp; soporte 8-bit (tag modelopt) |
| Idiomas soportados | Inglés y soporte multilingüe general; múltiples lenguajes de programación |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF para llama.cpp/Ollama |

## Arquitectura y entrenamiento

Inkling 2 Mini es un transformer autoregresivo multimodal de 24 capas con capas de alimentación hacia delante de tipo MoE dispersa. En cada capa, cada token se enruta a 8 de 128 expertos. Las 12 capas centrales se ejecutan tres veces compartiendo pesos, de modo que el modelo aplica 48 capas por token a partir de 24 capas de pesos; cada pasada adicional por las capas en bucle añade aproximadamente 1,0B de parámetros activos efectivos, resultando en unos 5,4B efectivos por token. La atención es híbrida, combinando capas locales y globales. El modelo es nativamente multimodal: las imágenes se codifican mediante un vision transformer y las entradas de imagen y texto se proyectan a un espacio oculto compartido que el decoder procesa conjuntamente.

Los datos de entrenamiento incluyen texto, imágenes y vídeo, procedentes de fuentes públicas de internet, repositorios públicos, generación interna y datos sintéticos o aumentados. El proceso de curación incluye limpieza, deduplicación y filtrado para eliminar contenido de baja calidad y avanzar objetivos de seguridad. La model card no detalla el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO. El modelo se distribuye en precisiones mixtas NVFP4 y MXFP8, lo que reduce el tamaño del checkpoint a unos 20 GB.

## Capacidades

- Generación de texto y conversación multi-turno con instrucciones.
- Comprensión de imágenes (image-text-to-text) con resolución óptima por dimensión entre 40 px y 4096 px.
- Razonamiento y resolución de tareas de lenguaje natural de propósito general.
- Soporte de múltiples lenguajes de programación para asistentes de código.
- Capacidades multilingües generales, con inglés como idioma principal.
- Orientado a sistemas agénticos y de uso de herramientas (tool calling / function calling), según la model card.
- Aplicable a sistemas RAG gracias a la ventana de contexto de hasta 1M tokens.
- Ajuste fino posterior soportado mediante las plataformas Miles y SkyRL, y la plataforma Tinker de Thinking Machines.

## Casos de uso

- Asistentes de código en producción: el modelo soporta múltiples lenguajes de programación y puede integrarse en pipelines de CI/CD o en IDE para autocompletado, revisión de código y generación de tests, aprovechando su contexto largo para procesar repositorios completos.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener historiales extensos y documentación de producto en la misma ventana sin truncamiento.
- Sistemas RAG sobre documentación extensa: la ventana de 1M tokens permite incluir grandes volúmenes de documentos recuperados junto con la consulta, reduciendo la necesidad de fragmentación agresiva.
- Análisis de documentos con imágenes: al aceptar entradas de imagen y texto conjuntamente, puede procesar facturas, formularios, capturas de pantalla o diagramas junto con instrucciones textuales para extracción de datos y resumen.
- Agentes autónomos multi-paso: su orientación a tool calling y razonamiento multi-paso lo hace adecuado para orquestar flujos de trabajo que requieren llamadas a APIs y planificación.
- Despliegue en el borde y en local: con un checkpoint de ~20 GB en NVFP4/MXFP8, puede ejecutarse en una NVIDIA DGX Spark o en Apple Silicon con 32 GB o más, habilitando asistentes privados sin dependencia de la nube.
- Ajuste fino para dominios específicos: mediante Tinker, Miles o SkyRL, los desarrolladores pueden adaptar el modelo a tareas verticales (legal, sanitario, financiero) partiendo de los pesos abiertos.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluaciones que compara Inkling 2 Mini con Gemma 4 31B, Muse Glimmer, Qwen3.8-27B y Nemotron 3.5 Super VL. Sin embargo, los datos numéricos de esa tabla no están disponibles en la información proporcionada (el contenido citado se interrumpe antes de mostrar los valores).

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Checkpoint de ~20 GB en precisiones mixtas NVFP4 y MXFP8.
- VRAM/memoria recomendada: 32 GB o más.
- Hardware soportado oficialmente: 1x NVIDIA DGX Spark; dispositivos Apple Silicon con 32 GB o más de memoria unificada (MacBook, Mac mini, Mac Studio).
- Otras GPU y plataformas son posibles con 32 GB o más de VRAM recomendados.
- Opciones de despliegue: Hugging Face (transformers), SGLang, vLLM, TokenSpeed, NVIDIA NIM y Dynamo, Unsloth (incluidas versiones GGUF cuantizadas), llama.cpp (GGUF), Llama App; en Apple Silicon, Ollama y Exo Labs.
- Ajuste fino posterior: Miles y SkyRL; acceso API mediante la plataforma Tinker.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

La model card compara Inkling 2 Mini con los siguientes modelos, aunque los valores numéricos de rendimiento no están disponibles en la información proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini | 26,4B totales / 3,4B activos (~5,4B efectivos) | 1M tokens | Apache 2.0 | Pesos abiertos en Hugging Face |
| Gemma 4 31B | 31B (según denominación) | no disponible | no disponible | no disponible |
| Muse Glimmer | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-27B | 27B (según denominación) | no disponible | no disponible | no disponible |
| Nemotron 3.5 Super VL | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos específicos; al entrenarse con datos de internet, es probable que herede sesgos presentes en esas fuentes.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado tasas de alucinación en la información disponible.
- El idioma principal es el inglés; el soporte multilingüe es general pero no se especifica el nivel de calidad por idioma.
- Aunque la licencia es Apache 2.0, existe una Política de Uso Aceptable del modelo que los desarrolladores deben respetar.
- El contexto de 1M tokens puede implicar costes computacionales elevados en inferencia; no se han publicado datos de latencia o throughput.
- La información sobre el proceso de alineación (RLHF/DPO) y seguridad no está detallada en la model card.
- El modelo está fechado en noviembre de 2026; verificar la vigencia de los frameworks de despliegue recomendados.

## Enlaces

- Hugging Face: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook (GitHub): https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers (PyPI): https://pypi.org/project/tml-renderers/
- Blog de Hugging Face: https://hf.co/blog/inkling2mini
- Receta SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- Receta TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- NVIDIA NIM: https://catalog.ngc.nvidia.com/orgs/nim/nvidia/resources/inkling-2-mini-recipe
- NVIDIA Dynamo: https://docs.nvidia.com/dynamo/recipes/inkling-2-mini
- Unsloth: https://unsloth.ai/docs/models/inkling-2-mini
- llama.cpp (GitHub): https://github.com/ggml-org/llama.cpp
- GGUF en Hugging Face: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Llama App: https://llama.app/
- Ollama: https://ollama.com/library/inkling-2-mini
- Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- Política de Uso Aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
