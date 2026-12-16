# RaghavanandTripathi/decision-model-blank

## Resumen

Decision model es una herramienta de entrenamiento de modelos tabulares desarrollada por RaghavanandTripathi y publicada en Hugging Face bajo el identificador `RaghavanandTripathi/decision-model-blank`. No es un modelo de lenguaje ni un modelo preentrenado con pesos listos para inferencia: es una plantilla vacia que el usuario descarga, alimenta con un CSV o un Excel propio y entrena en su CPU eligiendo la columna objetivo. El repositorio incluye una aplicacion local que se arranca con `start.sh` y expone en `http://127.0.0.1:8000`.

El proposito es ofrecer una via rapida para obtener un clasificador o regresor tabular sin GPU, sin dependencias de LLM y sin infraestructura de servidor. La libreria declarada es `sklearn`, con etiquetas de clasificacion y regresion tabular, y el pipeline registrado en Hugging Face es `tabular-classification`. El autor reporta mediciones de latencia y consumo de recursos hechas el 26 de noviembre de 2026 sobre un Mac, con una prediccion mediana de 5,8 ms en local y unos 199 MB de memoria residente durante una rafaga de peticiones.

Su relevancia es acotada pero clara: cubre el caso de quien necesita una linea base rapida sobre datos tabulares pequenos (hasta 8.000 filas y 40 columnas) con licencia MIT y despliegue puramente local. No compite con modelos fundacionales ni con arquitecturas transformer; compite con un script de scikit-learn empaquetado como aplicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal; entrenador tabular basado en `sklearn` (el ejemplo medido usa un arbol de decision) |
| Parametros totales | No disponible (depende del modelo entrenado por el usuario) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la interfaz y la documentacion estan en ingles) |
| Licencia | MIT |
| Formato de pesos | No disponible; el artefacto distribuido es `decision-model-blank.zip` y cada entrenamiento guarda una nueva version del modelo |
| Libreria | sklearn |
| Pipeline | tabular-classification (tambien soporta regresion tabular) |
| Entradas admitidas | CSV y Excel `.xlsx` |
| Limite de subida | 8 MB |
| Limite de filas | 8.000 filas de entrenamiento; 1.000 filas por lote de prediccion |
| Limite de columnas | 40 |
| Minimo de datos | 30 filas etiquetadas |
| Hardware | Solo CPU, sin GPU |
| Tamano del repositorio | 0,0 GB |
| Descargas / likes | 0 descargas, 1 like |

## Arquitectura y entrenamiento

El componente no implementa una arquitectura de aprendizaje profundo propia. Segun la model card, se trata de un entrenador vacio que envuelve `sklearn`: el usuario sube una tabla, selecciona la columna a predecir y lanza el entrenamiento en CPU. El modelo medido en las pruebas de velocidad del autor fue un arbol de decision entrenado sobre una muestra de 120 filas, lo que indica que el flujo por defecto produce modelos clasicos de arbol, no redes neuronales.

No hay datos publicados sobre volumen de entrenamiento, composicion de dataset, tecnicas de regularizacion ni procesos de ajuste fino como RLHF o DPO, porque el entrenamiento lo ejecuta el usuario sobre sus propios datos. La innovacion practica del proyecto no es algorítmica sino de producto: cada ejecucion de entrenamiento guarda una version nueva del modelo y el usuario decide cuando activarla, y siempre se puntua una linea base para que un modelo debil quede reportado como debil en lugar de pasar desapercibido. El entrenamiento se serializa: solo se admite un trabajo de entrenamiento a la vez.

## Capacidades

- Clasificacion tabular sobre columnas propias del usuario.
- Regresion tabular sobre columnas propias del usuario.
- Carga de datos en CSV y en Excel `.xlsx`.
- Evaluacion con linea base obligatoria: el resultado de evaluacion se calcula sobre filas no vistas durante el entrenamiento.
- Versionado de modelos: cada entrenamiento genera una version que se activa manualmente.
- Prediccion por lotes de hasta 1.000 filas.
- Prediccion individual con latencia mediana de 5,8 ms en local.
- Ejecucion completamente en CPU, sin llamadas a LLM ni a servicios externos.
- Interfaz web local servida en `http://127.0.0.1:8000` tras ejecutar `sh start.sh`.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues, porque no es un modelo de lenguaje.

## Casos de uso

- Linea base rapida en proyectos de ciencia de datos: antes de invertir en un modelo complejo, se sube el CSV, se elige la columna objetivo y se obtiene una referencia con su metrica de evaluacion sobre filas no vistas. Sirve para decidir si merece la pena seguir iterando.
- Clasificacion de leads o clientes en pequenos volumenes: con hasta 8.000 filas y 40 columnas se puede entrenar un clasificador de conversion o de riesgo y consultarlo por lotes de hasta 1.000 registros desde la propia aplicacion local.
- Prediccion de precios o demanda en negocios pequenos: el modo regresion permite estimar una variable continua (importe, unidades, tiempo) a partir de un Excel historico, sin salir del portatil y sin coste de GPU.
- Triaje de incidencias internas: clasificar tickets o solicitudes por categoria usando columnas como texto codificado, departamento y prioridad, con el modelo ejecutandose en el mismo equipo del analista.
- Validacion de pipelines de datos antes de produccion: como cada entrenamiento versiona el modelo y puntua una linea base, se puede usar para detectar si una nueva extraccion de datos degrada la calidad del predictor antes de activar la version.
- Prototipado en entornos sin conectividad o con datos sensibles: al ser 100 % local y CPU only, encaja en equipos donde no se permite enviar tablas a servicios en la nube; el autor recomienda configurar `SECRET_KEY` y `ARTIFACT_SECRET` en `.env` antes de usar datos reales.
- Docencia y demostraciones de machine learning tabular: el flujo de subir tabla, elegir objetivo y comparar contra linea base ilustra de forma directa conceptos de evaluacion fuera de muestra y versionado de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision en la informacion disponible. La model card solo incluye mediciones de latencia y consumo, no de exactitud.

| Peticion | En la maquina (mediana) | Por internet (mediana) | En la maquina (pico tipico) | Por internet (pico tipico) |
|---|---:|---:|---:|---:|
| Comprobacion de salud | 1,3 ms | 122 ms | 3,6 ms | 187 ms |
| Una prediccion | 5,8 ms | 150 ms | 9,6 ms | 163 ms |

Medido el 26 de noviembre de 2026 en un Mac, sirviendo la aplicacion en local y a traves de un tunel rapido de Cloudflare, con un arbol de decision ya entrenado sobre una muestra de 120 filas. Durante la rafaga el proceso se mantuvo en torno a 199 MB de memoria, con un pico de CPU cercano al 29 % de un nucleo y cerca del 0 % en reposo. Una peticion por internet tardo unos 0,9 s mientras el tunel se calentaba; despues se estabilizo cerca de 150 ms. Estas cifras son tiempos de respuesta, no exactitud.

## Requisitos de hardware

- VRAM: no aplica; la herramienta es CPU only y no usa GPU.
- GPU recomendadas: ninguna; no se requiere ni se aprovecha GPU.
- Cabe en cualquier equipo consumer: las pruebas del autor se hicieron en un Mac, con unos 199 MB de memoria residente durante el servicio.
- CPU: pico observado de aproximadamente el 29 % de un nucleo durante una rafaga de peticiones y cerca del 0 % en reposo. El entrenamiento es el paso mas pesado; la puntuacion de una fila es el paso ligero.
- Despliegue: descarga de `decision-model-blank.zip`, descompresion y ejecucion de `sh start.sh`. La model card advierte de no lanzar `uvicorn` directamente si hay Miniforge o Conda instalados, porque esa otra copia puede fallar con `No module named 'itsdangerous'`.
- Exposicion remota: el autor probo el acceso a traves de un tunel rapido de Cloudflare. Un sitio alojado en Hugging Face Spaces requiere plan Pro; el repositorio es la descarga gratuita.
- Latencia y throughput: 5,8 ms medianos por prediccion en local y 150 ms medianos a traves del tunel, con los picos indicados en la tabla anterior. No se publica throughput agregado.

## Comparativa con modelos similares

No hay comparativas publicadas en la informacion disponible. Como referencia estructural, la alternativa natural no es otro modelo de Hugging Face sino un script propio de `scikit-learn` o una herramienta de AutoML tabular; frente a ellas, este proyecto aporta interfaz local, versionado de entrenamientos, linea base obligatoria y limites explicitos de carga (8 MB, 8.000 filas, 40 columnas, 1.000 filas por lote). No se dispone de datos de rendimiento frente a esas alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no hace tool calling y no tiene capacidades multimodales ni multilingues.
- Las predicciones son estimaciones. La model card advierte explicitamente de que la puntuacion de la pagina de evaluacion refleja el comportamiento sobre filas no usadas en entrenamiento y no equivale a la certeza de una prediccion nueva concreta.
- Limites duros de datos: 8 MB por subida, 8.000 filas, 40 columnas, un minimo de 30 filas etiquetadas y un maximo de 1.000 filas por lote de prediccion.
- Un solo trabajo de entrenamiento simultaneo.
- Solo CPU; no hay soporte de aceleracion por GPU.
- La calidad del modelo depende por completo de los datos y del algoritmo elegido por el usuario; el proyecto no garantiza ningun nivel de precision.
- Antes de usar datos reales hay que definir `SECRET_KEY` y `ARTIFACT_SECRET` en el archivo `.env`.
- Riesgo de sobreajuste en tablas pequenas (el ejemplo medido usa 120 filas), aunque la evaluacion contra linea base ayuda a detectarlo.
- Sesgos: no se documentan sesgos concretos, pero al entrenarse con datos del usuario heredara los sesgos presentes en esos datos.
- Licencia MIT: permite uso comercial sin restricciones relevantes, siempre que se conserve el aviso de copyright.
- El repositorio figura con 0 descargas y 1 like, y fue creado y actualizado el mismo dia (26 de noviembre de 2026), por lo que no hay historial de mantenimiento ni comunidad que lo respalde.

## Enlaces

- Hugging Face: https://huggingface.co/RaghavanandTripathi/decision-model-blank
- Artefacto de descarga citado en la model card: `decision-model-blank.zip` (disponible desde el repositorio de Hugging Face)
- Aplicacion local tras el arranque: http://127.0.0.1:8000
