# nilsbirk/sdxl-prompt-eval-notes

## Resumen

`nilsbirk/sdxl-prompt-eval-notes` no es un modelo de difusion entrenado, sino un repositorio de notas de evaluacion y artefactos de benchmark publicados en Hugging Face. Recoge observaciones comparativas sobre la sensibilidad a los prompts de tres baselines de difusion de pesos abiertos (`stabilityai/stable-diffusion-xl-base-1.0`, `stabilityai/sdxl-turbo` y `black-forest-labs/FLUX.1-schnell`), centrandose en como varian la escala de guiado (CFG), el numero de pasos de muestreo y el orden de los descriptores en el prompt.

El repositorio incluye un `config.json` con la configuracion de barrido (sweep) usada en las pruebas de temporizacion de descriptores y un `benchmark_results.json` con metricas de latencia y consistencia de formato sobre un conjunto de referencia de 120 filas. Su relevancia es practica: sirve como referencia para ingenieria de prompts en pipelines de text-to-image, no como modelo desplegable.

El pipeline declarado en la ficha de Hugging Face es `text-to-image`, pero conviene subrayar que el contenido es documental y de evaluacion, sin pesos de red neuronal propios. La licencia es MIT y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de notas de evaluacion, no un modelo) |
| Parametros totales | no disponible (no contiene pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a un repositorio de notas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | no disponible (incluye `config.json` y `benchmark_results.json`) |

## Arquitectura y entrenamiento

No hay arquitectura de red ni proceso de entrenamiento asociado a este repositorio: se trata de material de evaluacion comparativa sobre modelos de difusion de terceros. El autor documenta barridos de hiperparametros sobre SDXL Base 1.0, SDXL Turbo y FLUX.1-schnell, con foco en la escala de guiado (CFG), el numero de pasos de muestreo y el orden de los descriptores dentro del prompt.

Los artefactos incluidos son un fichero de configuracion del sweep (`config.json`) y un fichero de resultados (`benchmark_results.json`) con metricas de latencia y consistencia de formato sobre 120 filas de referencia. No se documentan tokens de entrenamiento, composicion de dataset ni tecnicas de alineacion como RLHF o DPO, porque no aplican.

## Capacidades

- Documentacion de sensibilidad al prompt en tres baselines de difusion: SDXL Base 1.0, SDXL Turbo y FLUX.1-schnell.
- Comparativa de escalas de guiado: SDXL Base 1.0 en el rango 5.5-7.0, SDXL Turbo en 1.0-1.5 y FLUX.1-schnell en 0.0 por destilacion.
- Comparativa de pasos de muestreo: 28 pasos para SDXL Base 1.0 y 4 pasos para SDXL Turbo y FLUX.1-schnell.
- Observaciones sobre sensibilidad a la longitud del prompt: moderada en SDXL Base 1.0, alta en SDXL Turbo y baja en FLUX.1-schnell.
- Guia de ordenacion de descriptores: sujeto al principio mas modificadores de iluminacion para SDXL Base 1.0; frases naturales en lugar de etiquetas separadas por comas para FLUX.1-schnell.
- Metricas de latencia y consistencia de formato sobre un conjunto de 120 filas.
- No incluye tool calling, agentes, vision, audio ni modo de razonamiento: no es un modelo generativo desplegable.

## Casos de uso

- Ingenieria de prompts para SDXL Base 1.0: usar las notas para fijar CFG entre 5.5 y 7.0 con 28 pasos y colocar el sujeto al inicio del prompt, lo que segun el autor produce la mayor consistencia.
- Ajuste de SDXL Turbo en produccion: consultar las advertencias sobre CFG por encima de 2.0 y el sobrepeso de tokens de estilo, que degradan los bordes, para configurar pipelines de baja latencia con 4 pasos.
- Migracion a FLUX.1-schnell: adoptar prompts en frase natural en lugar de etiquetas separadas por comas, dado que el modelo destilado muestra baja sensibilidad a la longitud del prompt.
- Diseno de suites de evaluacion internas: reutilizar el esquema de `benchmark_results.json` (latencia y consistencia de formato sobre 120 filas) como plantilla para comparar baselines propios.
- Documentacion de decisiones de hiperparametros: citar las notas como referencia en revisiones de configuracion de pipelines de generacion de imagen.
- Formacion de equipos: usar la tabla resumen como material didactico sobre el impacto de CFG, pasos y orden de descriptores en modelos de difusion.

## Benchmarks y rendimiento

El repositorio declara un fichero `benchmark_results.json` con metricas de latencia y consistencia de formato sobre 120 filas de referencia, pero la informacion proporcionada no incluye los valores numericos. La unica tabla disponible es la de observaciones cualitativas del autor:

| Baseline | Pasos | Guiado (CFG) | Sensibilidad a longitud de prompt | Notas |
|---|---:|---:|---|---|
| SDXL Base 1.0 | 28 | 5.5 - 7.0 | Moderada | Sujeto al principio mas modificadores de iluminacion dan la mayor consistencia |
| SDXL Turbo | 4 | 1.0 - 1.5 | Alta | El sobrepeso de tokens de estilo degrada los bordes por encima de CFG 2.0 |
| FLUX.1-schnell | 4 | 0.0 (destilado) | Baja | Maneja mejor descriptores en frase natural que etiquetas separadas por comas |

No se han publicado en la informacion disponible resultados numericos de benchmarks estandar (MMLU, HumanEval, GSM8K u otros), ya que no aplican a un repositorio de notas de evaluacion.

## Requisitos de hardware

- No aplica: el repositorio no contiene pesos y no requiere GPU para su consulta.
- Para reproducir los experimentos descritos habria que desplegar los baselines de terceros: SDXL Base 1.0 y SDXL Turbo (Stability AI) y FLUX.1-schnell (Black Forest Labs), cada uno con sus propios requisitos de VRAM.
- Los requisitos de hardware de esos baselines no se detallan en la informacion proporcionada; consultese la documentacion de cada modelo.
- Opciones de despliegue de los baselines: no disponibles en la informacion proporcionada.
- Latencia y throughput: el autor declara metricas de latencia en `benchmark_results.json`, pero los valores no se incluyen en la informacion disponible.

## Comparativa con modelos similares

| Repositorio | Tipo | Contenido | Licencia | Idiomas |
|---|---|---|---|---|
| nilsbirk/sdxl-prompt-eval-notes | Notas de evaluacion | Configuracion de sweep y resultados de benchmark sobre 120 filas | MIT | en |
| stabilityai/stable-diffusion-xl-base-1.0 | Modelo de difusion | Pesos de SDXL Base 1.0 | no disponible en la informacion | no disponible en la informacion |
| stabilityai/sdxl-turbo | Modelo de difusion | Pesos de SDXL Turbo | no disponible en la informacion | no disponible en la informacion |
| black-forest-labs/FLUX.1-schnell | Modelo de difusion | Pesos de FLUX.1-schnell | no disponible en la informacion | no disponible en la informacion |

La comparacion directa con otros repositorios de notas de evaluacion de prompts no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo: no genera imagenes ni texto; es un repositorio documental con notas y artefactos de evaluacion.
- El pipeline declarado en la ficha (`text-to-image`) puede inducir a error si se espera un modelo desplegable.
- Las observaciones son cualitativas y provienen de un unico autor; no se documenta metodologia estadistica ni intervalos de confianza.
- El conjunto de referencia es de 120 filas, un tamano reducido que limita la generalizacion de las conclusiones.
- Solo se declara el idioma ingles; no hay evidencia sobre otros idiomas.
- Las metricas numericas de latencia y consistencia estan en `benchmark_results.json`, pero no se incluyen en la informacion disponible; no deben citarse sin consultar el fichero original.
- La licencia MIT cubre el contenido del repositorio, no los pesos de los baselines de terceros, que se rigen por sus propias licencias.
- Fechas de creacion y actualizacion muy proximas (6 de diciembre de 2026), sin historial de mantenimiento; el repositorio podria no estar actualizado respecto a versiones posteriores de los baselines.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nilsbirk/sdxl-prompt-eval-notes
- Baseline SDXL Base 1.0: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Baseline SDXL Turbo: https://huggingface.co/stabilityai/sdxl-turbo
- Baseline FLUX.1-schnell: https://huggingface.co/black-forest-labs/FLUX.1-schnell
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este repositorio.
