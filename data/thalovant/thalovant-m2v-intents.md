# thalovant/thalovant-m2v-intents

## Resumen

Thalovant-m2v-intents es un clasificador de intenciones basado en embeddings estáticos (arquitectura Model2Vec) desarrollado por el usuario thalovant para el ecosistema OVOS (Open Voice OS). Su función es mapear una frase de usuario a una de 396 etiquetas con formato `<skill_id>:<intent>`, tal y como las registra el pipeline `ovos-m2v-pipeline`. No es un modelo generativo: no produce texto, sino una etiqueta de clasificación sobre una utterance de entrada.

El modelo parte de `Jarbas/m2v-256-distiluse-base-multilingual-cased-v2` (un modelo Model2Vec de 256 dimensiones derivado de distiluse-base-multilingual-cased-v2) y se afina con el entrenador de clasificadores de model2vec. Con 30.577.920 parámetros totales y pesos en safetensors, está pensado para inferencia muy ligera y despliegue en entornos con recursos limitados, típicos de asistentes de voz domésticos.

Su relevancia actual radica en que cubre 68 idiomas con una precisión de intención del 91,1 % y de skill del 96,1 % sobre 103.498 filas retenidas, y en que se integra con la herramienta `thalovant-skillkit check` para validar que una skill no publique frases que ya pertenecen a otra. La licencia Apache 2.0 facilita su uso comercial y su incorporación a pipelines propios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Model2Vec (embeddings estáticos destilados) con cabeza de clasificación |
| Parámetros totales | 30.577.920 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | 68 idiomas (variantes regionales incluidas: en-US, en-GB, es-ES, es-MX, fr-FR, de-DE, pt-BR, etc.) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimensión de embedding | 256 |
| Número de etiquetas | 396 (`<skill_id>:<intent>`) |
| Modelo base | Jarbas/m2v-256-distiluse-base-multilingual-cased-v2 |
| Librería | model2vec |
| Pipeline | text-classification |
| Tamaño del repo | 16,4 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Model2Vec, que sustituye el transformer por una tabla de embeddings estáticos de 256 dimensiones obtenida mediante destilación de un modelo sentence-transformer multilingüe. Sobre esos embeddings se añade una cabeza de clasificación entrenada con el `classifier trainer` de model2vec. Esto elimina el coste de atención y reduce drásticamente la latencia y los requisitos de memoria frente a un transformer equivalente, a cambio de renunciar a la comprensión contextual profunda.

El conjunto de entrenamiento consta de 527.510 filas del corpus de la flota Thalovant, con un máximo de 512 frases por etiqueta e idioma (los intents ingleses del pipeline de lectura por sí solos generan miles de frases); el índice completo `index.json` conserva 572.423 frases. Los pesos publicados se entrenan con la misma receta sobre todas las filas, de modo que las frases existentes de cada skill forman parte de los datos de entrenamiento. La evaluación se realizó sobre 103.498 filas retenidas cuyos textos, en cualquier idioma, y cuyas líneas de intención están ausentes del conjunto de entrenamiento del modelo de evaluación. No se menciona uso de RLHF ni DPO, lo cual es coherente con una tarea de clasificación supervisada.

## Capacidades

- Clasificación de intenciones en 396 etiquetas con formato `<skill_id>:<intent>`.
- Cobertura multilingüe de 68 idiomas, incluidas variantes regionales (es-AR, es-CO, es-ES, es-MX, es-US, en-AU, en-CA, en-GB, en-IE, en-NZ, en-US, fr-BE, fr-CA, fr-CH, fr-FR, de-AT, de-CH, de-DE, pt-AO, pt-BR, pt-MZ, pt-PT, etc.).
- Clasificación a nivel de skill además de a nivel de intención (precisión de skill del 96,1 % global).
- Integración con el pipeline `ovos-m2v-pipeline` mediante `"mode": "classifier"`.
- Uso con `StaticModelPipeline` de model2vec para predicción directa sobre listas de frases.
- Soporte de umbrales por idioma para controlar falsos avisos (por ejemplo, 0,92 en ar-SA, 0,98 en fi-FI y lt-LT).
- No soporta generación de texto, tool calling, razonamiento multi-paso ni visión; es exclusivamente un clasificador.

## Casos de uso

- Enrutado de intenciones en asistentes de voz OVOS: el modelo recibe la utterance transcrita y devuelve la etiqueta `<skill_id>:<intent>` que el hub usa para despachar la petición a la skill adecuada, con latencia mínima por su naturaleza de embeddings estáticos.
- Validación de corpus de skills en CI: `thalovant-skillkit check` consulta `index.json` y este clasificador para fallar una skill que publique una frase ya propiedad de otra, sin que las frases salgan de los repositorios privados.
- Detección de solapamientos entre skills: al clasificar frases candidatas y comparar la etiqueta predicha con la declarada, se identifican intenciones ambiguas antes de desplegar una nueva skill.
- Clasificación multilingüe en producción: con 68 idiomas y precisión superior al 80 % en la mayoría de variantes, sirve para enrutar utterances en despliegues internacionales ajustando el umbral por idioma.
- Filtrado y etiquetado de logs de conversación: procesar grandes volúmenes de utterances históricas para asignarles intención y skill, aprovechando el bajo coste computacional del modelo.
- Prototipado rápido de taxonomías de intenciones: entrenar o evaluar variantes sobre el corpus de la flota antes de fijar el conjunto de etiquetas definitivo.
- Despliegue en hardware de borde: al no requerir GPU para inferencia típica, puede ejecutarse en dispositivos domésticos que alojan el asistente de voz.

## Benchmarks y rendimiento

Resultados sobre 103.498 filas retenidas (texto e intención ausentes del entrenamiento del modelo de evaluación), 68 idiomas:

| Métrica | Valor |
|---|---|
| Precisión de intención (global) | 91,1 % |
| Precisión de skill (global) | 96,1 % |
| Mediana de precisión de intención por idioma | 89,5 % |
| Idiomas con precisión de intención inferior al 80 % | 2 |
| Frases retenidas asignadas a otra skill con confianza ≥ 0,9 | 0,7 % |

Resultados por idioma seleccionados:

| Idioma | Filas | Intención | Skill | Falsos avisos | Umbral |
|---|---:|---:|---:|---:|---:|
| `en-US` | 4777 | 94,8 % | 97,6 % | 0,7 % | 0,9 |
| `en-GB` | 3952 | 94,8 % | 97,6 % | 0,7 % | 0,9 |
| `es-ES` | 2887 | 94,6 % | 97,6 % | 0,5 % | 0,9 |
| `es-MX` | 2493 | 95,3 % | 98,0 % | 0,4 % | 0,9 |
| `es-AR` | 2369 | 95,6 % | 98,4 % | 0,4 % | 0,9 |
| `fr-FR` | 3257 | 93,8 % | 97,0 % | 0,6 % | 0,9 |
| `de-DE` | 2485 | 89,5 % | 97,0 % | 0,4 % | 0,9 |
| `pt-PT` | 2300 | 94,1 % | 97,8 % | 0,4 % | 0,9 |
| `ca-ES` | 2509 | 93,9 % | 96,8 % | 0,4 % | 0,9 |
| `gl-ES` | 2972 | 96,7 % | 98,2 % | 0,4 % | 0,9 |
| `it-IT` | 2067 | 90,8 % | 96,7 % | 0,8 % | 0,9 |
| `nl-NL` | 2652 | 84,4 % | 94,2 % | 1,0 % | 0,9 |
| `ru-RU` | 1028 | 89,1 % | 97,7 % | 0,6 % | 0,9 |
| `ja-JP` | 1122 | 85,9 % | 95,2 % | 0,7 % | 0,9 |
| `ko-KR` | 538 | 83,1 % | 91,8 % | 1,9 % | 0,97 |
| `hi-IN` | 2238 | 84,6 % | 92,0 % | 2,1 % | 0,97 |
| `fi-FI` | 791 | 80,9 % | 89,9 % | 2,1 % | 0,98 |
| `lt-LT` | 572 | 86,5 % | 92,1 % | 2,1 % | 0,98 |
| `kab` | 36 | 52,8 % | 88,9 % | 0,0 % | 0,9 |
| `it-CH` | 59 | 81,4 % | 83,0 % | 3,4 % | 0,9 |

Idiomas que requieren umbral superior a 0,9 para mantener los falsos avisos por debajo del 1,0 %: ar-SA (0,92), az-AZ (0,96), cs-CZ (0,95), et-EE (0,97), fi-FI (0,98), he-IL (0,97), hi-IN (0,97), hu-HU (0,95), ko-KR (0,97), lt-LT (0,98), lv-LV (0,97), oc-FR (0,92), sk-SK (0,94), sl-SI (0,97), sv-FI (0,94), sv-SE (0,94), tr-TR (0,95).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, dado que la tarea del modelo no es generativa.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 30,6 millones de parámetros y pesos safetensors, el modelo cabe holgadamente en memoria de una GPU consumer e incluso puede ejecutarse en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU con al menos unos pocos GB de VRAM es suficiente (RTX 3060, RTX 4090, A100, H100). En CPU la inferencia es viable por la naturaleza estática de los embeddings.
- Cabe en cualquier GPU consumer actual; también en dispositivos de borde y Raspberry Pi para despliegues OVOS.
- Opciones de despliegue: `model2vec.inference.StaticModelPipeline`, pipeline `ovos-m2v-pipeline` con `"mode": "classifier"`, y la librería model2vec. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que están orientadas a modelos generativos.
- Latencia y throughput: no disponibles de forma numérica; por la arquitectura de embeddings estáticos se espera un coste muy inferior al de un transformer de tamaño comparable, aunque no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Idiomas | Licencia | Contexto | Precisión de intención |
|---|---|---:|---|---|---|---|
| thalovant/thalovant-m2v-intents | Model2Vec clasificador | 30,6 M | 68 | Apache 2.0 | no disponible | 91,1 % (global, 103.498 filas) |
| Jarbas/m2v-256-distiluse-base-multilingual-cased-v2 | Model2Vec embeddings | no disponible | multilingüe | no disponible | no disponible | no disponible (modelo base, sin cabeza de clasificación) |
| distiluse-base-multilingual-cased-v2 | Sentence-transformer | no disponible | multilingüe | no disponible | no disponible | no disponible (modelo de embeddings) |

La comparación con clasificadores de intenciones transformer (por ejemplo, fine-tunes de XLM-R o mBERT) no está disponible en la información proporcionada; en cualquier caso, este modelo prioriza latencia y tamaño reducido frente a la capacidad contextual de un transformer completo.

## Limitaciones y advertencias

- No existe etiqueta de "ninguna de estas": una frase sobre algo que ninguna skill cubre recibe igualmente la etiqueta de la skill más cercana, a menudo con alta confianza. Es un riesgo claro de falsos positivos en producción.
- El 0,7 % de las frases retenidas se asignan a otra skill con confianza ≥ 0,9, lo que puede provocar enrutados erróneos silenciosos.
- Algunos idiomas requieren umbrales más altos para mantener los falsos avisos bajo el 1,0 % (hasta 0,98 en fi-FI y lt-LT); usar el umbral por defecto de 0,9 en esos idiomas incrementa los errores.
- Idiomas con cobertura y precisión débiles: kab (52,8 % de intención, 36 filas), it-CH (81,4 %, 59 filas), en-IE (81,8 %, 66 filas). No se recomienda su uso en esos casos sin validación adicional.
- Los pesos publicados se entrenan sobre todas las filas del corpus, incluidas las frases existentes de cada skill; esto puede inflar el rendimiento aparente en frases muy similares a las de entrenamiento.
- El conjunto de etiquetas está limitado a las 396 skills e intenciones de la flota Thalovant; no es extensible sin reentrenamiento.
- No soporta generación de texto ni razonamiento; no debe emplearse para tareas fuera de la clasificación de intenciones.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni sesgos específicos del corpus de entrenamiento.
- El tamaño del repositorio (16,4 GB) es desproporcionado respecto a los 30,6 M de parámetros, probablemente por artefactos auxiliares como `index.json`; conviene revisar qué se descarga antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thalovant/thalovant-m2v-intents
- Modelo base: https://huggingface.co/Jarbas/m2v-256-distiluse-base-multilingual-cased-v2
- Librería model2vec: no disponible en la información proporcionada
- Repositorio OVOS: no disponible en la información proporcionada
- Paper o blog del modelo: no disponible en la información proporcionada
