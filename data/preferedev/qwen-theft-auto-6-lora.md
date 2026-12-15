# preferedev/qwen-theft-auto-6-lora

## Resumen

Qwen Theft Auto 6 LoRA es un adaptador LoRA de bajo rango (r=32, alfa=64) entrenado sobre el modelo base Qwen3.5-4B de Qwen, especializado en responder preguntas sobre Grand Theft Auto VI: historia, personajes, misiones, el estado ficticio de Leonida, el historial de desarrollo de 13 anos, la filtración de 2022 y la recepción tras el lanzamiento. Lo desarrolla el usuario preferedev como proyecto fan, sin afiliación con Rockstar Games ni Take-Two Interactive.

El problema que aborda es la desinformación en torno a un título con enorme volumen de rumores y filtraciones: cada ejemplo de entrenamiento está etiquetado por fiabilidad (`confirmed`, `unconfirmed`, `opinion`), de modo que el modelo distingue entre canon confirmado, filtraciones y opiniones de la comunidad en lugar de presentar todo con la misma seguridad. El repositorio ocupa 0,2 GB y contiene únicamente los pesos del adaptador, que deben aplicarse sobre Qwen3.5-4B.

Es relevante como ejemplo de ajuste fino de coste cero (LoRA en fp16 con Unsloth sobre una T4 gratuita de Colab, unas 10 horas) y de diseño de datos con etiquetado de fiabilidad, un patrón aplicable a cualquier dominio con mezcla de hechos verificados y rumores. El modelo está orientado a un único idioma, inglés, y su conocimiento está congelado en noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-4B) con adaptador LoRA de bajo rango; la model card lo etiqueta como vision-language-model |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3.5-4B tiene 4B parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF en q2_k, q4_k_m, q8_0 y f16 (repositorio GGUF separado); adaptador en fp16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA); GGUF en el repositorio derivado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alfa 64 entrenado en fp16 mediante Unsloth sobre Qwen3.5-4B, en una única GPU T4 gratuita de Colab durante aproximadamente 10 horas. No se ha reentrenado el modelo base completo: el adaptador se aplica sobre los pesos originales de Qwen3.5-4B, por lo que hereda su arquitectura transformer y sus capacidades generales, y añade conocimiento específico del dominio GTA VI.

El conjunto de datos consta de unas 15.000 pares de instrucción etiquetados por fiabilidad, construidos a partir de la wiki de GTA, cobertura de prensa y ejemplos curados a mano sobre desarrollo y reseñas. Cada ejemplo lleva una de tres etiquetas: `confirmed` (canon de wiki y material oficial, respondido de forma directa), `unconfirmed` (filtraciones, rumores y especulación, respondido con matices del tipo "según las filtraciones") y `opinion` (reseñas y comunidad, enmarcado como opinión). Esta clasificación de la fuente es la innovación técnica principal del proyecto. No se documenta el uso de RLHF, DPO ni datos de visión en el adaptador, pese a la etiqueta `vision-language-model`.

## Capacidades

- Generación de texto en inglés sobre el dominio GTA VI: historia, personajes (Jason Duval, Lucia Caminos, Tomás, Brian Heder, Cal Hampton, Real Dimez, Dre'Quan Priest), mundo (Leonida, Vice City, Leonida Keys, Port Gellhorn, Ambrosia, Grassrivers, Mount Kalaga), misiones (unas 100 misiones en 5 capítulos, incluidos Strangers & Freaks), vehículos, armas y emisoras de radio.
- Conocimiento del historial de desarrollo: 13 años de espera, retrasos, la filtración de Lapsus$ de septiembre de 2022 y la historia de los tráilers.
- Conocimiento de la recepción: reseñas, puntuaciones y reacción de la comunidad y de streamers.
- Gestión explícita de la incertidumbre: distingue entre hechos confirmados, filtraciones y opiniones, y matiza las respuestas según la etiqueta de fiabilidad de la fuente.
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Hereda del modelo base Qwen3.5-4B las capacidades generales de generación, razonamiento y código, aunque el adaptador está especializado en el dominio GTA VI.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Asistente de consulta de lore para jugadores: responde preguntas sobre personajes, localizaciones y misiones citando si el dato es canon confirmado o filtración, gracias al etiquetado de fiabilidad del conjunto de entrenamiento.
- Moderación y respuesta en comunidades de fans: integrado en un bot de Discord o foro, responde dudas frecuentes sobre GTA VI y evita propagar rumores como hechos al marcarlos como no confirmados.
- Guía de misiones y progresión: con conocimiento de unas 100 misiones en 5 capítulos, puede orientar sobre el orden de misiones, personajes implicados y contenido de Strangers & Freaks.
- Cobertura periodística y verificación: como herramienta de apoyo para redactores, separa lo confirmado de lo filtrado en un tema con abundante desinformación, aunque requiere verificación externa.
- Análisis de recepción y comunidad: resume reseñas, puntuaciones y reacciones de streamers enmarcándolas como opinión, útil para informes de tendencias.
- Despliegue local en equipos de consumo: el adaptador de 170 MB sobre un modelo de 4B y las versiones GGUF (q4_k_m, q8_0) permiten ejecutarlo en portátiles con Ollama, LM Studio o llama.cpp sin GPU de datacenter.
- Base para experimentos de ajuste fino con etiquetado de fiabilidad: el patrón de datos (confirmed/unconfirmed/opinion) es reutilizable en otros dominios con mezcla de hechos y rumores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia por el modelo base de 4B, la cuantización q4_k_m ronda los 2,5-3 GB y f16 en torno a 8 GB, pero son estimaciones no confirmadas en la model card.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA T4 (Colab gratuito). Para inferencia no se especifican GPU concretas.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 6-8 GB de VRAM en cuantizaciones GGUF bajas o medias (q2_k, q4_k_m), aunque no hay datos oficiales.
- Opciones de despliegue: transformers (ejemplo con `AutoModelForCausalLM` y `AutoTokenizer`), llama.cpp, Ollama y LM Studio mediante el repositorio GGUF `preferedev/qwen-theft-auto-6-gguf`; el adaptador LoRA se aplica sobre Qwen3.5-4B.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen Theft Auto 6 LoRA | 4B (base) + adaptador LoRA | No disponible | GTA VI con etiquetado de fiabilidad | Apache 2.0 | Hugging Face (adaptador y GGUF) |
| Qwen3.5-4B (base) | 4B | No disponible | Generalista | No disponible en la informacion | Hugging Face (unsloth/Qwen3.5-4B) |
| Bots de lore de GTA basados en LLM generalistas | Variable | Variable | GTA sin etiquetado de fiabilidad | Variable | No disponible |

La comparativa con alternativas concretas de la misma categoría (adaptadores LoRA de dominio sobre modelos de 4B) no está disponible en la información proporcionada. Frente al modelo base Qwen3.5-4B, la diferencia principal es el conocimiento específico de GTA VI y la separación explícita entre hechos confirmados, filtraciones y opiniones.

## Limitaciones y advertencias

- Conocimiento congelado en el 21 de noviembre de 2026: la cobertura de finales y contenido de late-game era escasa en el momento del entrenamiento, y el autor anuncia una regeneración.
- Las respuestas etiquetadas como filtración pueden seguir siendo incorrectas; la etiqueta indica incertidumbre, no veracidad.
- Con 4B parámetros, el modelo confabula ocasionalmente; el autor recomienda verificar en gta.wiki cualquier dato importante.
- Solo soporta inglés; no hay soporte multilingüe documentado.
- Proyecto fan sin afiliación con Rockstar Games ni Take-Two Interactive; posibles implicaciones de marca en un uso comercial, aunque la licencia declarada es Apache 2.0.
- No se documentan datos de sesgo, evaluación de seguridad ni resultados de benchmarks.
- El ejemplo de código de la model card usa el identificador `preferedev/qwen-theft-auto-6`, distinto del ID del repositorio del adaptador (`preferedev/qwen-theft-auto-6-lora`), lo que puede causar errores de carga si se copia tal cual.
- La etiqueta `vision-language-model` aparece en los tags pero no hay evidencia de capacidades de visión en el adaptador ni en el ejemplo de uso.

## Enlaces

- Repositorio del adaptador LoRA: https://huggingface.co/preferedev/qwen-theft-auto-6-lora
- Repositorio GGUF: https://huggingface.co/preferedev/qwen-theft-auto-6-gguf
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Wiki de referencia citada por el autor: https://gta.wiki
