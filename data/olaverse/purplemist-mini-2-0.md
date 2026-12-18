# olaverse/PurpleMIST-Mini-2.0

## Resumen

PurpleMIST-Mini-2.0 es un modelo de decisión de tipo "System One" desarrollado por olaverse, construido sobre el backbone Qwen/Qwen3.5-4B-Base. No genera texto: recibe un estado (un mensaje, ticket, transcripción, recibo o captura de pantalla) junto con preguntas tipadas y devuelve, en un único forward pass, distribuciones de probabilidad calibradas para cada respuesta. Soporta tres tipos de pregunta: `choice` (elección entre opciones nombradas), `noul` (probabilidad de que una afirmación sea cierta) y `score` (nivel esperado sobre una escala ordenada).

El modelo tiene 4.539 millones de parámetros totales (aproximadamente 4,2B de texto más 0,33B del codificador de visión) y una ventana de contexto entrenada de 98.304 tokens, ampliable hasta los 262.144 del backbone. Su relevancia radica en que iguala el rendimiento de PurpleMIST-Flash-1.0 (7,9B) con la mitad de tamaño: puntúa 46,5 en el Jev Decision Index frente a 46,7 de Flash-1.0, y 0,723 zero-shot en LocalLLaMA/typed-decisions frente a 0,720. Está calibrado y evaluado en 19 idiomas, con especial énfasis en lenguas africanas (yoruba, hausa, igbo, pidgin nigeriano, suajili, amárico, somalí y zulú).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (24 capas Gated DeltaNet de atención lineal + 8 capas de atención completa) con codificador de visión y cabeza pointer |
| Parametros totales | 4.539.265.536 (≈4,2B texto + 0,33B visión) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 98.304 tokens por defecto (longitud de entrenamiento); hasta 262.144 configurables |
| Tipos de cuantizacion | No disponible (calibrado y publicado en bf16) |
| Idiomas soportados | 19 idiomas calibrados: en, yo, ha, ig, pcm, sw, am, so, zu, fr, ar, pt, es, hi, zh, de, id, ru, tr; el backbone cubre 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en bf16 (8,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base, conservando su codificador de visión y eliminando la cabeza de generación de lenguaje. El modelo de texto tiene 32 capas (24 de Gated DeltaNet con atención lineal y 8 de atención completa) con dimensión oculta de 2560. La atención de las 8 capas completas usa una máscara en dos bloques: el prefijo (cabecera, imágenes y estado) es causal y nunca ve las preguntas, de modo que se codifica igual independientemente de lo que se pregunte; cada token de pregunta ve todo el prefijo y el resto de preguntas, permitiendo leer cada pregunta junto a sus opciones. Las capas Gated DeltaNet permanecen causales.

La cabeza es un pointer head de 5,3M de parámetros: el logit de cada opción es un producto escalar entre proyecciones (2560 → 1024) de la posición de respuesta y la línea propia de la opción. El ajuste fino fue completo sobre todos los pesos del modelo de texto, con el codificador de visión congelado. Cada tipo de pregunta tiene su propia temperatura, ajustada por separado para estados de texto y de imagen sobre estados de validación de cada fuente de entrenamiento. Los datos de entrenamiento provienen de los datasets olaverse/african-typed-decisions y LocalLLaMA/typed-decisions; no se especifica el número de tokens ni la composición detallada del dataset.

## Capacidades

- Clasificación probabilística calibrada con tres tipos de pregunta: `choice` (distribución sobre opciones nombradas), `noul` (probabilidad de sí/no) y `score` (nivel esperado sobre escala ordenada).
- Procesamiento multimodal: acepta estados con una o varias imágenes, colocadas en orden; hasta 1.024 tokens por imagen por defecto (aproximadamente 1 MP a 32×32 píxeles por token).
- Contexto largo sin truncamiento: responde las 140.178 peticiones de texto del Decision Index completas, sin truncar ni rechazar; si las preguntas no caben junto al estado, se reparten en varias pasadas.
- Multilingüe con calibración verificada en 19 idiomas; la pregunta puede estar en un idioma distinto al del estado (0,937 de precisión en preguntas entre idiomas en validación).
- Buen rendimiento en lenguas africanas: 0,636 de precisión en African Typed Decisions en ocho idiomas.
- No genera texto; no dispone de tool calling ni de razonamiento multi-paso en el sentido de un LLM generativo.
- Inferencia rápida: mediana de 70 ms y media de 92 ms por petición de texto en una RTX PRO 6000.

## Casos de uso

- Enrutamiento de tickets de soporte: dado un mensaje de cliente y un conjunto de equipos o categorías como opciones `choice`, el modelo devuelve la distribución de probabilidad sobre cada equipo en una sola pasada, lo que permite aplicar umbrales de confianza y escalar automáticamente los casos ambiguos.
- Moderación y triaje de mensajes: con preguntas `noul` del tipo "¿el mensaje contiene una amenaza?" o "¿el usuario solicita un reembolso?", se obtiene una probabilidad calibrada que puede alimentar reglas de negocio sin necesidad de generar texto.
- Atención al cliente multilingüe: al estar calibrado en 19 idiomas y admitir pregunta y estado en idiomas distintos, puede clasificar conversaciones en yoruba, hausa, suajili o español con las mismas tuberías y umbrales.
- Procesamiento de documentos y recibos con imagen: el modelo lee capturas o recibos como estado multimodal y responde preguntas tipadas sobre ellos (categoría del gasto, nivel de prioridad, veracidad de una afirmación), sin OCR intermedio.
- Evaluación de calidad sobre transcripciones largas: con contexto de 98.304 tokens y reparto automático en varias pasadas, puede puntuar reuniones o llamadas completas con preguntas `score` sobre escalas ordenadas.
- Clasificación de riesgo en seguros o crédito: las probabilidades calibradas por tipo de pregunta permiten umbrales reproducibles y auditables, algo que un LLM generativo no ofrece de forma nativa.
- Enriquecimiento de datasets para entrenamiento: al devolver distribuciones en lugar de etiquetas duras, sirve para generar etiquetas suaves o detectar ejemplos ambiguos en pipelines de anotación.

## Benchmarks y rendimiento

| Benchmark | PurpleMIST-Mini-2.0 | PurpleMIST-Flash-1.0 (7,9B) | PurpleMIST-Mini-1.0 |
|---|---|---|---|
| Jev Decision Index (suite pública) | 46,5 | 46,7 | 13,1 |
| LocalLLaMA/typed-decisions (zero-shot) | 0,723 (KL 0,155, Brier 0,082) | 0,720 | 0,601 |
| Decision Index, suite de visión | 63,7 (6.º de 24 modelos ≤6B) | No disponible | No disponible |
| African Typed Decisions (8 idiomas) | 0,636 | 0,668 | 0,416 |
| Precisión en preguntas entre idiomas (validación) | 0,937 | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9-10 GB para los pesos (8,5 GB) más activaciones y caché; el modelo está calibrado en bf16 y no se documentan otras precisiones.
- GPU recomendadas: RTX PRO 6000 (referencia de las mediciones publicadas), A100, H100; cabe en GPUs de consumo con 12 GB o más en bf16 (por ejemplo RTX 3090, RTX 4090), aunque no se han publicado mediciones en esas tarjetas.
- Opciones de despliegue: la model card documenta uso con `transformers>=5.22`, `torch>=2.12` y el módulo `purplemist.py` del repositorio; opcionalmente `flash-linear-attention` y `causal-conv1d` para kernels rápidos de las capas de atención lineal. También está disponible vía API en el endpoint `POST /v1/decide` con el identificador `purplemist-mini-2.0`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 70 ms y media de 92 ms por petición de texto sobre el conjunto completo del Decision Index en una RTX PRO 6000.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Jev Decision Index | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PurpleMIST-Mini-2.0 | 4,5B | 98.304 (hasta 262.144) | 46,5 | Apache 2.0 | Hugging Face y API de Olaverse |
| PurpleMIST-Flash-1.0 | 7,9B | No disponible | 46,7 | No disponible en la información | Hugging Face |
| PurpleMIST-Mini-1.0 | No disponible | No disponible | 13,1 | No disponible en la información | Hugging Face |

No se dispone de comparativas con modelos de decisión de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto: solo puntúa opciones y afirmaciones; no es adecuado para tareas generativas.
- Fuera de los 19 idiomas calibrados, las probabilidades no están verificadas; la model card recomienda ajustar los umbrales sobre datos propios antes de usarlo en producción.
- El entrenamiento usó una sola imagen por estado; aunque admite varias imágenes colocadas en orden, no se entrenó para compararlas entre sí.
- La calibración depende de la temperatura por tipo de pregunta y del formato (texto o imagen); usarlo en precisiones distintas de bf16 puede degradar la calibración.
- Si un estado no cabe ni con el reparto en varias pasadas, el modelo lo rechaza en lugar de truncarlo; los pipelines deben manejar ese caso.
- No se documentan sesgos específicos ni tasas de alucinación; al tratarse de un clasificador calibrado, el riesgo principal es la confianza mal calibrada en dominios fuera de la distribución de entrenamiento.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- Requiere versiones recientes de dependencias (`transformers>=5.22`, `torch>=2.12`), lo que puede complicar la integración en entornos con versiones fijadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/PurpleMIST-Mini-2.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- PurpleMIST-Flash-1.0: https://huggingface.co/olaverse/PurpleMIST-Flash-1.0
- Dataset African Typed Decisions: https://huggingface.co/datasets/olaverse/african-typed-decisions
- Dataset LocalLLaMA/typed-decisions: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Jev Decision Index (Space): https://huggingface.co/spaces/multimodalart/jev-decision-index
- Consola de desarrolladores de Olaverse: https://console.olaverselab.com
- Documentación de la API: https://docs.olaverselab.com/api/decisions/
