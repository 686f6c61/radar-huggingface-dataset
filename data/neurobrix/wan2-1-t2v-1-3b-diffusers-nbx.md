# Neurobrix/Wan2.1-T2V-1.3B-Diffusers-nbx

## Resumen

Wan2.1-T2V-1.3B-Diffusers-nbx es una conversión al formato y runtime propietario de Neurobrix (extensión "nbx") del modelo de generación de vídeo texto-a-vídeo Wan2.1-T2V-1.3B-Diffusers, desarrollado originalmente por Alibaba (Wan-AI). El modelo base es un modelo de difusión de 1.300 millones de parámetros especializado en síntesis de vídeo a partir de prompts textuales, con una arquitectura DiT (Diffusion Transformer) optimizada para ejecución local.

La versión publicada por Neurobrix reempaqueta los pesos en un formato orientado a inferencia local con kernels Triton, eliminando dependencias del ecosistema Diffusers estándar y buscando despliegues más ligeros en hardware de consumo. Su relevancia radica en que democratiza la generación de vídeo texto-a-vídeo con un modelo de 1,3B parámetros bajo licencia Apache 2.0, aunque el repositorio está bajo acceso restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) del modelo base Wan2.1-T2V-1.3B, repaquetada para runtime Neurobrix con kernels Triton |
| Parametros totales | 1.300 millones (1.3B, segun el identificador del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato nbx (runtime Neurobrix); tamano del repo 28,9 GB |

## Arquitectura y entrenamiento

El modelo base Wan2.1-T2V-1.3B utiliza una arquitectura de transformador de difusión (DiT) diseñada para generación de vídeo condicionada por texto, con compresión en espacio latente mediante un autoencoder de vídeo (VAE) y un codificador de texto para los embeddings de condición. La variante publicada por Neurobrix mantiene la arquitectura y pesos del original, pero sustituye el backend de ejecución por un runtime propio basado en Triton, orientado a despliegue local.

No se dispone de información sobre la composición del dataset de entrenamiento, el número de tokens o frames procesados, ni sobre técnicas de alineación (RLHF, DPO) en la información proporcionada. La adaptación de Neurobrix es una conversión y reempaquetado, no un fine-tuning con datos nuevos, según las etiquetas de modelo base y "finetune" declaradas.

## Capacidades

- Generación de vídeo a partir de prompts textuales (pipeline text-to-video).
- Ejecución local mediante el runtime Neurobrix y kernels Triton, sin depender de la librería Diffusers estándar.
- Modelo de 1,3B parámetros optimizado para hardware de consumo.
- Se desconoce el soporte multilingüe del codificador de texto en esta ficha (idiomas no disponibles).
- No hay evidencia en la información disponible de soporte de tool calling, capacidades de agente ni modos de razonamiento extendido, al tratarse de un modelo de generación de vídeo.

## Casos de uso

- Prototipado creativo local: generación de clips de vídeo cortos a partir de descripciones textuales en un equipo con GPU de consumo, gracias a los 1,3B parámetros del modelo.
- Previsualización de storyboards: convertir descripciones de escenas en clips de referencia para equipos de animación o publicidad antes de producción completa.
- Generación de assets para redes sociales: creación de vídeos breves en pipelines automatizados bajo licencia Apache 2.0 sin costes de API.
- Investigación en difusión de vídeo: uso del modelo como baseline ligero para experimentar con prompts, seed y parámetros de muestreo en entornos sin clústeres grandes.
- Integración en herramientas de diseño: el formato nbx y el runtime Triton permiten incrustar la inferencia dentro de aplicaciones locales de edición o creación de contenido.
- Educación y demos: ejecución local para demostrar conceptos de modelos de difusión de vídeo en aulas o talleres con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 28,9 GB en pesos, por lo que se recomienda una GPU con al menos 24 GB de VRAM para cargar el modelo completo en precisión original, o menos si se aplica cuantización (tipos no documentados).
- GPU recomendadas por el fabricante del runtime: no disponible; por tamaño del modelo, una RTX 4090 (24 GB), RTX 3090 (24 GB) o A100/H100 son opciones plausibles para ejecución completa.
- Cabe en GPU de consumo: probablemente en RTX 3090/4090 (24 GB) con el modelo completo; en tarjetas de 12-16 GB sería necesaria cuantización, no documentada.
- Opciones de despliegue: runtime Neurobrix (librería "neurobrix") con kernels Triton; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI (son backends de LLM, no de difusión de vídeo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Wan2.1-T2V-1.3B-Diffusers-nbx (este) | 1,3B | No disponible | Apache 2.0 | Gated en Hugging Face, runtime nbx |
| Wan-AI/Wan2.1-T2V-1.3B-Diffusers (base) | 1,3B | No disponible | Apache 2.0 | Público en Hugging Face, librería Diffusers |
| Otros modelos T2V de ~1-2B | No disponible | No disponible | No disponible | No disponible |

La diferencia principal frente al modelo base es el runtime: Neurobrix ofrece un backend Triton propio, mientras que el original usa Diffusers. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Repositorio con acceso restringido (gated): es necesario aceptar condiciones en Hugging Face para descargar los pesos, lo que puede bloquear pipelines automáticos.
- Al ser una conversión propietaria del formato (nbx), la portabilidad a otras herramientas (Diffusers, ComfyUI, etc.) no está garantizada.
- No hay datos sobre sesgos, calidad de generación ni evaluación objetiva del modelo en esta información.
- Riesgo de alucinación visual y artefactos inherente a los modelos de difusión de vídeo, especialmente con prompts ambiguos.
- Idiomas soportados no documentados; el comportamiento con prompts en castellano no está verificado.
- Licencia Apache 2.0 permite uso comercial y modificación, pero conviene verificar las condiciones adicionales de acceso del repositorio gated.
- Tamaño del repo (28,9 GB) implica requisitos de almacenamiento y descarga significativos para despliegues locales.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/Wan2.1-T2V-1.3B-Diffusers-nbx
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
