# slopdam/chatter-tagger

## Resumen

Chatter-tagger es un modelo de clasificación de tokens (token classification) basado en DistilBERT multilingüe, desarrollado por el usuario slopdam. Su única función es detectar y eliminar las aperturas conversacionales ("openers") que los asistentes de IA anteponen a los mensajes de log y consola, como "Great news!", "살펴보겠습니다" o "¡Genial!", en inglés, coreano, japonés, chino y español. No genera texto: etiqueta cada subpalabra como KEEP, DELETE o UPPER, y una capa de reglas determinista (`chatter.py`) valida cada borrado antes de aplicarlo.

El modelo es un complemento del proyecto slopdam, un conjunto de reglas deterministas que limpian guiones, emoji y Markdown en logs. Las reglas no pueden cubrir la variabilidad casi infinita de las aperturas conversacionales, por lo que este modelo asume esa tarea concreta. Con 134,7 millones de parámetros y una ventana de contexto de 512 tokens (heredada de DistilBERT), está pensado para procesar línea a línea en pipelines de limpieza de logs, no para conversación.

Es relevante ahora porque el ruido introducido por asistentes de IA en la salida de herramientas y logs es un problema creciente en entornos de desarrollo, y este modelo ofrece una solución ligera, multilingüe y ejecutable en el navegador mediante una exportación ONNX int8 de 129 MB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT multilingüe, 6 capas) |
| Parámetros totales | 134.736.387 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite de DistilBERT; no especificado explícitamente en la model card) |
| Tipos de cuantización | ONNX int8 (exportación `onnx/model_int8.onnx`, 129 MB) |
| Idiomas soportados | inglés, coreano, japonés, chino, español |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-multilingual-cased`, un encoder transformer de 6 capas y 134,7 millones de parámetros, y se afina como clasificador de tokens con tres etiquetas: KEEP, DELETE y UPPER. La innovación principal no está en la arquitectura, sino en el diseño del pipeline: el modelo nunca escribe texto, solo etiqueta subpalabras, y cada borrado propuesto debe superar una guarda fija implementada en `chatter.py`. Esa guarda exige que el borrado sea una secuencia de palabras completas al inicio de la línea (tras un marcador de lista o encabezado), que termine en puntuación o en una terminación conectiva coreana, que deje contenido restante y que no contenga dígitos, rutas, nombres de fichero, pares `key=value`, mezclas de latino con hangul, kana o ideogramas CJK, ni niveles o etiquetas de log al inicio (`panic:`, `ERROR:`, `Caused by:`, `경고:`, entre otros).

El entrenamiento se realizó sobre el dataset `slopdam/log-slop` (versión v8), generado a partir de slopdam 1.1.0, que incluye español (20 % de las filas), aperturas dentro de líneas JSON, logfmt y con marca de tiempo, y líneas de etiqueta en inglés y coreano. El split de test emplea plantillas de mensaje, aperturas, etiquetas y formas de log que no aparecen en entrenamiento. No se especifica en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO (no aplica a un clasificador de tokens). Para japonés y chino, la puntuación de ancho completo (`、，！？。`) también delimita palabras, y los tramos que terminan en dos puntos de ancho completo nunca se borran, ya que suelen ser etiquetas (`状態：`, `来源：`).

## Capacidades

- Clasificación de tokens para detectar aperturas conversacionales en logs y mensajes de consola.
- Eliminación de aperturas con capitalización del siguiente token (etiqueta UPPER).
- Soporte multilingüe en inglés, coreano, japonés, chino y español.
- Procesamiento de líneas JSON (`msg`, `message`), logfmt (`msg`, `message`, `error`, `errmsg`) y líneas con marca de tiempo y nivel, aislando solo el mensaje.
- Integración con las reglas deterministas de slopdam (perfil de lector) antes de la inferencia.
- Exportación ONNX int8 para ejecución en navegador con onnxruntime-web, sin envío de datos a servidor.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un etiquetador.

## Casos de uso

- Limpieza de logs en producción: `tail -f app.log | slopdam clean --chatter` elimina aperturas conversacionales de cada línea en tiempo real, dejando el mensaje operativo intacto y preservando marcas de tiempo y niveles.
- Preprocesado de logs para sistemas de observabilidad: antes de indexar en Elasticsearch, Loki o Datadog, el modelo reduce el ruido y mejora la agrupación de mensajes similares, ya que las aperturas variables rompen los patrones de agrupación.
- Integración en pipelines de CI/CD: limpiar la salida de herramientas que usan asistentes de IA para generar mensajes, de modo que los logs de build sean legibles y comparables entre ejecuciones.
- Ejecución en el navegador para herramientas de desarrollo: la exportación ONNX int8 permite limpiar logs pegados en una página web sin enviar datos a ningún servidor, útil en entornos con requisitos de privacidad.
- Normalización de logs multilingües: en equipos con servicios que emiten mensajes en coreano, japonés, chino o español, el modelo unifica el formato eliminando aperturas en los cinco idiomas soportados.
- Limpieza de salidas de agentes y asistentes: cuando un asistente de IA genera mensajes de estado o consola con aperturas conversacionales, el modelo las elimina antes de almacenar o mostrar la salida.
- Procesamiento por lotes de ficheros de log históricos: la API `strip()` permite limpiar listas de líneas en Python, adecuada para tareas de post-procesado y análisis retrospectivo.

## Benchmarks y rendimiento

Resultados sobre log-slop v8 (split `test` con aperturas, plantillas y formas de log no vistas en entrenamiento):

| Métrica | v3 | v2 | Umbral de release |
|---|---:|---:|---:|
| `test`: aperturas no vistas eliminadas (exact match), fuera de alcance excluidas | 93,3 % (446 de 478) | 81,6 % | 90 % |
| `test`: ídem, inglés / coreano / japonés / chino / español | 80,6 % / 92,9 % / 97,1 % / 97,2 % / 100 % | 66,7 % / 85,8 % / 94,1 % / 97,2 % / 70,2 % | — |
| `test`: aperturas no vistas eliminadas, todas | 91,2 % (446 de 489) | 79,8 % | — |
| `test`: otras filas sin cambios | 100 % (3.998) | 94,6 % | 99,5 % |
| `test`: negativos difíciles sin cambios | 100 % (1.158) | — | 100 % |
| Set manuscrito 10: líneas de contenido sin cambios | 20 de 20 | 18 de 20 | 20 de 20 |
| Set manuscrito 10: aperturas eliminadas | 23 de 24 | 23 de 24 | 18 de 24 |
| Sets manuscritos 3 / 4 (en, ko): aperturas eliminadas | 20 / 16 de 24 | 23 / 20 de 24 | — |

La exportación ONNX int8 reproduce la salida del modelo PyTorch en 4.484 de 4.487 líneas del split `test` y obtiene los mismos diez scores. La paridad entre `chatter.js` y `chatter.py` se verificó en 5.469 líneas, todas iguales.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (134,7 M de parámetros); unos 130-200 MB en int8.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada puede ejecutar el modelo con holgura.
- Cabe en cualquier GPU consumer y en CPU: el modelo es lo bastante pequeño para inferencia en CPU con latencia de milisegundos por línea.
- Opciones de despliegue: transformers (PyTorch), onnxruntime-web (navegador), integración mediante el paquete `slopdam[chatter]`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de tokens de este tamaño.
- Latencia y throughput: no se publican cifras concretas en la información disponible; por el tamaño del modelo y el procesamiento línea a línea, se espera un throughput alto en CPU.

## Comparativa con modelos similares

No se han identificado en la información proporcionada modelos comparables de la misma categoría (clasificadores de tokens para limpieza de aperturas conversacionales en logs). La comparativa con alternativas genéricas de clasificación de tokens o con modelos de limpieza de texto no está disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| slopdam/chatter-tagger | 134,7 M | 512 tokens | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo detecta aperturas conversacionales; los adverbios de relleno (`Successfully`, `성공적으로`) quedan fuera de alcance y se gestionan con listas de palabras en slopdam.
- No puede distinguir aperturas no vistas en japonés o chino que terminan en dos puntos de ancho completo, por lo que esos tramos nunca se borran.
- Tramos de una sola palabra latina seguidos de dos puntos ASCII (`Source:`, `Nivel:`) nunca se borran, ya que suelen ser etiquetas; `Quick update:` sí puede borrarse.
- Llamar al modelo sin la guarda `chatter.py` no está soportado: el modelo por sí solo puede proponer borrados incorrectos.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos en la clasificación; la guarda mitiga este riesgo, y los negativos difíciles se mantuvieron sin cambios al 100 % en el test.
- Limitación de contexto de 512 tokens por línea, suficiente para mensajes de log típicos pero no para líneas excepcionalmente largas.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas.
- El rendimiento en español es alto en el test (100 %), pero el set manuscrito específico de español no se detalla en la información disponible.
- El modelo está afinado sobre la salida de las reglas de slopdam (perfil de lector); usarlo sobre texto no procesado por esas reglas puede degradar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/slopdam/chatter-tagger
- Repositorio slopdam: https://github.com/slopdam/slopdam
- Space de slopdam (demo en navegador): https://huggingface.co/spaces/slopdam/slopdam
- Dataset log-slop: https://huggingface.co/datasets/slopdam/log-slop
- Modelo base: https://huggingface.co/distilbert/distilbert-base-multilingual-cased
- Paquete onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
