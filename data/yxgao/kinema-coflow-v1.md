# yxgao/Kinema-coflow-V1

## Resumen

Kinema-coflow-V1 es un checkpoint de politica visuomotora ligero (aproximadamente 18,3 millones de parametros, unos 70 MB) publicado por el usuario yxgao en Hugging Face y orientado al benchmark de robotica LIBERO. El modelo se ha entrenado mediante DAgger iterativo sobre el dataset `yxgao/kinema-libero-DAgger` para resolver las 40 tareas que componen el conjunto de evaluacion oficial de LIBERO, que agrupa cuatro suites: LIBERO-Long, LIBERO-Spatial, LIBERO-Goal y LIBERO-Object.

Su relevancia radica en que ofrece un rendimiento agregado del 83,8 % (1.676 de 2.000 episodios oficiales) con un modelo de apenas 18 millones de parametros, lo que lo hace desplegable en hardware modesto y util como linea base reproducible para experimentos de aprendizaje por imitacion con correccion interactiva. La model card documenta resultados desglosados por suite y publica tanto los pesos en formato safetensors como el video de rollouts y el dataset de trayectorias.

No se dispone de informacion sobre arquitectura interna, licencia, idiomas ni proceso de entrenamiento mas alla de la referencia al bucle DAgger iterativo y al numero de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (politica visuomotora; no se detalla la arquitectura interna) |
| Parametros totales | ~18,3 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`imf_ema.safetensors`), mas `imf_config.json` con configuracion, vocabulario de tareas y estadisticas de normalizacion |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna (tipo de backbone visual, cabeza de accion, mecanismo de difusion o flow matching, etc.). El unico dato estructural explicito es el tamano: aproximadamente 18,3 millones de parametros, con pesos almacenados en un unico fichero safetensors y un fichero de configuracion JSON que incluye el vocabulario de tareas y las estadisticas de normalizacion. El nombre del checkpoint y del fichero de pesos (`imf_ema.safetensors`) sugiere el uso de pesos EMA, pero no se documenta el metodo de entrenamiento asociado.

El entrenamiento se ha realizado mediante DAgger iterativo sobre el dataset `yxgao/kinema-libero-DAgger`, compuesto por trayectorias de correccion interactiva recogidas para LIBERO. No se especifica el numero de iteraciones, el volumen de episodios ni la composicion del dataset. Tampoco se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Control visuomotor para manipulacion robotica en las 40 tareas del benchmark LIBERO (LIBERO-Long, LIBERO-Spatial, LIBERO-Goal y LIBERO-Object).
- Politica de accion condicionada a observaciones visuales y a la tarea, segun el vocabulario de tareas incluido en `imf_config.json`.
- Aprendizaje por imitacion con correcciones iterativas (DAgger), que permite mejorar la robustez frente a los errores propios de la politica.
- Evaluacion reproducible mediante los episodios oficiales de LIBERO (40 tareas × 50 episodios = 2.000 episodios) y un conjunto de desarrollo (40 × 5 = 200 episodios).
- No se documentan capacidades de generacion de texto, razonamiento simbolico, codigo, tool calling, agentes multi-paso, vision general, audio ni modo de pensamiento.

## Casos de uso

- Linea base para investigacion en aprendizaje por imitacion: el checkpoint sirve como referencia publicada y reproducible para comparar nuevos metodos de DAgger o de politicas visuomotoras sobre LAS 40 tareas de LIBERO, con resultados oficiales desglosados por suite.
- Experimentos de DAgger iterativo a bajo coste: dado su tamano (18,3 M de parametros, 70 MB), se puede reentrenar o afinar rapidamente en una unica GPU consumer para estudiar el efecto del numero de iteraciones de recogida de datos.
- Prototipado de politicas de manipulacion en simulacion: util para validar pipelines de evaluacion en LIBERO antes de escalar a modelos mayores, gracias a que el modelo ya alcanza un 83,8 % agregado.
- Analisis de fallos por suite: los resultados por suite (Spatial 87,4 %, Object 92,8 %, Goal 90,2 %, Long 64,8 %) permiten focalizar el estudio en tareas de horizonte largo, donde el modelo rinde peor.
- Docencia y formacion: el modelo y el dataset asociado constituyen un caso practico completo de DAgger con datos, pesos y video de rollouts, adecuado para cursos de robotica o aprendizaje por refuerzo.
- Reproduccion de resultados en entornos con recursos limitados: con 70 MB de pesos y 18,3 M de parametros, es viable ejecutar rollouts en estaciones de trabajo sin GPU de gama alta dedicada exclusivamente a robotica.
- Evaluacion comparativa de politicas: el desglose entre evaluacion oficial (2.000 episodios) y evaluacion de desarrollo (200 episodios) permite contrastar la variabilidad de la politica entre ambos conjuntos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto completo de 40 tareas de LIBERO:

| Suite | Evaluacion oficial (500 eps/suite) | Evaluacion de desarrollo (50 eps/suite) |
|---|---|---|
| LIBERO-Spatial | 87,4 % (437/500) | 90,0 % (45/50) |
| LIBERO-Object | 92,8 % (464/500) | 100,0 % (50/50) |
| LIBERO-Goal | 90,2 % (451/500) | 98,0 % (49/50) |
| LIBERO-Long (10) | 64,8 % (324/500) | 72,0 % (36/50) |
| Total (40 tareas) | 83,8 % (1.676/2.000) | 90,0 % (180/200) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparativas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Por el tamano del checkpoint (18,3 M de parametros, ~70 MB en safetensors), la inferencia en precision completa ocuparia del orden de decenas o pocos cientos de MB de memoria, aunque no se especifica.
- GPU recomendadas: no se indica ninguna. Dado el tamano reducido, el modelo es compatible con GPU consumer, pero no se documenta que modelos concretos se han probado.
- Opciones de despliegue: no se documentan frameworks de inferencia (vLLM, llama.cpp, Ollama, TGI u otros). El unico material publicado es el fichero safetensors junto con la configuracion JSON y un video de rollouts.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no incluye comparativas con otras politicas visuomotoras y no se dispone de informacion sobre modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta sesgos ni analisis de fallos.
- Riesgo de alucinacion: no aplica en el sentido textual habitual, pero si existe riesgo de fallos de ejecucion en tareas de horizonte largo; LIBERO-Long obtiene el rendimiento mas bajo (64,8 % oficial frente al 83,8 % agregado).
- Diferencia entre evaluacion oficial y de desarrollo: la brecha entre 83,8 % (oficial) y 90,0 % (desarrollo) indica que el conjunto de desarrollo sobreestima el rendimiento real.
- Licencia no disponible: no se puede confirmar la legalidad del uso comercial ni de la redistribucion de los pesos. Conviene contactar con el autor antes de integrarlo en produccion.
- Idiomas: no se especifican; el modelo no procesa lenguaje natural en el sentido habitual, solo el vocabulario de tareas del fichero de configuracion.
- Alcance limitado al benchmark LIBERO: no hay evidencia publicada de transferencia a robots reales, otras simulaciones o tareas fuera de las 40 incluidas en LIBERO.
- Documentacion incompleta: no se describe la arquitectura, el proceso de entrenamiento (iteraciones, volumen de datos, hiperparametros) ni el entorno de ejecucion, lo que dificulta reproducir el entrenamiento.
- Popularidad nula en Hugging Face (0 descargas y 0 likes en el momento de la consulta) y actualizacion reciente (25 de diciembre de 2026); el modelo no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yxgao/Kinema-coflow-V1
- Dataset asociado: https://huggingface.co/datasets/yxgao/kinema-libero-DAgger
- Video de rollouts: https://huggingface.co/yxgao/Kinema-coflow-V1/resolve/main/replay.mp4
- Fichero de pesos: https://huggingface.co/yxgao/Kinema-coflow-V1/resolve/main/imf_ema.safetensors
- Fichero de configuracion: https://huggingface.co/yxgao/Kinema-coflow-V1/resolve/main/imf_config.json
