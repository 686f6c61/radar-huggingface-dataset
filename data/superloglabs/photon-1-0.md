# superloglabs/photon-1.0

## Resumen

Photon 1.0 es un modelo pequeno de deteccion de anomalias en logs disenado para ejecutarse en CPU. Lo desarrolla superloglabs y no es un modelo generativo al uso: es un sistema de clasificacion y puntuacion construido sobre un encoder BERT de 12 capas afinado a partir de `BAAI/bge-small-en-v1.5`. Lee lineas de log en bruto en ventanas de 100 lineas, marca las ventanas anomalas y nombra la plantilla de log sospechosa detras de cada alerta, pensando siempre en un investigador posterior (un agente LLM o una persona) que valida o descarta cada sospecha.

La relevancia del modelo esta en su planteamiento operativo para AIOps: aprende en linea de los veredictos del investigador desde la primera linea de un sistema que nunca ha visto, sin datos de calentamiento ni etiquetas previas del sistema objetivo. Combina un enmascarador en C que normaliza campos variables (numeros, IPs, rutas, identificadores hex, fechas) con un encoder que puntua cada plantilla una sola vez y un adaptador Ridge en linea que ajusta las puntuaciones segun los veredictos acumulados.

El modelo es muy compacto: 44.009.867 parametros usados en inferencia (33,4M del encoder de puntuacion y las cabezas mas 10,6M de las capas superiores de referencia), con pesos en FP32 y un total de unos 179 MB en los ficheros principales. Su licencia es Apache-2.0 y esta orientado exclusivamente a logs en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder BERT de 12 capas (base `bge-small-en-v1.5`) con cabezas de puntuacion y adaptador Ridge en linea |
| Parametros totales | 44.009.867 en inferencia (33.360.000 encoder afinado + 3.083 cabezas + 10.646.784 capas superiores de referencia) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de 100 lineas de log |
| Tipos de cuantizacion | No disponible (pesos distribuidos en FP32) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (encoder en formato Hugging Face, cabezas y anclas en safetensors) |

## Arquitectura y entrenamiento

El modelo parte de `BAAI/bge-small-en-v1.5` (MIT) con las capas 0-5 y los embeddings congelados; solo se afinan las capas 6-11. Sobre ese encoder se anaden cabezas de puntuacion de 3.083 parametros que producen una distribucion de severidad en 5 niveles, log-odds de severidad grave, log-odds de fallo si/no y direccion de alerta por fuente. El repo incluye ademas `reference_upper.safetensors`, con las capas 6-11 sin modificar del encoder original, que junto con la mitad inferior compartida reconstruye el encoder de referencia usado para calcular caracteristicas de similitud. La mitad inferior (22,6M parametros) es compartida entre ambos encoders.

El entrenamiento se hizo sobre plantillas de log enmascaradas y etiquetas de linea de cuatro logs publicos de HPC: BGL (4,75M lineas), Liberty (10M), Spirit (5M) y Thunderbird (10M), procedentes de LogHub y del USENIX Computer Failure Data Repository. Se contaron 6.011 plantillas por sistema (4.843 distintas entre los cuatro). El profesor fue `Qwen/Qwen3-8B` (Apache-2.0), ejecutado localmente una vez por plantilla sin nombres de sistema ni etiquetas en el prompt, que aporta la distribucion de severidad y el log-odds de fallo. El alumno se entreno 4 epocas sobre los cuatro sistemas con perdida KL hacia la severidad del profesor, en 27,95 s sobre una GPU Apple M-series. El pipeline de inferencia incluye un enmascarador en C (`_fastmask.c`) que sustituye campos variables por `<*>` y conserva ceros literales como `<0>`, cachea las puntuaciones por plantilla y ajusta la decision por ventana con un modelo Ridge en linea sobre embeddings y n-gramas hasheados.

## Capacidades

- Deteccion de anomalias en ventanas de 100 lineas de log en bruto, con puntuacion por ventana.
- Nombrado de la plantilla de log sospechosa detras de cada alerta (como maximo una por alerta).
- Puntuacion de severidad en 5 niveles y log-odds de fallo si/no por plantilla.
- Aprendizaje en linea a partir de veredictos de un investigador (fault o benign), con cache permanente por plantilla y actualizacion del adaptador antes de la siguiente ventana.
- Funcionamiento zero-shot sin investigador: alerta y nombra sospechosos, pero no se adapta al sistema.
- Enmascarado automatico de campos variables (numeros, IPs, rutas, IDs hex, fechas) para construir plantillas.
- Ejecucion en CPU con un solo hilo por defecto.
- Capacidad de recibir solo el cuerpo del mensaje o descartar los primeros N campos separados por espacios (`header_fields=N`).

## Casos de uso

- Monitorizacion de logs de alta volumeria en produccion: Photon actua como primera etapa de cribado en CPU, marcando ventanas anomalas y nombrando la plantilla sospechosa para que un agente LLM o un operador la revise, reduciendo el volumen de revision manual.
- Sistemas con vocabulario de log en evolucion: al aprender en linea desde la primera linea de un sistema desconocido, es adecuado para entornos donde no existen datos etiquetados de fallo del sistema objetivo y el catalogo de mensajes cambia con frecuencia.
- Triaje en infraestructura HPC: los datos de entrenamiento provienen de BGL, Liberty, Spirit y Thunderbird, por lo que encaja en clusters de computacion de alto rendimiento con logs textuales en ingles.
- Integracion en pipelines de AIOps con investigador automatico: el modelo expone una interfaz `investigator(template) -> True/False/None`, lo que permite conectar un LLM que devuelva el veredicto y alimentar el adaptador en linea sin intervencion humana.
- Reduccion de coste de LLM en observabilidad: al puntuar cada plantilla una sola vez y cachear el resultado, las plantillas repetidas se resuelven como consulta de diccionario, evitando llamadas repetidas al investigador.
- Despliegue en entornos sin GPU: con 179 MB de pesos en FP32 y ejecucion en un solo hilo de CPU, puede correr en contenedores ligeros o nodos de borde donde no hay acelerador disponible.
- Analisis forense de incidentes: la capacidad de nombrar la plantilla sospechosa y su severidad ayuda a priorizar la revision de logs historicos de un sistema concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona cifras de BGL/Liberty/Spirit/Thunderbird asociadas a los checkpoints de validacion leave-one-system-out incluidos en `reproduction/`, pero no se detallan los valores numericos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta disenado para CPU. Los ficheros principales ocupan unos 179 MB en FP32.
- GPU recomendadas: no requiere GPU. El entrenamiento del alumno se completo en 27,95 s sobre una GPU Apple M-series.
- Cabe en cualquier equipo consumer: el runtime funciona en CPU con un solo hilo por defecto; requiere Python ≥ 3.10 y un compilador de C (Linux o macOS) para construir el enmascarador.
- Opciones de despliegue: paquete `photon_runtime` instalable desde `git+https://github.com/superloglabs/photon`, con CLI `python -m photon_runtime detect` y API `PhotonDetector.from_pretrained`. Depende de `torch`, `transformers`, `safetensors`, `scikit-learn` y `numpy`. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Photon 1.0 | 44,0M en inferencia | Ventanas de 100 lineas | Deteccion de anomalias en logs en CPU con aprendizaje en linea | Apache-2.0 | Hugging Face y GitHub |
| `BAAI/bge-small-en-v1.5` | 33,4M (encoder base) | 512 tokens | Embeddings de texto general | MIT | Hugging Face |
| `Qwen/Qwen3-8B` | 8B | No disponible | LLM generativo usado como profesor en el entrenamiento | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre Photon 1.0 y alternativas especificas de deteccion de anomalias en logs en la informacion proporcionada.

## Limitaciones y advertencias

- Sin investigador, el modelo funciona en zero-shot y no se adapta al sistema; las cifras reportadas asumen un investigador que responde a cada plantilla escalada.
- No detecta anomalias compuestas solo por plantillas rutinarias en orden inusual o a tasas normales (anomalias de secuencia o temporizacion).
- Solo soporta texto de log en ingles.
- Los logs cuya informacion relevante este exclusivamente en campos numericos quedan enmascarados como `<*>` y pierden senal.
- No apto para alertas de seguridad critica sin revision humana.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si hay riesgo de falsos positivos y de que una plantilla no juzgada siga alertando indefinidamente en modo zero-shot.
- La licencia Apache-2.0 permite uso comercial, pero el modelo depende de `bge-small-en-v1.5` (MIT) y su profesor fue Qwen3-8B (Apache-2.0); conviene verificar el cumplimiento de las licencias de las dependencias.
- El repo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica poca validacion externa por parte de la comunidad.
- La fecha de creacion indicada (2026-12-02) es posterior a la fecha habitual de referencia; conviene verificar la procedencia del artefacto antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/superloglabs/photon-1.0
- Codigo, runtime y paper: https://github.com/superloglabs/photon
- Pesos: https://huggingface.co/superloglabs/photon-1.0
- LogHub (datos de logs): https://github.com/logpai/loghub
- USENIX Computer Failure Data Repository: https://www.usenix.org/cfdr
- Encoder base `BAAI/bge-small-en-v1.5`: https://huggingface.co/BAAI/bge-small-en-v1.5
- Profesor `Qwen/Qwen3-8B`: https://huggingface.co/Qwen/Qwen3-8B
