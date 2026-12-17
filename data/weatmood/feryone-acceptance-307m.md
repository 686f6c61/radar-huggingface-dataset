# Weatmood/Feryone-acceptance-307m

## Resumen

Feryone-acceptance-307m es un modelo de clasificación de texto y toma de decisiones estructuradas desarrollado por Weatmood, afinado a partir de `intfloat/multilingual-e5-base`. Su función es leer un texto o registro JSON y responder preguntas frente a criterios suministrados: seleccionar una etiqueta (`choice`), puntuar un caso en una escala ordenada (`score`) o estimar la probabilidad de una respuesta afirmativa (`noul`). Está orientado a reglas de política, evidencia ausente, límites numéricos y escalas de valoración, además de extraer entidades como números, URL, nombres de usuario, teléfonos, correos, direcciones IP, identificadores de registro y fechas u horas.

La versión publicada es System One 307M v3, con 306.786.560 parámetros y pesos ternarios al estilo BitNet b1.58 (`-1`, `0`, `+1`) empaquetados a 1,5854 bits por parámetro, lo que reduce el checkpoint a 67,4 MiB. El modelo es bilingüe inglés-ruso y se distribuye bajo licencia Apache 2.0. Su relevancia radica en ofrecer decisiones estructuradas deterministas y de baja latencia en CPU (mediana de 91,0 ms en un Xeon E5-1650 v4 con seis hilos), como alternativa local a llamadas a APIs de modelos grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder derivado de `intfloat/multilingual-e5-base`, con pesos ternarios BitNet b1.58 |
| Parametros totales | 306.786.560 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria (`-1`, `0`, `+1`) empaquetada a 1,5854 bits por parametro; el loader de PyTorch expande a FP32 para inferencia en CPU |
| Idiomas soportados | Ingles y ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint propio `model.b158` (67,4 MiB) con cargador PyTorch incluido; no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo parte de `intfloat/multilingual-e5-base`, un encoder transformer multilingüe, y se afina como clasificador de decisiones estructuradas. Los pesos se almacenan en formato ternario BitNet b1.58, con valores `-1`, `0` y `+1` empaquetados a 1,5854 bits por parámetro, incluyendo factores de escala y metadatos en un archivo de 67,4 MiB. El cargador PyTorch suministrado expande los pesos a FP32 para ejecutar la inferencia en CPU.

El ajuste fino se centró en reglas de política, detección de evidencia ausente, límites numéricos y escalas de valoración. La model card menciona una atribución de datos de entrenamiento y un aviso MIT del modelo upstream, pero no detalla el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se documenta ninguna innovación de decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de texto con salida de etiqueta (`choice`) frente a criterios proporcionados.
- Puntuación de casos en escalas ordenadas (`score`).
- Estimación de probabilidad de respuesta afirmativa (`noul`).
- Seguimiento de reglas de política y detección de evidencia ausente.
- Manejo de límites numéricos y comparaciones de umbral.
- Extracción de entidades: números, URL, nombres de usuario, teléfonos, correos electrónicos, direcciones IP, identificadores de registro y fechas u horas.
- Procesamiento de registros JSON además de texto libre.
- Bilingüe inglés y ruso.
- Servidor local con API HTTP (`POST /v1/decisions` en `http://127.0.0.1:8770`) y script `feryone.py` para peticiones puntuales.
- No se documenta soporte de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y un conjunto de criterios de categoría y devuelve la etiqueta (`choice`) correspondiente; en el benchmark del autor obtiene 10/10 en la categoría de enrutamiento de soporte, lo que lo hace adecuado para triaje previo a un agente humano.
- Evaluación de solicitudes contra políticas internas: se le pasa un registro JSON con los campos de la solicitud y las reglas aplicables, y responde si cumple o no (`choice`) o con una probabilidad (`noul`); el autor reporta 13/20 en reglas de política en el seguimiento, por lo que conviene usarlo como filtro de primera pasada con revisión humana en casos límite.
- Puntuación de casos en escalas de valoración: para encuestas, evaluaciones de calidad o priorización de incidencias, devuelve un `score` en una escala ordenada; el seguimiento reporta 17/20 en escalas de valoración.
- Extracción y validación de datos técnicos: identifica números, URL, correos, IP, identificadores y fechas en registros para normalizar campos antes de almacenarlos; obtiene 9/10 en la categoría de datos técnicos del benchmark.
- Procesamiento local de baja latencia en CPU: con una mediana de 91,0 ms y un percentil 95 de 278,2 ms en un Xeon E5-1650 v4 con seis hilos, es viable para servicios de decisión en línea sin GPU.
- Despliegue en entornos con restricciones de memoria: el checkpoint de 67,4 MiB permite incluirlo en contenedores pequeños o dispositivos edge, aunque la expansión a FP32 en tiempo de inferencia aumenta el consumo de memoria en ejecución.
- Filtrado bilingüe inglés-ruso: útil en plataformas que reciben contenido en ambos idiomas y necesitan aplicar las mismas reglas de decisión.

## Benchmarks y rendimiento

El benchmark compartido del autor contiene 60 preguntas en inglés y ruso repartidas en seis categorías. Los resultados publicados son:

| Categoria | System One 62M | 307M v1 | 307M v2 | Feryone (307M v3) | Jev 1.13 |
|---|---:|---:|---:|---:|---:|
| Assistant commands | 2/10 | 9/10 | 9/10 | 9/10 | 10/10 |
| Support routing | 5/10 | 9/10 | 10/10 | 10/10 | 10/10 |
| Policy rules | 3/10 | 5/10 | 6/10 | 7/10 | 10/10 |
| Facts and negation | 7/10 | 7/10 | 8/10 | 8/10 | 10/10 |
| Rating scales | 4/10 | 9/10 | 7/10 | 8/10 | 10/10 |
| Technical data | 1/10 | 3/10 | 9/10 | 9/10 | 10/10 |
| Total correct | 22/60 | 42/60 | 49/60 | 51/60 | 60/60 |
| Accuracy | 36,7% | 70,0% | 81,7% | 85,0% | 100% |
| Median latency | 40,0 ms | 91,9 ms | 90,3 ms | 91,0 ms | 958,6 ms |
| 95th-percentile latency | 58,6 ms | 270,2 ms | 278,3 ms | 278,2 ms | 2.925,6 ms |

Seguimiento específico de reglas de política y escalas de valoración:

| Categoria | 307M v2 | Feryone (307M v3) |
|---|---:|---:|
| Policy rules | 10/20 | 13/20 |
| Rating scales | 11/20 | 17/20 |
| Total correct | 21/40 | 30/40 |

La latencia local se midió en un Intel Xeon E5-1650 v4 con seis hilos de CPU e incluye tokenización, inferencia y formateo de la respuesta; la latencia de Jev incluye el viaje de red a su API alojada. No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible. Las preguntas en ruso se muestran en traducción al inglés junto con los resultados de las ejecuciones en el idioma original.

## Requisitos de hardware

- Checkpoint en disco: 67,4 MiB en formato ternario empaquetado (`model.b158`).
- Memoria en inferencia: los pesos se expanden a FP32 con el cargador de PyTorch, por lo que el consumo en RAM es sensiblemente mayor que el tamaño del archivo; no se proporciona una cifra exacta de VRAM o RAM.
- CPU: el benchmark se ejecutó en un Intel Xeon E5-1650 v4 con seis hilos, con latencia mediana de 91,0 ms; no se especifica GPU recomendada.
- GPU: no se indica compatibilidad ni rendimiento en GPU en la información disponible.
- Despliegue: el paquete incluye `feryone.py` con modos `--request` y `--serve`, un servidor local en `http://127.0.0.1:8770` con `POST /v1/decisions` y el script `Start-Local-API.cmd` para Windows. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Throughput: no disponible; solo se publican latencias medianas y percentil 95.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (benchmark del autor) | Latencia mediana | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Feryone-acceptance-307m | 306.786.560 | No disponible | 85,0% (51/60) | 91,0 ms (CPU local) | Apache 2.0 | Hugging Face |
| System One 62M | No disponible | No disponible | 36,7% (22/60) | 40,0 ms (CPU local) | No disponible | Referenciado en la model card |
| 307M v2 | No disponible | No disponible | 81,7% (49/60) | 90,3 ms (CPU local) | No disponible | Referenciado en la model card |
| Jev 1.13 | No disponible | No disponible | 100% (60/60) | 958,6 ms (API remota) | No disponible | API alojada |

Los modelos comparados pertenecen a la misma familia de evaluación del autor; no se dispone de datos sobre alternativas externas de clasificación estructurada con los que comparar parámetros, contexto o licencia.

## Limitaciones y advertencias

- Las decisiones sobre reglas pueden variar según la redacción y la posición de la evidencia dentro del JSON.
- La evaluación detectó errores en casos de códigos ausentes, revocaciones, aprobaciones pendientes y límites numéricos.
- La precisión en reglas de política es la más baja de las categorías evaluadas (7/10 en el benchmark principal y 13/20 en el seguimiento), por lo que no es fiable sin supervisión en ese ámbito.
- Solo cubre inglés y ruso; no hay información sobre otros idiomas.
- No se documenta la longitud de contexto soportada, lo que limita el diseño de entradas largas.
- El modelo es un clasificador de decisiones, no un generador de texto generalista; no debe usarse para tareas fuera de su esquema de decisión.
- El uso comercial está permitido por la licencia Apache 2.0, pero el paquete incluye un aviso MIT del modelo upstream y atribuciones de datos de entrenamiento que conviene revisar antes de redistribuir.
- No se han publicado métricas de sesgo ni evaluaciones de alucinación independientes; el riesgo de respuestas incorrectas en decisiones binarias o de puntuación debe mitigarse con validación humana en flujos críticos.
- El rendimiento en GPU no está documentado; las cifras de latencia corresponden exclusivamente a CPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Weatmood/Feryone-acceptance-307m
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-base
- Esquema técnico (referenciado en la model card): `technical-schema.json`
- Informe de benchmark (PDF): `reports/Benchmark-Report.pdf`
- Casos de prueba completos (PDF): `reports/Test-Cases.pdf`
- Metadatos del checkpoint: `checkpoint-metadata.json`
- Sumas de verificación: `SHA256SUMS.txt`
- Aviso upstream MIT: `LICENSE-E5.txt`
- Fuentes de datos de entrenamiento: `docs/Data-Sources.md`
