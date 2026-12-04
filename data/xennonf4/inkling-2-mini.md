# xennonf4/Inkling-2-Mini

## Resumen

Inkling 2 Mini es un modelo multimodal de propósito general desarrollado por Thinking Machines Lab, Inc. que acepta entradas de texto e imagen y genera salidas de texto. Se trata de un transformer autoregresivo con arquitectura de bucle (looped transformer) y capas de mezcla de expertos dispersa (MoE), diseñado para aplicaciones de agentes, asistentes de código, chatbots y sistemas de generación aumentada por recuperación (RAG). Su publicación bajo licencia Apache 2.0 con pesos abiertos busca facilitar la investigación, el ajuste fino y la integración en productos de terceros.

El modelo cuenta con 26.400 millones de parámetros totales y 3.400 millones de parámetros activos por token, aunque cada pasada adicional por las capas en bucle añade aproximadamente 1.000 millones de parámetros activos efectivos, alcanzando 5.400 millones de parámetros activos efectivos por token con tres pasadas. Soporta una ventana de contexto de hasta 1 millón de tokens, lo que lo posiciona como una opción relevante para tareas que requieren manejar documentos extensos o conversaciones de múltiples turnos con gran cantidad de contexto.

La relevancia actual del modelo radica en su capacidad de ejecutarse en hardware local de consumo, como un único NVIDIA DGX Spark o dispositivos Apple Silicon con 32 GB o más de memoria, gracias a su distribución en precisiones mixtas NVFP4 y MXFP8 en un checkpoint de aproximadamente 20 GB. Esto lo convierte en una alternativa atractiva para desarrolladores que necesitan un modelo multimodal competente sin depender de infraestructura en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo con bucle (looped transformer) y capas MoE dispersas |
| Parámetros totales | 26.400 millones (26,4B) |
| Parámetros activos | 3.400 millones (3,4B) base; 5.400 millones (5,4B) efectivos por token con tres pasadas |
| Longitud de contexto | Hasta 1.000.000 tokens |
| Tipos de cuantización | NVFP4 y MXFP8 (checkpoint mixto); GGUF cuantizado disponible vía Unsloth y llama.cpp |
| Idiomas soportados | Inglés y soporte multilingüe general; lenguajes de programación múltiples |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); GGUF disponible para versiones cuantizadas |

## Arquitectura y entrenamiento

Inkling 2 Mini es un transformer decoder-only de 24 capas con capas de alimentación hacia adelante de mezcla de expertos dispersa. Su innovación principal es la arquitectura en bucle: las 12 capas centrales se ejecutan tres veces con pesos compartidos, lo que resulta en 48 aplicaciones de capa por token a partir de 24 capas de pesos. En cada capa, cada token se enruta a 8 de 128 expertos. La atención es un híbrido de capas locales y globales. El modelo es nativamente multimodal: las imágenes se codifican mediante un vision transformer y las entradas de imagen y texto se proyectan a un espacio oculto compartido y se procesan conjuntamente por el decoder.

Los datos de entrenamiento incluyen una variedad amplia de tipos de contenido, como texto, imágenes y vídeo, provenientes de fuentes públicas, adquisiciones de terceros, generación interna y generación o aumentación sintética. La curación de datos incluye limpieza, procesamiento y modificación de conjuntos de datos, con pasos que varían según el tipo de dato e incluyen deduplicación y filtrado para eliminar contenido de baja calidad o para avanzar en objetivos de seguridad. No se especifica en la información disponible el número total de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento general en inglés y otros idiomas.
- Procesamiento conjunto de texto e imagen (image-text-to-text) con soporte para imágenes de cualquier tipo basado en píxeles, con dimensiones óptimas entre 40 px y 4096 px por dimensión.
- Generación de código en múltiples lenguajes de programación.
- Soporte para uso conversacional multi-turno e instrucciones.
- Capacidad para sistemas agénticos y de uso de herramientas (tool calling / function calling), según la model card.
- Soporte para sistemas de generación aumentada por recuperación (RAG).
- Ventana de contexto de hasta 1 millón de tokens para manejar documentos extensos.
- Capacidades multimodales nativas con proyección de imagen y texto a un espacio compartido.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de 1 millón de tokens, lo que permite mantener el historial completo de interacciones y documentos de referencia sin truncamiento.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar código, generar pruebas unitarias o revisar cambios en repositorios, con la ventaja de ejecutarse en hardware local para evitar enviar código propietario a servicios en la nube.
- Análisis de documentos extensos con imágenes: al aceptar entradas de imagen y texto, puede procesar informes escaneados, gráficos y tablas junto con texto para extraer conclusiones o resumir contenido, adecuado para investigación y auditoría.
- Sistemas RAG locales: su contexto de 1M tokens y su capacidad multimodal permiten construir asistentes de conocimiento que recuperan fragmentos de bases documentales y generan respuestas fundamentadas, todo ejecutándose en un DGX Spark o un Mac con 32 GB de memoria.
- Asistentes de accesibilidad: puede describir imágenes y responder preguntas sobre ellas en tiempo real, útil para aplicaciones que ayudan a personas con discapacidad visual a interpretar su entorno.
- Prototipado e investigación en ajuste fino: al estar disponible en Tinker y con soporte para Unsloth, Miles y SkyRL, investigadores pueden ajustar el modelo para tareas específicas de dominio con recursos limitados.
- Automatización de soporte técnico con imágenes: integración en sistemas de ticketing donde el usuario adjunta capturas de pantalla y el modelo diagnostica errores o sugiere soluciones combinando texto e imagen.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluaciones que compara Inkling 2 Mini con Gemma 4 31B, Muse Glimmer, Qwen3.8-27B y Nemotron 3.5 Super VL. Sin embargo, la información proporcionada se interrumpe antes de mostrar los valores numéricos de los benchmarks, por lo que no es posible presentar una tabla con resultados concretos.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint se distribuye en aproximadamente 20 GB en precisiones mixtas NVFP4 y MXFP8; se recomiendan 32 GB o más de VRAM para otros GPUs y plataformas.
- GPU recomendadas: 1x NVIDIA DGX Spark; Apple Silicon con 32 GB o más de memoria (MacBooks, Mac minis y Studios); otras GPU con 32 GB o más de VRAM.
- Cabe en GPU de consumo: sí, en dispositivos Apple Silicon con 32 GB o más y en GPUs con al menos 32 GB de VRAM; también en DGX Spark.
- Opciones de despliegue: Hugging Face (transformers), SGLang, vLLM, TokenSpeed, NVIDIA Dynamo, Unsloth (incluye GGUF cuantizado), llama.cpp (GGUF), Llama App, Ollama y Exo Labs en Apple Silicon.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

La model card menciona los siguientes modelos como comparables en la tabla de evaluaciones: Gemma 4 31B, Muse Glimmer, Qwen3.8-27B y Nemotron 3.5 Super VL. No se dispone de los datos numéricos de rendimiento ni de las especificaciones completas de estos modelos en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini | 26,4B totales / 5,4B activos efectivos | 1M tokens | Apache 2.0 | Pesos abiertos en Hugging Face, Tinker |
| Gemma 4 31B | no disponible | no disponible | no disponible | no disponible |
| Muse Glimmer | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-27B | no disponible | no disponible | no disponible | no disponible |
| Nemotron 3.5 Super VL | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan sesgos específicos en la información proporcionada; como modelo entrenado con datos de internet, es probable que herede sesgos presentes en dichos datos.
- Riesgo de alucinación: no se cuantifica en la model card; como todo modelo generativo, puede producir información incorrecta o inventada, especialmente en tareas de razonamiento complejo o con contexto muy extenso.
- Limitaciones de contexto o idioma: aunque soporta hasta 1M tokens, el rendimiento en contextos muy largos puede degradarse; el soporte multilingüe es general pero no se especifican idiomas concretos más allá del inglés.
- Restricciones de licencia para uso comercial: la licencia Apache 2.0 permite uso comercial, pero existe una Política de Uso Aceptable del modelo que los desarrolladores deben cumplir.
- Caveats para producción: el modelo se distribuye en precisiones NVFP4 y MXFP8, lo que puede requerir hardware específico o conversión para otros formatos; el tamaño del repo es de 20,2 GB, lo que implica requisitos de almacenamiento y memoria considerables para despliegue local.
- La fecha de creación del repositorio en Hugging Face (2026-11-29) es posterior a la fecha de lanzamiento indicada en la model card (20 de noviembre de 2026), lo que puede indicar una discrepancia en los metadatos.

## Enlaces

- [Hugging Face - xennonf4/Inkling-2-Mini](https://huggingface.co/xennonf4/Inkling-2-Mini)
- [Hugging Face - thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- [Playground de Tinker](https://tinker.thinkingmachines.ai/playground)
- [Tinker Cookbook](https://github.com/thinking-machines-lab/tinker-cookbook)
- [Paquete tml-renderers en PyPI](https://pypi.org/project/tml-renderers/)
- [Blog de Hugging Face sobre Inkling 2 Mini](https://hf.co/blog/inkling2mini)
- [Receta de SGLang para Inkling 2 Mini](https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini)
- [Receta de vLLM para Inkling 2 Mini](https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini)
- [TokenSpeed - receta para Inkling 2 Mini](https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini)
- [Unsloth - documentación de Inkling 2 Mini](https://unsloth.ai/docs/inkling-2-mini)
- [Llama App](https://llama.app/)
- [Ollama - biblioteca de Inkling 2 Mini](https://ollama.com/library/inkling-2-mini)
- [Miles - documentación de Inkling 2 Mini](https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini)
- [SkyRL - documentación de Inkling 2](https://docs.skyrl.ai/docs/models/inkling2)
- [Política de Uso Aceptable del modelo](https://thinkingmachines.ai/model-acceptable-use-policy/)
- [Licencia Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)
