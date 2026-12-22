# thalovant/thalovant-m2v-intents

## Resumen

`thalovant/thalovant-m2v-intents` es un clasificador de intenciones basado en embeddings estáticos de la familia Model2Vec, desarrollado por el usuario `thalovant`. Su tarea es mapear una frase del usuario a una de 396 etiquetas con el formato `<skill_id>:<intent>`, tal y como las registra el pipeline `ovos-m2v-pipeline` de OVOS (Open Voice OS). Es, por tanto, un componente de enrutamiento para asistentes de voz: dada una utterance, decide qué skill debe atenderla.

El modelo parte de `Jarbas/m2v-256-distiluse-base-multilingual-cased-v2` y se afina con el entrenador de clasificadores de Model2Vec. Al ser un modelo de embeddings estáticos, la inferencia es extremadamente barata (una pasada de embedding más una capa de clasificación) en comparación con un transformer generativo, lo que lo hace adecuado para despliegues de baja latencia y hardware modesto. El corpus de entrenamiento procede exclusivamente del corpus de la flota Thalovant (537.777 filas) y las etiquetas cubren las skills de la flota más las intenciones de los pipelines de persona, lectura y wikihow.

Su relevancia radica en dos factores: cobertura multilingüe amplia (68 idiomas evaluados, con precisión de intención del 91,1 % y de skill del 95,9 % en retenido) y una licencia Apache 2.0 permisiva que facilita su integración en productos comerciales de asistentes de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Model2Vec (embeddings estáticos destilados de un transformer) + cabeza de clasificación |
| Parametros totales | 30.577.920 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de embeddings estáticos; no procesa secuencias generativas) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors; al ser embeddings estáticos, la cuantización no es el mecanismo habitual) |
| Idiomas soportados | 68 idiomas/variedades evaluados en retenido (entre ellos `es-ES`, `es-MX`, `es-AR`, `es-CO`, `es-US`, `en-US`, `en-GB`, `fr-FR`, `de-DE`, `pt-BR`, `pt-PT`, `ca-ES`, `gl-ES`, `eu-ES`, etc.) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `model2vec`) |
| Numero de etiquetas | 396 (formato `<skill_id>:<intent>`) |
| Modelo base | `Jarbas/m2v-256-distiluse-base-multilingual-cased-v2` |
| Pipeline | `text-classification` |
| Tamano del repo | 17,1 GB |

## Arquitectura y entrenamiento

El modelo es un clasificador sobre embeddings estáticos de Model2Vec. Model2Vec produce representaciones de frases mediante una tabla de embeddings de tokens destilada de un transformer (en este caso, `distiluse-base-multilingual-cased-v2`), seguida de una operación de pooling y una cabeza de clasificación lineal. No hay atención ni capas transformer en tiempo de inferencia, lo que reduce drásticamente el coste computacional frente a un modelo generativo.

El afinado se realizó con el entrenador de clasificadores de Model2Vec sobre el corpus de la flota Thalovant. Los datos de evaluación proceden de 106.825 filas retenidas cuyas frases (en cualquier idioma) y cuya línea de intención están ausentes de las 430.952 filas usadas para entrenar un modelo de evaluación; el particionado se hizo por fila para evitar que la variante `en-GB` de una frase de entrenamiento `en-US` contase como nueva. Los pesos publicados se entrenan después con la misma receta sobre las 537.777 filas completas, limitando a 512 frases por etiqueta e idioma (las intenciones inglesas del pipeline de lectura por sí solas superan los miles); `index.json` conserva las 602.150 frases. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Clasificación de intenciones en 396 etiquetas con formato `<skill_id>:<intent>`, alineadas con el registro de `ovos-m2v-pipeline`.
- Enrutamiento de utterances a skills de la flota Thalovant y a las intenciones de los pipelines de persona, lectura y wikihow.
- Cobertura multilingüe en 68 idiomas/variedades, con umbrales de confianza específicos por idioma para controlar falsos avisos.
- Inferencia de baja latencia por tratarse de embeddings estáticos (una pasada de embedding más una capa lineal).
- Integración con `thalovant-skillkit check` mediante `index.json`, que permite detectar colisiones de frases entre skills sin exponer el corpus privado.
- No dispone de etiqueta "ninguna de estas": una frase sobre algo que ninguna skill hace recibe igualmente la etiqueta de la skill más cercana, a menudo con alta confianza.
- No es un modelo generativo: no produce texto, no razona de forma multi-paso ni soporta tool calling.

## Casos de uso

- Enrutamiento de intenciones en asistentes de voz OVOS: el modelo recibe la transcripción del usuario y devuelve la etiqueta `<skill_id>:<intent>` que el pipeline usa para despachar la petición a la skill correspondiente. Su coste de inferencia mínimo lo hace apto para ejecutarse en el propio dispositivo.
- Control de calidad de skills en un hub: `thalovant-skillkit check` consulta `index.json` para fallar una skill que publica una frase ya propiedad de otra, y pregunta al clasificador por el resto sin sacar las frases de los repositorios privados.
- Asistentes multilingües en producción: con 68 idiomas evaluados y precisión de skill del 95,9 % en retenido, puede desplegarse en asistentes que atiendan a usuarios en español, inglés, francés, alemán, portugués, catalán, gallego, euskera y otras lenguas europeas sin entrenar un modelo por idioma.
- Clasificación de comandos en aplicaciones de domótica o automoción: las utterances cortas y directas ("pon la luz del salón", "baja la temperatura") encajan con la naturaleza de embeddings estáticos y el umbral de confianza configurable por idioma.
- Filtrado previo en pipelines de lectura o wikihow: las intenciones de esos pipelines están incluidas en las 396 etiquetas, por lo que el modelo puede decidir si una frase debe ir a lectura/wikihow antes de invocar un modelo generativo más caro.
- Prototipado rápido de nuevos dominios de intención: al ser un clasificador lineal sobre embeddings, se puede reentrenar o ajustar con pocos ejemplos por etiqueta y desplegar en CPU.
- Monitorización de deriva de intenciones: registrar la confianza del clasificador por etiqueta e idioma permite detectar utterances que caen por debajo del umbral recomendado (`thresholds` en `training.json`) y revisar si falta una skill.

## Benchmarks y rendimiento

Resultados en 106.825 filas retenidas (frases e intenciones ausentes del entrenamiento del modelo de evaluación):

| Metrica | Valor |
|---|---|
| Precision de intencion (global, 68 idiomas) | 91,1 % |
| Precision de skill (global) | 95,9 % |
| Precision de intencion (mediana por idioma) | 90,2 % |
| Idiomas con precision de intencion < 80 % | 2 |
| Falsos avisos (frases retenidas asignadas a otra skill con confianza >= 0,9) | 0,7 % |

Extracto por idioma (filas retenidas, precision de intencion, precision de skill, falsos avisos, umbral recomendado):

| Idioma | Filas | Intencion | Skill | Falsos avisos | Umbral |
|---|---:|---:|---:|---:|---:|
| `es-ES` | 2690 | 94,3 % | 97,0 % | 0,5 % | 0,9 |
| `es-MX` | 2031 | 96,0 % | 97,5 % | 0,5 % | 0,9 |
| `es-AR` | 1977 | 96,4 % | 97,9 % | 0,5 % | 0,9 |
| `es-CO` | 2048 | 96,0 % | 97,6 % | 0,5 % | 0,9 |
| `en-US` | 4693 | 95,4 % | 97,8 % | 0,4 % | 0,9 |
| `en-GB` | 3849 | 95,8 % | 97,9 % | 0,4 % | 0,9 |
| `fr-FR` | 4006 | 90,4 % | 95,4 % | 1,0 % | 0,9 |
| `de-DE` | 3123 | 90,4 % | 97,2 % | 0,5 % | 0,9 |
| `pt-PT` | 2734 | 92,7 % | 96,4 % | 0,4 % | 0,9 |
| `pt-BR` | 1420 | 93,3 % | 96,1 % | 0,4 % | 0,9 |
| `ca-ES` | 2238 | 94,4 % | 96,9 % | 0,4 % | 0,9 |
| `gl-ES` | 3036 | 95,4 % | 96,9 % | 0,8 % | 0,9 |
| `eu-ES` | 1957 | 89,4 % | 95,2 % | 0,6 % | 0,9 |
| `hu-HU` | 779 | 74,8 % | 89,7 % | 1,7 % | 0,96 |
| `az-AZ` | 650 | 84,8 % | 91,4 % | 2,1 % | 0,98 |

Idiomas que requieren un umbral superior a 0,9 para mantener los falsos avisos por debajo del 1,0 %: `az-AZ` 0,98, `et-EE` 0,95, `fi-FI` 0,95, `he-IL` 0,94, `hu-HU` 0,96, `it-CH` 0,94, `it-IT` 0,94, `lt-LT` 0,95, `lv-LV` 0,92, `ro-RO` 0,95, `sv-FI` 0,94, `sv-SE` 0,94, `sw-KE` 0,95, `th-TH` 0,92, `tr-TR` 0,92.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al no tratarse de un modelo generativo de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Al ser un modelo de embeddings estáticos con 30.577.920 parámetros en safetensors, la huella en memoria es de decenas de MB a unos pocos cientos de MB según la precisión de los pesos; el tamaño del repo (17,1 GB) se debe a artefactos adicionales (`index.json`, `labels.json`, `training.json`), no al modelo en sí.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU con latencia muy baja por utterance. Para lotes grandes, cualquier GPU consumer reciente (por ejemplo, RTX 3060 o superior) es más que suficiente.
- Cabe en GPU consumer: sí, en cualquier GPU consumer, y también en CPU.
- Opciones de despliegue: `model2vec.inference.StaticModelPipeline` (librería oficial), integración con `ovos-m2v-pipeline` en modo `"classifier"` apuntando a la ruta del modelo. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de comparación con alternativas en la información proporcionada. Como referencia estructural, este modelo se sitúa en la categoría de clasificadores de intenciones para asistentes de voz basados en embeddings estáticos, donde los competidores habituales serían clasificadores sobre sentence-transformers (por ejemplo, `distiluse-base-multilingual-cased-v2` con una cabeza lineal) o modelos de intenciones específicos de plataformas como Rasa o Snips; sin embargo, no hay cifras comparativas publicadas en la información disponible.

| Modelo | Parametros | Contexto | Precision intencion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `thalovant/thalovant-m2v-intents` | 30.577.920 | No disponible | 91,1 % (68 idiomas, retenido) | Apache 2.0 | Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No existe etiqueta "ninguna de estas": una frase sobre algo que ninguna skill hace recibe igualmente la etiqueta de la skill más cercana, a menudo con alta confianza. En producción conviene aplicar un umbral de confianza por idioma.
- Los umbrales recomendados varían por idioma: 15 idiomas requieren umbrales entre 0,92 y 0,98 para mantener los falsos avisos por debajo del 1,0 %. Usar un umbral único de 0,9 empeora la precisión en esos idiomas.
- Idiomas con precisión de intención baja: `hu-HU` (74,8 %), `cs-CZ` (80,7 %), `sk-SK` (80,9 %), `it-CH` (81,4 %), `et-EE` (81,5 %), `fi-FI` (82,5 %), `lv-LV` (82,5 %), `lt-LT` (83,1 %), `he-IL` (83,3 %), `en-IE` (83,3 %). No se recomienda su uso sin revisión en esos idiomas.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, pero el corpus procede exclusivamente de la flota Thalovant, por lo que el modelo refleja la distribución de frases y skills de ese ecosistema y puede generalizar mal a dominios ajenos.
- Riesgo de alucinación: al ser un clasificador, no genera texto, pero sí puede asignar con alta confianza una etiqueta incorrecta cuando la frase cae fuera de la distribución de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se documentan restricciones adicionales.
- Caveat para producción: los pesos publicados se entrenaron sobre las 537.777 filas completas (incluidas las frases de las skills), por lo que las métricas de retenido proceden de un modelo de evaluación entrenado con un subconjunto distinto; el rendimiento real sobre frases nuevas de una skill concreta puede diferir de las cifras globales.
- El tamaño del repo (17,1 GB) incluye artefactos auxiliares (`index.json`, `labels.json`, `training.json`) que no son pesos del modelo; conviene revisar qué ficheros se descargan en despliegues con espacio limitado.

## Enlaces

- Hugging Face: https://huggingface.co/thalovant/thalovant-m2v-intents
- Modelo base: https://huggingface.co/Jarbas/m2v-256-distiluse-base-multilingual-cased-v2
- Librería Model2Vec: no disponible en la información proporcionada
- Pipeline OVOS `ovos-m2v-pipeline`: no disponible en la información proporcionada
- Herramienta `thalovant-skillkit`: no disponible en la información proporcionada
