# pidsmaker/leaderboard

## Resumen

PIDSMaker leaderboard es un repositorio de Hugging Face publicado por el usuario `pidsmaker` que no contiene un modelo generativo al uso, sino una coleccion de pesos y configuraciones de referencia de los mejores sistemas evaluados en el leaderboard del proyecto PIDSMaker, orientado a la deteccion de intrusiones mediante grafos de procedencia (provenance graphs). Cada carpeta del repositorio corresponde a un sistema concreto sobre un conjunto de datos concreto, e incluye los pesos, la configuracion resuelta, el comando de ejecucion, las metricas y la distribucion de puntuaciones.

El repositorio esta etiquetado con `library_name: pidsmaker`, lo que indica que los artefactos se cargan y ejecutan mediante el framework PIDSMaker y no mediante librerias de inferencia de modelos de lenguaje como transformers, vLLM o llama.cpp. No se trata, por tanto, de un modelo de lenguaje: no hay arquitectura transformer descrita, ni parametros, ni ventana de contexto, ni capacidades de generacion de texto, codigo o vision.

La relevancia de este repositorio es la reproducibilidad: al publicar los pesos y las configuraciones exactas de cada entrada del leaderboard, permite replicar resultados y comparar sistemas de deteccion de intrusiones basados en grafos de procedencia sin reentrenar desde cero. La version actual es la v1 y el autor indica que los resultados de una version no cambian una vez esta se completa. El repositorio ocupa 127,3 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefactos para deteccion de intrusiones sobre grafos de procedencia; no es un modelo de lenguaje) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (pesos y configuracion resuelta gestionados por la libreria `pidsmaker`) |

## Arquitectura y entrenamiento

La informacion disponible no describe una arquitectura de red concreta. El repositorio agrupa los mejores modelos de cada sistema del leaderboard PIDSMaker sobre cada conjunto de datos, e incluye para cada entrada los pesos, la configuracion resuelta, el comando de ejecucion, las metricas y la distribucion de puntuaciones. El dominio declarado es la deteccion de intrusiones mediante grafos de procedencia, una linea de trabajo en la que los sistemas modelan eventos del sistema operativo como un grafo dirigido y aprenden a distinguir trazas benignas de trazas maliciosas.

No se dispone de datos sobre volumen de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni sobre innovaciones tecnicas especificas. Tampoco se documenta el proceso de seleccion de hiperparametros mas alla de la publicacion de la configuracion resuelta de cada entrada. La estructura por versiones (`v1/`) y por carpetas de dataset y sistema sugiere una organizacion reproducible, pero el contenido interno de cada carpeta no se detalla en la model card.

## Capacidades

- Deteccion de intrusiones: los artefactos estan pensados para clasificar o puntuar trazas de ejecucion representadas como grafos de procedencia.
- Reproduccion de resultados: cada entrada incluye pesos, configuracion resuelta y comando de ejecucion, lo que permite replicar la metrica publicada en el leaderboard.
- Comparacion entre sistemas: al reunir el mejor config de cada sistema por dataset, facilita la comparacion controlada entre enfoques.
- Distribucion de puntuaciones: se publica la distribucion de scores, util para analisis de umbrales y calibracion.
- Generacion de texto, razonamiento, codigo, matematicas, vision: no disponible; el repositorio no declara estas capacidades.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, audio): no disponibles.

## Casos de uso

- Evaluacion de sistemas de deteccion de intrusiones: descargar la carpeta `v1/<dataset>/<system>/` de un sistema concreto y ejecutar el comando incluido para reproducir la metrica publicada en el leaderboard, lo que permite validar una implementacion propia contra una referencia.
- Investigacion en seguridad basada en grafos de procedencia: usar los pesos y configuraciones como linea base en experimentos academicos sobre deteccion de ataques en trazas de sistema operativo.
- Analisis de calibracion de umbrales: emplear la distribucion de puntuaciones incluida en cada entrada para estudiar el compromiso entre falsos positivos y falsos negativos antes de desplegar un detector.
- Comparacion de metodos en un mismo dataset: al reunir el mejor config de cada sistema por dataset, sirve para contrastar enfoques alternativos bajo condiciones identicas de datos y evaluacion.
- Reproducibilidad de publicaciones: citar y verificar resultados de articulos que evaluan sobre el leaderboard PIDSMaker descargando los artefactos exactos de la version correspondiente.
- Formacion y docencia: utilizar las configuraciones resueltas como ejemplo practico de pipelines de deteccion de intrusiones y de evaluacion estandarizada en cursos de seguridad informatica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las metricas y la distribucion de puntuaciones estan dentro de cada carpeta de modelo, pero no reproduce sus valores en el texto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la unica via documentada es la libreria `pidsmaker`, con descarga mediante `hf download pidsmaker/leaderboard --include 'v1/<dataset>/<system>/*' --local-dir <dir>`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Almacenamiento: el repositorio completo ocupa 127,3 GB, por lo que conviene descargar solo la carpeta del dataset y sistema de interes con el patron `--include`.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos o repositorios comparables de la misma categoria (artefactos de deteccion de intrusiones sobre grafos de procedencia publicados con pesos y configuracion reproducible).

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite prompts de texto, generacion, tool calling ni razonamiento conversacional; cualquier uso en ese sentido es un error de categoria.
- Licencia no declarada: no se especifican condiciones de uso comercial, redistribucion ni modificacion, por lo que debe contactarse con el autor antes de un uso en produccion.
- Idiomas no declarados: la ficha de Hugging Face no registra idiomas, coherente con que el artefacto no procesa lenguaje natural de forma general.
- Ambito restringido al leaderboard: los pesos corresponden al mejor config de un sistema sobre un dataset concreto; no hay garantia de generalizacion a otros entornos, trazas o distribuciones de ataque.
- Resultados congelados por version: el autor indica que los resultados de una version no cambian una vez completada, de modo que comparaciones entre versiones distintas no son directamente equivalentes.
- Sin descargas ni likes registrados: no hay evidencia de validacion por parte de la comunidad en el momento de la consulta.
- Riesgo de sobreajuste al dataset de evaluacion: al tratarse de configuraciones seleccionadas por su rendimiento en el leaderboard, las metricas publicadas pueden sobreestimar el rendimiento en entornos reales.
- Sin datos de sesgo ni de alucinacion: no aplica en el sentido habitual, pero tampoco se documentan tasas de falsos positivos fuera del leaderboard.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pidsmaker/leaderboard
- Leaderboard PIDSMaker (guia): https://ubc-provenance.github.io/PIDSMaker/guide/leaderboard/
- Carpeta de la version actual: https://huggingface.co/pidsmaker/leaderboard/tree/main/v1
