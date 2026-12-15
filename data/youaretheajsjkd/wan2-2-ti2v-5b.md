# Youaretheajsjkd/Wan2.2-TI2V-5B

## Resumen

Wan2.2-TI2V-5B es un modelo generativo de vídeo de 5.000 millones de parámetros desarrollado por Wan-AI (Alibaba), presentado como la versión unificada de texto-a-vídeo e imagen-a-vídeo de la familia Wan2.2. Emplea una arquitectura de difusión con un VAE propio de alta compresión (ratio 16×16×4) que reduce el coste computacional y permite generar vídeo a 720p y 24 fps en una única GPU de consumo como la RTX 4090.

El modelo forma parte de la actualización de julio de 2025 de la serie Wan2.2, que introduce arquitectura Mixture-of-Experts (MoE) en los modelos A14B y 14B y amplía el dataset de entrenamiento en un 65,6 % de imágenes y un 83,2 % de vídeos respecto a Wan2.1. La variante TI2V-5B es la única de la familia que unifica generación texto-a-vídeo e imagen-a-vídeo en un solo checkpoint y está diseñada para ser una de las opciones más rápidas en 720p@24fps dentro del ecosistema open source.

La relevancia actual radica en que combina licencia Apache 2.0, integración con Diffusers y ComfyUI, y requisitos de hardware asequibles, lo que la sitúa como una alternativa abierta a modelos propietarios de generación de vídeo para investigación y aplicaciones industriales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para vídeo con VAE de alta compresión (ratio 16×16×4) |
| Parametros totales | 5B |
| Parametros activos | no disponible (no es MoE en esta variante) |
| Longitud de contexto | no disponible (modelo generativo de vídeo, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Wan2.2-TI2V-5B es un modelo de difusión para generación de vídeo que unifica las tareas texto-a-vídeo (T2V) e imagen-a-vídeo (I2V) en un único checkpoint de 5.000 millones de parámetros. Su principal innovación arquitectónica es el VAE Wan2.2, con un ratio de compresión de 16×16×4, que reduce drásticamente el coste de cómputo y permite generar vídeo a 720p y 24 fps en una sola GPU de consumo. A diferencia de las variantes A14B y 14B de la familia, que sí emplean arquitectura Mixture-of-Experts, esta variante 5B no es MoE.

El entrenamiento de la familia Wan2.2 se realizó sobre un dataset significativamente mayor que el de Wan2.1, con un 65,6 % más de imágenes y un 83,2 % más de vídeos, e incorpora datos estéticos curados con etiquetas detalladas de iluminación, composición, contraste y tono de color para permitir un control más preciso del estilo cinematográfico. No se dispone en la información proporcionada de datos concretos sobre número de tokens, composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) a 720p y 24 fps.
- Generación de vídeo a partir de una imagen (image-to-video) a 720p y 24 fps.
- Generación unificada TI2V en un único checkpoint (texto e imagen como entrada).
- Control de estética cinematográfica mediante etiquetas de iluminación, composición, contraste y tono de color.
- Generación de movimiento complejo, con mejor generalización en movimiento, semántica y estética respecto a Wan2.1.
- Soporte multilingüe de prompts en inglés y chino.
- Integración con ComfyUI y Diffusers.
- Inferencia multi-GPU disponible en el código oficial.

## Casos de uso

- Publicidad y marketing: generación de clips de producto a 720p@24fps a partir de una imagen de referencia o un prompt descriptivo, aprovechando el control de estética cinematográfica para ajustar iluminación y composición al estilo de marca.
- Prototipado rápido de vídeo en estudios creativos: los equipos pueden generar storyboards animados y previsualizaciones en una RTX 4090 sin depender de granjas de GPU, acelerando la iteración creativa.
- E-commerce: creación de vídeos demostrativos de productos a partir de una única fotografía (I2V), reduciendo el coste de producción de fichas de producto en vídeo.
- Investigación académica en generación de vídeo: el modelo sirve como baseline abierto con licencia Apache 2.0 para experimentos de difusión, evaluación de VAE de alta compresión y comparativas con modelos cerrados.
- Educación y formación: generación de vídeos explicativos cortos a partir de guiones de texto o ilustraciones, con soporte para prompts en inglés y chino.
- Contenido para redes sociales: producción automatizada de clips verticales u horizontales de 720p a 24 fps integrando el modelo en pipelines de Diffusers o ComfyUI.
- Aumento de datos sintéticos para entrenamiento de modelos de visión: generación de vídeos etiquetados con control estético para ampliar datasets de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo está diseñado para ejecutarse en una única GPU de consumo como la RTX 4090 (24 GB de VRAM).
- GPU recomendadas: RTX 4090 para inferencia en una sola tarjeta; el código oficial soporta inferencia multi-GPU para configuraciones mayores.
- Cabe en GPU de consumo: sí, según la model card, en tarjetas de gama alta como la RTX 4090.
- Opciones de despliegue: Diffusers, ComfyUI, código oficial de Wan2.2 (requiere torch >= 2.4.0). No se menciona soporte explícito de vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM, no a modelos de difusión).
- Latencia y throughput estimados: no disponibles. La model card lo describe como uno de los modelos 720p@24fps más rápidos disponibles, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Wan2.2-TI2V-5B | 5B | 720p @ 24fps, T2V+I2V | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.2-T2V-A14B | 14B (MoE) | 480p y 720p, T2V | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.2-I2V-A14B | 14B (MoE) | 480p y 720p, I2V | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.1 | no disponible | no disponible | Apache 2.0 | Hugging Face, GitHub |

La variante TI2V-5B se distingue de las A14B por ser más ligera (5B frente a 14B), unificar T2V e I2V en un solo checkpoint y estar optimizada para ejecutarse en una única GPU de consumo, mientras que las A14B emplean MoE y están orientadas a configuraciones multi-GPU. No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado con datos web y estéticos curados, es esperable un sesgo hacia estilos cinematográficos occidentales y asiáticos.
- Riesgo de alucinación: como modelo generativo de vídeo, puede producir contenido visual incoherente o no fiel al prompt; no se han publicado métricas de fidelidad.
- Limitaciones de contexto o idioma: los prompts solo están soportados en inglés y chino; no se garantiza el rendimiento en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del repositorio original de Wan-AI, ya que este repositorio (Youaretheajsjkd/Wan2.2-TI2V-5B) es una réplica con 0 descargas y 0 likes, no el repositorio oficial.
- Caveats para producción: el repositorio tiene 34,2 GB de tamaño, lo que implica requisitos de almacenamiento considerables; la fecha de creación (2026-12-14) y la ausencia de descargas sugieren que no es la fuente canónica; para producción conviene usar el repositorio oficial Wan-AI/Wan2.2-TI2V-5B.
- No se dispone de información sobre cuantización, latencia ni throughput, lo que dificulta planificar despliegues en producción.

## Enlaces

- Repositorio en Hugging Face (réplica): https://huggingface.co/Youaretheajsjkd/Wan2.2-TI2V-5B
- Repositorio oficial en Hugging Face: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Repositorio oficial en ModelScope: https://modelscope.cn/models/Wan-AI/Wan2.2-TI2V-5B
- GitHub oficial: https://github.com/Wan-Video/Wan2.2
- Informe técnico (arXiv): https://arxiv.org/abs/2503.20314
- Blog de Wan: https://wan.video/welcome
- Sitio de Wan: https://wan.video
- Organización Wan-AI en Hugging Face: https://huggingface.co/Wan-AI/
- Organización Wan-AI en ModelScope: https://modelscope.cn/organization/Wan-AI
- Discord: https://discord.gg/AKNgpMK4Yj
