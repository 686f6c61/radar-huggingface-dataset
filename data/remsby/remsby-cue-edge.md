# remsby/remsby-cue-edge

## Resumen

Remsby Cue Edge es un modelo de clasificación de texto (zero-shot entailment) desarrollado por remsby, una empresa de una aplicación de recordatorios. Su función es responder a una única pregunta: si una notificación del móvil indica que se ha cumplido la condición de un recordatorio (por ejemplo, "cuando me paguen", "cuando llegue mi paquete"). El modelo se ejecuta localmente en el teléfono, de modo que las notificaciones nunca salen del dispositivo.

Se trata de un fine-tuning de Horizon-Labs/multilingual-zeroshot-base (308M parámetros, Apache-2.0), que a su vez deriva de jhu-clsp/mmBERT-base (MIT). El modelo final tiene 184M parámetros tras reducir el vocabulario de 256.000 a 95.402 word pieces, y sus pesos están cuantizados a 4 bits en el formato ONNX. Soporta inglés, ucraniano, alemán y español, y devuelve una única salida `p_yes` (probabilidad de que la notificación implique que el evento esperado ha ocurrido).

Es relevante porque ejemplifica un caso de uso muy concreto de modelos pequeños en el borde (edge): clasificación de eventos en notificaciones con latencia baja y privacidad por diseño, sin necesidad de servidores externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mmBERT-base, fine-tuning de Horizon-Labs/multilingual-zeroshot-base) |
| Parametros totales | 184M (tras reducción de vocabulario; base original 308M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 160 word pieces (entrada) |
| Tipos de cuantizacion | 4 bits en bloques de 32 (ONNX Runtime MatMulNBitsQuantizer, simétrico); cálculos en precisión completa |
| Idiomas soportados | en, uk, de, es |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (repo de 0,1 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer (mmBERT-base) adaptado como clasificador zero-shot de entailment. Hereda la arquitectura y el objetivo de Horizon-Labs/multilingual-zeroshot-base: dado un texto y una afirmación, devuelve si el texto apoya la afirmación. Sobre esa base se realizó un fine-tuning adicional de todas las capas con pares de notificaciones y condiciones de recordatorio, manteniendo la salida yes/no original y congelando los embeddings de word pieces.

La innovación principal es la reducción de vocabulario: se contaron los word pieces usados en notificaciones de entrenamiento y en 150.000 pares de frases por idioma de OPUS-100, y se conservaron los más frecuentes hasta cubrir al menos el 99,1% del texto por idioma y el 98,8% de las notificaciones, más los 256 byte pieces y los especiales. El archivo `vocab_keep.json` mapea los índices originales. El efecto fue un cambio del 0,5% en las respuestas y una reducción de 308M a 184M parámetros. Posteriormente, todos los pesos y el vocabulario se cuantizaron a 4 bits en bloques de 32 (cambio aproximado del 3% en respuestas frente a precisión completa) y se exportó a ONNX con una única salida `p_yes`.

Los datos de entrenamiento son exclusivamente notificaciones sintéticas generadas por Gemma 4 26B (Apache-2.0): para cada condición de recordatorio se generaron 8 notificaciones de apps realistas (bancos, mensajería, chats, tiendas, domótica), incluyendo casos positivos y "near misses" (eventos futuros, en progreso, fallidos, dirección opuesta, otra persona u objeto, anuncios, etapas previas, preguntas). Gemma verificó las etiquetas sin ver la primera etiqueta y se descartaron las discrepancias, entrenando con el promedio de ambas. Se filtraron duplicados, notificaciones en idiomas no soportados y ejemplos demasiado cercanos al conjunto de test. No se usaron notificaciones reales de usuarios.

## Capacidades

- Clasificación binaria de entailment: dada una notificación y una condición de recordatorio, devuelve `p_yes` (probabilidad de que el evento esperado haya ocurrido).
- Comprensión de matices en notificaciones: distingue dinero entrante de saliente, etapas de una entrega, mensajes de la persona correcta, anuncios que reutilizan las mismas palabras, eventos anunciados para más tarde, preguntas y estados fallidos o en progreso.
- Multilingüe en inglés, ucraniano, alemán y español.
- Ejecución local en dispositivo (ONNX), sin envío de datos a servidores.
- Entrada de longitud variable hasta 160 word pieces.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Recordatorios basados en notificaciones bancarias: el modelo clasifica notificaciones de apps como Revolut para detectar ingresos ("cuando me paguen") y distinguir cobros de gastos, integrándose en la app Remsby para disparar el recordatorio cuando llega el dinero.
- Seguimiento de entregas: detecta cuándo una notificación de mensajería (DHL, etc.) indica que el paquete ha llegado, ignorando avisos de "en camino" o "llegará mañana".
- Automatización de recordatorios en el móvil: cualquier condición expresada en lenguaje natural ("cuando me escriba Ana", "cuando termine la lavadora") puede evaluarse contra las notificaciones entrantes sin salir del dispositivo.
- Clasificación de notificaciones en apps de productividad: filtrar y etiquetar notificaciones relevantes frente a ruido (anuncios, promociones) mediante entailment zero-shot.
- Procesamiento privado de notificaciones en el borde: al ejecutarse en ONNX con 184M parámetros a 4 bits, es adecuado para escenarios con requisitos estrictos de privacidad donde las notificaciones no pueden enviarse a la nube.
- Filtrado de eventos en domótica: evaluar notificaciones de apps de hogar conectado para detectar si una acción esperada (puerta cerrada, alarma activada) ha ocurrido.
- Investigación en clasificación zero-shot multilingüe de bajo coste: sirve como referencia de fine-tuning con reducción de vocabulario y cuantización agresiva para despliegue en dispositivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento reportados por el autor son de ablación interna: la reducción de vocabulario cambió el 0,5% de las respuestas y la cuantización a 4 bits cambió aproximadamente el 3% de las respuestas respecto al modelo en precisión completa.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0,1 GB en disco (pesos a 4 bits), por lo que la inferencia requiere muy poca memoria; no se especifica una cifra exacta de VRAM en la información disponible.
- GPU recomendadas: no disponible; el modelo está pensado para ejecutarse en el teléfono mediante ONNX Runtime, no en GPU de servidor.
- Cabe en cualquier GPU consumer (y en CPU y dispositivos móviles) dado su tamaño reducido y cuantización a 4 bits.
- Opciones de despliegue: ONNX Runtime (formato nativo del modelo); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| remsby-cue-edge | 184M (4 bits) | 160 word pieces | Clasificación entailment de notificaciones | Apache-2.0 | Hugging Face (ONNX) |
| Horizon-Labs/multilingual-zeroshot-base | 308M | no disponible | Clasificación zero-shot multilingüe general | Apache-2.0 | Hugging Face |
| jhu-clsp/mmBERT-base | no disponible | no disponible | Encoder multilingüe base | MIT | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con notificaciones sintéticas generadas por Gemma 4 26B; puede haber sesgos derivados del generador y de los formatos de apps simulados, y no se ha validado con notificaciones reales de usuarios.
- Riesgo de alucinación o clasificación errónea en notificaciones con formatos muy distintos a los vistos en entrenamiento, o en idiomas no soportados.
- La reducción de vocabulario hace que las palabras que requieren word pieces eliminados se escriban con byte pieces, lo que dificulta su representación al modelo.
- La cuantización a 4 bits introduce un cambio aproximado del 3% en las respuestas frente a precisión completa.
- Longitud de entrada limitada a 160 word pieces.
- Solo soporta en, uk, de, es; notificaciones en otros idiomas no están cubiertas.
- Licencia Apache-2.0: permite uso comercial con atribución y cumplimiento de sus términos.
- El modelo devuelve una única probabilidad `p_yes`; no proporciona explicaciones ni etiquetas multi-clase.
- Uso previsto muy específico (entailment de notificaciones); no es un modelo de propósito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/remsby/remsby-cue-edge
- Modelo base: https://huggingface.co/Horizon-Labs/multilingual-zeroshot-base
- Modelo subyacente: https://huggingface.co/jhu-clsp/mmBERT-base
- App Remsby: https://remsby.com
