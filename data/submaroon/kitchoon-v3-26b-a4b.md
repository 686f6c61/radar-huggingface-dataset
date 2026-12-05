# SubMaroon/Kitchoon-V3-26B-A4B

## Resumen

Kitchoon-V3-26B-A4B es un ajuste fino (fine-tune) de tipo LoRA fusionado sobre Gemma-4-26B-A4B-it-heretic-antislop, desarrollado por SubMaroon con la colaboración de Indexnusrefather. El modelo está especializado en roleplay (RP) y contenido erótico de rol (ERP), orientado al desarrollo de personajes y a un estilo de escritura neutro, pensado para su uso en frontends como SillyTavern. Se distribuye bajo licencia Apache 2.0 y solo declara soporte para inglés.

Técnicamente es un modelo de arquitectura Mixture of Experts (MoE) con aproximadamente 25.800 millones de parámetros totales (25.805.933.872 según los pesos en safetensors) y unos 4.000 millones de parámetros activos por token, de ahí el sufijo "A4B". Deriva de la familia Gemma 4 de Google y hereda el tokenizador, la torre de visión y el router originales sin modificar. La intervención del autor se limita a LoRA sobre las proyecciones de atención OV (capas 10-29) y sobre el MLP denso (capas 10-20), fusionadas a fuerza 0.5 con redondeo estocástico en bf16.

Su relevancia actual radica en dos aspectos: por un lado, demuestra una técnica de "antislop" basada en enmascarar en la función de pérdida las construcciones cliché (frases hechas, estructuras "not just X but Y", preguntas de cierre del tipo "X — or Y?", eco del usuario y eco de la ficha de personaje), en lugar de inyectar una cabeza de clasificación; por otro, conserva el modo de razonamiento (thinking) funcional del modelo base incluso con 5-7K tokens de contexto. Es un modelo de nicho, con 117 descargas y 13 likes en el momento de la consulta, y su evaluación se ha hecho sobre tarjetas de personaje propias del autor, por lo que la cobertura de validación es estrecha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) derivado de Gemma 4 |
| Parametros totales | 25.805.933.872 (~25,8B) |
| Parametros activos | ~4B (sufijo A4B; cifra exacta no disponible) |
| Longitud de contexto | 8192 tokens en entrenamiento; contexto nativo del base no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors bf16; no se listan GGUF ni otras) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 51,6 GB |
| Modelo base | Tetratype/Gemma-4-26B-A4B-it-heretic-antislop |
| Fecha de creacion | 2026-10-20 |
| Ultima actualizacion | 2026-10-25 |

## Arquitectura y entrenamiento

El modelo parte de Gemma-4-26B-A4B-it-heretic-antislop, una variante "heretic" (sin censura) y "antislop" del Gemma 4 26B-A4B instruct de Google. La arquitectura es un transformer con capas MoE: los expertos y el router se mantienen idénticos al base y el autor verificó que no se tocaron ni por nombre de módulo ni por forma de matriz. Tampoco se modifican `lm_head`, las proyecciones QK, los embeddings ni la torre de visión. El ajuste se aplica exclusivamente sobre las proyecciones OV de atención (`v_proj` + `o_proj`, capas 10-29, 36 objetivos, rango 32 / alpha 64) y sobre el MLP denso (`gate_proj` + `up_proj` + `down_proj`, capas 10-20, 33 objetivos, rango 16 / alpha 32). Ambos LoRA se entrenaron conjuntamente pero se fusionaron con fuerzas separadas, ambas a 0.5, usando redondeo estocástico en bf16 para que la fuerza fusionada coincida con la probada.

El entrenamiento usó un dataset de roleplay en inglés de aproximadamente 2.800 conversaciones multiturno construidas sobre tarjetas de personaje, con ventanas de 8192 tokens y conversaciones largas divididas en fragmentos de ese tamaño en lugar de truncadas. Se aplicó una época (754 pasos) con learning rate 2.5e-5 y scheduler coseno, y la pérdida de evaluación bajó de 4.32 a 1.41. La innovación principal es el enmascaramiento de "slop" en la pérdida: el modelo ve en contexto las frases cliché pero no recibe gradiente por reproducirlas. Se enmascararon frases hechas del stock, unos 400 n-gramas recurrentes entre personajes ("voice dropping to a", "a flicker of", "tilts her head"), construcciones del tipo "Not just X, but Y" e "It wasn't an X; it was a Y", preguntas finales de tipo "X — or Y?", la primera frase que repite las palabras del usuario y el texto copiado literalmente de la tarjeta de personaje. El dataset se limpió eliminando tarjetas con personajes menores de edad y personas reales, corrigiendo unos 640 system prompts que instruían al modelo a escribir por el usuario, recortando aleatoriamente el primer y/o último párrafo de parte de las respuestas y eliminando prefijos de nombre (`Name:`) en las réplicas.

## Capacidades

- Generación de texto para roleplay y ERP en inglés, con foco en desarrollo de personaje y estilo de escritura neutro.
- Modo de razonamiento (thinking) funcional en ambos modos, incluyendo contextos de 5-7K tokens, según el autor.
- Seguimiento fiable de reglas de formato estrictas y presets estructurados.
- Mayor uso de diálogo y voz de personaje más marcada que el base, con incorporación autónoma de personajes secundarios, hábitos y lore de la descripción.
- Reducción de cierres del tipo "X — or Y?" y de construcciones "not just X".
- Capacidades multilingües: solo inglés declarado; el resto de idiomas del base Gemma no se garantizan tras el ajuste.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.
- No se documenta explícitamente el uso de la torre de visión, aunque se conserva intacta del base.

## Casos de uso

- Roleplay conversacional en SillyTavern: el modelo está entrenado sobre tarjetas de personaje y sigue presets estructurados, por lo que encaja directamente en el flujo de trabajo de ese frontend con temperatura 0.85 y min-P 0.05.
- Sesiones largas de rol con múltiples personajes: al incorporar de forma autónoma personajes secundarios y lore de la ficha, resulta adecuado para escenas con varios interlocutores y contexto de hasta 8K tokens.
- Ficción interactiva y escritura creativa asistida: el estilo neutro y la reducción de clichés lo hacen útil para generar narrativa sin las muletillas típicas de los modelos ajustados sobre datasets ruidosos.
- Creación y prueba de tarjetas de personaje: el autor lo usa para validar sus propias fichas; sirve para comprobar si una descripción se traduce en comportamiento consistente y en voz propia.
- Generación de diálogo extenso: con respuestas de unas 400 palabras y una longitud mínima recomendada de 900 tokens, es apropiado para escenas que requieren réplicas largas y detalladas.
- Prototipado de asistentes de personaje sin censura: para equipos que necesitan un modelo permisivo con licencia Apache 2.0 y despliegue local, evita las restricciones de uso de modelos propietarios.
- Investigación sobre mitigación de "slop": el enmascaramiento selectivo en la pérdida es un caso de estudio reproducible para quienes trabajan en calidad de datos y ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta métricas internas de entrenamiento (pérdida de evaluación de 4.32 a 1.41) y observaciones cualitativas comparativas con el modelo base, sin cifras de MMLU, HumanEval, GSM8K ni evaluaciones de roleplay estandarizadas.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 52 GB solo para pesos, más caché KV y activaciones; en la práctica se necesitan del orden de 60-70 GB para contexto largo.
- Cuantización a 8 bits: unos 26 GB de pesos, viable en una RTX 4090 de 24 GB solo con cuantizaciones más agresivas o descarga parcial.
- Cuantización a 4 bits: unos 13-15 GB de pesos, cabe en GPUs de consumo de 16-24 GB (RTX 4080, 4090, 3090) siempre que exista una versión GGUF, que no se lista en el repo.
- GPUs recomendadas para bf16: A100 80 GB, H100 80 GB o dos GPUs de 40-48 GB en tensor parallelism.
- Opciones de despliegue: al ser safetensors de un modelo Gemma 4 MoE, los candidatos habituales son vLLM, TGI y transformers; llama.cpp u Ollama requerirían una conversión a GGUF que el autor no proporciona.
- Latencia y throughput estimados: no disponibles; al tener ~4B parámetros activos, el coste por token debería ser inferior al de un modelo denso de 26B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Kitchoon-V3-26B-A4B | ~25,8B totales / ~4B activos | 8192 en entrenamiento | Apache 2.0 | Roleplay/ERP, antislop | Hugging Face, safetensors |
| Tetratype/Gemma-4-26B-A4B-it-heretic-antislop (base) | ~25,8B totales / ~4B activos | no disponible | Apache 2.0 | Instruct sin censura, antislop | Hugging Face |
| Gemma 4 26B-A4B-it (original) | ~25,8B totales / ~4B activos | no disponible | Términos de Gemma | Instruct generalista | Hugging Face, Vertex AI |

La comparación cuantitativa de rendimiento entre estos tres modelos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho entrenado sobre unas 2.800 conversaciones y validado principalmente con las tarjetas del propio autor; la cobertura es estrecha y el comportamiento fuera de ese dominio no está verificado.
- Solo declara inglés; el multilingüismo del Gemma base puede haberse degradado tras el ajuste.
- Se conservan rarezas conocidas: los personajes a veces repiten las palabras del usuario en su primera línea, muchos párrafos empiezan por un nombre o "He/She" (heredado de Gemma) y el asterisco de acción (*smirk*) y la raya larga no han desaparecido del todo.
- Riesgo de alucinación no evaluado; al ser un modelo de roleplay sin censura, puede generar contenido sensible y no es adecuado para aplicaciones de atención al cliente o información factual sin salvaguardas adicionales.
- El contexto de entrenamiento es de 8192 tokens; no se documenta la ventana nativa del base ni el comportamiento más allá de ese límite.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base deriva de Gemma 4, cuyos términos originales pueden imponer condiciones adicionales que conviene revisar antes de desplegar en producción.
- No se ofrecen cuantizaciones GGUF ni versiones optimizadas, lo que limita el despliegue en hardware de consumo sin trabajo adicional de conversión.
- Contenido "uncensored" y orientado a ERP: requiere moderación propia si se expone a usuarios finales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SubMaroon/Kitchoon-V3-26B-A4B
- Modelo base: https://huggingface.co/Tetratype/Gemma-4-26B-A4B-it-heretic-antislop
- Perfil del colaborador del dataset: https://huggingface.co/Indexnusrefather
- Perfil del autor del base: https://huggingface.co/Tetratype
- Donaciones del autor: https://boosty.to/submaroon/donate
