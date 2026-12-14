# Vortex5/Glistening-Citrus-31B

## Resumen

Glistening-Citrus-31B es un ajuste fino (fine-tune) del modelo Glimmering-Citrus-31B, publicado por el usuario Vortex5 en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text, construido sobre la arquitectura Gemma (etiquetado como gemma4 en los metadatos del Hub), con 31.273.088.876 parámetros totales. El objetivo declarado del autor es reducir la tendencia de Gemma a emplear eufemismos en escritura NSFW y favorecer un lenguaje más directo.

El modelo está orientado a roleplay, escritura creativa, narrativa e ficción interactiva, y se distribuye bajo licencia Apache 2.0. El repositorio ocupa 62,6 GB y los pesos se publican en formato safetensors compatibles con la librería transformers. La model card no documenta datos de entrenamiento, benchmarks ni detalles sobre la composición del dataset.

La relevancia de esta ficha es acotada: se trata de un fine-tune de nicho con cero descargas y un único "like" en el momento de la consulta, sin resultados de evaluación publicados. Resulta útil para quienes buscan un modelo conversacional de 31B con capacidad de imagen a texto y sesgo hacia narrativa explícita, pero no para evaluación comparativa rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo Gemma (etiqueta gemma4 en el Hub); detalles internos no disponibles |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el repo contiene safetensors en precisión original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card indica que el modelo es un fine-tune del propio Glimmering-Citrus-31B, que a su vez se apoya en una arquitectura Gemma de 31B con capacidad image-text-to-text. El ajuste se realizó con Unsloth Studio y se dirigió específicamente a las capas `gate_proj`, `up_proj` y `down_proj`, es decir, las proyecciones de las capas MLP del transformer. No se especifica si se aplicó LoRA, QLoRA u otra técnica de parametrización eficiente, ni se detallan hiperparámetros, número de pasos o tamaño del dataset de ajuste.

No hay información sobre el volumen de tokens de entrenamiento, la composición del corpus, el uso de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal. La model card tampoco documenta el proceso de alineación del modelo base. Todo lo relativo a datos y metodología de entrenamiento debe considerarse no disponible.

## Capacidades

- Generación de texto conversacional y narrativo en formato multi-turno.
- Roleplay con personajes, diálogos y escenas encadenadas.
- Escritura creativa: ficción, descripciones, variaciones de escena.
- Storytelling: relatos cortos, tramas largas y construcción de mundo.
- Ficción interactiva: aventuras dinámicas y narrativa colaborativa.
- Procesamiento de imagen y texto (pipeline image-text-to-text), aunque la model card no detalla las capacidades de visión.
- Escritura NSFW con menor uso de eufemismos que el modelo base, según el autor.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking, audio u otras capacidades especiales: no disponibles.

## Casos de uso

- Roleplay conversacional con personajes: el modelo está ajustado para mantener personas y diálogos multi-turno, por lo que encaja en aplicaciones de chat con personajes persistentes donde se requiere coherencia de voz y estilo.
- Escritura de ficción asistida: útil para redactar borradores de relatos, descripciones y variaciones de escena, con un tono más directo que el modelo base en contenido adulto.
- Narrativa larga y worldbuilding: adecuado para desarrollar tramas, cronologías y ambientación de mundos ficticios en sesiones iterativas.
- Ficción interactiva tipo "elige tu propia aventura": permite generar ramificaciones narrativas y respuestas a las decisiones del usuario en tiempo de ejecución.
- Generación de diálogo para guiones o videojuegos: puede producir líneas de personaje y variantes de registro para prototipado rápido.
- Análisis y descripción de imágenes combinadas con texto: al ser image-text-to-text, puede emplearse para generar descripciones narrativas a partir de imágenes en flujos creativos, si bien la model card no detalla la calidad de esta capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31.273 millones de parámetros, en FP16 se requieren aproximadamente 62,5 GB solo para pesos, más overhead de activaciones y caché KV. En cuantización de 8 bits, en torno a 31-35 GB; en 4 bits, aproximadamente 16-18 GB.
- GPU recomendadas: para FP16, A100 80 GB, H100 80 GB o múltiples GPU de 40-48 GB. Para 8 bits, A100 40 GB o dos RTX 4090. Para 4 bits, una RTX 4090 (24 GB) o RTX 3090 (24 GB) puede ser suficiente para los pesos, con margen limitado para contexto largo.
- Cabe en GPU de consumo: sí, en cuantización de 4 bits en GPUs de 24 GB; en 8 bits requiere GPUs profesionales o configuraciones multi-GPU.
- Opciones de despliegue: transformers (formato nativo del repo); vLLM, llama.cpp, Ollama y TGI no están confirmados para esta arquitectura concreta en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Glistening-Citrus-31B | 31,27 B | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Glimmering-Citrus-31B (base) | no disponible | no disponible | no disponible | Hugging Face |
| Gemma 2 27B (referencia de familia) | 27 B | no disponible en esta ficha | Gemma license | Hugging Face |
| Modelos de roleplay 30B+ de la comunidad | variable | variable | variable | Hugging Face |

La comparación cuantitativa con alternativas no es posible: no hay benchmarks publicados ni datos de contexto del modelo, y el modelo base Glimmering-Citrus-31B no expone especificaciones en la información proporcionada. La comparativa con Gemma 2 27B se incluye solo como referencia de familia y tamaño, no como evaluación de rendimiento.

## Limitaciones y advertencias

- El modelo está etiquetado como `not-for-all-anchored` y `nsfw`; su uso previsto incluye contenido adulto explícito, lo que exige filtrado y control de acceso en producción.
- No hay benchmarks publicados, por lo que no puede afirmarse su calidad relativa frente a alternativas.
- No se documentan sesgos conocidos, pero al derivar de Gemma y de un fine-tune comunitario, es probable que herede sesgos del modelo base; no verificable con la información disponible.
- Riesgo de alucinación no cuantificado; en narrativa larga y roleplay es esperable, pero no hay evaluación.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe más allá de lo que herede del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el contenido NSFW puede incumplir políticas de plataformas y legislación local; la responsabilidad recae en el desplegador.
- Contexto máximo no disponible, lo que impide planificar aplicaciones con ventanas largas.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta: no hay evidencia de uso en producción ni validación comunitaria.
- El autor no documenta el proceso de entrenamiento ni los datos, lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Vortex5/Glistening-Citrus-31B
- Modelo base: https://huggingface.co/Vortex5/Glimmering-Citrus-31B
- Unsloth Studio (herramienta de fine-tune citada): https://unsloth.ai/docs/new/studio
- Perfil del colaborador citado: https://huggingface.co/UnstableLlama
