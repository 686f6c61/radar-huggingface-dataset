# slopworks/chat-trigger

## Resumen

`slopworks/chat-trigger` es un clasificador de texto en formato cross-encoder, destilado y exportado a ONNX en cuantización INT8, desarrollado por el usuario slopworks. Su función es actuar como filtro previo (gatekeeper) delante de un LLM conversacional en chats de grupo (Telegram, Discord, Slack): decide si el bot debe permanecer en silencio, reaccionar con un emoji o responder, y en este último caso si debe consultar conocimiento general, el historial del chat o mantener una réplica social breve.

El modelo resuelve un problema de coste y latencia: invocar un LLM grande en cada mensaje de un grupo activo es caro y difícil de controlar. Este clasificador lee el mensaje entrante junto con hasta 8 mensajes previos y devuelve cuatro probabilidades calibradas e independientes (`react`, `reply_world`, `reply_memory`, `reply_social`), de modo que el bot permanece callado en torno al 90 % de los mensajes y solo se activa cuando aporta valor.

Se distribuye en tres variantes con la misma arquitectura `TargetCrossEncoder` y el mismo conjunto de destilación con etiquetas suaves: una basada en `deepvk/RuModernBERT-base` (149 M de parámetros, 143 MB en ONNX INT8, 54 ms en 2 núcleos de CPU), otra basada en `intfloat/multilingual-e5-base` (278 M, 265 MB, 42 ms) y una ultrarrápida basada en `intfloat/multilingual-e5-small` (118 M, 113 MB, 18 ms).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder (`TargetCrossEncoder`) sobre encoder tipo transformer (ModernBERT / E5), con cabeza de 4 salidas independientes |
| Parametros totales | 149 M (variante `rumodernbert-base`), 278 M (`e5-base`), 118 M (`e5-small`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como cifra explícita; el formato de entrada admite 1 mensaje objetivo (hasta 450 caracteres) más hasta 8 mensajes de contexto |
| Tipos de cuantizacion | INT8 dinámica (exportación ONNX) |
| Idiomas soportados | Ruso, inglés y multilingüe (la variante `e5-base` cubre aproximadamente 100 idiomas según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (INT8); tamaño del repositorio 0,6 GB |
| Tarea | Clasificación de texto (4 cabezas probabilísticas calibradas) |
| Librería de inferencia | `onnxruntime`, `tokenizers`, `numpy` (sin PyTorch) |
| Modelos base | `deepvk/RuModernBERT-base`, `intfloat/multilingual-e5-base`, `intfloat/multilingual-e5-small` |

## Arquitectura y entrenamiento

El modelo emplea un cross-encoder con entrada explícita en pares `(TARGET, CONTEXT)`. El segmento A contiene únicamente el mensaje entrante, con su delta temporal relativo y la referencia de respuesta, limitado a 450 caracteres para evitar truncamientos. El segmento B contiene hasta 8 mensajes previos numerados con desplazamientos relativos (`[-8] .. [-1]`) y tokens de separación temporal normalizados (`+5s`, `+2m`, `+3h`, `+1d`), lo que elimina atajos basados en números de línea absolutos. Este diseño evita el fallo típico del mean pooling sobre toda la ventana, que diluye un mensaje objetivo corto entre 250 tokens de conversación de fondo y provoca que el modelo explote atajos de longitud de ventana.

Cada ventana se anonimiza: los participantes humanos se reasignan a `U1`, `U2`, `U3`, etc. por orden de aparición, los bots se etiquetan como `BOT`, las menciones pasan a `@user`, los correos a `[email]`, los teléfonos a `[phone]` y las URL se reducen al dominio (`[url: example.com]`). El entrenamiento se realizó mediante destilación con etiquetas suaves sobre un conjunto común a las tres variantes; la model card no detalla el número de tokens, la composición del dataset ni si hubo RLHF o DPO. Las tres variantes comparten arquitectura, formato de entrada y conjunto de destilación, y se exportan como ONNX cuantizado dinámicamente en INT8 para inferencia en CPU sin PyTorch.

## Capacidades

- Clasificación de texto en cuatro cabezas independientes y calibradas: `react` (reacción con emoji), `reply_world` (ayuda práctica con conocimiento general o búsqueda web), `reply_memory` (consulta o verificación del historial del chat) y `reply_social` (réplica social breve).
- Decisión de silencio (`silent`) cuando las cuatro probabilidades quedan por debajo de los umbrales configurados.
- Umbrales ajustables por grupo y por cabeza sin reentrenamiento.
- Procesamiento de ventanas conversacionales de hasta 8 mensajes previos con marcas temporales relativas.
- Anonimización por ventana de participantes, menciones, correos, teléfonos y URL.
- Inferencia solo en CPU con latencias de 18 a 54 ms en 2 núcleos.
- Soporte multilingüe (ruso, inglés y, en la variante `e5-base`, alrededor de 100 idiomas).
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso; su salida son probabilidades para enrutar a un LLM posterior.

## Casos de uso

- Filtro previo para asistentes proactivos en Telegram, Discord o Slack: el clasificador se coloca delante del LLM principal y descarta aproximadamente el 90 % de los mensajes, reduciendo coste y latencia de forma drástica.
- Enrutamiento a búsqueda en historial: cuando `reply_memory` supera el umbral (por ejemplo, ante preguntas como "¿quién compartió ese enlace?"), el bot lanza una consulta al almacén de memoria del chat antes de responder.
- Enrutamiento a búsqueda web o conocimiento general: cuando `reply_world` se activa ante preguntas factuales o técnicas abiertas, el sistema deriva la petición a un LLM con acceso a herramientas.
- Reacciones de bajo coste: cuando `react` es la única cabeza activa, el bot responde con un emoji sin invocar al LLM, cubriendo chistes, victorias o momentos reconocibles solo por el texto.
- Moderación de ruido en grupos grandes: los administradores pueden desactivar cabezas concretas (por ejemplo, `reply_social`) subiendo su umbral, manteniendo reacciones y consultas de memoria.
- Despliegue en VPS de baja memoria: la variante `e5-small` (113 MB, 18 ms en 2 núcleos) permite procesar alto volumen de mensajes en servidores sin GPU.
- Chats multilingües: la variante `e5-base` cubre alrededor de 100 idiomas con el mejor Macro F1 en chats futuros (0,572) según la model card.
- Chats en ruso o mixtos ruso/inglés con coloquialismos: la variante `rumodernbert-base` obtiene la mejor alineación con el benchmark humano (Macro F1 0,462, Active F1 0,486).

## Benchmarks y rendimiento

Resultados publicados en la model card para las tres variantes:

| Variante | Base | Tamano ONNX INT8 | Latencia (2 CPU) | Future Real Chat (Macro F1 / Active F1) | 12 dominios no vistos (Acc / PR-AUC) | Human Gold (Macro F1 / Active F1) |
|---|---|---:|---:|---:|---:|---:|
| `rumodernbert-base` | RuModernBERT-base (149 M) | 143 MB | 54 ms | 0,476 / 0,556 (`react` 0,50, `memory` 0,64) | 90,0 % / 0,937 | 0,462 / 0,486 (`world` AP 0,78) |
| `e5-base` | multilingual-e5-base (278 M) | 265 MB | 42 ms | 0,572 / 0,516 (`memory` 0,63, `social` 0,55) | 90,0 % / 0,945 | 0,385 / 0,429 |
| `e5-small` | multilingual-e5-small (118 M) | 113 MB | 18 ms | 0,458 / 0,340 | 80,8 % / 0,912 | 0,311 / 0,422 |

El desglose completo por clase de precisión, recall, F1 y PR-AUC está en `benchmark_summary.json` y en el `config.json` de cada variante, según la model card.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia es solo en CPU mediante `onnxruntime`.
- Memoria en disco: 113 MB (`e5-small`), 143 MB (`rumodernbert-base`) o 265 MB (`e5-base`) para el checkpoint ONNX INT8; el repositorio completo ocupa 0,6 GB.
- CPU: latencias medidas en 2 núcleos (18 ms, 54 ms y 42 ms respectivamente). Cabe en cualquier VPS de baja memoria.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU. No se han publicado datos de aceleración en GPU.
- Opciones de despliegue: `onnxruntime` con `tokenizers` y `numpy`; la API de ejemplo es `ProactiveTrigger.from_hub("slopworks/chat-trigger", variant=...)`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de clasificador.
- Throughput: no se publica una cifra de mensajes por segundo; solo las latencias por inferencia indicadas.

## Comparativa con modelos similares

No se han publicado comparativas con otros clasificadores de activación proactiva en la información disponible. La comparación interna entre las tres variantes del propio modelo es la siguiente:

| Variante | Parametros | Tamano ONNX INT8 | Latencia (2 CPU) | Future Real Chat Macro F1 | Human Gold Macro F1 | Idiomas |
|---|---:|---:|---:|---:|---:|---|
| `rumodernbert-base` | 149 M | 143 MB | 54 ms | 0,476 | 0,462 | Ru/En |
| `e5-base` | 278 M | 265 MB | 42 ms | 0,572 | 0,385 | ~100 |
| `e5-small` | 118 M | 113 MB | 18 ms | 0,458 | 0,311 | Multilingüe |

## Limitaciones y advertencias

- Es un clasificador de enrutamiento, no un generador: no produce respuestas ni razona; requiere un LLM posterior para responder.
- Las métricas de F1 son moderadas (Macro F1 entre 0,311 y 0,572 según variante y conjunto), por lo que los umbrales deben calibrarse por grupo y caso de uso.
- El modelo se entrenó con destilación sobre etiquetas suaves; la model card no documenta la composición del dataset ni posibles sesgos de los datos de origen.
- La ventana de contexto se limita a 8 mensajes previos y el mensaje objetivo a 450 caracteres; conversaciones con dependencias más largas pueden quedar fuera del alcance del clasificador.
- La anonimización sustituye entidades por marcadores genéricos (`@user`, `[email]`, `[phone]`, dominio de URL), lo que puede perder información relevante para la decisión en algunos casos.
- No se han publicado evaluaciones de sesgo ni de robustez frente a adversarios.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las licencias de los modelos base (`RuModernBERT-base` y `multilingual-e5-*`) antes de distribuirlo en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de adopción en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/slopworks/chat-trigger
- Modelo base (variante ruso/inglés): https://huggingface.co/deepvk/RuModernBERT-base
- Modelo base multilingüe: https://huggingface.co/intfloat/multilingual-e5-base
- Modelo base ultrarrápido: https://huggingface.co/intfloat/multilingual-e5-small
- Benchmark resumido: `benchmark_summary.json` (incluido en el repositorio del modelo)
