# yesdoo/yesdoo-TH

## Resumen

yesdoo TH es un sistema de reconocimiento automático del habla (ASR) para tailandés que combina un modelo base congelado con un adaptador LoRA de rango 8 y un clasificador logístico que decide, a partir del audio, cuándo aplicar dicho adaptador. Lo desarrolla el usuario yesdoo sobre el reconocedor iApp OpenThai2.1 ASR Offline, y aborda un problema concreto: una actualización del decodificador puede mejorar la transcripción con micrófonos lejanos pero degradarla con micrófonos cercanos. La propuesta es usar las características acústicas de la grabación para seleccionar los pesos del decodificador de forma condicional.

El modelo no entrena el backbone: mantiene congelado el reconocedor iApp (aproximadamente 3,3 GB) y añade un adaptador LoRA sobre el decodificador, junto con un clasificador que estima la similitud con la condición de micrófono distante. La decisión se toma una sola vez, a partir del primer segmento, y se aplica a todo el archivo. El sistema transcribe voz tailandesa de forma offline tras la instalación y no traduce idiomas ni etiqueta hablantes.

La relevancia de esta ficha es acotada: se trata de un proyecto experimental con métricas muy ajustadas (mejoras de centésimas de punto porcentual en CER) y sin descargas ni validación externa en el momento de redactarla. Es útil como ejemplo de adaptación condicional mediante LoRA y como referencia para quienes trabajan con ASR tailandés en entornos offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (backbone iApp OpenThai2.1 ASR Offline) con adaptador LoRA de rango 8 en el decodificador y clasificador logístico de selección |
| Parametros totales | no disponible (el backbone ocupa aproximadamente 3,3 GB en disco) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de hasta tres minutos en la demo local) |
| Tipos de cuantizacion | no disponible (pesos en Safetensors; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | tailandés (th) |
| Licencia | openthai-community-license-1.1 |
| Formato de pesos | Safetensors (adapter.safetensors y gate.safetensors), distribuidos también en un ZIP con código y loader |

## Arquitectura y entrenamiento

El sistema parte de un encoder congelado que produce 1.280 canales. Sobre esas activaciones se construyen características de 5.120 dimensiones concatenando medias y desviaciones típicas por canal sobre todas las posiciones y sobre las primeras 64 posiciones; estas se estandarizan con estadísticas de entrenamiento y se recortan al rango de −8 a 8. Un clasificador logístico calcula una probabilidad p y activa el adaptador cuando p ≥ 0,90. El clasificador se entrenó con 19.702 vistas de entrenamiento, de las cuales 11.668 corresponden a ejemplos de micrófono distante.

El adaptador es un LoRA de rango 8 sobre el decodificador, con matrices A de 8×1280 y B de 1280×8, aplicado con escala 2: W_eff = W + 2gBA, donde g es la decisión binaria del clasificador. Cuando g = 0 se usan los pesos originales; cuando g = 1 se suma la actualización aprendida. Los datos de entrenamiento y evaluación citados incluyen los conjuntos nectec/LOTUSDIS y google/fleurs, además de grupos propios de evaluación (reuniones y micrófonos distantes). No se documentan detalles sobre RLHF, DPO ni el número total de tokens de audio empleados.

## Capacidades

- Transcripción de voz tailandesa a texto en modo offline tras la instalación inicial.
- Selección condicional del decodificador según las características acústicas del audio (aplicar o no el adaptador LoRA).
- Decodificación con búsqueda por haces (5 beams) o greedy (1 beam) mediante la CLI incluida.
- Comparación en la demo local entre selección automática, reconocedor sin modificar y LoRA siempre activo.
- Procesamiento de grabaciones de hasta tres minutos en la demo de escritorio.
- No traduce idiomas, no etiqueta hablantes y no entrena con las grabaciones del usuario.
- No se documenta soporte de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción offline de reuniones grabadas con micrófonos lejanos: el clasificador activa el adaptador cuando detecta características de micrófono distante, condición en la que el CER baja de 43,678% a 43,452% en la evaluación del autor.
- Archivado de audio en entornos sin conectividad: el sistema funciona localmente tras descargar el backbone y no envía datos a servicios externos.
- Evaluación comparativa de adaptadores LoRA en ASR: la CLI permite alternar entre base, LoRA siempre activo y selección condicional sobre el mismo audio, útil para reproducir experimentos.
- Prototipado de ASR tailandés en investigación: el proyecto incluye notebook de Colab, demo de navegador local y scripts de evaluación con recuentos por dominio.
- Preprocesado de material audiovisual tailandés para subtitulado: la transcripción puede servir como borrador que un revisor humano corrige, dado que los errores siguen siendo frecuentes en condiciones difíciles.
- Docencia y demostración de gating acústico: el clasificador logístico sobre características del encoder es un ejemplo sencillo y reproducible de selección de pesos guiada por audio.
- Integración en pipelines de investigación con verificación de integridad: el notebook valida código y pesos contra hashes SHA-256 embebidos, lo que facilita la reproducibilidad.

## Benchmarks y rendimiento

Resultados de CER ponderado por caracteres sobre 38.493 clips en seis grupos de evaluación tailandeses, según el autor:

| Decodificacion | iApp base | LoRA siempre activo | yesdoo TH condicional |
|---|---:|---:|---:|
| Greedy | 12,235% | 12,312% | 12,222% |
| Cinco haces | 12,050% | 12,122% | 12,027% |

El experimento preseleccionado (LoRA en todos los clips con greedy) aumentó el error en 0,077 puntos porcentuales. La selección automática con cinco haces redujo el error en 0,0225 puntos porcentuales respecto a la base correspondiente, con intervalo de confianza del 95% emparejado de −0,040 a −0,004 puntos, sin corrección por comparaciones múltiples. En micrófonos distantes el CER pasó de 43,678% a 43,452%, con mejora en 8 de 11 reuniones. El autor indica que Paxa PoopeyASR FP32 alcanzó 13,734% en su evaluación, que el backbone iApp es unas 16 veces mayor y que no se reclama ninguna posición oficial en el Thai ASR Leaderboard.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el backbone pesa aproximadamente 3,3 GB en disco y el adaptador y el clasificador son de tamaño reducido (rango 8), por lo que la inferencia cabe previsiblemente en GPUs de consumo con 8 GB o más, aunque el autor no publica cifras de VRAM.
- GPU recomendadas: no disponibles; el proyecto se distribuye para ejecución local y en Google Colab, sin especificar modelos de GPU.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del backbone, pero no confirmado por el autor.
- Opciones de despliegue: loader propio incluido en el ZIP, CLI `transcribe.py`, demo de escritorio `demo/studio.py` en el puerto 8765 (configurable con `YESDOO_PORT`) y notebook de Colab. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (evaluacion del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yesdoo TH | no disponible (backbone ~3,3 GB) | no disponible | 12,027% (5 haces, condicional) | openthai-community-license-1.1 | Hugging Face, 0 descargas |
| iApp OpenThai2.1 ASR Offline | no disponible (~3,3 GB) | no disponible | 12,050% (5 haces) | no disponible en esta ficha | Hugging Face (iapp) |
| Paxa PoopeyASR FP32 | no disponible | no disponible | 13,734% | no disponible en esta ficha | no disponible en esta ficha |

La comparación se limita a los datos publicados por el autor; no se dispone de resultados independientes ni de especificaciones completas de los modelos alternativos.

## Limitaciones y advertencias

- Las mejoras son muy pequeñas (0,0225 puntos porcentuales en CER con cinco haces) y el intervalo de confianza incluye valores próximos a cero; no hay corrección por comparaciones múltiples.
- El clasificador estima similitud con la condición de micrófono distante, no precisión de la transcripción; puede seleccionar mal los pesos.
- En archivos largos, un cambio de micrófono tras el primer segmento deja la decisión inicial aplicada a todo el archivo.
- Los errores siguen siendo frecuentes en condiciones de micrófono distante (CER en torno al 43%), por lo que se recomienda revisar las transcripciones antes de usarlas.
- Solo soporta tailandés; no traduce, no etiqueta hablantes y no entrena con las grabaciones del usuario.
- La licencia openthai-community-license-1.1 es de tipo "other": deben revisarse sus términos antes de un uso comercial.
- Los dos pesos Safetensors no funcionan como pipeline autónomo de Transformers; es necesario usar el loader incluido en el ZIP.
- El repositorio muestra 0 descargas y 0 likes en el momento de redactar la ficha, sin validación externa conocida.
- No se han documentado sesgos específicos ni riesgos de alucinación más allá de los errores propios de ASR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yesdoo/yesdoo-TH
- Modelo base: https://huggingface.co/iapp/OpenThai2.1-ASR-Offline-20261212
- Repositorio GitHub: https://github.com/yesdoo/yesdoo-TH
- Notebook de Colab: https://colab.research.google.com/github/yesdoo/yesdoo-TH/blob/main/yesdoo-TH.ipynb
- Descarga del proyecto completo: https://huggingface.co/yesdoo/yesdoo-TH/resolve/main/yesdoo-TH.zip?download=true
- Documento de método: https://github.com/yesdoo/yesdoo-TH/blob/main/METHOD.th.md
- Experimentos completos: https://github.com/yesdoo/yesdoo-TH/blob/main/EXPERIMENTS.md
- Resultados por dominio: https://github.com/yesdoo/yesdoo-TH/blob/main/evidence/beam-study/beam-results.json
- Análisis de reuniones: https://github.com/yesdoo/yesdoo-TH/blob/main/evidence/meeting-analysis.json
- Comparación con Paxa: https://github.com/yesdoo/yesdoo-TH/blob/main/evidence/beam-study/paxa-comparisons.json
- Thai ASR Leaderboard: https://thai-asr-leaderboard.visai.ai/
- Paper de LoRA (arXiv 2106.09685): https://arxiv.org/abs/2106.09685
- Dataset LOTUSDIS: https://huggingface.co/datasets/nectec/LOTUSDIS
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
