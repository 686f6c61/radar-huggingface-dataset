# odissey/Inkling-2-Mini

## Resumen

Inkling 2 Mini es un modelo multimodal de proposito general desarrollado por Thinking Machines Lab, Inc. que acepta entradas de texto e imagen y genera salidas de texto. Se trata de un transformer autoregresivo con arquitectura de bucle ("looped transformer") y capas de mezcla de expertos (MoE) dispersa, disenado para aplicaciones de desarrollo que incluyen sistemas agénticos, asistentes de codigo, chatbots y sistemas de generacion aumentada por recuperacion (RAG). Su publicacion con pesos abiertos bajo licencia Apache 2.0 lo posiciona como una opcion relevante para investigacion, ajuste fino e integracion en productos de terceros.

El modelo destaca por combinar un tamano total de 26.4B parametros con solo 3.4B parametros activos por token (5.4B efectivos por token debido a las tres pasadas por las capas bucleadas), lo que permite una inferencia relativamente ligera en hardware de consumo. Ademas, soporta una ventana de contexto de hasta 1M tokens y se distribuye en un unico checkpoint de aproximadamente 20 GB en precisiones mixtas NVFP4 y MXFP8, lo que facilita su despliegue en dispositivos como NVIDIA DGX Spark o equipos Apple Silicon con 32 GB o mas de memoria.

La relevancia actual de Inkling 2 Mini radica en su capacidad de ejecutarse en hardware local con requisitos moderados, manteniendo capacidades multimodales y de contexto largo. Su arquitectura innovadora de capas compartidas en bucle y su soporte para multiples frameworks de inferencia (SGLang, vLLM, llama.cpp, Ollama, entre otros) lo convierten en una alternativa atractiva para desarrolladores que buscan un modelo potente y eficiente sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE dispersa y bucle de capas (looped transformer) |
| Parametros totales | 26.4B |
| Parametros activos | 3.4B por token (5.4B efectivos por token debido a tres pasadas) |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | NVFP4, MXFP8; GGUF cuantizado disponible via Unsloth y llama.cpp |
| Idiomas soportados | Ingles y soporte multilingue general (no se detallan idiomas especificos) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (checkpoint unico de ~20 GB en precisiones mixtas NVFP4/MXFP8); GGUF disponible |

## Arquitectura y entrenamiento

Inkling 2 Mini es un transformer decoder-only de 24 capas con capas de feed-forward de mezcla de expertos (MoE) dispersa. La innovacion principal reside en su arquitectura de bucle: las 12 capas centrales se ejecutan tres veces con pesos compartidos, lo que resulta en 48 aplicaciones de capa por token a partir de solo 24 capas de pesos. En cada capa, cada token se enruta a 8 de 128 expertos. La atencion es un hibrido de capas locales y globales. El modelo es nativamente multimodal: las imagenes se codifican mediante un vision transformer y las entradas de imagen y texto se proyectan en un espacio oculto compartido para ser procesadas conjuntamente por el decoder.

Los datos de entrenamiento incluyen una amplia variedad de tipos de contenido, como texto, imagenes y video, provenientes de fuentes publicas, terceros, generacion interna y datos sinteticos o aumentados. El proceso de curacion incluye limpieza, procesamiento y modificacion de datasets, con pasos como deduplicacion y filtrado para eliminar datos de baja calidad o avanzar en objetivos de seguridad. No se especifica el numero exacto de tokens de entrenamiento ni si se utilizaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento general.
- Procesamiento de imagenes: acepta cualquier imagen basada en pixeles, con dimensiones optimas entre 40px y 4096px por lado.
- Capacidades multimodales: integracion conjunta de texto e imagen en un espacio oculto compartido.
- Soporte de codigo en multiples lenguajes de programacion.
- Uso en sistemas agénticos y de tool-use (segun la model card, disenado para sistemas agénticos y de uso de herramientas).
- Conversacion multi-turno e instrucciones.
- Soporte de contexto largo de hasta 1M tokens.
- Capacidades multilingues generales (ingles y otros idiomas).
- Ajuste fino y post-entrenamiento soportado mediante Miles y SkyRL.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1M tokens, lo que permite mantener historiales extensos de interaccion sin perder informacion relevante.
- Asistentes de codigo en produccion: su soporte para multiples lenguajes de programacion y su capacidad de tool calling lo hacen adecuado para integrarse en pipelines de CI/CD, generacion de codigo y revision automatizada.
- Sistemas de generacion aumentada por recuperacion (RAG): la combinacion de contexto largo y capacidades multimodales permite procesar documentos extensos que incluyan texto e imagenes, recuperando y sintetizando informacion de manera conjunta.
- Analisis de documentos con imagenes: el modelo puede extraer y razonar sobre informacion presente en capturas, diagramas o graficos, integrándola con el texto del documento para tareas de resumen o extraccion de datos.
- Agentes autonomos multi-paso: su soporte para razonamiento multi-paso y tool-use lo hace adecuado para orquestar tareas complejas que requieran planificacion y ejecucion de acciones encadenadas.
- Despliegue en entornos con recursos limitados: al caber en un unico checkpoint de ~20 GB y poder ejecutarse en Apple Silicon con 32 GB o en una NVIDIA DGX Spark, es viable para prototipado local y aplicaciones en el borde sin infraestructura en la nube.
- Fine-tuning para dominios especificos: la disponibilidad de pesos abiertos bajo Apache 2.0 y el soporte de plataformas como Tinker, Miles y SkyRL permiten adaptar el modelo a tareas verticales con datos propios.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluaciones que compara Inkling 2 Mini con Gemma 4 31B, Muse Glimmer, Qwen3.8-27B y Nemotron 3.5 Super VL. Sin embargo, los datos numericos de los benchmarks no estan completos en la informacion proporcionada (la tabla aparece truncada). No se han publicado resultados numericos detallados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20 GB para el checkpoint completo en precisiones mixtas NVFP4/MXFP8; se recomiendan 32 GB o mas de VRAM para otras GPUs y plataformas.
- GPU recomendadas: 1x NVIDIA DGX Spark; otras GPUs con 32 GB o mas de VRAM.
- Apple Silicon: dispositivos con 32 GB o mas de memoria (MacBooks, Mac minis y Studios).
- Cabe en GPU de consumo: si, en configuraciones con 32 GB o mas de VRAM (por ejemplo, GPUs de gama alta con esa capacidad); tambien en Apple Silicon con 32 GB o mas.
- Opciones de despliegue: Hugging Face, SGLang, vLLM, TokenSpeed, NVIDIA Dynamo, Unsloth (incluyendo GGUF cuantizado), llama.cpp, Llama App, Ollama y Exo Labs en Apple Silicon.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini | 26.4B totales, 3.4B activos (5.4B efectivos) | 1M tokens | Apache 2.0 | Pesos abiertos en Hugging Face |
| Gemma 4 31B | 31B (no se detalla si es MoE) | no disponible | no disponible | no disponible |
| Muse Glimmer | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-27B | 27B | no disponible | no disponible | no disponible |
| Nemotron 3.5 Super VL | no disponible | no disponible | no disponible | no disponible |

Los datos de rendimiento comparativo no estan completos en la informacion proporcionada. No se dispone de detalles sobre parametros activos, contexto o licencia de los modelos comparados mas alla de lo indicado.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan sesgos especificos en la informacion proporcionada; como modelo entrenado con datos de internet, es probable que herede sesgos presentes en dichos datos.
- Riesgo de alucinacion: no se menciona explicitamente, pero es inherente a los modelos de lenguaje generativos; se recomienda validacion en produccion.
- Limitaciones de contexto o idioma: aunque soporta hasta 1M tokens, el rendimiento en contextos extremadamente largos puede degradarse; el soporte multilingue es general pero no se especifican idiomas concretos ni niveles de calidad.
- Restricciones de licencia para uso comercial: la licencia Apache 2.0 permite uso comercial, pero existe una Model Acceptable Use Policy adicional que puede imponer restricciones adicionales.
- Caveats para produccion: el modelo se distribuye en precisiones NVFP4 y MXFP8, lo que puede requerir hardware especifico o conversiones para otros formatos; el tamano del repo es de 20.2 GB, lo que implica requisitos de almacenamiento y transferencia considerables.
- No se especifican limitaciones sobre el numero de tokens de entrenamiento ni sobre el proceso de alineacion (RLHF/DPO), lo que limita la evaluacion de su robustez en tareas de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/odissey/Inkling-2-Mini
- Modelo en Thinking Machines: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Playground: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Blog de Hugging Face: https://hf.co/blog/inkling2mini
- SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- Unsloth: https://unsloth.ai/docs/inkling-2-mini
- Llama App: https://llama.app/
- Ollama: https://ollama.com/library/inkling-2-mini
- Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
