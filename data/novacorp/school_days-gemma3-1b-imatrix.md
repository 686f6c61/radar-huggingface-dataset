# NovaCorp/SCHOOL_DAYS.Gemma3-1B-iMatrix

## Resumen

SCHOOL_DAYS.Gemma3-1B-iMatrix es un fine-tuning de Gemma 3 de 1B parámetros, publicado por NovaCorp el 29 de diciembre de 2026 y distribuido en formato GGUF cuantizado con iMatrix para su uso en llama.cpp. Está orientado a simulación social conversacional: drama psicológico, romance, novela visual e ficción interactiva con múltiples finales, todo ello en un único modelo de ~999,9 millones de parámetros.

El modelo se construye sobre la arquitectura Gemma 3 (transformer denso) y hereda las capacidades multilingües de la familia, con soporte declarado de español e inglés. Su propósito es actuar como motor de rol conversacional para escenarios narrativos con personajes y decisiones ramificadas, un nicho donde los modelos generalistas de 1B suelen fallar por falta de consistencia de personaje y de memoria de guion a lo largo de turnos.

Es relevante porque demuestra que es posible empaquetar un fine-tuning temático de 1B en GGUF iMatrix (repo de 3,8 GB para todas las cuantizaciones) y desplegarlo en hardware consumer, con 3.491 descargas registradas en el Hub desde su publicación. La etiqueta `not-for-all-audiences` advierte de contenido sensible, coherente con el género de drama psicológico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (fine-tuning de Gemma 3 1B) |
| Parametros totales | 999.885.952 (~1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF cuantizado con iMatrix (calibracion de importancia); niveles concretos no especificados |
| Idiomas soportados | Español (es), Inglés (en) |
| Licencia | Gemma (términos de licencia de Google) |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

La base es Gemma 3 1B, un transformer denso de aproximadamente 999,9 millones de parámetros. NovaCorp ha aplicado un fine-tuning temático orientado a rol y simulación social (tags: school-days, psychological-drama, romance, social-simulation, visual-novel, interactive-fiction, roleplay, multiple-endings). El modelo resultante se ha cuantizado con iMatrix, técnica que ajusta los niveles de cuantización según la importancia de cada tensor calibrada sobre datos representativos, lo que suele preservar mejor la calidad en modelos pequeños que la cuantización estándar.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de fine-tuning, ni si se empleó RLHF, DPO o preferencias humanas. Tampoco se especifican innovaciones técnicas adicionales más allá de la cuantización iMatrix y el formato GGUF. La model card del autor incluye únicamente contenido decorativo (HTML/CSS) y metadatos, sin detalles técnicos del proceso de entrenamiento.

## Capacidades

- Generación de texto conversacional orientada a rol e interpretación de personajes.
- Simulación social y narrativa interactiva con múltiples finales.
- Soporte de drama psicológico y romance como temática principal del fine-tuning.
- Capacidades multilingües en español e inglés (heredadas de Gemma 3).
- Formato de novela visual / ficción interactiva (turnos de diálogo, elecciones).
- Integración con llama.cpp mediante formato GGUF, con soporte de endpoints compatibles (tag `endpoints_compatible`).
- Modo de roleplay (tags `rp`, `roleplay`).
- No se declara soporte explícito de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Motores de novela visual independientes: el modelo puede gestionar los turnos de diálogo de personajes y responder a las elecciones del jugador, generando rutas ramificadas con múltiples finales sin necesidad de un guion totalmente cerrado.
- Prototipado de juegos de rol narrativos en local: al caber en hardware consumer con llama.cpp, permite iterar escenarios de drama escolar o romance en escritorio y portátil sin servidor.
- Chatbots de personaje para demo y experimentación: su etiqueta `conversational` y su orientación a `social-simulation` lo hacen adecuado para asistentes de rol con personalidad fija en entornos lúdicos.
- Generación asistida de guiones de ficción interactiva: el autor puede pedir al modelo que continúe escenas manteniendo el tono de drama psicológico, generando borradores de diálogo para revisión humana.
- Investigación sobre consistencia de personaje en modelos pequeños: sirve como caso de estudio de la cuantización iMatrix para verificar cuánta coherencia de rol conserva un modelo de 1B tras comprimirse a GGUF.
- Despliegues embebidos o sin GPU: con llama.cpp puede ejecutarse en CPU sobre dispositivos modestos, útil para prototipos de ficción interactiva en Raspberry Pi o portátiles sin GPU dedicada.
- Simulación de conversaciones con restricciones de contenido sensible: la etiqueta `not-for-all-audiences` permite explorar escenarios de drama psicológico que requieren control editorial en entornos aislados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Para un modelo de ~1B en GGUF, la estimación habitual es del orden de 1-2 GB para cuantizaciones de 4 bits a 8 bits, y en torno a 2-3 GB en FP16/BF16; estas cifras son orientativas y no proceden de la model card.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cualquier GPU con ≥4 GB de VRAM debería ser suficiente; no hay requisitos publicados para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, con alta probabilidad en cualquier tarjeta consumer reciente (RTX 3060, RTX 4060, RTX 4090, Apple Silicon), aunque no se publican confirmaciones ni configuraciones concretas.
- Opciones de despliegue: llama.cpp (librería declarada en el Hub); el formato GGUF es también compatible con Ollama y otros runners GGUF. No se menciona vLLM ni TGI.
- Latencia y throughput: no disponibles. No se ofrecen mediciones de tokens/s ni de latencia por token.
- El repositorio completo ocupa 3,8 GB, lo que sugiere múltiples archivos GGUF con distintos niveles de cuantización; se recomienda seleccionar el fichero adecuado según VRAM disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SCHOOL_DAYS.Gemma3-1B-iMatrix | ~1B | No disponible | Gemma | GGUF en Hugging Face | Fine-tuning temático de rol y simulación social |
| Gemma 3 1B (base de Google) | ~1B | No disponible en esta ficha | Gemma | Hugging Face | Modelo base generalista, sin especialización narrativa |
| Qwen2.5 1.5B Instruct | ~1.5B | No disponible en esta ficha | Apache 2.0 | Hugging Face, GGUF | Alternativa multilingüe generalista; no es un fine-tuning de rol |
| Llama 3.2 1B Instruct | ~1.2B | No disponible en esta ficha | Llama | Hugging Face, GGUF | Alternativa generalista con amplia comunidad |

No se dispone de comparativas publicadas directamente relacionadas con este fine-tuning. Las alternativas listadas son modelos base de tamaño similar que podrían servir como punto de partida para tareas de rol, pero no son especializaciones narrativas equivalentes.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al derivar de Gemma 3 hereda los sesgos del modelo base, no detallados en la información disponible.
- Riesgo de alucinación: inherente a un modelo de 1B; no hay evaluaciones publicadas de fidelidad factual. En contextos narrativos puede generar continuaciones inconsistentes con el guion.
- Limitaciones de contexto e idioma: la longitud de contexto no está publicada. Los idiomas soportados son español e inglés; no se declaran otros idiomas.
- Restricciones de licencia: la licencia Gemma impone condiciones de uso comercial (política de uso prohibido y obligaciones de atribución) que deben revisarse antes de producción.
- Contenido sensible: la etiqueta `not-for-all-audiences` indica contenido potencialmente inapropiado; conviene aplicar filtros o advertencias en despliegues públicos.
- Tamano pequeño: 1B parámetros limita la consistencia a largo plazo en conversaciones multiturno y la capacidad de razonamiento complejo.
- Despliegue: al ser GGUF con cuantización iMatrix, la salida depende del nivel de cuantización elegido; no se especifican qué niveles están presentes en el repo.
- No se ha publicado información sobre el proceso de entrenamiento, qué datos se usaron ni cómo se evaluó la calidad del fine-tuning, lo que dificulta juzgar su robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NovaCorp/SCHOOL_DAYS.Gemma3-1B-iMatrix
- Los resultados de búsqueda web proporcionados no contienen enlaces relevantes al modelo; no ha sido posible verificar la existencia de paper, blog, repositorio o demo adicionales.
