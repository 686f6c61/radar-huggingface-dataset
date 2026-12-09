# NorviTech/armiger

## Resumen

Armiger es un clasificador de texto en formato ONNX cuantizado a INT8, publicado por NorviTech bajo licencia Apache-2.0. Su tarea declarada es la clasificación de metadatos (etiqueta `metadata-classification`) y el repositorio contiene un unico fichero `armiger.int8.onnx` de 8,2 MB pensado para ejecutarse en CPU con solo NumPy y ONNX Runtime, sin GPU ni API de pago. Se enmarca en la familia de releases `v4.0.0` (Foundry Gen-4) del ecosistema Armiger, cuya variante completa se distribuye en el repositorio separado `NorviTech/armiger-ultra`.

El modelo no es un LLM generativo: es un clasificador que recibe metadatos (por ejemplo, un nombre de fichero y un tamano) y devuelve una prediccion, segun el ejemplo de la model card orientado a nombres de ficheros de tipo `Tears.of.Steel.2012.1080p.BluRay.x264-OPEN`. La model card advierte explicitamente de que Armiger predice a partir de los metadatos suministrados y no inspecciona el contenido multimedia ni certifica la seguridad de una descarga.

Su relevancia practica esta en el coste de despliegue: un unico fichero de 8,2 MB, dependencias minimas y ejecucion en CPU lo hacen adecuado para clasificacion de metadatos a gran escala en entornos sin acelerador. La informacion publica disponible sobre arquitectura interna, datos de entrenamiento y evaluacion es muy limitada, por lo que varios campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de texto exportado a ONNX; la model card no detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (fichero `armiger.int8.onnx`); no se documentan otras variantes en este repositorio |
| Idiomas soportados | en; multilingual (declarados en las etiquetas de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (INT8); el quickstart menciona ademas `vocab.json` y `calibration.json` |
| Tamano del repositorio | 0,2 GB |
| Tamano del fichero del modelo | 8,2 MB |
| Libreria | onnx (ONNX Runtime) |
| Pipeline | text-classification |
| Dependencias de inferencia | NumPy y ONNX Runtime |
| Descargas / likes | 138 / 1 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del clasificador (tipo de encoder, numero de capas, dimension del embedding ni vocabulario). Lo que si se documenta es el formato de despliegue: un unico grafo ONNX cuantizado a INT8, acompanado de un `vocab.json` y un `calibration.json` que el quickstart pasa al constructor `ArmigerStandaloneONNX`. La presencia de un fichero de calibracion es coherente con una cuantizacion post-entrenamiento a INT8, aunque el autor no detalla el procedimiento.

Respecto al entrenamiento, no se publican en la informacion disponible el numero de tokens, la composicion del dataset, el uso de RLHF/DPO ni tecnicas de aumento de datos. La model card si menciona, para la variante completa `armiger-ultra`, componentes como un featurizer en Rust, un modelo Potion-128M podado a INT8 y modulos lexicos dispersos, pero esos detalles corresponden al pipeline de 15 ficheros y no al fichero unico de este repositorio. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion de texto a partir de metadatos suministrados por el usuario (pipeline `text-classification`).
- Clasificacion de metadatos de ficheros: el ejemplo de la model card recibe un diccionario con `name` y `size` y devuelve una prediccion.
- Ejecucion en CPU sin GPU ni API de pago, con dependencias limitadas a NumPy y ONNX Runtime.
- Distribucion en un unico fichero ONNX de 8,2 MB, lo que simplifica el empaquetado y el despliegue.
- Soporte declarado de ingles y de contenido multilingue en las etiquetas de la model card.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes.
- No se documenta un modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Clasificacion de nombres de ficheros en bibliotecas locales: el modelo recibe el nombre y el tamano de un fichero y devuelve una categoria, lo que permite ordenar o etiquetar grandes colecciones sin inspeccionar el contenido.
- Enriquecimiento de catalogos de metadatos: integrado en un pipeline por lotes, puede asignar etiquetas a registros existentes (nombre, tamano y campos asociados) para mejorar la busqueda y el filtrado.
- Prefiltrado en sistemas de moderacion o revision: al ser un clasificador ligero en CPU, puede actuar como primera etapa que descarta o marca registros antes de un revisor humano o de un modelo mayor.
- Despliegue en entornos con recursos restringidos: un unico fichero de 8,2 MB que solo requiere NumPy y ONNX Runtime encaja en contenedores pequenos, dispositivos de borde o funciones serverless con poca memoria.
- Servicio de clasificacion de baja latencia: al no depender de GPU, puede ejecutarse en la misma maquina que el servicio que consume las predicciones, evitando llamadas a APIs externas.
- Prototipado rapido de flujos de clasificacion: el quickstart de la model card permite instalar el paquete desde el repositorio de GitHub y descargar la variante CPU en dos comandos, lo que facilita validar el comportamiento antes de adoptar el pipeline completo de `armiger-ultra`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye graficos comparativos entre `armiger-ultra v4.0.0` y `v3.18.0` (precision en holdouts y auditoria en produccion), pero no proporciona cifras numericas en el texto ni resultados para el fichero unico `armiger.int8.onnx` de este repositorio. Tampoco se documentan metricas como MMLU, HumanEval o GSM8K, que no aplican a un clasificador de metadatos.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta disenado para CPU y no requiere GPU.
- Memoria del sistema: no se publica una cifra para este fichero; el fichero ONNX ocupa 8,2 MB y el repositorio completo 0,2 GB.
- GPU recomendadas: no aplica. La model card indica que solo requiere NumPy y ONNX Runtime.
- Compatibilidad con GPU de consumo: no aplica, al ser una variante CPU INT8.
- Opciones de despliegue: ONNX Runtime mediante el paquete `armiger` (instalacion desde `git+https://github.com/spencernorton/armiger.git@v4.0.0` y descarga con `python -m armiger download --directory ./models-cpu --variant cpu`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para este fichero. La model card cita 5,93 ms de latencia y 106,2 MiB de RAM para el pipeline completo `armiger-ultra v4.0.0`, cifras que no deben extrapolarse a este modelo.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria (clasificadores de metadatos en ONNX INT8) en la documentacion proporcionada, por lo que la comparativa se marca como no disponible. Como referencia interna del propio autor, existe la variante `NorviTech/armiger-ultra`, que no es un modelo equivalente sino un pipeline de 15 ficheros y 26,1 MB de pesos activos con etapas adicionales (featurizer en Rust, Potion-128M podado a INT8, modulos lexicos dispersos y defensas de seguridad).

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NorviTech/armiger (este) | no disponible | no disponible | Apache-2.0 | ONNX INT8, 8,2 MB | Clasificador de metadatos en fichero unico para CPU |
| NorviTech/armiger-ultra | no disponible (26,1 MB de pesos activos en 15 ficheros) | no disponible | no disponible en la informacion | varios | Pipeline completo con etapas adicionales |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se identifican en la informacion disponible |

## Limitaciones y advertencias

- El modelo predice unicamente a partir de los metadatos suministrados; no inspecciona el contenido multimedia ni certifica la seguridad de una descarga, tal como advierte la model card.
- No se documentan sesgos conocidos, pero tampoco se publica informacion sobre la composicion del dataset que permita evaluarlos.
- Riesgo de alucinacion: al ser un clasificador y no un modelo generativo, el riesgo se traslada a predicciones erroneas o poco calibradas; no se publican metricas de calibracion ni de error para este fichero.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada y el soporte multilingue solo aparece como etiqueta, sin evaluacion publicada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del ecosistema completo (paquete `armiger` y repositorio `armiger-ultra`) antes de integrarlo en produccion.
- La informacion publica sobre arquitectura, parametros y entrenamiento es insuficiente para una evaluacion tecnica profunda; la documentacion se centra en el pipeline `armiger-ultra`, no en este fichero.
- El modelo tiene un volumen de adopcion bajo (138 descargas y 1 like en el momento de la consulta), lo que limita la evidencia externa sobre su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NorviTech/armiger
- Variante completa: https://huggingface.co/NorviTech/armiger-ultra
- Repositorio de software y setup: https://github.com/spencernorton/armiger
- Vision general de modelos de NorviTech: https://norvitech.com/ai-models/#armiger
- Grafico comparativo v4.0.0 vs v3.18.0: https://huggingface.co/NorviTech/armiger/resolve/main/assets/chart1_v400_vs_v318_accuracy_and_shadow.png
- Grafico de huella en produccion: https://huggingface.co/NorviTech/armiger/resolve/main/assets/chart2_v400_live_production_progression.png
