# parasite6/pplx-decider-flash-v1.3-GGUF

## Resumen

pplx-decider-flash-v1.3-GGUF es una cuantización en formato GGUF del modelo pplx-decider-flash-v1.3, publicado originalmente por Perplexity AI (perplexity-ai/pplx-decider-flash-v1.3). El repositorio ha sido convertido y subido por el usuario parasite6 el 30 de diciembre de 2026, empleando llama.cpp build b13810 como herramienta de conversión. La pipeline declarada en el Hub es text-classification y el modelo se etiqueta como "decider" o "decision-model", lo que apunta a un modelo orientado a tareas de clasificación y toma de decisiones, si bien la información disponible no detalla el caso de uso exacto para el que fue entrenado.

El modelo base tiene 4.841.450.496 parámetros según los metadatos del Hub, lo que lo sitúa en la categoría de modelos de aproximadamente 4,8 mil millones de parámetros. El repo GGUF ocupa 19,4 GB e incluye cuatro niveles de cuantización (Q8_0, Q6_K, Q5_K_M y Q4_K_M). La licencia declarada es Apache 2.0, lo que facilita el uso comercial. No obstante, la información pública disponible sobre arquitectura, contexto, idiomas o benchmarks es muy escasa, por lo que las secciones técnicas se completan con lo que consta explícitamente y se marca el resto como no disponible.

La relevancia de esta ficha radica sobre todo en la disponibilidad de una versión GGUF de un modelo de Perplexity AI, algo que permite ejecutarlo con llama.cpp en hardware de consumo; no obstante, conviene verificar el repositorio original antes de usarlo en producción, dado que la documentación del cuantizador es mínima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (metadatos indican custom-code y pytorch; probablemente transformer, sin confirmar) |
| Parametros totales | 4.841.450.496 (~4,8 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (GGUF) |
| Idiomas soportados | No disponible (el Hub no lista idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de origen en pytorch) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base pplx-decider-flash-v1.3: los metadatos indican la etiqueta "custom-code" y librería PyTorch, y la pipeline es text-classification con etiquetas "decider" y "decision-model", además de "multimodal" y "conversational". No se especifican el tipo de bloque (transformer, MoE, híbrido), la longitud de contexto, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco hay datos sobre innovaciones técnicas (decodificación especulativa, atención lineal, etc.).

La única información técnica verificable sobre este repositorio es el proceso de cuantización: la conversión a GGUF se realizó con llama.cpp b13810, lo que implica compatibilidad con el ecosistema llama.cpp y con los formatos K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M). Para arquitectura y entrenamiento del modelo base, consúltese el repo de Perplexity AI; en esta ficha se marca todo lo no confirmado como no disponible.

## Capacidades

- Clasificación de texto: el tag de pipeline es text-classification y el modelo se identifica como "decider" / "decision-model", orientado a tareas de decisión y clasificación.
- Capacidad multimodal: la tarjeta incluye el tag "multimodal", aunque no se detalla qué modalidades concretas soporta ni si la cuantización GGUF las conserva.
- Conversación: tag "conversational", compatible con uso en chat multi-turno en teoría, aunque la longitud de contexto no está especificada.
- Tool calling / function calling: no disponible.
- Agenticidad / multi-step reasoning: no disponible (la etiqueta "decider" sugiere razonamiento de decisión, pero no está documentado).
- Capacidades multilingües: no disponible; el Hub no lista idiomas.
- Modo de pensamiento explícito, visión o audio: no disponible.

## Casos de uso

- Clasificación de tickets de soporte: dado que la pipeline declarada es text-classification y el modelo se define como "decider", se puede emplear para etiquetar entradas de texto en categorías predefinidas (prioridad, tipo de incidencia) siempre que se valide con datos propios; el modelo no documenta el esquema de etiquetas.
- Enrutamiento de decisiones en flujos conversacionales: el tag "conversational" y el carácter de "decision-model" permiten usarlo como componente de selección de acciones en un chatbot (por ejemplo, decidir si escalar a un agente humano). Requiere pruebas de calibración porque no hay benchmarks publicados.
- Filtrado previo en pipelines de moderación: uso como clasificador intermedio para descartar o marcar contenido antes de un modelo mayor, aprovechando la disponibilidad de cuantizaciones Q4_K_M para despliegues ligeros.
- Evaluación offline en investigación: la combinación de licencia Apache 2.0 y formato GGUF facilita su uso en entornos sin GPU dedicada para estudiar el comportamiento de modelos "decider" frente a clasificadores clásicos.
- Prototipado de sistemas multimodales: la etiqueta "multimodal" sugiere capacidad de procesar más de una modalidad, aunque no se detalla cuál; puede servir para experimentar con entradas mixtas, verificando antes que la cuantización GGUF conserva la parte no textual.
- Despliegue en entornos con recursos limitados: las variantes Q4_K_M y Q5_K_M permiten ejecutar el modelo con llama.cpp en CPU o GPU de consumo, útil para pruebas locales de integración de un modelo de ~4,8 B parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra oficial. Como referencia en función del tamaño del repo (19,4 GB con cuatro cuantizaciones), cada fichero GGUF concreto ocupará una fracción del total; con 4,8 B parámetros, las cuantizaciones Q4_K_M suelen situarse en el rango de 2,5–3,5 GB y las Q8_0 en el rango de 5–6 GB, aunque el tamaño exacto de cada fichero no consta en la información proporcionada.
- GPU recomendadas: no disponible (el autor no especifica). Para un modelo de ~4,8 B, GPU de 8–12 GB son candidatas razonables en cuantizaciones Q4_K_M, pero no hay confirmación del propio repo.
- Compatibilidad con GPU de consumo: probable en cuantizaciones Q4_K_M y Q5_K_M si el tamaño real del fichero es el esperado, sin confirmación oficial.
- Opciones de despliegue: llama.cpp (el autor indica conversión con llama.cpp b13810), y formatos GGUF compatibles con Ollama, LM Studio, text-generation-webui, etc. No se indican opciones como vLLM o TGI, que no soportan GGUF de forma nativa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| pplx-decider-flash-v1.3-GGUF (este) | ~4,8 B | No disponible | Apache 2.0 | Hub (parasite6) |
| pplx-decider-flash-v1.3 (original) | ~4,8 B (según base_model) | No disponible | Apache 2.0 (declarada en el base_model) | Hub (perplexity-ai) |
| Otras cuantizaciones GGUF del mismo base_model | ~4,8 B | No disponible | Apache 2.0 | No disponible (no se han identificado en la búsqueda) |

La información proporcionada no permite comparar con modelos de la misma categoría fuera del propio base_model. No se dispone de benchmarks ni de especificaciones de modelos alternativos en la información de búsqueda.

## Limitaciones y advertencias

- Documentación mínima: la model card solo describe el proceso de cuantización; no hay información sobre arquitectura, contexto, idiomas ni entrenamiento.
- Riesgo de alucinación y de etiquetas erróneas: al ser un clasificador sin benchmarks publicados, no hay garantía de calibración en categorías fuera de las de entrenamiento.
- Etiqueta "multimodal": no se aclara si la cuantización GGUF conserva las capacidades multimodales del modelo original; el formato GGUF y llama.cpp pueden no soportar todas las modalidades.
- Idiomas: no se declara ningún idioma; no asumir soporte de castellano o multilingüismo sin verificación.
- Licencia: Apache 2.0 permite uso comercial con atribución; no obstante, conviene revisar la licencia del modelo base original (perplexity-ai) por si introduce restricciones adicionales (la tarjeta la declara también Apache 2.0).
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria; el mantenedor es un usuario individual (parasite6) y no Perplexity AI, por lo que la fiabilidad de la conversión no está contrastada.
- No hay versión Q3 ni Q2 en el repo, lo que limita el despliegue en hardware muy restringido; las opciones disponibles van de Q4_K_M a Q8_0.
- Fecha de publicación (30 de diciembre de 2026) muy reciente; no hay informes de uso en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/parasite6/pplx-decider-flash-v1.3-GGUF
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- Ficheros de cuantización:
  - https://huggingface.co/parasite6/pplx-decider-flash-v1.3-GGUF/blob/main/pplx-decider-flash-v1.3-Q8_0.gguf
  - https://huggingface.co/parasite6/pplx-decider-flash-v1.3-GGUF/blob/main/pplx-decider-flash-v1.3-Q6_K.gguf
  - https://huggingface.co/parasite6/pplx-decider-flash-v1.3-GGUF/blob/main/pplx-decider-flash-v1.3-Q5_K_M.gguf
  - https://huggingface.co/parasite6/pplx-decider-flash-v1.3-GGUF/blob/main/pplx-decider-flash-v1.3-Q4_K_M.gguf
- Herramienta de conversión: llama.cpp (build b13810); no se ha encontrado enlace directo en la búsqueda.
