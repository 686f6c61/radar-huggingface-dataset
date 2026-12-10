# shashi0001/colexpand-14m

## Resumen

colexpand-14m es un modelo de lenguaje de 14 millones de parámetros desarrollado por el usuario shashi0001, obtenido mediante fine-tuning completo de EleutherAI/pythia-14m. Su tarea es muy concreta: expandir nombres de columnas crípticos de bases de datos a formas legibles en inglés, de modo que `cust_nm_tx_dt` se convierta en `customer name transaction date`. Resuelve un problema acotado pero recurrente en ingeniería de datos: la documentación de esquemas y la construcción de capas semánticas sobre catálogos con nomenclatura abreviada.

El modelo no pretende competir en capacidades generales. Está pensado para funcionar junto a un glosario de abreviaturas conocidas: el glosario resuelve lo que ya sabe y el modelo intenta adivinar el resto. Se distribuye con una licencia Apache 2.0 y un fichero auxiliar `lexicon.json.gz` con estadísticas de 4.647 palabras y pares de palabras observados en nombres de columnas, que permite resolver por diccionario buena parte del trabajo antes de recurrir a la red neuronal.

Su relevancia es la de un experimento pequeño y transparente sobre una tarea de nicho, con evaluación publicada por el propio autor que compara el modelo frente a un glosario simple y frente a un matcher léxico. Los resultados muestran que el modelo por sí solo rinde peor que las alternativas basadas en diccionario, lo que conviene tener en cuenta antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-NeoX, base Pythia-14m) |
| Parametros totales | 14.067.712 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16 según el repo base) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de EleutherAI/pythia-14m, un transformer decoder-only de la familia GPT-NeoX con 14 millones de parámetros. Sobre esa base se aplicó un fine-tuning completo de todos los pesos con AdamW, learning rate 0,0002, schedule coseno y early stopping sobre la pérdida de validación. El entrenamiento duró 1,2 minutos, con un máximo de 6 épocas y una mejor pérdida de validación de 1,745.

Los datos de entrenamiento son sintéticos. Nombres de columna legibles se abreviaron mediante diccionario, truncación y eliminación de vocales, se renderizaron en siete estilos de nomenclatura y se les asignaron pistas aleatorias. Además, se recolectaron nombres de columna de las sentencias CREATE TABLE del dataset b-mc2/sql-create-context (CC BY 4.0). El autor declara 0 nombres legibles y 0 pares reales usados en entrenamiento, y 0 pares reales reservados para test. No se emplearon esquemas propietarios. El formato de prompt (`abbr: ...`, `hints: ...`, `full:`) forma parte del modelo y debe respetarse exactamente.

## Capacidades

- Expansión de nombres de columna abreviados a palabras legibles en inglés, siempre en minúsculas.
- Aceptación de pistas (`hints`) que orientan la expansión de abreviaturas ambiguas ya conocidas.
- Generación determinista en el ejemplo del autor (`do_sample=False`), adecuada para tareas de normalización repetible.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni uso como agente.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe nula: solo inglés.
- No es un modelo de propósito general; su vocabulario y su capacidad de razonamiento son muy limitados.

## Casos de uso

- Catalogación de datos: dado un esquema con columnas como `cstmr_nm_tx_dt`, el modelo propone una versión legible que un humano revisa antes de incorporarla al catálogo. Es adecuado porque la tarea es exactamente la que se entrenó y el coste de un error es bajo al haber revisión humana.
- Borrador de capa semántica: al definir métricas y dimensiones sobre un almacén de datos, el modelo sugiere nombres legibles para columnas heredadas, que luego se contrastan con el glosario corporativo.
- Documentación automática de pipelines: en la generación de documentación de tablas y vistas, el modelo rellena descripciones preliminares de columnas crípticas para que el equipo de datos las valide.
- Preprocesado en herramientas de linaje de datos: como paso previo a un matcher léxico, el modelo puede proponer expansiones que después se comparan con `lexicon.json.gz` para decidir la versión final.
- Asistencia en migraciones de esquemas: al trasladar tablas antiguas a un nuevo modelo de datos, el modelo ayuda a mapear nombres abreviados a nombres descriptivos en la nueva definición.
- Enriquecimiento de metadatos en un catálogo tipo DataHub o similar: integrado como servicio ligero (14M de parámetros), puede procesar lotes de nombres de columna y devolver sugerencias que se almacenan como metadatos candidatos.
- Prototipado de investigación sobre abreviaturas: sirve como base pequeña y reproducible para estudiar la expansión de abreviaturas con datos sintéticos, dado su bajo coste de entrenamiento (1,2 minutos).

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. `test_seen` contiene palabras vistas en entrenamiento; `test_unseen`, solo palabras no vistas; `test_real`, pares reales del autor nunca entrenados. La fila "glossary" es un diccionario simple sin modelo.

| Test set | Backend | n | Exact match | Word accuracy |
|---|---|---|---|---|
| test_seen | glossary | 336 | 29,8% | 49,5% |
| test_seen | lexicon | 336 | 61,0% | 71,5% |
| test_seen | model | 336 | 33,6% | 46,7% |
| test_seen | hybrid | 336 | 60,1% | 72,1% |
| test_seen (pattern only) | glossary | 242 | 4,5% | 31,1% |
| test_seen (pattern only) | lexicon | 242 | 55,8% | 67,6% |
| test_seen (pattern only) | model | 242 | 30,6% | 44,6% |
| test_seen (pattern only) | hybrid | 242 | 56,6% | 69,9% |
| test_unseen | glossary | 2715 | 28,7% | 54,2% |
| test_unseen | lexicon | 2715 | 49,5% | 67,5% |
| test_unseen | model | 2715 | 1,7% | 29,0% |
| test_unseen | hybrid | 2715 | 48,8% | 68,9% |
| test_unseen (pattern only) | glossary | 1940 | 6,2% | 40,3% |
| test_unseen (pattern only) | lexicon | 1940 | 40,2% | 61,5% |
| test_unseen (pattern only) | model | 1940 | 0,5% | 27,2% |
| test_unseen (pattern only) | hybrid | 1940 | 40,1% | 63,9% |

Lectura de los datos: el modelo solo supera al glosario simple en `test_seen` (33,6% frente a 29,8% de exact match), pero queda por debajo del matcher léxico en todos los conjuntos. En `test_unseen` el modelo cae al 1,7% de exact match, lo que confirma que generaliza mal a palabras no vistas. El autor advierte además que los resultados del lexicon se obtuvieron con una lista general de palabras inglesas en tiempo de test; sin ella, los resultados de "unseen words" serían inferiores.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en fp32 (14M de parámetros ocupan unos 56 MB en fp32 y unos 28 MB en fp16), más el overhead del runtime de transformers.
- GPU recomendadas: cualquier GPU consumer moderna sirve; también es viable en CPU. No requiere A100 ni H100.
- Cabe en cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) y en Raspberry Pi o entornos sin GPU.
- Opciones de despliegue: transformers (uso indicado por el autor), text-generation-inference (el repo declara compatibilidad con endpoints), llama.cpp u Ollama si se convierte a GGUF, aunque el autor no publica pesos GGUF.
- Latencia y throughput: no disponibles de forma publicada. Por el tamaño, la latencia por petición en GPU consumer debería ser de milisegundos, pero no hay cifras oficiales.

## Comparativa con modelos similares

No se dispone de información sobre modelos directamente comparables en la misma tarea de expansión de nombres de columna. La comparación más relevante que publica el autor es contra los backends alternativos del mismo sistema:

| Alternativa | Tipo | Exact match (test_seen) | Exact match (test_unseen) | Licencia |
|---|---|---|---|---|
| colexpand-14m | modelo neuronal 14M | 33,6% | 1,7% | Apache 2.0 |
| glossary | diccionario simple | 29,8% | 28,7% | no aplica |
| lexicon | matcher léxico con `lexicon.json.gz` | 61,0% | 49,5% | incluido en el repo |
| hybrid | lexicon + modelo | 60,1% | 48,8% | Apache 2.0 |

Frente a modelos de lenguaje generales de mayor tamaño (por ejemplo, la familia Pythia completa o modelos instruct de 1B a 7B), colexpand-14m ofrece la ventaja de un coste de despliegue mínimo y una salida determinista, pero carece de razonamiento y de vocabulario general. No se han publicado comparaciones con esos modelos en la información disponible.

## Limitaciones y advertencias

- Modelo muy pequeño: vocabulario limitado y sin capacidad de razonamiento. Se esperan errores en palabras desconocidas y en abreviaturas ambiguas como `tx`, `cur` o `act`.
- Las abreviaturas sintéticas del entrenamiento difieren de cómo abrevian realmente las personas; el autor recomienda probar sobre esquemas propios antes de confiar en el modelo.
- Solo inglés. La salida es siempre en minúsculas.
- En `test_unseen` el exact match cae al 1,7%, muy por debajo del matcher léxico (49,5%); el modelo no generaliza bien a palabras no vistas.
- El formato de prompt es parte del modelo y debe respetarse literalmente; alterarlo degrada la salida.
- El fichero `lexicon.json.gz` no incluye una lista general de palabras inglesas; los resultados publicados del lexicon se obtuvieron con una lista externa en tiempo de test.
- Uso previsto como sugerencia con revisión humana; no debe usarse para generar nombres de columna en producción sin validación.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre la calidad de las expansiones.
- El modelo se creó en diciembre de 2026 según los metadatos del repo, con 0 descargas en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shashi0001/colexpand-14m
- Modelo base: https://huggingface.co/EleutherAI/pythia-14m
- Dataset de entrenamiento: https://huggingface.co/datasets/b-mc2/sql-create-context
- Fichero auxiliar: `lexicon.json.gz` dentro del repositorio del modelo
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
