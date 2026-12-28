# slopdam/chatter-tagger

## Resumen

`slopdam/chatter-tagger` es un modelo de etiquetado de tokens (*token classification*) desarrollado por el usuario slopdam, construido sobre `distilbert/distilbert-base-multilingual-cased`. Su función es eliminar las aperturas conversacionales que los asistentes de IA añaden al principio de mensajes de log y consola ("Great news!", "さて、", "¡Genial!") en inglés, coreano, japonés, chino y español.

El modelo no genera texto: etiqueta cada pieza de palabra como KEEP, DELETE o UPPER, y un módulo de salvaguarda determinista (`chatter.py`) decide si la eliminación se aplica. Se integra en la herramienta `slopdam` (`pip install "slopdam[chatter]"`) y en el flujo `tail -f app.log | slopdam clean --chatter`. Es relevante porque las reglas deterministas no cubren la variabilidad de las aperturas conversacionales, y este modelo resuelve esa tarea acotada con un DistilBERT multilingüe de 134,7 millones de parámetros.

El repositorio incluye una exportación ONNX int8 de 129 MB para ejecución en navegador mediante `onnxruntime-web`, con paridad casi total frente al modelo PyTorch (4.484 de 4.487 líneas idénticas en el conjunto `test` de log-slop).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer DistilBERT (base: `distilbert/distilbert-base-multilingual-cased`) |
| Parametros totales | 134.736.387 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (exportación ONNX `onnx/model_int8.onnx`, 129 MB) |
| Idiomas soportados | Inglés, coreano, japonés, chino y español (la metadata del Hub lista solo en y ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

Se trata de un modelo de clasificación de tokens (*token classification*) basado en DistilBERT multilingüe con case, con 134,7 millones de parámetros totales. Cada pieza de palabra recibe una etiqueta KEEP, DELETE o UPPER; no hay generación de texto propiamente dicha. El modelo se entrenó sobre el dataset `slopdam/log-slop` (versión v8), generado a partir de slopdam 1.1.0, que incorpora español (20% de las filas), aperturas dentro de líneas JSON, logfmt y con marca de tiempo, y líneas de etiqueta en inglés y coreano.

El conjunto `test` de v8 usa plantillas de mensaje, aperturas, etiquetas, líneas señuelo y formas de log ausentes en entrenamiento. Las filas con adverbios de relleno ("Successfully", "성공적으로") quedan excluidas porque están fuera del alcance del modelo y las gestiona una lista de palabras de slopdam. Además del conjunto generado, la evaluación incluye conjuntos escritos a mano de 44 líneas cada uno (24 aperturas, 20 líneas de contenido) por idioma y por tipo de línea estructurada.

La innovación principal no está en la arquitectura, sino en el esquema de etiquetado y la salvaguarda determinista: una eliminación solo se aplica si es un tramo de palabras completas al inicio de la línea (tras un marcador de lista o encabezado), termina en puntuación o en una terminación conectiva coreana (`-면`, `-로`, `-히`, etc.), deja contenido detrás y no contiene dígitos, rutas, nombres de fichero, pares `key=value`, mezclas de latino con hangul, kana o ideogramas CJK, ni un nivel o etiqueta de log al principio (`panic:`, `ERROR:`, `Caused by:`, `ValueError:`, `경고:`, `エラー：`, `错误：`, `Advertencia:`). En japonés y chino, la puntuación de ancho completo también delimita palabras, y un tramo terminado en dos puntos de ancho completo nunca se elimina. Por la misma razón, un tramo de una sola palabra latina con dos puntos ASCII (`Source:`, `Nivel:`, `Update:`) tampoco se elimina; sí puede eliminarse algo como `Quick update:`.

## Capacidades

- Etiquetado de tokens por pieza de palabra con tres etiquetas: KEEP, DELETE y UPPER.
- Eliminación de aperturas conversacionales al inicio de líneas de log y consola en inglés, coreano, japonés, chino y español.
- Capitalización de la palabra siguiente a una eliminación mediante la etiqueta UPPER.
- Extracción de la parte de mensaje en líneas JSON (`msg` o `message`), logfmt (`msg`, `message`, `error`, `errmsg`) y líneas con marca de tiempo y nivel, devolviendo el resto de la línea intacta.
- Integración con las reglas deterministas de slopdam (perfil *reader*), que se aplican antes del modelo porque este se entrenó sobre su salida.
- Exportación ONNX int8 para inferencia en navegador con `onnxruntime-web`, usando `chatter.js` como tokenizador, guarda y reconstrucción.
- Módulo `chatter.py` equivalente a `slopdam.chatter` para usar sin instalar slopdam.
- No soporta tool calling, agentes, generación de texto ni visión. No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Limpieza de logs en tiempo real: `tail -f app.log | slopdam clean --chatter` procesa cada línea, elimina aperturas conversacionales y conserva niveles, etiquetas y contenido estructurado.
- Normalización de logs generados por asistentes de IA en pipelines de observabilidad: el modelo extrae el mensaje de campos `msg` o `message` en JSON y logfmt y devuelve el resto de campos sin tocar.
- Reducción de ruido en consolas de aplicaciones multilingües: cubre inglés, coreano, japonés, chino y español en un único modelo, útil en equipos con salidas de depuración en varios idiomas.
- Procesamiento previo en el navegador: la exportación `onnx/model_int8.onnx` (129 MB) permite limpiar logs localmente con `onnxruntime-web` sin enviar datos a un servidor, como en el Space de slopdam.
- Integración en herramientas de depuración local: el módulo `chatter.py` con `ChatterTagger()(lines)` permite limpiar líneas ya procesadas por las reglas de slopdam sin instalar el paquete completo.
- Análisis de incidentes y agregación de logs: al eliminar aperturas irrelevantes y capitalizar la primera palabra de contenido, facilita el agrupamiento y el filtrado de mensajes repetidos.
- Enrutado y clasificación de líneas de error: al respetar etiquetas y niveles (`ERROR:`, `경고:`, `エラー：`, `Advertencia:`), las líneas con nivel o etiqueta se conservan intactas para sistemas de alerta.

## Benchmarks y rendimiento

Evaluado sobre log-slop v8. Las filas con adverbios de relleno están excluidas.

| Metrica | v3 | v2 | Umbral de release |
|---|---:|---:|---:|
| `test`: aperturas no vistas eliminadas (exact match), aperturas fuera de alcance excluidas | 93,3% (446 de 478) | 81,6% | 90% |
| `test`: igual, por idioma (en / ko / ja / zh / es) | 80,6% / 92,9% / 97,1% / 97,2% / 100% | 66,7% / 85,8% / 94,1% / 97,2% / 70,2% | — |
| `test`: aperturas no vistas eliminadas, todas | 91,2% (446 de 489) | 79,8% | — |
| `test`: resto de filas sin cambios | 100% (3.998) | 94,6% | 99,5% |
| `test`: negativos difíciles sin cambios | 100% (1.158) | — | 100% |
| Conjunto manual 10: líneas de contenido sin cambios | 20 de 20 | 18 de 20 | 20 de 20 |
| Conjunto manual 10: aperturas eliminadas | 23 de 24 | 23 de 24 | 18 de 24 |
| Conjuntos manuales 3 / 4 (en, ko): aperturas eliminadas | 20 / 16 de 24 | 23 / 20 de 24 | — |

Paridad ONNX: la exportación int8 en el navegador da la misma salida que el modelo PyTorch en 4.484 de 4.487 líneas del `test` de log-slop y la misma puntuación en el conjunto 10. La comprobación `hf/model/js_parity.py` verifica que `chatter.js` convierte las mismas etiquetas en el mismo texto que `chatter.py` en 5.469 líneas.

## Requisitos de hardware

- Inferencia PyTorch: 134,7 millones de parámetros; el peso en fp32 ocupa en torno a 0,54 GB (539 MB), aunque el tamaño del repositorio es de 1,9 GB por incluir ONNX y otros artefactos.
- Exportación ONNX int8: 129 MB, apta para ejecución en CPU y en navegador mediante `onnxruntime-web`.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU con 1-2 GB de VRAM, incluidas RTX 3060, RTX 4090 o tarjetas integradas, puede alojar el modelo. En CPU es viable para procesamiento de líneas.
- Opciones de despliegue: `transformers`, `onnxruntime` y `onnxruntime-web` para navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La paridad con la exportación int8 sugiere que la inferencia en navegador es práctica para lotes de líneas, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| slopdam/chatter-tagger | 134,7 M | Clasificación de tokens, limpieza de aperturas | No disponible | Apache 2.0 | Hugging Face, ONNX int8, Space |
| distilbert/distilbert-base-multilingual-cased | 134,7 M | Modelo base multilingüe | No disponible | Apache 2.0 | Hugging Face |
| Otros modelos de limpieza de logs | No disponible | No disponible | No disponible | No disponible | No disponible |

El único comparable directo documentado es su modelo base, del que hereda arquitectura y tamaño. No se han identificado en la información disponible otros modelos de la misma categoría específica de limpieza de aperturas conversacionales en logs.

## Limitaciones y advertencias

- El modelo no genera texto: solo etiqueta palabras, por lo que no puede reformular, resumir ni corregir contenido más allá de eliminar tramos y capitalizar.
- No se permite llamar al modelo sin la guarda `chatter.py`; la documentación indica explícitamente que ese uso no está soportado.
- Los adverbios de relleno (`Successfully`, `성공적으로`) están fuera de alcance y se gestionan con una lista de palabras; un adverbio no visto puede confundirse con contenido (por ejemplo, un bloque `finally` de Java).
- Los tramos de japonés o chino terminados en dos puntos de ancho completo nunca se eliminan, porque el modelo no distingue etiquetas no vistas (`状態：`, `来源：`) de aperturas.
- Los tramos de una sola palabra latina con dos puntos ASCII (`Source:`, `Nivel:`, `Update:`) nunca se eliminan; solo los de varias palabras (`Quick update:`).
- En negativos difíciles, el conjunto `test` alcanza 100% sin cambios, pero las aperturas no vistas en inglés se eliminan solo en el 80,6% de los casos (v3), frente al 92,9% en coreano o el 97,2% en chino y japonés.
- La metadata del Hub lista solo inglés y coreano, aunque la model card y los tags declaran también japonés, chino y español.
- Riesgo de alucinación: no aplica a la generación de texto al no haberla; el riesgo se limita a etiquetar erróneamente contenido como DELETE.
- La licencia Apache 2.0 permite uso comercial, con las obligaciones habituales de aviso y preservación de licencia.
- El modelo fue entrenado sobre la salida de las reglas de slopdam (perfil *reader*); ejecutarlo sobre líneas sin ese preprocesado puede degradar los resultados.
- Uso en producción: la portabilidad entre `chatter.py` y `chatter.js` está verificada en 5.469 líneas, y la paridad ONNX en 4.484 de 4.487 líneas, pero no hay datos de latencia ni de throughput publicados.

## Enlaces

- Hugging Face: https://huggingface.co/slopdam/chatter-tagger
- Repositorio slopdam: https://github.com/slopdam/slopdam
- Space de slopdam: https://huggingface.co/spaces/slopdam/slopdam
- Dataset: https://huggingface.co/datasets/slopdam/log-slop
- Modelo base: https://huggingface.co/distilbert/distilbert-base-multilingual-cased
- Paquete npm onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
