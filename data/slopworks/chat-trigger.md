# slopworks/chat-trigger

## Resumen

slopworks/chat-trigger v2 es un clasificador cross-encoder en formato ONNX INT8, desarrollado por slopworks, que actúa como filtro previo (gatekeeper) para asistentes de grupo proactivos en Telegram, Discord o Slack. En lugar de invocar un LLM grande en cada mensaje de un chat activo, este modelo lee el mensaje más reciente junto con hasta 8 mensajes precedentes y devuelve cuatro probabilidades calibradas e independientes que indican si la respuesta del bot aportaría valor.

El modelo se distribuye en cuatro variantes con distintos encoders base (rubert-tiny2, multilingual-e5-small, multilingual-e5-base y RuModernBERT-base), todas con la arquitectura TargetCrossEncoderV2 y exportadas como ONNX QInt8 fusionado con ONNX Runtime, lo que permite inferencia exclusivamente en CPU sin PyTorch. Los tamaños van de 28,0 MB a 265,8 MB, con latencias de 4,22 ms a 54,53 ms en Apple Silicon y de 62,0 ms a 1.502,3 ms en CPU x86_64 AVX2 sin AVX-512 VNNI.

Su relevancia radica en el ahorro de coste y latencia: la documentación del autor indica que el bot permanece en silencio en más del 95 % de los mensajes y reduce los falsos positivos en chats reales de 99 (21,24 % de FPR, v1) a 7–21 (1,50 %–4,51 %, v2). La versión 2 elimina además los falsos disparos de `reply_memory` y acelera la inferencia entre 4 y 25 veces en CPUs débiles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder (TargetCrossEncoderV2) sobre encoders transformer; exportado como ONNX QInt8 fusionado |
| Parametros totales | Depende de la variante: 29 M (rubert-tiny2), 118 M (e5-small), 278 M (e5-base), 149 M (rumodernbert-base) |
| Parametros activos | No es MoE; la model card indica para rubert-tiny2 "29M / 3.2M active" y para e5-small "118M / 21.7M active" sin detallar el criterio |
| Longitud de contexto | Mensaje actual más hasta 8 mensajes precedentes (4,2–54,5 ms con 2 hilos) |
| Tipos de cuantizacion | INT8 (QInt8, U8xS8 MatMulInteger) con fusión de grafo ORT_ENABLE_EXTENDED |
| Idiomas soportados | Ruso, inglés y multilingüe (e5 base/small cubren 100 idiomas según el autor) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (QInt8); repo de 1,2 GB en total |
| Salida | 4 probabilidades independientes calibradas: `react`, `reply_world`, `reply_memory` y una cuarta no detallada en el texto disponible |
| Librería | onnx |

## Arquitectura y entrenamiento

`TargetCrossEncoderV2` es una arquitectura cross-encoder que procesa el mensaje candidato junto con su contexto de conversación. Incluye resolución en línea de citas de respuesta, un módulo `AttentionPool` que excluye metadatos y 10 características estructurales del diálogo. El entrenamiento emplea LLRD (layer-wise learning rate decay) y R-Drop, y la calibración de la probabilidad final se realiza con regresión logística de Platt nativa de ONNX. Los umbrales de producción se ajustan mediante bayesian live-prior threshold tuning.

Las variantes e5-small y rubert-tiny2 se obtuvieron por destilación de ensamblado a partir de un blend `0.55 * rumodernbert-base + 0.45 * e5-base` combinado al 50/50 con las probabilidades calibradas del profesor. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Clasificación de texto multi-clase con cuatro cabezas de probabilidad independientes: reacción con emoji (`react`), ayuda práctica o búsqueda web (`reply_world`), consulta al historial de chat o verificación de hechos (`reply_memory`) y una cuarta cabeza no descrita en el texto disponible.
- Gatekeeping de bajo coste para bots proactivos: decide si el asistente debe hablar o permanecer callado.
- Procesamiento de contexto conversacional: lee el mensaje actual junto con hasta 8 mensajes previos e incluye las citas de respuesta.
- Soporte de inferencia en CPU sin PyTorch mediante ONNX Runtime.
- Multilingüe: ruso e inglés en todas las variantes y hasta 100 idiomas en e5-base.
- No se describe soporte de tool calling, agentes, visión ni audio; es un clasificador, no un generador.

## Casos de uso

- Moderación de intervenciones en bots de Telegram, Discord y Slack: el modelo se coloca delante del LLM principal y solo lo despierta cuando la probabilidad de alguna de las cuatro cabezas supera el umbral; reduce las llamadas al LLM en más del 95 % de los mensajes.
- Bots de atención comunitaria en grupos grandes: con la variante `rubert-tiny2` (28 MB, 62 ms en x86 AVX2) se puede ejecutar en un VPS de bajo coste o en un homelab y filtrar mensajes en tiempo real.
- Detección de preguntas factuales para activar búsqueda web: la cabeza `reply_world` identifica preguntas abiertas, peticiones de recomendación o disputas verificables, lo que permite enrutar solo esos mensajes a un pipeline con herramientas.
- Resolución de referencias al historial de chat: la cabeza `reply_memory` se activa cuando el usuario pide recuperar algo dicho antes o verificar un dato de la conversación, evitando que el bot responda incorrectamente sin contexto.
- Confirmaciones sociales ligeras mediante reacciones: la cabeza `react` permite reaccionar con un emoji a chistes, logros o momentos reconocibles sin invocar al LLM.
- Asistentes multilingües en comunidades con hasta 100 idiomas: la variante `e5-base` (265,8 MB) obtiene la mayor precisión en 12 dominios no vistos (81,7 % de accuracy) y sirve como filtro previo en chats internacionales.
- Evaluación en sombra (shadow mode) antes de producción: la documentación cita `prod_shadow_eval` con 36 casos para validar umbrales dispatch sin impacto en usuario final.

## Benchmarks y rendimiento

Datos publicados en la model card para las cuatro variantes:

| Variante | Tam. ONNX INT8 | Latencia Apple Silicon (2T) | Latencia x86 AVX2 (2T) | Live Stream (496 msgs): Prec / F0.5 / FPs | Future Chat (394 msgs): Macro PR-AUC / memory AP | 12 dominios no vistos: Acc / PR-AUC |
|---|---:|---:|---:|---:|---:|---:|
| rubert-tiny2 | 28,0 MB | 4,22 ms | 62,0 ms (p50 51,1 ms) | 0,462 / 0,366 / 7 (1,50 %) | 0,464 / 0,666 | 73,3 % / 0,767 |
| e5-small | 112,7 MB | 19,76 ms | 392,6 ms (p50 396,7 ms) | 0,210 / 0,189 / 15 (3,22 %) | 0,533 / 0,861 | 77,5 % / 0,827 |
| e5-base | 265,8 MB | 40,37 ms | 947,6 ms (p50 744,1 ms) | 0,320 / 0,308 / 17 (3,65 %) | 0,466 / 0,931 | 81,7 % / 0,882 |
| rumodernbert-base | 143,4 MB | 54,53 ms | 1.502,3 ms (p50 1.405,3 ms) | 0,192 / 0,187 / 21 (4,51 %) | 0,407 / 0,658 | 80,0 % / 0,917 |

Mejoras de v2 frente a v1 según el autor: los falsos positivos en el stream de 496 mensajes bajan de 99 (21,24 %, rumodernbert-base v1) y 68 (14,59 %, e5-base v1) a 7–21 (1,50 %–4,51 %); el PR-AUC de `reply_memory` pasa de 0,131–0,236 a 0,658–0,931; y en `prod_shadow_eval` los 14 logs trampa registran 0 falsos disparos de `reply_memory` (frente a 1/14 en v1), con `mean p_memory` entre 0,028 y 0,047.

## Requisitos de hardware

- Inferencia solo en CPU: los cuatro modelos son ONNX QInt8 y no requieren GPU ni PyTorch.
- RAM en disco para pesos entre 28,0 MB (rubert-tiny2) y 265,8 MB (e5-base); el repositorio completo ocupa 1,2 GB.
- CPU recomendada: cualquier x86_64 con AVX2, o ARM64. La variante rubert-tiny2 es la más adecuada para VPS débiles (62 ms medios con 2 hilos en AMD Excavator sin AVX-512 VNNI); e5-small es la opción equilibrada (393 ms); e5-base y rumodernbert-base requieren servidores más potentes (948 ms y 1.502 ms).
- En Apple Silicon las latencias son de 4,22 a 54,53 ms con 2 hilos, por lo que caben también en un portátil para prototipado.
- Despliegue previsto: ONNX Runtime (con ORT_ENABLE_EXTENDED); no se citan integraciones específicas con vLLM, llama.cpp o TGI, que además no aplican a un clasificador.
- No se proporcionan datos de throughput ni de consumo de memoria en producción.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la información disponible. La propia model card compara las cuatro variantes entre sí:

| Criterio | rubert-tiny2 | e5-small | e5-base | rumodernbert-base |
|---|---|---|---|---|
| Tamaño ONNX | 28,0 MB | 112,7 MB | 265,8 MB | 143,4 MB |
| Mejor para | CPU x86 débil, mayor F0.5 en stream | PR-AUC y Macro F1 en chats futuros | 100 idiomas, mayor AP de `reply_memory` | ARM64 y servidores modernos, mayor F1 en `reply_world` |
| Macro PR-AUC future chat | 0,464 | 0,533 | 0,466 | 0,407 |
| memory AP | 0,666 | 0,861 | 0,931 | 0,658 |
| Acc. 12 dominios no vistos | 73,3 % | 77,5 % | 81,7 % | 80,0 % |

## Limitaciones y advertencias

- El modelo está diseñado exclusivamente como clasificador desacoplado de un LLM; no genera texto y su salida requiere umbralización externa (la model card indica ajuste bayesiano de umbrales).
- El repo tiene 0 descargas y 1 like en el momento de la consulta: no hay validación de la comunidad ni evidencia independiente de los resultados declarados.
- La model card no documenta sesgos, ni tasas de alucinación (no aplica a un clasificador), ni composición de los datos de entrenamiento, por lo que es difícil evaluar el sesgo de dominios o idiomas.
- El soporte de idiomas fuera de ruso e inglés depende de la variante: e5-base es la única que declara cobertura de 100 idiomas; rubert-tiny2 y rumodernbert-base están orientados a ruso e inglés.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los encoders base (cointegrated/rubert-tiny2, intfloat/multilingual-e5-small, intfloat/multilingual-e5-base y deepvk/RuModernBERT-base), que no se detallan en la información disponible.
- Los benchmarks se han medido con contextos de hasta 8 mensajes y ventanas de chat concretas (496 y 394 mensajes); el rendimiento en chats más largos o dominios muy distintos a los 12 evaluados no está garantizado.
- Algunos términos de la model card están incompletos (`reply_memory` se describe a medias y falta la descripción de la cuarta cabeza), lo que dificulta una integración precisa sin revisar los archivos `config.json` y `benchmark_summary.json`.

## Enlaces

- Hugging Face: https://huggingface.co/slopworks/chat-trigger
- Encoders base: https://huggingface.co/cointegrated/rubert-tiny2, https://huggingface.co/intfloat/multilingual-e5-small, https://huggingface.co/intfloat/multilingual-e5-base, https://huggingface.co/deepvk/RuModernBERT-base
- Archivos de referencia citados en la model card: `benchmark_summary.json`, `config.json` de cada variante y `prod_shadow_eval` (disponibles dentro del repositorio).
