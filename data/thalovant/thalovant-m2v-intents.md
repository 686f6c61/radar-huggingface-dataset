# thalovant/thalovant-m2v-intents

## Resumen

Thalovant M2V Intents es un clasificador estático de intenciones desarrollado por thalovant para el ecosistema de asistentes de voz OVOS (Open Voice OS). Convierte una frase de usuario en una de 396 etiquetas con formato `<skill_id>:<intent>`, tal y como las registra el pipeline `ovos-m2v-pipeline`. No es un modelo generativo: es un clasificador de texto basado en embeddings estáticos de Model2Vec, derivado del modelo base `Jarbas/m2v-256-distiluse-base-multilingual-cased-v2` y afinado con el entrenador de clasificadores de Model2Vec.

El modelo resuelve el enrutamiento de intenciones en un asistente de voz multilingüe: dada una locución, decide qué skill debe atenderla. Su relevancia actual radica en que combina un tamaño reducido (unos 30,6 millones de parámetros en safetensors) con cobertura en 68 idiomas y una precisión de intención del 90,5 % sobre datos no vistos, lo que lo hace apto para despliegue en entornos con recursos limitados y para servir como validador de calidad en el desarrollo de skills.

No dispone de etiqueta de "ninguna de estas": cualquier frase recibe la etiqueta de la skill más cercana, incluso si ninguna skill la cubre, a menudo con alta confianza. Este comportamiento es una decisión de diseño explícita que condiciona su uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Model2Vec (embeddings estáticos destilados de un transformer, con clasificador lineal) |
| Parámetros totales | 30.577.920 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos safetensors; el modelo es de tamaño reducido) |
| Idiomas soportados | 68 idiomas (variantes regionales incluidas: en-US, en-GB, es-ES, es-MX, fr-FR, pt-BR, pt-PT, etc.) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Etiquetas | 396 del tipo `<skill_id>:<intent>` |
| Librería | model2vec |
| Pipeline | text-classification |
| Modelo base | Jarbas/m2v-256-distiluse-base-multilingual-cased-v2 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Model2Vec, que sustituye un transformer por una tabla de embeddings estáticos de 256 dimensiones obtenida mediante destilación del modelo `distiluse-base-multilingual-cased-v2`. Sobre esos embeddings se aplica un clasificador lineal entrenado con el entrenador de clasificadores de Model2Vec. El resultado es un modelo de inferencia muy ligera, sin atención ni cálculo autoregresivo, adecuado para clasificación de frases cortas.

El entrenamiento se realizó sobre un corpus de flota de 527.120 filas, con hasta 512 frases por etiqueta e idioma (los intents ingleses del pipeline de lectura se expanden a miles). El índice completo `index.json` conserva 572.033 frases. La evaluación se hizo sobre 104.307 filas retenidas cuyos textos e intenciones no aparecen en las 422.813 filas de entrenamiento del modelo de evaluación. Los pesos publicados se reentrenaron con la misma receta sobre el corpus completo, por lo que las frases existentes de cada skill forman parte de los datos de entrenamiento del clasificador publicado.

Como innovación destacable, el modelo incorpora umbrales por idioma en `training.json` para mantener las falsas advertencias por debajo del 1,0 %: por ejemplo, `ar-SA` 0,99, `hi-IN` 0,99, `lv-LV` 0,99, `az-AZ` 0,98, `hu-HU` 0,98, `fi-FI` 0,97, `ko-KR` 0,97, `et-EE` 0,96, `pl-PL` 0,96, `he-IL` 0,95, `el-GR` 0,92, `lt-LT` 0,92, `oc-FR` 0,92, `sk-SK` 0,92, `sl-SI` 0,98, `sv-FI` 0,92, `sv-SE` 0,92, `sw-KE` 0,92, `th-TH` 0,92 y `tr-TR` 0,92.

## Capacidades

- Clasificación de intenciones de texto en 396 etiquetas `<skill_id>:<intent>` del ecosistema OVOS.
- Cobertura multilingüe en 68 idiomas y variantes regionales, con resultados medidos por idioma.
- Clasificación a nivel de skill (qué skill debe atender) además de a nivel de intent.
- Integración con `ovos-m2v-pipeline` mediante el modo `classifier` y el fichero `labels.json`.
- Validación de calidad de skills mediante `thalovant-skillkit check`, que usa `index.json` para detectar frases duplicadas entre skills y consultar al clasificador sobre el resto.
- Inferencia estática sin generación de texto: no produce respuestas, solo etiquetas y puntuaciones.
- No soporta tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Enrutamiento de intenciones en asistentes de voz OVOS: el modelo recibe la transcripción del usuario y devuelve la etiqueta `<skill_id>:<intent>` que el hub usa para despachar la petición a la skill correcta, con una precisión de intención del 90,5 % en datos no vistos.
- Asistentes multilingües con cobertura regional: al soportar 68 variantes como `es-ES`, `es-MX`, `pt-BR`, `pt-PT`, `en-GB` o `de-AT`, permite desplegar un único clasificador para flotas de dispositivos en distintos mercados sin modelos por idioma.
- Validación en CI de skills de voz: `thalovant-skillkit check` falla una skill que publica una frase ya propiedad de otra skill y consulta al clasificador sobre el resto, de modo que se detectan solapamientos antes de desplegar.
- Despliegue en hardware de borde: con unos 30,6 millones de parámetros y embeddings estáticos, el modelo puede ejecutarse en dispositivos con poca memoria y sin GPU dedicada, algo inviable con un transformer generativo del mismo alcance lingüístico.
- Clasificación de comandos en domótica y asistentes domésticos: frases cortas como "enciende la luz del salón" se mapean a la skill e intent correspondientes con latencia baja al no requerir decodificación autoregresiva.
- Filtrado previo en pipelines de lectura o persona: las etiquetas cubren también los intents de los pipelines de persona y lectura y de wikihow, por lo que el modelo puede decidir si una frase corresponde a esos flujos antes de invocarlos.
- Análisis de corpus de locuciones: `index.json`, con 572.033 frases indexadas por digest de idioma y texto, permite auditar qué frases publica cada skill y con qué etiquetas.

## Benchmarks y rendimiento

Resultados sobre 104.307 filas retenidas, con texto e intención ausentes del conjunto de entrenamiento del modelo de evaluación:

| Métrica | Valor |
|---|---|
| Precisión de intención (68 idiomas) | 90,5 % |
| Precisión de skill (68 idiomas) | 95,9 % |
| Mediana por idioma (intención) | 90,2 % |
| Idiomas por debajo del 80 % (intención) | 5 |
| Frases retenidas asignadas a otra skill con confianza ≥ 0,9 | 0,7 % |

Resultados por idioma seleccionados (intención / skill / falsas advertencias / umbral):

| Idioma | Filas | Intención | Skill | Falsas advertencias | Umbral |
|---|---:|---:|---:|---:|---:|
| `en-US` | 4732 | 92,5 % | 97,4 % | 0,7 % | 0,9 |
| `en-GB` | 4002 | 92,1 % | 97,5 % | 0,7 % | 0,9 |
| `es-ES` | 3051 | 93,4 % | 96,4 % | 0,3 % | 0,9 |
| `es-MX` | 2674 | 93,8 % | 96,8 % | 0,2 % | 0,9 |
| `ca-ES` | 2440 | 93,6 % | 97,3 % | 0,3 % | 0,9 |
| `gl-ES` | 3029 | 95,3 % | 96,9 % | 0,4 % | 0,9 |
| `pt-PT` | 2219 | 95,7 % | 97,9 % | 0,4 % | 0,9 |
| `fr-FR` | 3225 | 93,5 % | 96,4 % | 0,6 % | 0,9 |
| `de-DE` | 2671 | 89,1 % | 96,7 % | 0,5 % | 0,9 |
| `it-IT` | 2059 | 92,0 % | 96,7 % | 0,8 % | 0,9 |
| `nb-NO` | 905 | 95,2 % | 98,0 % | 0,2 % | 0,9 |
| `fi-FI` | 782 | 78,0 % | 87,6 % | 1,5 % | 0,97 |
| `et-EE` | 500 | 78,8 % | 87,4 % | 1,8 % | 0,96 |
| `lv-LV` | 606 | 79,4 % | 90,9 % | 2,6 % | 0,99 |
| `ar-SA` | 645 | 80,9 % | 91,8 % | 1,9 % | 0,99 |
| `hi-IN` | 2061 | 86,9 % | 92,4 % | 2,1 % | 0,99 |
| `it-CH` | 59 | 81,4 % | 81,4 % | 6,8 % | 0,9 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 30.577.920 parámetros en safetensors, los pesos ocupan del orden de decenas de MB en precisión nativa, por lo que cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es más que suficiente. En servidor, A100 o H100 no aportan ventaja significativa frente a una GPU de gama media.
- Cabe en GPU consumer: sí, en todas las gamas, e incluso en dispositivos de borde sin GPU dedicada.
- Opciones de despliegue: librería `model2vec` con `StaticModelPipeline.from_pretrained(...)`; integración con `ovos-m2v-pipeline` en modo `classifier`. No se documentan opciones para vLLM, TGI, llama.cpp u Ollama, al no ser un modelo generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al tratarse de embeddings estáticos más un clasificador lineal, la inferencia es de una sola pasada y no requiere decodificación.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, se compara con su modelo base y con la alternativa genérica de usar un transformer multilingüe para clasificación de intenciones:

| Modelo | Parámetros | Contexto | Precisión intención | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thalovant-m2v-intents | 30.577.920 | no disponible | 90,5 % (68 idiomas) | Apache 2.0 | Hugging Face |
| Jarbas/m2v-256-distiluse-base-multilingual-cased-v2 | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Clasificador basado en distiluse-base-multilingual-cased-v2 sin destilar | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- No existe etiqueta de "ninguna de estas": una frase sobre algo que ninguna skill cubre recibe igualmente la etiqueta de la skill más cercana, a menudo con alta confianza. En producción es necesario aplicar umbrales de confianza y un mecanismo de rechazo externo.
- El 0,7 % de las frases retenidas se asigna a otra skill con confianza ≥ 0,9; en idiomas como `it-CH` las falsas advertencias alcanzan el 6,8 %.
- Cinco idiomas quedan por debajo del 80 % de precisión de intención; los idiomas con umbral elevado (`ar-SA` 0,99, `hi-IN` 0,99, `lv-LV` 0,99, `az-AZ` 0,98, `hu-HU` 0,98, `fi-FI` 0,97, `ko-KR` 0,97) requieren configuración específica para mantener las falsas advertencias bajo control.
- Los pesos publicados se entrenaron sobre el corpus completo, incluidas las frases existentes de cada skill; las métricas reportadas provienen de un modelo de evaluación entrenado con un subconjunto, no del modelo publicado.
- El modelo solo clasifica entre las 396 etiquetas del hub; no genera respuestas ni ejecuta acciones, y no soporta tool calling, agentes, visión ni audio.
- No se documentan sesgos específicos más allá de la variación de rendimiento por idioma; al estar entrenado únicamente con el corpus de la flota, su dominio queda limitado a los intents y skills registrados.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia del ecosistema OVOS y de `labels.json` e `index.json` condiciona la portabilidad a otros entornos.
- El tamaño del repositorio (16,9 GB) es desproporcionado respecto a los 30,6 millones de parámetros del modelo, probablemente por los ficheros de índice y corpus asociados; conviene revisar qué artefactos se descargan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thalovant/thalovant-m2v-intents
- Modelo base: https://huggingface.co/Jarbas/m2v-256-distiluse-base-multilingual-cased-v2
- Model2Vec (librería y documentación): https://github.com/MinishLab/model2vec
- OVOS (Open Voice OS): https://github.com/OpenVoiceOS
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios de `thalovant-skillkit` o demos.
