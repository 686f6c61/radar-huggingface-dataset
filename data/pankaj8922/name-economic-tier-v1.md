# Pankaj8922/name-economic-tier-v1

## Resumen

`Pankaj8922/name-economic-tier-v1` es un artefacto de aprendizaje automatico publicado en Hugging Face por el usuario Pankaj8922, distribuido en formato `joblib` y acompanado de un fichero de mapeo JSON (`nat_to_wb_tier.json`) y dos scripts de inferencia (`predict.py` y `predict_pyramid.py`). Por la nomenclatura de los ficheros y del ejemplo de uso (`predictor.predict("Haruki Murakami")`), el paquete predice una "pirámide" o nivel económico asociado a un nombre propio, tomando la nacionalidad o el nombre y consultando un mapa de niveles.

No es un modelo de lenguaje ni una red neuronal generativa: no hay pesos en `safetensors`, ni tokenizador, ni arquitectura transformer documentada. Se trata de un clasificador/regresor clasico serializado con `joblib` y apoyado en las dependencias `numpy`, `scikit-learn` y `scipy`, lo que apunta a un pipeline de scikit-learn. Su relevancia es minima: cero descargas, cero likes, repositorio de 0.0 GB y una model card sin información sobre entrenamiento, datos, metricas ni rendimiento.

Dado que el identificador incluye `economic-tier` y el repositorio se creo y actualizo el 30 de diciembre de 2026 en cuestion de minutos, se trata de un experimento personal o un artefacto de demostracion, sin indicios de validacion ni de uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de aprendizaje supervisado serializado con `joblib` (pipeline de scikit-learn, segun las dependencias declaradas); no disponible en detalle |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible; no se distribuyen pesos cuantizados |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `joblib` (`name_nat_model.joblib`), acompanado de `nat_to_wb_tier.json` y scripts `predict.py` y `predict_pyramid.py` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna mas alla del formato de serializacion (`joblib`) y las dependencias declaradas en la model card (`numpy`, `scikit-learn`, `scipy`). El punto de entrada documentado es la clase `NamePyramidPredictor`, construida con la ruta del modelo y la ruta del mapa de niveles, y con un unico metodo visible, `predict`, que recibe una cadena de nombre propio y devuelve una prediccion. Los nombres de los ficheros (`name_nat_model.joblib`, `nat_to_wb_tier.json`) sugieren una primera etapa de inferencia de nacionalidad o categoria a partir del nombre y una segunda etapa de consulta del nivel economico en el mapa JSON.

No se publica numero de ejemplos de entrenamiento, composicion del dataset, proceso de anotacion, tecnicas de regularizacion, ni si hubo ajuste de hiperparametros o validacion cruzada. Tampoco hay informacion sobre sesgo de etiquetado, fuentes de los datos economicos ni sobre la metodologia empleada para construir `nat_to_wb_tier.json`. Cualquier afirmacion sobre el proceso de entrenamiento seria especulativa.

## Capacidades

- Prediccion de una etiqueta o nivel a partir de un nombre propio, mediante `NamePyramidPredictor.predict`.
- Consulta de un mapa externo de niveles economicos por nacionalidad o categoria (`nat_to_wb_tier.json`).
- Inferencia local en Python puro, sin GPU ni librerias de deep learning.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agentes ni de razonamiento multi-paso.
- No se documentan capacidades multilingues; los idiomas soportados figuran como no disponibles.
- No dispone de modo de pensamiento ni de etiquetas think.

## Casos de uso

- Enriquecimiento de bases de datos de contactos: aplicar el predictor sobre una columna de nombres para asignar un nivel economico estimado y usar el resultado derivado como caracteristica adicional en un modelo de segmentacion, siempre que se valide antes su calidad.
- Analisis exploratorio de datos demograficos: el mapa `nat_to_wb_tier.json` permite agrupar nombres por nacionalidad estimada y nivel, util para visualizaciones iniciales o deteccion de patrones en un dataset propio.
- Prototipado docente: el repositorio sirve como ejemplo minimo de publicacion de un artefacto de scikit-learn en Hugging Face con `hf_hub_download` y un wrapper de inferencia, apto para talleres de despliegue de modelos clasicos.
- Pruebas de integracion de pipelines de datos: los scripts `predict.py` y `predict_pyramid.py` pueden usarse como fixture para validar que un entorno tiene `joblib`, `numpy` y `scikit-learn` correctamente instalados y que la descarga desde el Hub funciona.
- Comparacion de heuristicas: al ser un modelo pequeno y de ejecucion inmediata, permite contrastar la salida de un clasificador entrenado frente a reglas manuales o tablas de referencia en un analisis de sensibilidad.
- Base para experimentos reproducibles: el autor o terceros pueden partir de este repositorio para sustituir el mapa JSON por una fuente de datos economica propia y reentrenar el pipeline con datos verificados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; la inferencia se ejecuta en CPU con `joblib` y `scikit-learn`.
- GPU recomendadas: no aplica; no hay dependencias de CUDA ni de librerias de deep learning.
- GPU de consumo: no es necesaria ninguna; el modelo cabe en cualquier equipo con Python.
- Opciones de despliegue: Python con `huggingface_hub`, `joblib`, `numpy`, `scikit-learn` y `scipy`, segun la model card; no se contemplan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el tamano del repositorio es de 0.0 GB, por lo que la carga del artefacto deberia ser inmediata.
- Almacenamiento: el repositorio completo ocupa 0.0 GB, sin ficheros de pesos de gran tamano.

## Comparativa con modelos similares

No disponible. No hay en la informacion proporcionada otros modelos comparables en la misma categoria (predictores de nivel economico a partir de nombres) ni datos de rendimiento que permitan establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe esperarse generacion de texto, razonamiento ni conversacion.
- Riesgo de alucinacion no aplica en sentido estricto, pero si existe riesgo de predicciones incorrectas sin calibracion documentada: no se publican metricas de precision, recall, AUC ni matriz de confusion.
- Riesgo de sesgo elevado: inferir un nivel economico a partir de un nombre propio y una nacionalidad puede reproducir estereotipos etnicos o geograficos, especialmente si el mapa `nat_to_wb_tier.json` se construyo con fuentes agregadas o sin control estadistico.
- Ausencia de informacion sobre procedencia de los datos de entrenamiento y sobre la metodologia de etiquetado del nivel economico.
- Idiomas soportados no disponibles; el comportamiento con nombres no latinos o transliterados es desconocido.
- No se documenta validacion de sesgo, ni evaluacion de equidad, ni proceso de revision.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantia; aun asi, la ausencia de documentacion desaconseja su uso en decisiones que afecten a personas (credito, seguros, contratacion, precios).
- Sin descargas ni likes y con creacion y actualizacion el mismo dia: no hay evidencia de uso, mantenimiento ni revision por terceros.
- No hay garantia de compatibilidad futura de los scripts `predict.py` y `predict_pyramid.py`, que no se describe en la model card mas alla del ejemplo de uso.

## Enlaces

- Hugging Face: https://huggingface.co/Pankaj8922/name-economic-tier-v1
- Fichero de modelo: https://huggingface.co/Pankaj8922/name-economic-tier-v1/blob/main/name_nat_model.joblib
- Mapeo de niveles: https://huggingface.co/Pankaj8922/name-economic-tier-v1/blob/main/nat_to_wb_tier.json
- Script de inferencia: https://huggingface.co/Pankaj8922/name-economic-tier-v1/blob/main/predict.py
- Script de inferencia (piramide): https://huggingface.co/Pankaj8922/name-economic-tier-v1/blob/main/predict_pyramid.py
