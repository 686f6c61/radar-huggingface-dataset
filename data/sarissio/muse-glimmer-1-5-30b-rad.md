# sarissio/Muse-Glimmer-1.5-30B-RAD

## Resumen

Muse-Glimmer-1.5-30B-RAD es una cuantizacion de 4 bits del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario sarissio en el formato `.rad` del motor de inferencia Radiance. El modelo original es un modelo de 30.000 millones de parametros con capacidades de vision y razonamiento (pipeline `image-text-to-text`), y esta build lo empaqueta en un unico fichero de 22,25 GB (20,72 GiB) pensado para ejecutarse en una tarjeta AMD de 32 GB de memoria grafica.

El interes de esta publicacion es practico: ofrece una via para ejecutar localmente un modelo multimodal de 30B en hardware AMD consumer o profesional de gama alta mediante una receta de cuantizacion W4A8 (pesos de 4 y 8 bits). La build se ha convertido con Radiance 2.12.0 y se distribuye bajo licencia Apache-2.0, con la advertencia explicita de que no ha sido probada en GPU y de que su calidad no se ha comparado con la del modelo original.

La informacion disponible es escasa: no se publican especificaciones de arquitectura, contexto nativo, idiomas ni resultados de benchmarks, por lo que varios apartados de esta ficha quedan marcados como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal `image-text-to-text`; arquitectura interna no documentada) |
| Parametros totales | 30B (segun el nombre del modelo base; no se detalla el desglose) |
| Parametros activos | no disponible (no se indica si el modelo base es MoE) |
| Longitud de contexto | no disponible en el modelo base; la conversion se realizo con `--max-ctx 4096` |
| Tipos de cuantizacion | W4A8: pesos de 4 y 8 bits; 364 de 1184 tensores cuantizados; fichero `.rad` de 22,25 GB (20,72 GiB) |
| Idiomas soportados | no disponible (la model card menciona una prueba en arabe, sin lista oficial de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.rad` (formato propietario del motor Radiance) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B: la model card de esta build no describe si se trata de un transformer denso, un MoE o una arquitectura hibrida, ni detalla el numero de tokens de entrenamiento, la composicion del dataset o si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas del modelo original.

Lo unico documentado es el proceso de cuantizacion: la build se genero a partir de la revision `4bc2b405` del modelo base con el conversor Radiance 2.12.0, aplicando la receta `museglimmer-30b-w4a8.recipe` (originalmente escrita para la version 30B y aplicada aqui a la 1.5). La receta cuantiza 364 de los 1184 tensores del modelo a 4 y 8 bits y no utiliza datos de calibracion. La conversion se ejecuto con los parametros `--max-ctx 4096 --max-tok 128`.

## Capacidades

- Generacion de texto y razonamiento, segun las etiquetas `reasoning` y `vision` de la model card.
- Procesamiento de imagen y texto (`image-text-to-text`): la model card indica que se genero correctamente una imagen de dos formas como prueba.
- Generacion de codigo: se verifico la lectura de una funcion Python pequena (no ejecutada).
- Soporte de tool calling: se comprobo una llamada a herramienta con resultado correcto.
- Capacidades multilingues: se realizo una pregunta en arabe con respuesta correcta; no hay lista oficial de idiomas.
- Razonamiento aritmetico basico: se verifico una suma correcta.
- Compatibilidad con agentes de codigo a traves del servidor de inferencia Sarissio, que gestiona "agent slots" (numero no medido).

## Casos de uso

- Agentes de codigo locales: la build esta pensada para Sarissio, un servidor de inferencia local para agentes de codigo, de modo que un desarrollador puede ejecutar un modelo de 30B con tool calling en una estacion de trabajo AMD de 32 GB sin depender de la nube.
- Asistente multimodal de escritorio: al aceptar entrada de imagen y texto, puede usarse para describir capturas, diagramas o imagenes tecnicas junto con preguntas en lenguaje natural en un flujo local.
- Automatizacion de tareas de razonamiento con herramientas: el soporte verificado de tool calling permite integrarlo en pipelines donde el modelo decide que funcion invocar (consultas a APIs, lectura de ficheros, calculos) y encadena varios pasos.
- Prototipado de aplicaciones de vision-lenguaje en hardware AMD: sirve como banco de pruebas para validar flujos image-text-to-text en GPUs Radeon antes de invertir en infraestructura mayor, aunque el rendimiento real esta sin medir.
- Evaluacion de cuantizacion W4A8: investigadores interesados en el impacto de la cuantizacion de 4 y 8 bits sobre un modelo multimodal de 30B pueden usar esta build como referencia, comparandola con el modelo base (comparacion aun no realizada por el autor).
- Generacion de codigo asistida en entornos con requisitos de privacidad: al ejecutarse integramente en local con el motor Radiance, el codigo y las imagenes no salen de la maquina, lo que encaja en entornos con restricciones de confidencialidad.
- Soporte multilingue puntual: la prueba en arabe sugiere uso en atencion o consultas en idiomas distintos del ingles, aunque la cobertura real de idiomas no esta documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta comprobaciones cualitativas realizadas en CPU el 22 de diciembre de 2026: un dato factual, una suma, una funcion Python (leida, no ejecutada), una llamada a herramienta, una pregunta en arabe y la generacion de una imagen de dos formas, todas con resultado correcto. No se midieron memoria grafica en uso, contexto por peticion, slots de agente, velocidad de lectura ni velocidad de escritura.

## Requisitos de hardware

- VRAM estimada: el fichero de pesos ocupa 22,25 GB (20,72 GiB); el autor indica que esta pensado para una tarjeta AMD de 32 GB, lo que deja margen para cache KV y overhead del motor. La memoria real en uso no se ha medido.
- GPU objetivo: Radeon AI PRO R9700 (32 GB) segun la model card, aunque el autor aclara que no se ha probado en esa tarjeta ni en ninguna otra GPU.
- GPU consumer: no hay datos de ejecucion en GPU consumer; por tamano de pesos, encajaria en tarjetas con 24 GB o mas solo con margen muy ajustado, y no se ha verificado.
- Opciones de despliegue: motor Radiance (Codeberg: `StillDeadcode/radiance`) o el servidor Sarissio (`sarissio.com`), que lo selecciona desde su pagina de modelos. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.rad` es especifico de Radiance.
- Latencia y throughput: no medidos. La unica ejecucion registrada fue en CPU, sin cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-RAD (esta build) | 30B | no disponible (conversion a 4096) | W4A8, `.rad`, 22,25 GB | Apache-2.0 | No probado en GPU; calidad no comparada |
| Muse-Glimmer-1.5-30B (base, Meta) | 30B | no disponible | pesos originales (formato no disponible) | Apache-2.0 | Modelo de referencia; politica de uso adicional de Meta |
| Otras builds cuantizadas del mismo base | no disponible | no disponible | no disponible | no disponible | No se han encontrado en la informacion proporcionada |

No se dispone de datos de rendimiento de ninguno de los modelos de la tabla, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- La build no se ha ejecutado en ninguna GPU: se desconoce si cabe en una Radeon AI PRO R9700 de 32 GB, que velocidad alcanza y cuanto contexto soporta en la practica.
- La calidad de la version cuantizada no se ha comparado con la del modelo original de Meta.
- La receta de cuantizacion se escribio para Muse Glimmer 30B y se aplico a la version 1.5, lo que introduce un riesgo de desajuste no evaluado.
- La cuantizacion se hizo sin datos de calibracion, lo que puede degradar la precision en tareas sensibles.
- La conversion se limito a `--max-ctx 4096 --max-tok 128`; no se garantiza un contexto mayor en esta build.
- El formato `.rad` es propietario del motor Radiance, lo que limita la portabilidad a otros runtimes.
- La model card remite a la politica de uso de Meta para el modelo base; esta build no esta hecha ni respaldada por Meta.
- No hay lista oficial de idiomas ni evaluacion de sesgos; el riesgo de alucinacion no se ha cuantificado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar la politica de uso del modelo base de Meta antes de desplegarlo en produccion.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/sarissio/Muse-Glimmer-1.5-30B-RAD
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Revision usada en la conversion: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Politica de uso del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Servidor Sarissio: https://sarissio.com
