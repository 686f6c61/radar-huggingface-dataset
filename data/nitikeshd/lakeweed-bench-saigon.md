# nitikeshd/lakeweed-bench-saigon

## Resumen

LakeWeedBench · Saigon model es un clasificador binario de vegetación acuática desarrollado por el usuario de Hugging Face nitikeshd. No se trata de un modelo de lenguaje ni de una red neuronal profunda, sino de una regresión logística implementada sobre NumPy que se ejecuta íntegramente en CPU. Su tarea concreta es distinguir entre jacinto de agua (water hyacinth) y agua abierta a partir de reflectancias de superficie de Sentinel-2, complementadas con índices de vegetación NDVI y green NDVI.

El modelo se entrenó sobre 596 coordenadas etiquetadas manualmente en el río Saigón (Vietnam), lo que lo convierte en un artefacto muy especializado geográficamente. Su relevancia radica en que ofrece una alternativa ligera y reproducible a los enfoques de umbral fijo sobre NDVI, con una mejora sustancial de F1 en validación cruzada geográfica dentro de la misma región (98,01 % frente a 86,09 % del umbral NDVI ≥ 0,30).

Es importante subrayar que este repositorio no contiene pesos en formato safetensors ni GGUF, sino un fichero JSON con los coeficientes del modelo y un script Python auxiliar. La ficha siguiente adapta la estructura habitual de modelos generativos a la naturaleza real de este artefacto, indicando "no disponible" en todos aquellos parámetros que no aplican o no se han publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica (implementacion NumPy, ejecucion en CPU) |
| Parametros totales | no disponible (coeficientes en `model-saigon.json`, numero no publicado) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (entrada tabular por pixel/coordenada) |
| Tipos de cuantizacion | no disponible (coeficientes en JSON; sin versiones GGUF/INT8 publicadas) |
| Idiomas soportados | no aplica (clasificacion de imagenes, no procesamiento de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | JSON (`model-saigon.json`) + codigo Python (`lakeweed_model.py`) |

## Arquitectura y entrenamiento

El modelo es una regresion logistica binaria cuyas entradas son seis caracteristicas derivadas de Sentinel-2: reflectancia de superficie en azul, verde, rojo e infrarrojo cercano, mas NDVI y green NDVI. La implementacion vive en el modulo `lakeweed_model.py`, que expone las funciones `scene_features` (extraccion de caracteristicas por escena) y `predict` (inferencia), y depende de NumPy. No hay capas ocultas, atencion ni componentes de deep learning.

El entrenamiento se realizo sobre 596 coordenadas etiquetadas a mano en el rio Saigon, con dos clases: jacinto de agua y agua abierta. La model card no detalla el numero de epocas, la funcion de perdida exacta, el esquema de regularizacion ni la fecha de recogida de las etiquetas. La evaluacion reportada incluye validacion cruzada geografica en Saigon y una prueba de transferencia a la cobertura de Bellandur del 20 de marzo de 2019, que se describe mas abajo. No se menciona uso de RLHF, DPO ni tecnicas de aumento de datos.

## Capacidades

- Clasificacion binaria pixel a pixel de vegetacion acuatica (jacinto de agua) frente a agua abierta.
- Extraccion de caracteristicas espectrales a partir de escenas Sentinel-2 (azul, verde, rojo, NIR, NDVI, green NDVI).
- Generacion de mascaras booleanas de vegetacion sobre la rejilla de la escena, con gestion de pixeles invalidos mediante la variable `valid`.
- Ejecucion en CPU sin GPU, lo que permite desplegarlo en entornos de bajo coste.
- Reproducibilidad completa: pesos en JSON y codigo Python versionado en el repositorio.
- No soporta tool calling, agentes, razonamiento multi-paso, vision general, audio ni capacidades multilingues.

## Casos de uso

- Monitorizacion de jacinto de agua en el rio Saigon: el modelo clasifica cada pixel de una escena Sentinel-2 y produce una mascara booleana que permite estimar la superficie cubierta por vegetacion invasora en cada pasada del satelite.
- Seguimiento temporal de la proliferacion: al aplicar el modelo a series de escenas (el dataset de ejemplo incluye `2019-03-20.npz`), se puede construir una serie temporal de cobertura y detectar picos estacionales.
- Priorizacion de operaciones de limpieza: las mascaras generadas sirven para localizar las zonas con mayor densidad de jacinto y planificar la retirada mecanica o manual con mayor eficiencia.
- Validacion de umbrales NDVI en nuevos sensores: al comparar el modelo con el umbral fijo NDVI ≥ 0,30 se dispone de una referencia empirica para calibrar pipelines existentes en la region de Saigon.
- Prototipado rapido en entornos sin GPU: al ejecutarse en CPU con NumPy, puede integrarse en scripts de preprocesado o en un portatil para pruebas exploratorias antes de escalar a modelos mas pesados.
- Investigacion sobre transferencia geografica: la evaluacion en Bellandur (India) documenta el comportamiento del modelo fuera de su region de entrenamiento, lo que lo hace util como caso de estudio de generalizacion en teledeteccion.

## Benchmarks y rendimiento

| Evaluacion | Umbral fijo NDVI ≥ 0,30 (F1) | Modelo Saigon (F1) |
|---|---:|---:|
| Validacion cruzada geografica en Saigon | 86,09 % | 98,01 % |
| Cobertura retenida de Bellandur, 20 de marzo de 2019 | 98,62 % | 95,29 % |

La model card advierte que la puntuacion de Bellandur mide la concordancia de cobertura con un unico mapa de referencia de 2019 y que la reproduccion de limpieza no dispone de una puntuacion verificada de reaparicion. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU con NumPy y no requiere GPU.
- GPU recomendadas: ninguna; cualquier CPU moderna es suficiente para inferencia sobre escenas Sentinel-2.
- Cabe en cualquier equipo consumer: portatiles, Raspberry Pi o instancias cloud de gama baja, siempre que tengan Python y NumPy instalados.
- Opciones de despliegue: scripts Python directos con `lakeweed_model.py` y NumPy; no hay soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no publicados; dependera del tamano de la escena y de la implementacion de `scene_features`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LakeWeedBench · Saigon | Regresion logistica NumPy | no disponible | no aplica | F1 98,01 % (Saigon), 95,29 % (Bellandur) | no disponible | Hugging Face |
| Umbral fijo NDVI ≥ 0,30 | Regla heuristica | 0 | no aplica | F1 86,09 % (Saigon), 98,62 % (Bellandur) | no aplica | Implementacion trivial |
| Modelos de segmentacion profunda para vegetacion acuatica | CNN/transformer | no disponible | no aplica | no disponible | variable | variable |

No se dispone de datos publicados de otros modelos comparables en la informacion proporcionada; la comparativa se limita al umbral NDVI de referencia incluido en la propia model card.

## Limitaciones y advertencias

- Transferencia geografica limitada: el F1 cae del 98,01 % en Saigon al 95,29 % en Bellandur, y la propia model card reconoce que la definicion de etiquetas y la region influyen en el resultado.
- Entrenamiento con solo 596 coordenadas de una unica region, lo que reduce la robustez ante cambios de sensor, atmosfera o epoca del ano.
- La puntuacion de Bellandur se basa en un unico mapa de referencia de 2019; no hay validacion independiente con multiples fechas.
- La reproduccion de limpieza no cuenta con una puntuacion verificada de reaparicion de la vegetacion, por lo que no debe usarse como unica fuente para evaluar la eficacia de intervenciones.
- Licencia no especificada: no se puede confirmar el uso comercial sin consultar al autor.
- No apto para tareas de lenguaje, vision general, agentes ni tool calling; su ambito es exclusivamente la clasificacion espectral de vegetacion acuatica.
- Riesgo de falsos positivos en aguas con alta turbidez o presencia de otras plantas flotantes no representadas en el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nitikeshd/lakeweed-bench-saigon
- Dataset y atribucion: https://huggingface.co/datasets/nitikeshd/lakeweed-bench
- Benchmark reproducible en GitHub: https://github.com/nitikeshq/lakeweed-bench
