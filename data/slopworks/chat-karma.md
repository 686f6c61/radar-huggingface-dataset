# slopworks/chat-karma

## Resumen
`slopworks/chat-karma` es un clasificador cross-encoder de toxicidad dirigida a bots, desarrollado por el usuario slopworks, pensado para moderación en chats grupales de asistentes (Telegram, Discord, Slack). A diferencia de los clasificadores de toxicidad genéricos, el modelo recibe el mensaje disparador junto con hasta 5 turnos recientes de conversación para distinguir hostilidad real hacia el bot de palabrotas dirigidas a bugs, bromas entre amigos o citas reenviadas.
Se distribuye en cuatro variantes (rumodernbert-base, e5-base, e5-small y rubert-tiny2) exportadas como ONNX cuantizado a 8 bits, con tamaños de entre 27,9 MB y 265,4 MB y latencias de 0,8 a 19,8 ms en 2 hilos de CPU. Su relevancia ahora radica en que permite una pasada de moderación local con coste cero de API (modo A) o un filtrado previo que descarta entre el 82 % y el 92 % de turnos benignos antes de escalar el resto a un LLM más grande (modo B).
La salida es un esquema conjunto de 9 logits que se decodifica en tres decisiones estructuradas: probabilidad calibrada de hostilidad dirigida al bot, severidad en cuatro clases y categoría en cuatro clases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder (`KarmaCrossEncoder`) sobre encoder tipo BERT/ModernBERT, exportado a ONNX |
| Parametros totales | 149 M (rumodernbert-base), 278 M (e5-base), 118 M (e5-small), 29 M (rubert-tiny2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | El modelo procesa una ventana de hasta 5 turnos recientes de conversación más el mensaje disparador; la longitud máxima en tokens no se indica en la información disponible |
| Tipos de cuantizacion | ONNX int8 con cuantización dinámica |
| Idiomas soportados | Ruso, inglés y multilingüe (variante e5 orientada a ~100 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (int8); las variantes ocupan 27,9 MB a 265,4 MB (tamaño total del repo: 0,6 GB) |

## Arquitectura y entrenamiento
Cada variante comparte la misma arquitectura `KarmaCrossEncoder`, el mismo formato de entrada y el mismo conjunto de datos de destilación con etiquetas suaves a partir de `Cloudflare/clef-flash`. Los encoders base son `deepvk/RuModernBERT-base` (149 M), `intfloat/multilingual-e5-base` (278 M), `intfloat/multilingual-e5-small` (118 M) y `cointegrated/rubert-tiny2` (29 M).
La innovación principal es el diseño de entrada contextualizado: el modelo lee el mensaje candidato junto con hasta 5 turnos previos y la identidad del remitente y del bot, de modo que puede resolver la referenciación pronominal y distinguir hostilidad dirigida al bot de frustración general. La cabeza de clasificación produce 9 logits decodificados en tres decisiones: `directed_at_bot` (probabilidad calibrada por temperatura), `severity` (`none`/`mild`/`moderate`/`severe`) y `category` (`none`/`insult`/`harassment`/`provocation`).
El autor reporta que `MoritzLaurer/mDeBERTa-v3-base-mnli-xnli` se degradó severamente bajo cuantización dinámica int8 (AP en ONNX de 0,143 frente a 0,749 en PyTorch) y por eso se excluyó de los checkpoints exportados. `Cointegrated/rubert-tiny2` es el modelo base indicado en las etiquetas de la ficha, mientras que la model card describe las cuatro arquitecturas como checkpoints de la misma familia.

## Capacidades
- Clasificación de texto multimodalidad de contexto: evalúa hostilidad dirigida específicamente al bot integrando contexto conversacional de hasta 5 turnos.
- Decodificación conjunta de tres señales: probabilidad calibrada, severidad en cuatro niveles y categoría en cuatro clases.
- Distinción de casos límite: palabrotas dirigidas a un problema técnico, bromas entre amigos, críticas legítimas, citas reenviadas y ataques personales sin vulgarismos.
- Inferencia únicamente en CPU sin PyTorch (solo `onnxruntime`, `tokenizers` y `numpy`).
- Modo B de filtro previo: descarta entre el 82 % y el 92 % de turnos obviamente benignos en unos 20 ms y escala el resto a un LLM de decisión.
- Soporte de umbrales configurables: `confidence_threshold` para decisión local y `gate_threshold` para escalado (0,25–0,35).
- Capacidades multilingües: ruso e inglés prioritarios, ~100 idiomas en la variante e5.
- No se dispone de información sobre tool calling, agentes, visión, audio o modo de razonamiento extendido en la model card.

## Casos de uso
- Moderación de bots de Telegram: el modelo evalúa cada mensaje dirigido a la cuenta del bot y calcula `toxic`, `confidence`, `severity` y `category` para alimentar un motor determinista de karma o puntuación social, sin coste de API.
- Pasarela económica antes de un LLM de moderación: en producción se ejecuta primero `chat-karma` en CPU y solo se escalan a un modelo fronterizo los turnos con `confidence >= 0,25..0,35`, lo que el autor cifra en un ahorro del 82–92 % y una recuperación cercana al 100 %.
- Distinción de frustración legítima en soporte técnico: la ventana de hasta 5 turnos previos permite no sancionar a un usuario que insulta a Docker o a Webpack mientras azión de ayuda al bot, reduciendo falsos positivos en mesas de ayuda.
- Moderación de comunidades Discord/Slack con bromas internas: el modelo diferencia banter entre usuarios de ataques reales al bot y detecta ataques personales sin palabras malsonantes, que los filtros de profanidad no capturan.
- Defensa frente a reenvíos instrumentalizados: la etiqueta `category` y la probabilidad dirigida permiten detectar mensajes reenviados con contenido insultante para el bot aunque el texto llegue como cita neutral.
- Despliegue en VPS pequeños o edge: las variantes `rubert-tiny2` (27,9 MB, 0,8 ms) y `e5-small` (112,7 MB, 4,0 ms) se ejecutan en 2 hilos de CPU con RAM limitada, adecuadas para bots residentes en máquinas modestas.
- Integración en pipelines de análisis de conversaciones: en investigación y evaluación de comunidades, la salida estructurada (severidad y categoría) permite etiquetar conjuntos de mensajes sin usar modelos de lenguaje.
- Frente de protección en asistentes de terceros: la salida calibrada por temperatura actúa como gate de seguridad antes de que un asistente compatible con API ejecute acciones mediante tool calling.

## Benchmarks y rendimiento

| Variante (encoder) | Tamano ONNX | Latencia (2 CPU) | Real Chat ONNX PR-AUC / ROC-AUC | Modo A F1 (Prec / Rec) | Suite de 40 casos límite (AP / Acc) | Modo B @0,25 (Recall / Normal salvado) |
|---|---:|---:|---:|---:|---:|---:|
| rumodernbert-base (149 M) | 142,4 MB | 19,8 ms | 0,841 / 0,968 | 0,812 (86,7 % / 76,5 %) | 1,000 / 100 % (40/40) | 100 % / 82,2 % (91,7 % @0,35) |
| e5-base (278 M) | 265,4 MB | 8,8 ms | 0,774 / 0,952 | 0,731 (80,9 % / 66,7 %) | 0,998 / 95,0 % | 100 % / 81,7 % (89,9 % @0,35) |
| e5-small (118 M) | 112,7 MB | 4,0 ms | 0,726 / 0,924 | 0,680 (67,3 % / 68,6 %) | 0,972 / 87,5 % | 100 % / 58,7 % |
| rubert-tiny2 (29 M) | 27,9 MB | 0,8 ms | 0,738 / 0,911 | 0,651 (80,0 % / 54,9 %) | 0,952 / 82,5 % | 100 % / 46,2 % |

Los datos de latencia se midieron en Apple Silicon con `CPUExecutionProvider` y 2 hilos; el autor indica que en VPS x86_64 la latencia típica varía entre 20 y 90 ms según el soporte de AVX-512/VNNI. El propio autor reporta un tercer punto de comparación: `MoritzLaurer/mDeBERTa-v3-base-mnli-xnli` obtuvo AP en PyTorch de 0,749 y AP en ONNX de 0,143, motivo de su exclusión.

## Requisitos de hardware
- VRAM: no se requiere GPU; la inferencia es CPU únicamente mediante ONNX Runtime (la variante tiny puede ocupar decenas de MB de RAM; la e5-base, alrededor de 265 MB de pesos más overhead de ONNX).
- GPU recomendadas: no aplica; el autor no proporciona datos de ejecución en GPU.
- Cabe en cualquier GPU consumer y también en CPU sin acelerador dedicado.
- Despliegue: `onnxruntime` con `CPUExecutionProvider`; la API de conveniencia se ofrece a través de `KarmaClassifier.from_hub` del módulo `src.karma` (pip: `onnxruntime tokenizers numpy`).
- Latencia: 0,8 ms (tiny), 4,0 ms (e5-small), 8,8 ms (e5-base) y 19,8 ms (rumodernbert-base) en Apple Silicon con 2 hilos; 20–90 ms en VPS x86_64 según el ISA vectorial disponible.
- Throughput: no se han publicado cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de entrada | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `slopworks/chat-karma` (rumodernbert-base) | 149 M | Mensaje + hasta 5 turnos | Real Chat PR-AUC 0,841; ROC-AUC 0,968; AP 1,000 en 40 casos límite | Apache-2.0 | ONNX int8 en Hugging Face |
| `slopworks/chat-karma` (e5-base) | 278 M | Mensaje + hasta 5 turnos | Real Chat PR-AUC 0,774; ROC-AUC 0,952; AP 0,998 | Apache-2.0 | ONNX int8 en Hugging Face |
| `slopworks/chat-karma` (rubert-tiny2) | 29 M | Mensaje + hasta 5 turnos | Real Chat PR-AUC 0,738; ROC-AUC 0,911; AP 0,952 | Apache-2.0 | ONNX int8 en Hugging Face |
| `MoritzLaurer/mDeBERTa-v3-base-mnli-xnli` | ~280 M (base mDeBERTa v3) | Texto de una sola frase | Real AP 0,749 en PyTorch; AP 0,143 en ONNX int8 dinámico | No disponible en la información proporcionada | PyTorch en Hugging Face; no incluido como checkpoint exportado |
| `Cloudflare/clef-flash` | No disponible | Conversación (según descripción del autor) | Usado como profesor para etiquetas suaves; métricas propias no disponibles | No disponible | Hugging Face (citado en la model card) |

## Limitaciones y advertencias
- El modelo está especializado en toxicidad dirigida al bot; otras formas de toxicidad entre usuarios pueden no estar bien cubiertas.
- El contexto de entrada se limita a 5 turnos recientes; conversaciones con referencias más antiguas pueden degradar la decisión.
- Riesgo de alucinación no aplica al ser un clasificador, pero sí de falsos positivos y negativos según el umbral: el propio autor recomienda subir `confidence_threshold` a 0,65–0,75 para priorizar precisión.
- La calibración de la probabilidad depende de la temperatura aplicada; si se reentrena o se cambia el encoder, conviene recalibrar.
- La degradación bajo cuantización dinámica int8 es sensible al encoder: el autor documenta caídas severas en mDeBERTa-v3 y reporta métricas inferiores en modelos pequeños (por ejemplo, F1 0,651 en rubert-tiny2 frente a 0,812 en rumodernbert-base).
- La latencia depende del soporte AVX-512/VNNI de la CPU objetivo; los 20–90 ms en VPS x86_64 deben presupuestarse en consecuencia.
- El repositorio tiene 0 descargas y 1 like; la información pública es mínima y no hay garantías de mantenimiento comunitario.
- Licencia Apache-2.0: permite uso comercial, pero el usuario debe conservar los avisos de copyright y licencia; no depende de los términos del modelo base si estos fueran distintos (no se detallan en la ficha).
- Existen cuatro variantes con métricas muy distintas; usar la variante inadecuada para el idioma o el presupuesto de RAM cambia de forma notable la tasa de falsos negativos y de escalado.

## Enlaces
- Ficha del modelo en Hugging Face: https://huggingface.co/slopworks/chat-karma
- Modelo base (rumodernbert): https://huggingface.co/deepvk/RuModernBERT-base
- Modelo base (e5-base): https://huggingface.co/intfloat/multilingual-e5-base
- Modelo base (e5-small): https://huggingface.co/intfloat/multilingual-e5-small
- Modelo base (tiny ru): https://huggingface.co/cointegrated/rubert-tiny2
- Profesor de destilación: https://huggingface.co/Cloudflare/clef-flash
- Fichero de métricas citado en la model card: `benchmark_summary.json` (en el repositorio del modelo)
- Comparativo citado: https://huggingface.co/MoritzLaurer/mDeBERTa-v3-base-mnli-xnli
