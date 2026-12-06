# olaverse/PurpleMIST-Mini-2.0

## Resumen

PurpleMIST-Mini-2.0 es un modelo de decisión ("System One") desarrollado por olaverse que lee texto e imágenes y devuelve distribuciones de probabilidad calibradas para preguntas tipadas, en un único forward pass. No genera texto libre: puntúa opciones. Se construye sobre el backbone Qwen/Qwen3.5-4B-Base (sin su cabeza de lenguaje) y añade una cabeza pointer de 5,3 millones de parámetros que calcula el logit de cada opción como producto escalar entre proyecciones del token de respuesta y la línea de la opción.

El modelo resuelve un problema concreto: clasificación y decisión probabilística con umbrales fiables en producción. En lugar de pedir a un LLM que "elija" y parsear su salida, PurpleMIST devuelve directamente `{"choice": key, "probabilities": {key: p}}`, con temperaturas ajustadas por tipo de pregunta y por modalidad (texto o imagen) sobre estados de validación. Soporta tres tipos de pregunta: `choice` (opciones nombradas), `noul` (probabilidad de sí para un enunciado) y `score` (niveles ordenados).

Es relevante por su combinación de tamaño contenido (4,5B parámetros, 8,5 GB en bf16), contexto largo sin truncado (98.304 tokens por defecto, hasta 262.144), soporte multimodal (varias imágenes por estado), calibración explícita y cobertura evaluada en 19 idiomas, con especial énfasis en lenguas africanas (yoruba, hausa, igbo, pidgin nigeriano, suajili, amárico, somalí, zulú). La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida sobre Qwen3.5: 32 capas (24 Gated DeltaNet de atención lineal + 8 de atención completa), hidden size 2560, más encoder de visión; cabeza pointer de decisión |
| Parámetros totales | 4.539.265.536 (4,5B): ~4,2B texto + 0,33B visión + 5,3M cabeza |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 98.304 tokens por defecto (longitud de entrenamiento); hasta 262.144 configurable; sin truncado (divide en varias pasadas) |
| Tipos de cuantización | No disponible (entrenado y calibrado en bf16; se recomienda ejecutar en bf16) |
| Idiomas soportados | 19 evaluados: en, yo, ha, ig, pcm, sw, am, so, zu, fr, ar, pt, es, hi, zh, de, id, ru, tr; el backbone cubre 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, 8,5 GB) |

## Arquitectura y entrenamiento

El backbone es Qwen3.5-4B-Base con su encoder de visión pero sin la cabeza de lenguaje. Las 32 capas combinan 24 capas de Gated DeltaNet (atención lineal) con 8 capas de atención completa. Sobre las capas de atención completa se aplica una máscara de dos bloques: el prefijo (cabecera, imágenes y estado) es causal y nunca ve las preguntas, de modo que se codifica igual independientemente de lo que se pregunte; cada token de pregunta ve todo el prefijo y el resto de preguntas, permitiendo leer una pregunta junto a sus opciones. Las capas Gated DeltaNet permanecen causales.

La cabeza es un pointer head: el logit de cada opción es un producto escalar escalado entre proyecciones (2560 → 1024) de la posición de respuesta y la línea propia de la opción, con 5,3M de parámetros. El ajuste fino fue completo sobre todos los pesos del modelo de texto, con el encoder de visión congelado. Los datos de entrenamiento provienen de los datasets olaverse/african-typed-decisions y LocalLLaMA/typed-decisions, con estados de hasta 98.304 tokens y una imagen por estado. La calibración usa una temperatura por tipo de pregunta, ajustada por separado para estados de texto e imagen sobre estados de validación de cada fuente de entrenamiento. No se documenta en la información disponible el número total de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Decisión probabilística tipada: preguntas `choice` (opciones con clave y descripción), `noul` (probabilidad de sí) y `score` (niveles ordenados, devuelve nivel esperado y distribución).
- Procesamiento de estados multimodales: mensajes, tickets, registros, transcripciones, recibos o capturas de pantalla, con varias imágenes por estado colocadas en orden.
- Contexto largo sin truncado: responde el 100% de las peticiones dividiendo preguntas en varias pasadas cuando no caben junto al estado.
- Multilingüismo: evaluado y calibrado en 19 idiomas; soporta preguntas en un idioma distinto al del estado (0,937 de precisión en preguntas cruzadas de validación).
- Cobertura reforzada de lenguas africanas: yoruba, hausa, igbo, pidgin nigeriano, suajili, amárico, somalí y zulú.
- Calibración por tipo de pregunta y modalidad, apta para fijar umbrales de decisión.
- Baja latencia: mediana de 70 ms y media de 92 ms por petición de texto en una RTX PRO 6000.
- Integración vía API (endpoint `POST /v1/decide`, modelo `purplemist-mini-2.0`) y ejecución local con la clase `Decider` de transformers.
- No genera texto libre ni mantiene conversaciones: es un modelo de puntuación, no un chatbot.

## Casos de uso

- Enrutado de tickets de soporte: se define una pregunta `choice` con equipos como opciones y el modelo devuelve la distribución de probabilidad por equipo; el umbral de confianza permite derivar a revisión humana los casos ambiguos.
- Moderación y triaje de mensajes: con preguntas `noul` ("¿este mensaje contiene una amenaza?") se obtiene una probabilidad calibrada que se compara con un umbral operativo, sin necesidad de parsear texto generado.
- Verificación de recibos y capturas: se envía la imagen como estado y se pregunta por categoría de gasto (`choice`) o por nivel de riesgo (`score`), aprovechando el encoder de visión y la calibración específica para imágenes.
- Clasificación de transcripciones de atención al cliente: estados largos de hasta 98.304 tokens permiten analizar conversaciones completas sin truncar y extraer intención, sentimiento por niveles o necesidad de escalado.
- Procesamiento de formularios y registros estructurados en varios idiomas: con la cobertura de 19 idiomas y preguntas cruzadas entre idioma del estado y de la pregunta, útil para operaciones multinacionales en África, Europa y Asia.
- Priorización de colas en back office: preguntas `score` sobre urgencia o complejidad devuelven un nivel esperado y su distribución, lo que permite ordenar casos por valor esperado.
- Señal de confianza para pipelines de LLM: usar PurpleMIST como verificador barato (70 ms de mediana) que decide si la salida de un generador requiere revisión, sustituyendo llamadas adicionales a modelos grandes.
- Clasificación por lotes de alto volumen: al no generar texto y tener latencia baja, es adecuado para etiquetar grandes volúmenes de mensajes o documentos con umbrales calibrados.

## Benchmarks y rendimiento

| Benchmark | PurpleMIST-Mini-2.0 | PurpleMIST-Flash-1.0 (7,9B) | PurpleMIST-Mini-1.0 |
|---|---|---|---|
| Jev Decision Index (suite pública) | 46,5 | 46,7 | 13,1 |
| LocalLLaMA/typed-decisions (zero-shot, accuracy) | 0,723 | 0,720 | 0,601 |
| LocalLLaMA/typed-decisions (KL) | 0,155 | no disponible | no disponible |
| LocalLLaMA/typed-decisions (Brier) | 0,082 | no disponible | no disponible |
| Decision Index, suite pública de visión | 63,7 (6.º de 24 modelos hasta 6B) | no disponible | no disponible |
| African Typed Decisions (8 idiomas, accuracy) | 0,636 | 0,668 | 0,416 |
| Precisión en preguntas cruzadas de idioma | 0,937 | no disponible | no disponible |
| Latencia por petición de texto (RTX PRO 6000) | mediana 70 ms, media 92 ms | no disponible | no disponible |

En la suite del Decision Index se respondieron las 140.178 peticiones de texto completas, sin truncamientos ni rechazos.

## Requisitos de hardware

- VRAM estimada: unos 9-10 GB en bf16 para pesos (8,5 GB) más overhead de activaciones y caché; el contexto largo incrementa el consumo de memoria.
- GPU recomendadas: RTX PRO 6000 (usada en la evaluación), A100, H100 para despliegues de alto volumen; en consumer, tarjetas con 16 GB o más (RTX 4080/4090, RTX 5080/5090) para bf16.
- Cabe en GPU de consumo con 16 GB o más en bf16; no se documentan pesos cuantizados, por lo que no se garantiza la calibración en precisiones menores.
- Opciones de despliegue: transformers (>= 5.22) con la clase `Decider` del repositorio; kernels opcionales flash-linear-attention y causal-conv1d para las capas de atención lineal; API gestionada en `POST /v1/decide`.
- Latencia y throughput: mediana de 70 ms y media de 92 ms por petición de texto en una RTX PRO 6000; no se publican cifras de throughput por lote.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Decision Index | African Typed Decisions | Licencia |
|---|---|---|---|---|---|
| PurpleMIST-Mini-2.0 | 4,5B | 98.304 (hasta 262.144) | 46,5 | 0,636 | Apache 2.0 |
| PurpleMIST-Flash-1.0 | 7,9B | no disponible | 46,7 | 0,668 | no disponible |
| PurpleMIST-Mini-1.0 | no disponible | no disponible | 13,1 | 0,416 | no disponible |

La comparativa con clasificadores o LLM genéricos de tamaño similar no está disponible en la información proporcionada; los únicos puntos de referencia publicados son los propios modelos de la familia PurpleMIST.

## Limitaciones y advertencias

- No genera texto: solo puntúa opciones; no sirve para tareas generativas ni conversacionales.
- Las probabilidades fuera de los 19 idiomas evaluados no están verificadas; es necesario probar los umbrales con datos propios antes de usarlo en producción en otros idiomas.
- El entrenamiento usó una imagen por estado; con varias imágenes funciona y las coloca en orden, pero no fue entrenado para compararlas entre sí.
- El encoder de visión quedó congelado durante el ajuste fino, lo que puede limitar la adaptación a dominios visuales muy específicos.
- La calibración está ajustada en bf16; ejecutar en otras precisiones o cuantizaciones puede degradar la fiabilidad de las probabilidades.
- Riesgo de sesgo heredado del backbone Qwen3.5 y de los datasets de entrenamiento; no se documentan auditorías de sesgo en la información disponible.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de calibración defectuosa ante distribuciones de datos distintas de las de validación.
- Los estados que no caben en la ventana configurada se rechazan en lugar de truncarse; hay que prever ese caso en el pipeline.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-4B-Base y de los datasets empleados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/PurpleMIST-Mini-2.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Modelo hermano PurpleMIST-Flash-1.0: https://huggingface.co/olaverse/PurpleMIST-Flash-1.0
- Dataset African Typed Decisions: https://huggingface.co/datasets/olaverse/african-typed-decisions
- Dataset LocalLLaMA/typed-decisions: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Jev Decision Index (Space): https://huggingface.co/spaces/multimodalart/jev-decision-index
- Consola de desarrollador de Olaverse: https://console.olaverselab.com
- Documentación de la API de decisiones: https://docs.olaverselab.com/api/decisions/
