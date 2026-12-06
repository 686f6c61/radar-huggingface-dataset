# slopdam/chatter-tagger

## Resumen

chatter-tagger es un modelo de clasificación de tokens (token classification) desarrollado por slopdam que tiene un único cometido: eliminar las muletillas conversacionales que los asistentes de IA anteponen a los mensajes de log y consola, en inglés, coreano, japonés y chino. No genera texto: etiqueta cada pieza de palabra como KEEP, DELETE o UPPER, de modo que solo puede borrar palabras y capitalizar la siguiente. Está pensado para ejecutarse después de las reglas deterministas de slopdam, que ya se encargan de guiones, emoji y markdown.

El modelo parte de distilbert-base-multilingual-cased y cuenta con 134.736.387 parámetros (unos 135 millones), lo que lo sitúa en la gama de modelos pequeños y ligeros aptos para CPU. Su relevancia radica en que resuelve un problema que las listas de palabras no pueden cubrir: hay demasiadas formas de decir "Great news!" o "살펴보겠습니다" como para enumerarlas, y el modelo aprende a reconocer aperturas no vistas.

La versión actual se ha entrenado sobre log-slop v6, que añade japonés y chino (20 % de filas cada uno) respecto a v5, y se distribuye con licencia Apache 2.0, pesos safetensors y una exportación ONNX int8 de 129 MB para ejecución en navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilación de BERT) |
| Parametros totales | 134.736.387 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (exportación ONNX `onnx/model_int8.onnx`, 129 MB); safetensors en precisión completa |
| Idiomas soportados | inglés, coreano, japonés, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un DistilBERT multilingüe (distilbert-base-multilingual-cased) afinado para token classification con tres etiquetas: KEEP, DELETE y UPPER. Al ser un encoder destilado, su coste computacional es bajo en comparación con los modelos generativos, lo que permite inferencia en CPU con latencias de milisegundos. La tarea se formula como etiquetado por pieza de palabra, sin generación autoregresiva, lo que elimina por diseño el riesgo de que el modelo reescriba contenido.

El entrenamiento se realizó sobre el dataset slopdam/log-slop en su versión v6, generado a partir de la rama principal de slopdam. La evaluación se hace sobre una partición `test` con plantillas de mensajes, aperturas, etiquetas, líneas señuelo y formas de log que nunca aparecen en entrenamiento. El conjunto de datos incluye un 20 % de filas en japonés y otro 20 % en chino. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre el uso de RLHF o DPO; el modelo se evalúa con exact match y no con métricas generativas.

La innovación principal no está en la arquitectura sino en el sistema de guardas: toda eliminación propuesta por el modelo debe pasar por un guard fijo (`chatter.py`) que solo la aplica si se trata de una secuencia de palabras completas al inicio de la línea (tras un marcador de lista o encabezado), termina en puntuación o en una terminación conectiva coreana, deja algo detrás y no contiene dígitos, rutas, nombres de fichero, `key=value`, mezcla de latino con hangul, kana o ideogramas CJK, ni un nivel o etiqueta de log al inicio. En japonés y chino, la puntuación de ancho completo también termina palabra, y un tramo que acabe en dos puntos de ancho completo nunca se elimina.

## Capacidades

- Eliminación de aperturas conversacionales en mensajes de log y consola en inglés, coreano, japonés y chino.
- Etiquetado por pieza de palabra con tres clases (KEEP, DELETE, UPPER) sin generación de texto libre.
- Capitalización de la palabra siguiente tras una eliminación, cuando procede.
- Protección de números, identificadores, URL y rutas: solo pueden conservarse o eliminarse, nunca modificarse.
- Detección y respeto de niveles y etiquetas de log (`panic:`, `ERROR:`, `Caused by:`, `ValueError:`, `경고:`, `エラー：`, `错误：`), que impiden la eliminación.
- Manejo de puntuación de ancho completo en japonés y chino como delimitador de palabra.
- Ejecución en navegador mediante ONNX int8 y onnxruntime-web, con paridad casi total respecto a PyTorch (4.551 de 4.552 líneas idénticas en el conjunto `test`).
- No cubre adverbios de relleno como "Successfully" o "성공적으로"; esos quedan fuera del alcance y se gestionan con listas de palabras en slopdam.

## Casos de uso

- Limpieza de logs en producción: integrado en un pipeline de ingestión, el modelo elimina aperturas como "Great news!" o "好的，" de cada línea antes de indexar en sistemas como Elasticsearch o Loki, reduciendo ruido y mejorando la agrupación de mensajes.
- Monitorización en tiempo real: con latencias de 2,5 ms de mediana y 7,3 ms en p99 por línea en CPU (ONNX int8), puede procesar flujos de log en vivo mediante `tail -f app.log | slopdam clean --chatter` sin introducir cuello de botella.
- Normalización de logs multilingües: equipos con servicios en inglés, coreano, japonés y chino pueden aplicar una misma capa de limpieza sin mantener listas de palabras por idioma, gracias al entrenamiento multilingüe sobre log-slop v6.
- Herramientas de desarrollador en el navegador: la exportación ONNX int8 permite ejecutar la limpieza en el cliente (como en el Space de slopdam), sin enviar logs a un servidor, útil para visores de log o extensiones de IDE.
- Preprocesado para análisis de logs: al eliminar aperturas conversacionales antes de tareas de clustering o detección de anomalías, se reduce la dimensionalidad del texto y se evitan falsos positivos por prefijos variables.
- Limpieza de salidas de asistentes de IA en pipelines de CI/CD: cuando un agente genera mensajes de estado o resúmenes de despliegue, el modelo recorta las muletillas y deja el contenido operativo (por ejemplo, "Deployed api: 3 pods") listo para registros y notificaciones.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre log-slop v6 (conjunto `test` y conjuntos escritos a mano):

| Metrica | Resultado | Umbral de release |
|---|---:|---:|
| `test`: aperturas no vistas eliminadas (exact match), excluyendo las que acaban en `：` | 90,7 % (343 de 378) | 90 % |
| `test`: mismo cálculo, inglés / coreano / japonés / chino | 99,3 % / 87,8 % / 77,3 % / 91,7 % | |
| `test`: aperturas no vistas eliminadas, todas | 84,3 % (343 de 407) | |
| `test`: otras filas sin cambios | 100 % (4.145) | 99,5 % |
| `test`: negativos difíciles sin cambios | 100 % (1.130) | 100 % |
| Conjunto escrito a mano 7 (ja, zh): líneas de contenido sin cambios | 20 de 20 | 20 de 20 |
| Conjunto escrito a mano 7 (ja, zh): aperturas eliminadas | 21 de 24 | 18 de 24 |
| Conjunto escrito a mano 6 (ja, zh): contenido / aperturas | 20 de 20 / 22 de 24 | |
| Conjunto escrito a mano 5 (ja, zh): contenido / aperturas | 20 de 20 / 18 de 24 | |
| Conjunto escrito a mano 4 (en, ko): contenido / aperturas | 20 de 20 / 21 de 24 | |
| Conjunto escrito a mano 3 (en, ko): contenido / aperturas | 20 de 20 / 23 de 24 | |
| ONNX int8: `test` aperturas no vistas, `：` excluidas / todas | 90,5 % (342 de 378) / 84,0 % | 90 % |
| ONNX int8: otras filas / negativos difíciles / conjunto 7 | 100 % / 100 % / 20 de 20, 21 de 24 | |
| ONNX int8: por línea en CPU (onnxruntime), mediana / p99 | 2,5 ms / 7,3 ms | |

Las tres aperturas que falla el conjunto 7 terminan en `：` (`報告いたします：`, `郑重通知：`, `划重点：`), que el guard conserva por diseño.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 135 millones de parámetros; la exportación ONNX int8 ocupa 129 MB en disco.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU es suficiente. En GPU el modelo se ejecuta con holgura en menos de 1 GB de VRAM.
- Cabe en cualquier GPU consumer e incluso en CPU: el modelo está diseñado para inferencia ligera.
- Opciones de despliegue: transformers (PyTorch), onnxruntime (incluido onnxruntime-web para navegador), integración con el paquete `slopdam[chatter]` mediante `strip` o `--chatter`.
- Latencia y throughput: 2,5 ms de mediana y 7,3 ms en p99 por línea en CPU con ONNX int8; el throughput no se especifica en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| slopdam/chatter-tagger | 134,7 M | no disponible | Token classification (limpieza de aperturas en logs) | Apache 2.0 | Hugging Face, ONNX para navegador |
| distilbert-base-multilingual-cased | 135 M (aprox.) | 512 tokens | Modelo base multilingüe (encoder) | Apache 2.0 | Hugging Face |
| Modelos de limpieza basados en reglas (slopdam) | no aplica | no aplica | Reglas deterministas de limpieza de logs | Apache 2.0 | GitHub, paquete pip |

La comparación directa con otros taggers especializados no está disponible en la información proporcionada. Frente a distilbert-base-multilingual-cased, chatter-tagger es un afinamiento específico para la tarea de etiquetado de aperturas, con guardas externas que limitan las eliminaciones. Frente a las reglas deterministas de slopdam, cubre las aperturas que una lista de palabras no puede enumerar.

## Limitaciones y advertencias

- El modelo solo etiqueta palabras; no genera texto. No debe usarse como modelo generativo ni para tareas fuera del etiquetado de aperturas en logs.
- No cubre adverbios de relleno como "Successfully" o "성공적으로"; esos se gestionan con listas de palabras en slopdam.
- Las aperturas que terminan en dos puntos de ancho completo (`：`) nunca se eliminan por diseño, lo que reduce la cobertura en japonés y chino (77,3 % en japonés en el conjunto `test`).
- El rendimiento en japonés es inferior al de los demás idiomas (77,3 % en `test` frente a 99,3 % en inglés).
- Toda eliminación pasa por un guard fijo; si el guard no la aprueba, la línea queda exactamente como estaba. Esto limita los falsos positivos pero también la cobertura.
- No se dispone de información sobre sesgos específicos del modelo; al derivar de distilbert-base-multilingual-cased, podría heredar sesgos del corpus multilingüe original.
- Riesgo de alucinación bajo por diseño (no genera texto), pero puede proponer eliminaciones incorrectas que el guard debe filtrar.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del dataset log-slop.
- El modelo se carga desde este repositorio en una revisión fijada por slopdam; llamarlo sin el guard no está soportado según la model card.

## Enlaces

- Hugging Face: https://huggingface.co/slopdam/chatter-tagger
- Repositorio slopdam: https://github.com/slopdam/slopdam
- Space de slopdam: https://huggingface.co/spaces/slopdam/slopdam
- onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
- Modelo base: https://huggingface.co/distilbert/distilbert-base-multilingual-cased
- Dataset: https://huggingface.co/datasets/slopdam/log-slop
