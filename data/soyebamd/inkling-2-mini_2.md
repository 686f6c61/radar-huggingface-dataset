# soyebamd/Inkling-2-Mini_2

## Resumen

Inkling 2 Mini es un modelo multimodal de propósito general desarrollado por Thinking Machines Lab que acepta entradas de texto e imagen y genera texto. Con 26.400 millones de parámetros totales y 3.400 millones activos por token, emplea una arquitectura de transformer decodificador con capas de mezcla de expertos (MoE) dispersa y un mecanismo de "looping" que reutiliza los 12 niveles centrales tres veces, logrando 48 aplicaciones de capa por token a partir de solo 24 capas de pesos. Esta innovación reduce el coste de memoria sin sacrificar profundidad efectiva.

El modelo se distribuye en un único checkpoint de aproximadamente 20 GB en precisiones mixtas NVFP4 y MXFP8, lo que lo hace desplegable en hardware de consumo como un DGX Spark o un Apple Silicon con 32 GB de memoria unificada. Soporta una ventana de contexto de hasta 1 millón de tokens y está pensado para aplicaciones agénticas, asistentes de código, chatbots y sistemas de generación aumentada por recuperación (RAG).

Su relevancia actual radica en la combinación de un tamaño contenido, capacidades multimodales nativas y una licencia Apache 2.0 permisiva, lo que facilita su integración en productos comerciales y su ajuste fino por parte de desarrolladores. La fecha de publicación indicada es noviembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decodificador con MoE dispersa y bucle de capas (looped transformer) |
| Parámetros totales | 26.400 millones (26,4 B) |
| Parámetros activos | 3,4 B base; 5,4 B efectivos por token con los tres pases |
| Longitud de contexto | Hasta 1.000.000 tokens |
| Tipos de cuantización | NVFP4 y MXFP8 (checkpoint nativo); GGUF cuantizado disponible vía Unsloth y llama.cpp |
| Idiomas soportados | Inglés y soporte multilingüe general |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); GGUF para llama.cpp/Ollama |

## Arquitectura y entrenamiento

Inkling 2 Mini es un transformer decodificador de 24 capas con capas de alimentación hacia delante de mezcla de expertos dispersa. En cada capa, cada token se enruta a 8 de 128 expertos. Las 12 capas centrales se ejecutan tres veces con pesos compartidos, de modo que el modelo aplica 48 capas por token a partir de 24 capas de pesos. La atención es híbrida, combinando capas locales y globales. El modelo es multimodal de forma nativa: las imágenes se codifican mediante un vision transformer y tanto las entradas de imagen como las de texto se proyectan a un espacio oculto compartido que el decodificador procesa conjuntamente.

Los datos de entrenamiento incluyen texto, imágenes y vídeo, procedentes de fuentes públicas de internet, repositorios accesibles, datos generados internamente y datos sintéticos o aumentados. El proceso de curación incluye limpieza, deduplicación y filtrado para eliminar contenido de baja calidad y avanzar en objetivos de seguridad. La model card no detalla el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de propósito general.
- Comprensión de imágenes: acepta imágenes de hasta 4096 px por dimensión y las procesa conjuntamente con el texto.
- Soporte de múltiples lenguajes de programación y tareas de código.
- Conversación multi-turno e instrucciones de seguimiento.
- Capacidades agénticas y de uso de herramientas (tool calling / function calling), según la model card orientada a sistemas agénticos.
- Soporte multilingüe general, con inglés como idioma principal.
- Contexto extremadamente largo de hasta 1 millón de tokens, adecuado para documentos extensos y recuperación.
- Ajuste fino disponible mediante las plataformas Tinker, Miles y SkyRL.

## Casos de uso

- Asistentes de código en producción: el modelo soporta instrucciones de programación en varios lenguajes y puede integrarse en pipelines de CI/CD para revisión automática de parches, generación de tests y explicación de errores, aprovechando su contexto largo para analizar repositorios completos.
- Sistemas RAG sobre documentación extensa: con 1 millón de tokens de contexto, puede ingerir manuales, contratos o bases de conocimiento completas sin fragmentación agresiva, reduciendo la pérdida de contexto en la recuperación.
- Atención al cliente multimodal: puede gestionar conversaciones multi-turno que incluyan capturas de pantalla o fotos de productos, combinando texto e imagen en un mismo hilo.
- Análisis de documentos con imágenes: extracción de información de facturas, informes escaneados o gráficos, ya que el modelo procesa imágenes y texto de forma conjunta.
- Agentes autónomos con uso de herramientas: su soporte de tool calling permite construir flujos multi-paso que consultan APIs, ejecutan código y razonan sobre los resultados.
- Despliegue en el borde o en local: al caber en un DGX Spark o en un Mac con 32 GB, es adecuado para prototipos y aplicaciones con requisitos de privacidad que no pueden enviar datos a la nube.
- Ajuste fino para dominios verticales: con licencia Apache 2.0 y soporte de Tinker, Miles y SkyRL, los equipos pueden adaptar el modelo a sectores como legal, sanitario o financiero.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluaciones que compara Inkling 2 Mini con Gemma 4 31B, Muse Glimmer, Qwen3.8-27B y Nemotron 3.5 Super VL. Sin embargo, en la información proporcionada la tabla aparece truncada y no se incluyen los valores numéricos de los benchmarks. Por tanto:

No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware

- Checkpoint de aproximadamente 20 GB en NVFP4 y MXFP8; se recomienda un mínimo de 32 GB de VRAM o memoria unificada para inferencia.
- GPU compatibles: 1x NVIDIA DGX Spark; otras GPU con 32 GB o más de VRAM (por ejemplo, A100, H100, RTX 4090 de 24 GB quedaría justa y requeriría cuantización adicional).
- Apple Silicon: MacBooks, Mac minis y Studios con 32 GB o más de memoria unificada.
- Frameworks de despliegue soportados: Hugging Face Transformers, SGLang, vLLM, TokenSpeed, NVIDIA Dynamo, Unsloth (incluye GGUF cuantizado), llama.cpp, Llama App; en Apple Silicon, Ollama y Exo Labs.
- Ajuste fino: Tinker, Miles y SkyRL.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini | 26,4 B totales / 5,4 B activos | 1 M tokens | Apache 2.0 | Pesos abiertos en Hugging Face, Tinker |
| Gemma 4 31B | 31 B (no confirmado) | no disponible | no disponible | no disponible |
| Muse Glimmer | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-27B | 27 B (no confirmado) | no disponible | no disponible | no disponible |
| Nemotron 3.5 Super VL | no disponible | no disponible | no disponible | no disponible |

Los modelos comparables aparecen mencionados en la tabla de evaluaciones de la model card, pero no se dispone de sus especificaciones detalladas ni de los resultados numéricos en la información proporcionada.

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos ni evaluaciones de seguridad específicas; se recomienda auditar el modelo antes de usarlo en producción.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado tasas de error en la información disponible.
- El soporte multilingüe es general, con el inglés como idioma principal; el rendimiento en otros idiomas no está cuantificado.
- Aunque la licencia es Apache 2.0, existe una Política de Uso Aceptable del modelo que puede imponer restricciones adicionales al uso comercial.
- El checkpoint nativo en NVFP4 y MXFP8 puede requerir hardware y frameworks específicos; para GPUs de consumo es necesario recurrir a cuantizaciones GGUF.
- La ventana de 1 millón de tokens puede implicar un coste computacional elevado en memoria KV; no se dispone de datos de latencia para contextos largos.
- No se especifica el número de tokens de entrenamiento ni el proceso de alineación (RLHF/DPO), lo que limita la evaluación de su calidad instruccional.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/soyebamd/Inkling-2-Mini_2
- Hugging Face (modelo original del autor): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
- Blog de Hugging Face: https://hf.co/blog/inkling2mini
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta de vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- Receta de TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- Unsloth: https://unsloth.ai/docs/inkling-2-mini
- Llama App: https://llama.app/
- Ollama: https://ollama.com/library/inkling-2-mini
- Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
