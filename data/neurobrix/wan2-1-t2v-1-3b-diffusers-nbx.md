# Neurobrix/Wan2.1-T2V-1.3B-Diffusers-nbx

## Resumen

Wan2.1-T2V-1.3B-Diffusers-nbx es un modelo de generacion de video texto-a-video (text-to-video) derivado del modelo Wan2.1-T2V-1.3B-Diffusers de Wan-AI, adaptado por Neurobrix para su ejecucion local mediante su propia libreria de inferencia (neurobrix) con kernels en Triton. Se trata de un fine-tuning del modelo base, empaquetado en el formato nbx propio de Neurobrix, con el objetivo de habilitar la generacion de video en hardware local sin depender de servicios en la nube.

El modelo hereda la arquitectura y el tamano del Wan2.1-T2V-1.3B (aproximadamente 1.300 millones de parametros), pensado para generar clips de video a partir de una descripcion textual. Su relevancia actual radica en que demuestra el empaquetado de un modelo de difusion para video en un formato optimizado para inferencia local con Triton, aunque el repositorio es de gran tamano (86,8 GB) y su acceso esta restringido mediante condiciones en Hugging Face.

No se dispone de informacion detallada sobre los datos de entrenamiento del fine-tuning, los idiomas soportados ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para generacion de video texto-a-video (base: Wan2.1-T2V-1.3B-Diffusers) |
| Parametros totales | ~1.3B (segun el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato nbx (libreria neurobrix); repositorio de 86,8 GB |

## Arquitectura y entrenamiento

El modelo se basa en Wan2.1-T2V-1.3B-Diffusers de Wan-AI, un modelo de difusion texto-a-video de aproximadamente 1.300 millones de parametros. Neurobrix ha realizado un fine-tuning sobre este modelo base y lo ha empaquetado en su formato nbx, orientado a la inferencia local con kernels escritos en Triton. El pipeline declarado en Hugging Face es text-to-video, lo que confirma que la tarea principal es la generacion de video a partir de texto.

No se dispone de informacion sobre el numero de tokens o frames de entrenamiento, la composicion del dataset del fine-tuning, ni si se emplearon tecnicas de RLHF, DPO u otros metodos de alineacion. Tampoco se documentan innovaciones tecnicas especificas del fine-tuning de Neurobrix mas alla del empaquetado nbx y el uso de Triton para acelerar la inferencia en local.

## Capacidades

- Generacion de video a partir de descripciones textuales (text-to-video).
- Inferencia local optimizada mediante kernels en Triton (tag `triton`).
- Empaquetado en formato nbx para la libreria neurobrix.
- Soporte multilingue: no disponible.
- Tool calling / function calling: no disponible (no es un modelo de lenguaje conversacional).
- Capacidades de agente o razonamiento multi-paso: no disponible.
- Otras capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Prototipado de clips de video a partir de prompts de texto en entornos de desarrollo local: el modelo permite generar videos cortos sin enviar datos a APIs externas, lo que resulta util para equipos que trabajan con contenido sensible o sin conectividad.
- Generacion de material de storyboard y previsualizacion creativa: guionistas y disenadores pueden obtener clips preliminares a partir de descripciones textuales para validar ideas antes de una produccion completa.
- Creacion de contenido para redes sociales y marketing: generacion de clips cortos a partir de prompts para anuncios, banners animados o publicaciones, aprovechando la licencia Apache 2.0 que permite uso comercial.
- Investigacion en generacion de video: el modelo sirve como base para experimentos academicos sobre difusion texto-a-video, fine-tuning adicional o comparativas de tecnicas de inferencia local con Triton.
- Automatizacion de contenido educativo: generacion de videos explicativos breves a partir de guiones textuales para plataformas de e-learning.
- Integracion en pipelines de creacion de contenido con control de privacidad: al ejecutarse en local, el modelo encaja en flujos donde los prompts no deben salir de la infraestructura propia, por ejemplo en sectores regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 86,8 GB, lo que sugiere pesos en precision alta (posiblemente fp32 o multiples variantes), aunque no se detalla el desglose.
- GPU recomendadas: no disponible; el uso de Triton sugiere compatibilidad con GPUs NVIDIA.
- Compatibilidad con GPU de consumo: no disponible; un modelo de 1,3B en difusion de video suele requerir VRAM considerable, pero no se confirma en la informacion proporcionada.
- Opciones de despliegue: libreria neurobrix (formato nbx); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a modelos de difusion de video).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Wan2.1-T2V-1.3B-Diffusers-nbx (este) | ~1.3B | No disponible | Apache 2.0 | Gated en Hugging Face |
| Wan-AI/Wan2.1-T2V-1.3B-Diffusers (base) | ~1.3B | No disponible | Apache 2.0 | Publico en Hugging Face |
| Otros modelos texto-a-video de ~1.3B | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base del que deriva, ya que no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- Repositorio de gran tamano (86,8 GB), lo que exige espacio en disco y ancho de banda considerables.
- Dependencia de la libreria neurobrix y del formato nbx, que limita la portabilidad frente a formatos estandar como safetensors o GGUF.
- No se documentan idiomas soportados; el comportamiento multilingue de los prompts no esta garantizado.
- No hay informacion sobre sesgos, tasas de alucinacion visual ni calidad de generacion en la informacion disponible.
- Al ser un fine-tuning de un modelo de difusion de video, la calidad y coherencia temporal de los clips no estan verificadas con benchmarks publicados.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de acceso del repositorio y las del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/Wan2.1-T2V-1.3B-Diffusers-nbx
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
- Repositorio de la libreria neurobrix: no disponible en la informacion proporcionada.
