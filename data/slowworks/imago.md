# slowworks/imago

## Resumen

Imago es un modelo de regresion tabular desarrollado por Superfive que estima las puntuaciones de los cinco grandes rasgos de personalidad (Big Five) a partir de respuestas parciales al cuestionario IPIP de 50 items. Concretamente, a partir de 20, 25 o 50 respuestas devuelve percentiles estimados e intervalos de prediccion para cada rasgo (Extraversion, Agreeableness, Conscientiousness, Emotional Stability e Intellect/Imagination). El modelo se distribuye como un unico archivo ONNX de 6,21 MB y permite puntuar respuestas completamente en local, sin conexion de red, por lo que los datos de los evaluados no salen del dispositivo.

La version publicada es la 1.0.0 y se entreno con 422.326respondientes, procedentes de la muestra autoseleccionada del Open-Source Psychometrics Project (OSPP). La inferencia se ejecuta en CPU y esta pensada para integrarse mediante ONNX Runtime en Python o Node.js. Su relevancia radica en la combinacion de tres factores: el modelo es muy pequeno, la licencia CC0-1.0 permite reutilizacion sin restricciones y la capacidad de evaluar con formularios reducidos (20 o 25 preguntas frente a las 50 originales) reduce la carga sobre el usuario.

No se trata de un modelo de lenguaje: es un regresor tabular con arquitectura basada en XGBoost (etiquetado como tal en los metadatos), no disponible en detalle en la model card. Tampoco se publica el numero de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion tabular basada en XGBoost, exportada a ONNX (detalles de capas no disponibles) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica (entrada tabular de 20, 25 o 50 respuestas) |
| Tipos de cuantizacion | No disponible (el artefacto ya pesa 6,21 MB en ONNX) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | CC0-1.0 |
| Formato de pesos | ONNX (`model.onnx`), acompanado de `config.json`, `questionnaire.json`, `adaptive.json` y `test-vectors.json` |

## Arquitectura y entrenamiento

Imago es un modelo de regresion tabular exportado a ONNX y ejecutable con ONNX Runtime. Los metadatos del repositorio indican XGBoost como tecnologia subyacente, aunque la model card no detalla el numero de arboles, la profundidad, el esquema de entrenamiento ni las features exactas de entrada. La interfaz del modelo soporta tres formularios: `mini_ipip` (20 items del Mini-IPIP), `bffm_50` (50 items del IPIP Big-Five Factor Markers) y `adaptive_25` (los mismos 20 items del Mini-IPIP mas cinco preguntas de seguimiento seleccionadas entre los 30 restantes).

El entrenamiento se realizo sobre 422.326 respondientes de la muestra del Open-Source Psychometrics Project. La puntuacion se genera ajustando una distribucion normal sobre la muestra de entrenamiento, de modo que las salidas son percentiles estimados con intervalo de prediccion por rasgo. No se informa de RLHF, DPO ni de otros metodos de alineacion, algo esperable en un modelo de regresion tabular. La seleccion adaptativa de las cinco preguntas adicionales se delega a una tabla de errores estimados en `adaptive.json`, que asigna presupuesto por rasgo segun la anchura del intervalo de prediccion del primer pase.

## Capacidades

- Estimacion de percentiles e intervalos de prediccion para los cinco rasgos del modelo Big Five a partir de 20 respuestas (`mini_ipip`), 25 (`adaptive_25`) o 50 (`bffm_50`).
- Seleccion adaptativa de cinco preguntas de seguimiento entre las 30 no administradas, con reparto de presupuesto por rasgo segun `adaptive.json`.
- Gestion de la direccion de las claves y del orden de las respuestas por parte del scorer de referencia, con validacion de identificadores duplicados.
- Inferencia local en CPU sin conexion de red, usando una unica sesion ONNX reutilizable.
- Integracion en Python 3.14 y Node.js 22.18 o superior como ejemplo incluido en el repositorio.
- No dispone de generacion de texto, codigo, tool calling, capacidades multimodales ni razonamiento multi-paso: es un regresor tabular.
- Multilingue solo en la documentacion; el cuestionario y los datos estan en ingles.

## Casos de uso

- **Evaluacion de personalidad dentro de una aplicacion web o movil**: el modelo permite administrar el Mini-IPIP de 20 items y obtener percentiles estimados e intervalos en el dispositivo, lo que evita enviar respuestas a un servidor. La licencia CC0-1.0 facilita su redistribucion en producto.
- **Cuestionarios adaptativos embebidos**: con `adaptive_25` se pueden administrar cinco preguntas de seguimiento elegidas segun los intervalos del primer pase, lo que reduce la carga percibida sin perder precision frente al formulario completo de 50 items.
- **Investigacion psicometrica**: los desarrolladores pueden recoger respuestas parciales en estudios con alta tasa de abandono y estimar percentiles como si se hubiese administrado el BFFM-50 completo, registrando los intervalos de prediccion como medida de incertidumbre.
- **Integracion en plataformas de salud u orientacion con requisitos de privacidad**: al ejecutarse en una unica sesion ONNX en local, encaja en entornos donde no se permite transmitir respuestas individuales a servicios en la nube.
- **Backend de reclutamiento o evaluacion interna**: el scorer devuelve percentiles e intervalos por rasgo; el intervalo permite modular la confianza de una recomendacion o derivar a una evaluacion presencial cuando la incertidumbre es alta.
- **Sistemas de autoconocimiento y coaching**: pueden ofrecer devoluciones cuantitativas basadas en percentiles comparados con la muestra de referencia de OSPP, siempre declarando el grupo de comparacion junto al resultado.
- **Prototipado rapido en Node.js o Python**: los ejemplos incluidos con `test-vectors.json` permiten verificar la integracion en pocos minutos y con dependencias minimas (ONNX Runtime y NumPy), lo que acelera pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de error (MAE, RMSE, correlacion con el cuestionario completo) ni comparaciones cuantitativas con modelos alternativos.

## Requisitos de hardware

- El modelo ocupa 6,21 MB en disco (un unico `model.onnx`) y se ejecuta en CPU; no requiere GPU.
- VRAM necesaria: no aplica; en GPU solo requeriria unos pocos MB, no cuantificados.
- GPU recomendadas: no disponibles; el caso de uso previsto es CPU.
- Cabe en cualquier equipo consumer, incluidos despliegues en navegador, moviles y entornos con recursos limitados, siempre que haya un runtime ONNX.
- Opciones de despliegue: ONNX Runtime para Python (ejemplo con `onnxruntime==1.24.1` y `numpy==2.4.2`) y `onnxruntime-node@1.24.1` para Node.js 22.18 o superior; no se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; por el tamano del artefacto caben inferencias en el rango de milisegundos en CPU, aunque no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Imago (Superfive, 1.0.0) | Regresion tabular (XGBoost en ONNX) | 6,21 MB | 20, 25 o 50 items | CC0-1.0 | Hugging Face `slowworks/imago` |
| Mini-IPIP original (psicometria clasica) | Cuestionario de 20 items con puntuacion convencional | no aplica | 20 items fijos | variable | openpsychometrics.org |
| BFFM-50 (IPIP) | Cuestionario de 50 items | no aplica | 50 items | variable | ipip.ori.org / openpsychometrics.org |

No se han identificado en la informacion disponible otros modelos de regresion tabular comparables publicados que cubran la misma tarea (estimacion adaptativa de Big Five a partir de respuestas parciales). La comparativa con los cuestionarios originales no es estricta, porque estos son instrumentos de medida y no modelos entrenados.

## Limitaciones y advertencias

- La muestra de entrenamiento procede de un test online autoseleccionado del Open-Source Psychometrics Project; el propio autor advierte de que no representa a la poblacion general. Los percentiles solo son interpretables frente a ese grupo de comparacion, que debe nombrarse siempre junto al resultado.
- Los percentiles se obtienen ajustando una distribucion normal a la muestra de entrenamiento; un percentil estimado del 80 no implica que exactamente el 80 % de los respondientes puntuen por debajo.
- El modelo no mide directamente los 50 items originales en formularios reducidos: estima lo que una persona podria haber obtenido, con intervalos de prediccion que en Mini-IPIP son amplios (en el ejemplo de la model card, anchuras de mas de 30 puntos percentiles en Extraversion).
- Las puntuaciones no son diagnosticas; el autor desaconseja inferir rankings o afirmaciones sobre personas sin contexto.
- Idiomas soportados: solo ingles. Los items y la logica de direccion de claves estan en ese idioma.
- En `adaptive_25` la seleccion admite reparto por rasgo con presupuesto fijo; la administracion debe respetar el orden y reiniciar la seleccion si cambia alguna respuesta inicial.
- Licencia CC0-1.0: permite uso comercial sin atribucion obligatoria, aunque conviene citar la fuente y la version.
- Al integrar, se recomienda fijar la revision del repositorio para que `model.onnx`, `config.json`, `questionnaire.json` y `adaptive.json` permanezcan sincronizados.
- El repositorio tiene 0 descargas y 0 likes en la fecha de consulta, y la version 1.0.0 se publico el 26 de diciembre de 2026, por lo que no existe validacion independiente reportada.

## Enlaces

- Hugging Face: https://huggingface.co/slowworks/imago
- Sitio del autor (Superfive): https://superfive.co
- Open-Source Psychometrics Project (datos brutos): https://openpsychometrics.org/_rawdata/
