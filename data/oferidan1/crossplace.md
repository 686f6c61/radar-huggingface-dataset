# oferidan1/CrossPlace

## Resumen

CrossPlace es un modelo de reconocimiento de lugares (place recognition) cross-modal desarrollado por Ofer Idan, Dan Badur y Yoli Shavit, publicado en arXiv (2611.34877). Su objetivo es reducir la brecha de rendimiento entre el reconocimiento de lugares texto-a-imagen y el tradicional imagen-a-imagen, un problema relevante para sistemas de localización visual y geolocalización asistida por lenguaje natural.

El modelo implementa un framework CMPR (Cross-Modal Place Recognition) en dos etapas: primero recupera candidatos mediante un embedding global imagen-texto y después reordena (reranking) esos candidatos usando correspondencias finas imagen-texto. Los pesos publicados corresponden al checkpoint principal del paper, entrenado sobre el dataset GSV Cities.

Se distribuye como un repositorio de 0,9 GB con pesos en formato `.ckpt` bajo licencia CC BY 4.0. No es un modelo generativo de lenguaje, sino un modelo de visión-lenguaje especializado en recuperación y localización, por lo que sus especificaciones y casos de uso difieren de los de un LLM convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Framework CMPR en dos etapas (embedding global imagen-texto + reranking con correspondencias finas); backbone no especificado en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | `.ckpt` (checkpoint, probablemente PyTorch) |

## Arquitectura y entrenamiento

CrossPlace se plantea como un sistema de dos etapas para reconocimiento de lugares cross-modal. La primera etapa genera un embedding global que permite recuperar un conjunto de candidatos a partir de una consulta en texto; la segunda etapa aplica un reranking basado en correspondencias finas entre imagen y texto, lo que permite refinar el orden de los candidatos con información más granular que la del embedding global.

El checkpoint publicado (`cross_place.ckpt`) se entrena sobre GSV Cities. La model card no detalla el número de tokens, la composición exacta del dataset, ni si se emplearon técnicas de alineación adicionales (por ejemplo, RLHF o DPO, poco habituales en este tipo de modelos). Tampoco se especifica el backbone visual o textual utilizado ni innovaciones como decodificación especulativa, que no aplican a esta categoría de modelo.

## Capacidades

- Recuperación texto-a-imagen de lugares: dada una descripción textual, devuelve imágenes candidatas de ubicaciones.
- Reranking fino imagen-texto: refina el orden de candidatos mediante correspondencias detalladas entre modalidades.
- Localización visual cross-modal: orientada a emparejar descripciones con ubicaciones geográficas.
- Reconocimiento de lugares imagen-a-imagen (por comparación con el paradigma clásico, aunque el foco del paper es el escenario texto-a-imagen).
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, tool calling, agentes ni multilingüismo.
- No se documentan modos especiales como thinking mode, visión generativa o audio.

## Casos de uso

- Localización visual asistida por lenguaje: un usuario describe un lugar ("una plaza con una fuente y edificios de ladrillo") y el sistema recupera imágenes candidatas de GSV Cities para su verificación. Es adecuado porque el modelo está entrenado específicamente para emparejar texto e imagen a nivel de lugar.
- Búsqueda en archivos geoetiquetados: integrar CrossPlace como motor de recuperación sobre un repositorio de imágenes con metadatos para localizar ubicaciones a partir de descripciones textuales.
- Navegación asistida y accesibilidad: generar descripciones textuales de referencia y usarlas para localizar el entorno en aplicaciones de asistencia a personas con discapacidad visual.
- Verificación de geolocalización en OSINT: contrastar una descripción textual de un lugar con imágenes de referencia para tareas de verificación de ubicación.
- Reconstrucción y enriquecimiento de datasets: usar el reranking fino para etiquetar o validar pares imagen-texto en corpus de lugares.
- Investigación en visión-lenguaje: servir como baseline reproducible (pesos y código públicos) para estudiar la brecha texto-a-imagen frente a imagen-a-imagen en place recognition.
- Sistemas de realidad aumentada: anclar contenido digital a ubicaciones identificadas a partir de descripciones textuales del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper (arXiv:2611.34877) para los resultados de evaluación, pero no incluye tablas de métricas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,9 GB, lo que sugiere que el checkpoint cabe holgadamente en GPUs de consumo, pero no se especifica el consumo real en inferencia.
- GPU recomendadas: no disponible. Por el tamaño del checkpoint, es plausible su ejecución en GPUs de consumo (por ejemplo, RTX 3060 o superiores), aunque no está confirmado por el autor.
- ¿Cabe en GPU de consumo? Probablemente sí, dado el tamaño del repositorio, pero no hay confirmación oficial.
- Opciones de despliegue: el autor remite al repositorio de GitHub para instalación e inferencia; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a LLMs y no aplicables directamente a este modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparación rigurosa con alternativas de reconocimiento de lugares cross-modal.

## Limitaciones y advertencias

- Entrenado únicamente sobre GSV Cities según la model card; la generalización a otros dominios geográficos o visuales no está documentada.
- Es un modelo de recuperación/localización, no un LLM: no genera texto ni razona de forma general.
- No se documentan sesgos conocidos, pero al depender de imágenes de Street View puede heredar sesgos de cobertura geográfica y urbana del dataset.
- Riesgo de falsos positivos en la recuperación: el reranking mitiga pero no elimina errores de emparejamiento.
- Idiomas soportados no especificados; el rendimiento multilingüe en las consultas de texto es desconocido.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero conviene revisar los términos del dataset subyacente (GSV Cities) para producción.
- Formato de pesos `.ckpt` requiere cargar el modelo con el código del repositorio; no hay conversiones a safetensors o GGUF publicadas.
- Sin descargas ni likes en Hugging Face en el momento de la consulta: ecosistema de adopción aún muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/oferidan1/CrossPlace
- Paper: https://arxiv.org/abs/2611.34877
- Código: https://github.com/oferidan1/CrossPlace
- Licencia: https://github.com/oferidan1/CrossPlace/blob/main/LICENSE
