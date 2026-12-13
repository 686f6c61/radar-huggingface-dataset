# NTRanch/SkyReels-V3-R2V-14B

## Resumen

SkyReels-V3-R2V-14B es un modelo de generación de vídeo a partir de imágenes de referencia (reference-to-video, R2V) desarrollado por Skywork (Kunlun). Forma parte de la familia SkyReels V3, un marco de generación de vídeo multimodal basado en un esquema unificado de aprendizaje en contexto (in-context learning) que cubre tres capacidades: generación de vídeo multi-sujeto desde imágenes de referencia, generación guiada por audio y generación vídeo-a-vídeo. Esta variante concreta se centra en la primera de ellas.

El repositorio analizado (NTRanch/SkyReels-V3-R2V-14B) es un espejo de preservación del release oficial de Skywork, subido el 13 de diciembre de 2026 con verificación byte a byte (tamaños y SHA-256) contra la revisión `8df04fa97e062099633b366d19a6b0b2dabd5a69` del repositorio original. No contiene modificaciones de pesos ni de contenido: solo añade un aviso de espejo en el README y una línea en `.gitattributes` para permitir la subida del shard de 28,6 GB del transformer.

El modelo tiene 14.288.491.584 parámetros y un tamaño de repositorio de 51,8 GB, con pesos en formato safetensors y compatibilidad con la librería diffusers mediante `WanPipeline`. Está pensado para pipelines de image-to-video en producción creativa, y su relevancia actual radica en que ofrece generación de vídeo de 720P condicionada por referencias visuales dentro del ecosistema open source, con licencia Skywork Community que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) para vídeo, marco multimodal in-context; pipeline `WanPipeline` en diffusers |
| Parametros totales | 14.288.491.584 (14B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de difusión de vídeo; no aplica contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Skywork Community License (license: other, license_name: skywork-license) |
| Formato de pesos | safetensors |
| Tamano del repo | 51,8 GB |
| Shard principal | 28,6 GB (transformer) |
| Resolucion | 720P |
| Pipeline | image-to-video (reference-to-video) |

## Arquitectura y entrenamiento

SkyReels-V3 se construye sobre un marco de aprendizaje multimodal en contexto aplicado a un Diffusion Transformer para vídeo. La variante R2V (reference-to-video) toma una o varias imágenes de referencia y genera un vídeo coherente con los sujetos y la identidad visual de dichas referencias, soportando generación multi-sujeto. El modelo se empaqueta para diffusers como `WanPipeline`, lo que sugiere una base arquitectónica compatible con la familia Wan de modelos de vídeo.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF/DPO o fine-tuning preferencial. La model card menciona dos informes técnicos relacionados (arXiv:2601.17323 para SkyReels V3 y arXiv:2506.00830 para SkyReels-Audio), pero no se reproducen en el repositorio los hiperparámetros ni la innovación técnica concreta más allá del marco in-context unificado. La familia incluye también variantes V2V (vídeo-a-vídeo) y de extensión de vídeo, así como modelos previos (V1, A1, A2, V2) que contextualizan la evolución del proyecto.

## Capacidades

- Generación de vídeo a partir de imágenes de referencia (reference-to-video), incluyendo composición multi-sujeto.
- Generación de vídeo en resolución 720P.
- Coherencia de identidad visual respecto a las referencias proporcionadas.
- Integración con el ecosistema diffusers mediante `WanPipeline`.
- La familia V3 cubre además generación guiada por audio y vídeo-a-vídeo, aunque esta variante concreta se limita a R2V.
- Soporte de tool calling, agentes y razonamiento multi-paso: no aplica (modelo generativo de vídeo, no LLM).
- Capacidades multilingües: no disponible (no se documentan idiomas; el condicionamiento es visual).
- Modo thinking, visión o audio como entrada: no disponible para esta variante; el audio corresponde a otras variantes de la familia.

## Casos de uso

- Publicidad y marketing personalizado: generar vídeos de producto a partir de fotos de referencia del artículo, manteniendo la identidad visual del producto en todas las tomas y escenas.
- Creación de contenido para redes sociales: producir clips de 720P con personajes recurrentes a partir de una o varias imágenes de referencia, útil para series o avatares de marca consistentes.
- Previsualización de storyboards: convertir ilustraciones o concept art en secuencias de vídeo animadas para validar dirección de arte antes de la producción final.
- E-commerce con vídeo de catálogo: generar vídeos demostrativos de productos a partir de fotografías de estudio, reduciendo el coste de rodaje por referencia.
- Videojuegos y animación: crear cinemáticas o material promocional con personajes definidos por referencias visuales, manteniendo coherencia entre planos.
- Educación y formación: animar diagramas o figuras de referencia para explicar procesos, con control sobre la apariencia de los elementos mostrados.
- Prototipado rápido en estudios de animación: iterar sobre variaciones de escena a partir de una referencia fija antes de comprometer recursos de render final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 14B parámetros en precisión completa (fp16/bf16) se requieren del orden de 28 GB solo para pesos, más memoria para activaciones y el VAE de vídeo, por lo que en la práctica se necesitan GPUs de 40-80 GB para 720P sin optimizaciones.
- GPU recomendadas: A100 80GB, H100 80GB para inferencia cómoda en 720P; A100 40GB o RTX 6000 Ada podrían requerir offloading o cuantización.
- ¿Cabe en GPU de consumo? No de forma directa en precisión completa; sería necesario cuantización y/o offloading a CPU, no documentado en la información disponible.
- Opciones de despliegue: diffusers (`WanPipeline`), repositorio oficial SkyReels-V3 en GitHub; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de vídeo).
- Latencia y throughput: no disponible.
- Entorno: Python 3.12+, CUDA 12.8+ según las instrucciones del repositorio oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SkyReels-V3-R2V-14B | 14B | 720P | Reference-to-video | Skywork Community (uso comercial permitido) | Hugging Face, ModelScope, API apifree.ai |
| SkyReels-V3-V2V-14B | 14B | 720P | Video-to-video | Skywork Community | Hugging Face, ModelScope |
| SkyReels-V2-I2V-14B-720P | 14B | 720P | Image-to-video | no disponible en la informacion | Hugging Face |
| SkyReels-V2-DF-14B-720P | 14B | 720P | Vídeo autorregresivo de longitud infinita | no disponible en la informacion | Hugging Face |

No se dispone en la información proporcionada de datos de benchmarks que permitan comparar rendimiento cuantitativo con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo generativo visual, puede reproducir sesgos presentes en los datos de entrenamiento (no especificados).
- Riesgo de alucinación visual: posible deriva de identidad respecto a las referencias, artefactos en movimiento y pérdida de coherencia en escenas complejas o multi-sujeto; no se documentan tasas.
- Limitaciones de contexto o idioma: no se documentan idiomas soportados; el condicionamiento es principalmente visual.
- Restricciones de licencia: Skywork Community License permite uso comercial, pero exige conservar el texto de la licencia y la atribución en cualquier redistribución. Cualquier uso debe revisar el archivo LICENSE del repositorio.
- Este repositorio es un espejo no oficial: no está mantenido por Skywork y podría no recibir actualizaciones; para producción conviene referenciar el repositorio upstream.
- Requisitos de hardware elevados (51,8 GB de repo, shard de 28,6 GB) que dificultan el despliegue en entornos con recursos limitados.
- No se documentan procesos de moderación, filtros de seguridad ni salvaguardas específicas para contenido generado.

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/NTRanch/SkyReels-V3-R2V-14B
- Repositorio oficial upstream: https://huggingface.co/Skywork/SkyReels-V3-R2V-14B
- Repositorio GitHub oficial: https://github.com/SkyworkAI/SkyReels-V3
- Playground: https://huggingface.co/spaces/Skywork/SkyReels-V3
- Plataforma API: https://www.apifree.ai/explore
- Colección Hugging Face SkyReels V3: https://huggingface.co/collections/Skywork/skyreels-v3
- Colección ModelScope SkyReels V3: https://www.modelscope.cn/collections/Skywork/SkyReels-V3
- Informe técnico SkyReels V3: https://arxiv.org/abs/2601.17323
- Informe técnico SkyReels-Audio: https://arxiv.org/pdf/2506.00830
- Modelo SkyReels-V3-V2V-14B: https://huggingface.co/Skywork/SkyReels-V3-V2V-14B
- Modelo SkyReels-V2-I2V-14B-720P: https://huggingface.co/Skywork/SkyReels-V2-I2V-14B-720P
- Modelo SkyReels-V2-DF-14B-720P: https://huggingface.co/Skywork/SkyReels-V2-DF-14B-720P
- Proyecto SkyReels-A2: https://github.com/SkyworkAI/SkyReels-A2
- Proyecto SkyReels-A1: https://github.com/SkyworkAI/SkyReels-A1
- Proyecto SkyReels-V1: https://github.com/SkyworkAI/SkyReels-V1
