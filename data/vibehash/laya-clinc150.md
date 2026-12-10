# VibeHash/laya-clinc150

## Resumen

laya-clinc150 es un ajuste fino supervisado del modelo base Laya, desarrollado por VibeHash, especializado en clasificación de intenciones con detección de consultas fuera de alcance (out-of-scope). El modelo resuelve un problema concreto en asistentes de voz y chatbots: distinguir entre peticiones que caen en alguna de las 150 intenciones de CLINC150 (banca, viajes, cocina, trabajo, small talk, etc.) y peticiones que no pertenecen a ninguna de ellas, devolviendo la etiqueta "none of these" en ese caso.

La relevancia del modelo reside en su calibración: proporciona una probabilidad por cada una de las 151 opciones en un único forward pass y su confianza está bien calibrada (ECE de 0,0499 en el conjunto de test), lo que permite aplicar selective prediction. Durante el ajuste se fijó un umbral de confianza de 0,9687 que permite al modelo actuar solo cuando está seguro y derivar el resto a un fallback, con una precisión del 98,6% entre las respuestas que emite.

El modelo cuenta con 421.293.830 parámetros y se distribuye en formato safetensors bajo licencia Apache 2.0. Está entrenado exclusivamente en inglés y su uso previsto es la clasificación de texto en pipelines de asistentes conversacionales, no la generación libre de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Laya, ajustado para clasificación de intenciones) |
| Parametros totales | 421.293.830 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 0,8 GB) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de convaiinnovations/laya sobre el conjunto de datos CLINC150 en su configuración "plus". No se detalla en la información disponible la arquitectura interna del modelo base Laya (transformer, híbrida u otra), más allá de que se trata de un modelo de 421 millones de parámetros y que la librería de inferencia asociada se denomina `laya` (versión 0.4.31). El ajuste se realizó con una sola semilla (seed 0) sobre una NVIDIA RTX 4070 SUPER, con fecha 2026-11-18.

El aspecto técnico más destacable es el procedimiento de calibración y selección de umbral: durante el entrenamiento se reservaron 400 consultas para ajustar un umbral de confianza orientado a alcanzar un 99% de precisión entre las respuestas emitidas, resultando un valor de 0,9687. El modelo produce una distribución de probabilidad sobre las 151 opciones (150 intenciones más "none of these") en un solo forward pass, lo que permite aplicar selective prediction sin coste adicional de inferencia. No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset más allá de CLINC150, ni si se emplearon técnicas de RLHF o DPO (no procede en un clasificador de este tipo).

## Capacidades

- Clasificación de intenciones en 150 categorías de CLINC150 (banca, viajes, cocina, trabajo, small talk y otras).
- Detección de consultas fuera de alcance (out-of-scope) mediante la etiqueta "none of these" (label `oos`).
- Salida de probabilidad calibrada para cada una de las 151 opciones en un único forward pass.
- Selective prediction: aplicación de un umbral de confianza (0,9687) para decidir cuándo actuar y cuándo derivar a fallback.
- Clasificación de texto en inglés exclusivamente.
- No soporta tool calling, function calling, generación de texto libre, razonamiento multi-paso, visión ni audio según la información disponible.
- Inferencia tanto en GPU como en CPU (se reportan resultados en ambas).

## Casos de uso

- Enrutamiento de intenciones en asistentes de voz: el modelo clasifica cada petición del usuario en una de las 150 intenciones de CLINC150 y, gracias a su calibración, permite derivar a un flujo de fallback las consultas dudosas o fuera de alcance, reduciendo respuestas erróneas en producción.
- Atención al cliente automatizada en banca: con una precisión del 95,0% en consultas in-scope y detección de out-of-scope del 71,6%, puede enrutar consultas sobre saldos, transferencias o historial de gastos a los agentes o flujos adecuados.
- Triaje de consultas en asistentes de viajes: clasifica peticiones de reservas de restaurantes, vuelos o alojamiento, y envía a fallback las que no encajan en el catálogo de intenciones soportadas.
- Control de calidad y monitorización: el ECE de 0,0499 permite usar la confianza del modelo como señal fiable para detectar consultas ambiguas o mal formuladas y priorizar su revisión humana.
- Sistemas de bajo coste en CPU: con una latencia mediana de 24 ms por consulta en CPU y unos 13 ms por consulta en lotes de 32 en GPU, es adecuado para despliegues con requisitos de latencia moderados y sin GPU dedicada.
- Filtrado previo en pipelines conversacionales: actuar como primera etapa que descarta o deriva consultas antes de invocar modelos generativos más costosos, ahorrando cómputo en las peticiones que no corresponden a ninguna intención conocida.
- Investigación en selective prediction: el umbral fijado y las métricas de calibración publicadas lo convierten en un punto de referencia reproducible para estudiar el compromiso entre cobertura y precisión en clasificación de intenciones.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test "plus" de CLINC150 (5.500 consultas: 4.500 in-scope y 1.000 out-of-scope), una sola semilla, GPU RTX 4070 SUPER.

| Metrica | Laya sin ajustar | laya-clinc150 |
|---|---|---|
| Precisión in-scope (de 4.500) | 2.352 (52,3%) | 4.277 (95,0%) |
| Intervalo de confianza al 95% (in-scope) | 50,8 a 53,7% | 94,4 a 95,6% |
| Recall out-of-scope (de 1.000) | 490 (49,0%) | 716 (71,6%) |
| Confianza media declarada (5.500) | 0,666 | 0,955 |
| Error de calibración (ECE, menor es mejor) | 0,251 | 0,050 |

Con el umbral de 0,9687 aplicado al test:

| Metrica | Valor |
|---|---|
| Consultas in-scope atendidas | 3.795 de 4.500 (84,3%) |
| Aciertos entre las atendidas | 3.741 (98,6%) |
| Consultas out-of-scope que pasan el umbral | 83 de 1.000 (8,3%) |

Comparación con resultados publicados en el paper de CLINC150 (Larson et al. 2019, Tabla 2, columna "OOS+"):

| Modelo | Precisión in-scope | Recall out-of-scope |
|---|---|---|
| BERT (tamaño no especificado en el paper) | 96,7% | 59,2% |
| Rasa | 90,9% | 66,0% |
| laya-clinc150 (sin umbral) | 95,0% | 71,6% |

El autor indica que el modelo es 1,7 puntos inferior a BERT en precisión in-scope y 12,4 puntos superior en recall out-of-scope, y superior a Rasa en ambas métricas. Con umbral, detiene el 91,7% de las consultas out-of-scope pero solo atiende el 84,3% de las in-scope.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 421 millones de parámetros y pesos en safetensors (repo de 0,8 GB), la inferencia en FP32 requeriría aproximadamente 1,7 GB de VRAM, y en FP16 alrededor de 0,9 GB, aunque estas cifras no las proporciona el autor.
- GPU recomendadas: el autor reporta mediciones en una RTX 4070 SUPER; por tamaño, el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Cabe en GPU de consumo: sí, según el tamaño del modelo y los pesos publicados.
- Opciones de despliegue: la librería oficial es `laya` (versión 0.4.31), instalable vía pip; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: mediana de 24 ms por consulta individual y percentil 95 de 26 ms en GPU; aproximadamente 13 ms por consulta en lotes de 32. En CPU se reportan resultados equivalentes en la primera centena de consultas del test, con diferencias de confianza de hasta 0,07 en una consulta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión in-scope (CLINC150 plus) | Recall out-of-scope | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| laya-clinc150 | 421.293.830 | no disponible | 95,0% | 71,6% | Apache 2.0 | Hugging Face |
| BERT (paper CLINC150) | no disponible | no disponible | 96,7% | 59,2% | no disponible | no disponible |
| Rasa (paper CLINC150) | no disponible | no disponible | 90,9% | 66,0% | no disponible | no disponible |

No se dispone de información sobre otros ajustes finos comparables de Laya ni sobre modelos de clasificación de intenciones con detección de out-of-scope y calibración publicada en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se ha evaluado su comportamiento en otros idiomas.
- El recall out-of-scope es del 71,6% sin umbral: 284 de las 1.000 consultas fuera de alcance reciben una intención, con especial confusión en las categorías directions (16), vaccines (13) y order (11).
- Entre las intenciones, transactions y calendar aciertan el 76,7% de las veces; yes, restaurant reviews, how busy, pin change y report fraud, el 80%. La confusión más frecuente es transactions tomada por spending history (6 de 30).
- El modelo es ligeramente sobreconfiado: declara 0,955 de media y acierta en el 90,8% de las 5.500 consultas; las consultas con confianza entre 0,95 y 0,98 aciertan el 93,1%, y las de 0,98 o más, el 97,9%.
- El umbral de 0,9687 reduce la cobertura al 84,3% de las consultas in-scope; el compromiso entre cobertura y precisión debe evaluarse para cada caso de uso.
- Las confidencias pueden variar ligeramente entre CPU y GPU (hasta 0,07 en una consulta), por lo que una consulta cercana al umbral puede caer a un lado u otro según el hardware.
- Es imprescindible formular la consulta exactamente con la instrucción y las 151 opciones en el mismo orden que en `questions.json`; alterar el formato invalida los resultados.
- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso.
- Los resultados reportados provienen de una sola semilla de ajuste y de un único conjunto de test; no se han verificado de forma independiente (verified: false en el model-index).
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base convaiinnovations/laya y del dataset CLINC150.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VibeHash/laya-clinc150
- Modelo base Laya: https://huggingface.co/convaiinnovations/laya
- Dataset CLINC150: https://huggingface.co/datasets/clinc/clinc_oos
- Sitio del autor: https://vibehash.org
- Paper de CLINC150 (Larson et al. 2019): no disponible en la información proporcionada
