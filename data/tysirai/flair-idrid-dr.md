# tysirai/FLAIR-IDRiD-DR

## Resumen

FLAIR-IDRiD-DR v2 es un modelo de clasificación multiclase de imágenes de fondo de ojo para graduar la retinopatía diabética en cinco niveles (0 a 4), publicado por TysirAI bajo el identificador `tysirai/FLAIR-IDRiD-DR`. Se construye como un *rebuild* del encoder de la fundación retina FLAIR (Silva-Rodriguez et al., Medical Image Analysis 99, 103357, 2025), que permanece congelado, al que se le añade una cabeza lineal de regresión logística ajustada específicamente sobre el conjunto de entrenamiento oficial de IDRiD (413 imágenes).

La relevancia del modelo reside en que demuestra una receta de adaptación parámetro-eficiente: en lugar de reentrenar el encoder visión-lenguaje de FLAIR, se extraen características y se ajusta un clasificador lineal con regularización fuerte (C = 0,01). El resultado en el split de test de IDRiD es un kappa cuadrático de 0,774 (intervalo de confianza del 95 %: 0,650 a 0,867), con exactitud del 66,0 %, exactitud balanceada del 52,6 % y F1 macro de 53,1 %.

El repositorio ocupa 0,1 GB y se distribuye bajo licencia Apache-2.0. La versión v2 elimina la copia redundante de los pesos del encoder: en la primera carga descarga el fichero original de Hugging Face y genera el mismo `model.safetensors`; `head.safetensors` contiene únicamente los tensores propios de la cabeza. Se trata de un modelo de uso exclusivamente en investigación y no está destinado a diagnóstico clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FLAIR congelado (modelo fundacional visión-lenguaje de retina) más cabeza lineal de regresión logística |
| Parametros totales | No disponible (el repositorio no desglosa el recuento de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de imagen única) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento: varios (datasets públicos del paper FLAIR); IDRiD: CC-BY-4.0 |
| Formato de pesos | safetensors (`model.safetensors` para el encoder y `head.safetensors` para la cabeza) |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder `tysirai/FLAIR@v1`, derivado del modelo FLAIR original y cargado desde el repositorio del autor bajo Apache-2.0. Este encoder se mantiene completamente congelado. Sobre sus características se ajusta una regresión logística de scikit-learn con estandarización de características integrada en la propia cabeza, con parámetro de regularización C = 0,01. La cabeza se entrenó con las 413 imágenes del split oficial de entrenamiento de IDRiD; el valor de C se seleccionó mediante kappa cuadrático sobre un subconjunto de 41 imágenes con semilla 0, dado que el split oficial no incluye partición de validación.

Los datos de entrenamiento del encoder provienen de los conjuntos públicos de fondo de ojo del paper FLAIR (pretrain), de los datasets `tysirai/RFMiD-Cls@v1` (pretrain) y `tysirai/IDRiD-Cls@v1` (pretrain y train). No se han publicado datos sobre número total de tokens, composición exacta del dataset de pretraining ni técnicas de alineamiento como RLHF o DPO. La interfaz expone una entrada `images` de tipo imagen y devuelve `cls:logits` (tensor B×C), `cls:probs` (opcional) y `cls:label` (opcional, int64).

## Capacidades

- Clasificación multiclase de imágenes de fondo de ojo en cinco grados de retinopatía diabética (0 a 4).
- Salida de logits, probabilidades y etiqueta predicha en una única pasada.
- Extracción de características de retina mediante el encoder fundacional FLAIR.
- Ajuste lineal con regularización (C = 0,01) y estandarización de características embebida.
- Inferencia por lotes (la salida tiene dimensión B×C).
- Sin capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo más allá de la clasificación visual.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- **Cribado asistido de retinopatía diabética en investigación clínica**: el modelo produce una etiqueta 0-4 y probabilidades por clase a partir de una imagen de fondo de ojo, adecuado para estudios poblacionales donde se necesita un primer filtrado y no un diagnóstico definitivo.
- **Evaluación de pipelines de clasificación médica**: sirve como referencia reproducible para comparar recetas de adaptación parámetro-eficiente (cabeza lineal con C = 0,01 sobre encoder congelado) frente a fine-tuning completo en IDRiD.
- **Aprendizaje por transferencia sobre retina**: la cabeza lineal puede sustituirse o entrenarse de nuevo sobre otros datasets de retinopatía manteniendo el encoder FLAIR congelado, reduciendo el coste de entrenamiento a minutos y a una GPU de consumo.
- **Prototipado clínico-epidemiológico**: el tamaño del repo (0,1 GB) y el formato safetensors facilitan la descarga y el despliegue en una estación de trabajo para validar el modelo con imágenes propias antes de pasar a producción.
- **Análisis retrospectivo de cohorts de imagen oculares**: la disponibilidad de probabilidades por clase permite analizar la incertidumbre y la distribución de grados en grandes lotes de imágenes con kappa cuadrático como métrica principal.
- **Docencia y formación en visión médica**: el código de ejemplo (carga con `tysirai.load` y acceso a logits/probs/label) y la métrica reportada con su intervalo de confianza lo hacen útil como caso de estudio de evaluación con pocos datos y sin split de validación.

## Benchmarks y rendimiento

| Dataset / Protocolo | Kappa cuadrático | IC 95 % | Exactitud | Exactitud balanceada | F1 macro |
|---|---|---|---|---|---|
| IDRiD test (retina/idrid-dr@v1) | 0,774 | 0,650 - 0,867 | 0,660 | 0,526 | 0,531 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; el modelo es de clasificación de imágenes y los únicos datos reportados corresponden al protocolo de IDRiD.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación del modelo; el tamaño del repositorio es de 0,1 GB (repartido entre `model.safetensors` y `head.safetensors`), aunque no se detalla el tamaño del encoder FLAIR.
- GPU recomendadas: no disponible.
- Cabeza lineal: por su naturaleza (regresión logística sobre características extraídas) la inferencia es muy ligera y funciona en CPU una vez calculadas las características del encoder.
- Despliegue: no se mencionan servidores de inferencia (vLLM, llama.cpp, Ollama, TGI); la carga se realiza mediante la API `tysirai.load("hf://tysirai/FLAIR-IDRiD-DR@v2")`, que requiere una versión de TysirAI posterior a v0.1.6 (las versiones anteriores cargan v1).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Rendimiento reportado | Disponibilidad |
|---|---|---|---|---|---|---|
| tysirai/FLAIR-IDRiD-DR v2 | Rebuild FLAIR + cabeza lineal | No disponible | No aplica | Apache-2.0 | Kappa cuadrático 0,774 en IDRiD test | Hugging Face |
| jusiro2/FLAIR | Modelo fundacional visión-lenguaje de retina | No disponible | No aplica | Apache-2.0 | No disponible | Hugging Face |
| tysirai/IDRiD-Cls@v1 | Dataset de clasificación IDRiD | No aplica | No aplica | No disponible | No disponible | Hugging Face |
| tysirai/RFMiD-Cls@v1 | Dataset de clasificación RFMiD | No aplica | No aplica | No disponible | No disponible | Hugging Face |

No se indican modelas comparables con métricas publicadas en la información disponible; la tabla recoge las piezas de la cadena de linaje del propio modelo.

## Limitaciones y advertencias

- **Uso exclusivamente en investigación**: el propio autor declara «Research use only; not for diagnosis». No debe emplearse para diagnóstico clínico de pacientes.
- **Exactitud balanceada baja (0,526)**: el modelo muestra un degradado notable hacia las clases mayoritarias; conviene revisar el rendimiento por clase antes de usarlo en producción.
- **Entrenamiento con solo 413 imágenes**: el split oficial de IDRiD no tiene validación y C se eligió sobre 41 imágenes con semilla 0, lo que introduce variabilidad en la selección del hiperparámetro.
- **Encoder congelado**: no hubo fine-tuning del encoder; agregar una cabeza más expresiva podría mejorar resultados pero el modelo publicado se limita a una regresión logística.
- **Verificación no independiente**: la métrica proviene del propio autor; el intervalo de confianza de kappa (0,650 a 0,867) es amplio.
- **Dependencia de TysirAI**: la carga requiere la librería `tysirai` en versión superior a v0.1.6; versiones previas descargan v1 en lugar de v2.
- **Licencia de datos**: los pesos y el código son Apache-2.0, pero los datos de entrenamiento mezclan datasets públicos del paper FLAIR y IDRiD (CC-BY-4.0), por lo que conviene revisar los términos de cada conjunto si se redistribuyen derivados.
- **Idiomas y modalidades**: solo imagen de fondo de ojo; no soporta texto, audio ni otras tareas médicas.

## Enlaces

- Hugging Face: <https://huggingface.co/tysirai/FLAIR-IDRiD-DR>
- Paper FLAIR (Silva-Rodriguez et al., Medical Image Analysis 99, 103357, 2025): no disponible enlace directo en la información proporcionada.
- Repositorio original: <https://github.com/jusiro/FLAIR>
- Pesos originales: <https://huggingface.co/jusiro2/FLAIR/resolve/5f6bdd0a068353dc41a896ba3abdd7c0f6d35938/model.safetensors>
- Encoder: <https://huggingface.co/tysirai/FLAIR@v1> (según la model card)
