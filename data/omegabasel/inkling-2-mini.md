# omegabasel/Inkling-2-Mini

## Resumen

Inkling 2 Mini es un modelo multimodal de propósito general desarrollado por Thinking Machines Lab, Inc. que acepta entradas de texto e imagen y genera salidas de texto. Se trata de un transformer autoregresivo con arquitectura "looped" (recurrente en profundidad) y capas de mezcla de expertos (MoE) dispersa, con 26.400 millones de parámetros totales y aproximadamente 5.400 millones de parámetros activos efectivos por token. Fue publicado el 20 de noviembre de 2026 bajo licencia Apache 2.0.

El modelo está pensado para desarrolladores que construyen aplicaciones de IA: sistemas agénticos y de uso de herramientas, asistentes de código, chatbots y sistemas de generación aumentada por recuperación (RAG). Su ventana de contexto alcanza 1 millón de tokens, lo que lo sitúa en la gama alta de modelos abiertos de su tamaño.

Su relevancia actual radica en la combinación de tres factores poco habituales en modelos abiertos de esta escala: multimodalidad nativa (visión integrada mediante vision transformer), una arquitectura de capas repetidas que incrementa la capacidad efectiva sin aumentar el número de pesos, y una distribución en precisiones reducidas (NVFP4 y MXFP8) que permite ejecutarlo en hardware de consumo con 32 GB de memoria. El checkpoint ocupa aproximadamente 20 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE dispersa y capas "looped" (recurrentes en profundidad) |
| Parámetros totales | 26.400 millones (26.388.646.440 según safetensors) |
| Parámetros activos | 3.400 millones base; 5.400 millones efectivos por token (tres pasadas por las capas looped) |
| Longitud de contexto | Hasta 1.000.000 tokens |
| Tipos de cuantización | NVFP4 y MXFP8 (checkpoint nativo); versiones GGUF cuantizadas vía llama.cpp y Unsloth |
| Idiomas soportados | Inglés y soporte multilingüe general; múltiples lenguajes de programación |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (checkpoint único de ~20 GB en precisión mixta NVFP4/MXFP8); GGUF disponible por terceros |

## Arquitectura y entrenamiento

Inkling 2 Mini es un transformer decoder-only de 24 capas con capas de alimentación hacia delante de mezcla de expertos dispersa. Su rasgo distintivo es el mecanismo "looped": las 12 capas centrales se ejecutan tres veces con pesos compartidos, de modo que cada token atraviesa 48 aplicaciones de capa a partir de 24 capas de pesos. En cada capa, cada token se enruta a 8 de 128 expertos. La atención es híbrida, combinando capas locales y globales. Cada pasada adicional por las capas looped añade aproximadamente 1.000 millones de parámetros activos efectivos, lo que explica que el modelo opere con 5.400 millones de parámetros activos por token pese a tener 3.400 millones base.

El modelo es multimodal de forma nativa: las imágenes se codifican mediante un vision transformer y tanto las representaciones visuales como las textuales se proyectan a un espacio oculto compartido que el decoder procesa conjuntamente. Los datos de entrenamiento abarcan texto, imágenes y vídeo, procedentes de fuentes públicas de internet, repositorios accesibles públicamente, generación interna y datos sintéticos o aumentados. El proceso de curación incluye limpieza, deduplicación y filtrado para eliminar contenido de baja calidad y reforzar objetivos de seguridad. La model card no detalla el número de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno con instrucciones.
- Comprensión de imágenes: entrada de cualquier imagen basada en píxeles, con rendimiento óptimo entre 40 y 4096 píxeles por dimensión.
- Razonamiento y resolución de tareas de lenguaje natural de propósito general.
- Generación y comprensión de código en múltiples lenguajes de programación.
- Soporte para sistemas agénticos y de uso de herramientas (tool calling), según la orientación de uso declarada por el autor.
- Integración en pipelines de generación aumentada por recuperación (RAG).
- Capacidades multilingües generales, con inglés como idioma principal.
- Contexto largo de hasta 1 millón de tokens para documentos extensos o conversaciones prolongadas.
- Ajuste fino posterior soportado mediante las plataformas Miles y SkyRL, y acceso a fine-tuning vía Tinker.

## Casos de uso

- Asistentes de código en producción: el modelo puede integrarse en pipelines de CI/CD y entornos de desarrollo para autocompletar, revisar y explicar código en varios lenguajes, aprovechando su soporte de tool calling para invocar linters, compiladores o APIs.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con contexto largo gracias a su ventana de 1 millón de tokens, lo que permite mantener el historial completo de un cliente sin truncamiento.
- Análisis de documentos con imágenes: procesa facturas, capturas de pantalla, diagramas o formularios combinando entrada visual y textual, adecuado para extracción de datos y verificación documental.
- Sistemas RAG sobre corpus extensos: su contexto de 1 millón de tokens permite incorporar grandes volúmenes de documentación recuperada en una sola llamada, reduciendo la necesidad de fragmentación agresiva.
- Agentes autónomos multi-paso: la orientación explícita a sistemas agénticos y de uso de herramientas lo hace apto para orquestar tareas que requieren planificación, llamadas a funciones y razonamiento encadenado.
- Asistentes de accesibilidad: descripción de imágenes y respuesta a preguntas sobre contenido visual en aplicaciones de apoyo a personas con discapacidad visual.
- Despliegue en local para privacidad: al caber en equipos Apple Silicon con 32 GB o en una NVIDIA DGX Spark, permite ejecutar inferencia sin enviar datos a la nube, útil en entornos con requisitos de confidencialidad.
- Fine-tuning especializado: mediante Tinker, Miles o SkyRL, se puede adaptar a dominios concretos (legal, médico, industrial) partiendo de los pesos abiertos.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluaciones comparativa con Gemma 4 31B, Muse Glimmer, Qwen3.8-27B y Nemotron 3.5 Super VL, pero los valores numéricos de esa tabla no están disponibles en la información proporcionada (el contenido aparece truncado). No se han podido extraer resultados concretos de MMLU, HumanEval, GSM8K ni de otros benchmarks.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Checkpoint único de aproximadamente 20 GB en precisión mixta NVFP4 y MXFP8.
- VRAM recomendada: 32 GB o más para inferencia con el checkpoint nativo.
- Hardware soportado oficialmente: 1x NVIDIA DGX Spark; dispositivos Apple Silicon con 32 GB o más de memoria (MacBook, Mac mini, Mac Studio); otras GPU con 32 GB o más de VRAM.
- Cabe en GPU de consumo de gama alta con 32 GB o más (por ejemplo, tarjetas con 32 GB de VRAM); no se especifica compatibilidad con GPU de 24 GB en la información disponible.
- Frameworks de inferencia soportados: Hugging Face (transformers), SGLang, vLLM, TokenSpeed, NVIDIA NIM y Dynamo, Unsloth (incluidas versiones GGUF cuantizadas), llama.cpp (GGUF), Llama App, Ollama y Exo Labs en Apple Silicon.
- Entrenamiento y post-entrenamiento: Miles y SkyRL; fine-tuning vía Tinker.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

La model card cita como comparables Gemma 4 31B, Muse Glimmer, Qwen3.8-27B y Nemotron 3.5 Super VL, pero los datos de rendimiento de la tabla están truncados en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini | 26,4B totales / 5,4B activos efectivos | 1M tokens | Apache 2.0 | Pesos abiertos en Hugging Face; API vía Tinker |
| Gemma 4 31B | no disponible | no disponible | no disponible | no disponible |
| Muse Glimmer | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-27B | no disponible | no disponible | no disponible | no disponible |
| Nemotron 3.5 Super VL | no disponible | no disponible | no disponible | no disponible |

Los datos de parámetros, contexto, licencia y disponibilidad de los modelos comparables no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación inherente a los modelos generativos; no se documentan tasas específicas en la información disponible.
- Sesgos conocidos: no documentados explícitamente; el entrenamiento con datos de internet y sintéticos puede introducir sesgos de diversa índole.
- El idioma principal es el inglés; el soporte multilingüe se describe como "general" sin garantías por idioma.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), el autor remite a una Política de Uso Aceptable del modelo que puede imponer restricciones adicionales de uso.
- El contexto de 1 millón de tokens es amplio, pero el rendimiento en contextos extremos no está documentado en la información disponible.
- El checkpoint se distribuye en precisiones reducidas (NVFP4/MXFP8); la fidelidad numérica frente a una versión en BF16/FP16 no está documentada.
- La información de benchmarks está truncada, lo que impide verificar el rendimiento real frente a los modelos comparables citados.
- El modelo tiene pocas descargas (27) y ningún "like" en el momento de la consulta, lo que sugiere una adopción aún muy limitada y escasa validación comunitaria.
- El repositorio consultado (omegabasel/Inkling-2-Mini) es una réplica; el repositorio oficial indicado por el autor es thinkingmachines/Inkling-2-Mini.

## Enlaces

- Repositorio consultado en Hugging Face: https://huggingface.co/omegabasel/Inkling-2-Mini
- Repositorio oficial indicado por el autor: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook (GitHub): https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers (PyPI): https://pypi.org/project/tml-renderers/
- Blog de Hugging Face: https://hf.co/blog/inkling2mini
- Receta en SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta en vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- Receta en TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- NVIDIA NIM: https://catalog.ngc.nvidia.com/orgs/nim/nvidia/resources/inkling-2-mini-recipe
- NVIDIA Dynamo: https://docs.nvidia.com/dynamo/recipes/inkling-2-mini
- Unsloth: https://unsloth.ai/docs/models/inkling-2-mini
- llama.cpp (GitHub): https://github.com/ggml-org/llama.cpp
- GGUF de terceros: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Llama App: https://llama.app/
- Ollama: https://ollama.com/library/inkling-2-mini
- Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
