# thalovant/thalovant-m2v-intents

## Resumen

`thalovant/thalovant-m2v-intents` es un clasificador de intenciones basado en embeddings estáticos de la familia Model2Vec, desarrollado por el usuario `thalovant` para el hub de asistentes de voz Thalovant, construido sobre OVOS (Open Voice OS). El modelo mapea una frase de entrada a una de 543 etiquetas con formato `<skill_id>:<intent>`, exactamente tal y como las registra el pipeline `ovos-m2v-pipeline`. No es un modelo generativo: es un clasificador de texto que asigna etiquetas mediante similitud en un espacio de embeddings estático.

Se trata de un fine-tuning de `Jarbas/m2v-256-distiluse-base-multilingual-cased-v2` con el entrenador de clasificadores de Model2Vec, entrenado sobre un corpus propio de la flota de skills (587 520 filas en el entrenamiento final, con 118 331 filas retenidas para evaluación). Su relevancia radica en que permite clasificar intenciones en 69 idiomas con un modelo de 30,6 millones de parámetros totales que no requiere GPU para inferencia, y en que su entrenamiento es completamente local al corpus de la flota, con un índice de huellas (`index.json`) que permite detectar colisiones de frases entre skills.

La última actualización del repositorio es del 29 de diciembre de 2026 y acumula 2032 descargas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Model2Vec (embeddings estáticos destilados de un transformer, sin capas de atención en inferencia) |
| Parametros totales | 30 577 920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 69 idiomas/variantes regionales según la evaluación publicada (en-US, en-GB, es-ES, es-MX, fr-FR, de-DE, pt-BR, etc.) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `model2vec`) |

## Arquitectura y entrenamiento

El modelo es un clasificador sobre embeddings estáticos Model2Vec. La técnica Model2Vec parte de un modelo transformer preentrenado (`distiluse-base-multilingual-cased-v2` en este caso) y destila sus representaciones en una tabla de embeddings por token, eliminando por completo las capas de atención y las operaciones matriciales propias de un transformer. En inferencia, la representación de una frase se obtiene promediando los embeddings de sus tokens y el clasificador asigna la etiqueta más cercana entre las 543 clases. El modelo base intermedio es `Jarbas/m2v-256-distiluse-base-multilingual-cased-v2`, con dimensión de embedding de 256.

El entrenamiento se realizó con el entrenador de clasificadores de Model2Vec sobre el corpus de la flota Thalovant. Los pesos publicados se entrenaron sobre las 587 520 filas completas del corpus (con un límite de 512 frases por etiqueta e idioma; `index.json` conserva las 652 957 frases originales). La evaluación se realizó sobre 118 331 filas retenidas cuyo texto, en cualquier idioma, y cuya línea de intención están ausentes de las 469 189 filas de entrenamiento del modelo de evaluación. No se menciona uso de RLHF ni DPO; es un entrenamiento supervisado de clasificación.

## Capacidades

- Clasificación de intenciones en texto: asigna una de 543 etiquetas `<skill_id>:<intent>` a una frase de entrada.
- Multilingüe: cobertura evaluada en 69 variantes de idioma, con precisión de intención del 91,1 % global y del 96,2 % a nivel de skill.
- Clasificación en un solo paso sin generación de texto: la inferencia consiste en embedding + similitud, por lo que es determinista y rápida.
- Integración con OVOS: compatible con `ovos-m2v-pipeline` en modo `classifier` y con `thalovant-skillkit check` para validación de skills.
- Umbral por idioma: el fichero `training.json` incluye umbrales de confianza específicos por idioma para mantener la tasa de falsos avisos por debajo del 1 %.
- No dispone de tool calling, generación de texto, razonamiento multi-paso, visión, audio ni modo de pensamiento; es exclusivamente un clasificador.

## Casos de uso

- Enrutado de comandos en asistentes de voz OVOS: dado un enunciado transcrito, seleccionar la skill y la intención correspondientes. Es el uso principal y para el que el modelo fue entrenado; el pipeline `ovos-m2v-pipeline` lo consume directamente en modo `classifier`.
- Validación de skills en CI: mediante `thalovant-skillkit check`, comprobar que una skill nueva no publica frases que ya pertenecen a otra skill y evaluar qué intención predice el clasificador para las frases restantes, sin sacar las frases de los repositorios privados.
- Asistente multilingüe europeo: clasificar enunciados en `es-ES`, `ca-ES`, `gl-ES`, `eu-ES`, `fr-FR`, `it-IT`, `de-DE` o `pt-BR` con tasas de acierto de intención entre el 90 % y el 97 % según la tabla publicada.
- Despliegue en dispositivos de borde: al ser un modelo de embeddings estáticos de 30,6 M de parámetros, la inferencia puede ejecutarse en CPU sin GPU, lo que permite integrarlo en Raspberry Pi o dispositivos domésticos de asistente.
- Filtrado previo de peticiones en backends de voz: usar la etiqueta y la confianza como primer filtro para descartar o redirigir peticiones antes de invocar pipelines más costosos.
- Análisis de corpus de frases de usuario: clasificar grandes volúmenes de enunciados históricos para auditar qué intenciones se activan y detectar skills con solapamiento.

## Benchmarks y rendimiento

Resultados sobre las 118 331 filas retenidas publicadas en la model card:

| Metrica | Valor |
|---|---|
| Exactitud de intención (global, 69 idiomas) | 91,1 % |
| Exactitud de skill (global) | 96,2 % |
| Exactitud de intención mediana por idioma | 89,3 % |
| Idiomas con exactitud de intención bajo 80 % | 9 |
| Falsos avisos (frases asignadas a otra skill con confianza ≥ 0,9) | 0,8 % |

Selección por idioma (exactitud de intención / exactitud de skill / umbral):

| Idioma | Intención | Skill | Umbral |
|---|---:|---:|---:|
| `es-ES` | 95,5 % | 98,1 % | 0,9 |
| `es-MX` | 97,3 % | 98,6 % | 0,9 |
| `en-US` | 95,7 % | 97,6 % | 0,9 |
| `fr-FR` | 95,3 % | 97,2 % | 0,9 |
| `pt-BR` | 94,6 % | 96,8 % | 0,9 |
| `gl-ES` | 93,4 % | 98,4 % | 0,9 |
| `de-DE` | 82,6 % | 95,1 % | 0,92 |
| `ja-JP` | 87,6 % | 94,2 % | 0,92 |
| `ko-KR` | 66,9 % | 91,1 % | 0,97 |
| `el-GR` | 73,3 % | 84,1 % | 0,99 |
| `hu-HU` | 75,3 % | 88,4 % | 0,995 |
| `lt-LT` | 82,9 % | 89,2 % | 0,995 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 30,6 M de parámetros; en safetensors en float32 ocupa aproximadamente 122 MB, por lo que cabe holgadamente en cualquier GPU consumer y también en CPU.
- GPU recomendadas: no requiere GPU. Cualquier RTX o iGPU sirve; incluso ejecución en CPU es viable por la naturaleza estática de los embeddings.
- Compatibilidad con GPU consumer: sí, en todas (RTX 3060 y superiores, e incluso inferiores).
- Opciones de despliegue: `StaticModelPipeline` de la librería `model2vec` (Python), integración en `ovos-m2v-pipeline` en modo `classifier`. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI porque no aplica a modelos de embeddings estáticos.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por la arquitectura, la inferencia es un promedio de embeddings y una similitud sobre 543 etiquetas, por lo que la latencia esperada es del orden de milisegundos por frase en CPU, aunque el dato exacto no está publicado.

## Comparativa con modelos similares

No se han publicado comparativas directas en la información disponible. Como referencia estructural, el modelo comparte arquitectura con el base `Jarbas/m2v-256-distiluse-base-multilingual-cased-v2` del que deriva, del cual se diferencia por estar especializado en las 543 intenciones de la flota Thalovant (frente a un uso genérico de embeddings). No se dispone de datos de otros clasificadores de intenciones comparables en la información proporcionada.

| Modelo | Parametros | Contexto | Licencia | Uso |
|---|---:|---|---|---|
| `thalovant/thalovant-m2v-intents` | 30,6 M | no disponible | apache-2.0 | Clasificación de 543 intenciones OVOS |
| `Jarbas/m2v-256-distiluse-base-multilingual-cased-v2` | no disponible | no disponible | no disponible | Embeddings multilingües genéricos |
| Otros clasificadores de intenciones | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No existe la etiqueta «ninguna de estas»: una frase sobre algo que ninguna skill hace recibe igualmente la etiqueta de la skill más cercana, a menudo con confianza alta. Hay que usar umbrales de confianza para filtrar.
- El modelo está entrenado exclusivamente sobre el corpus de la flota Thalovant; fuera de ese dominio, el comportamiento no está garantizado.
- La tasa global de falsos avisos es del 0,8 %, pero asciende en varios idiomas: en `it-CH` llega al 10 %, en `az-AZ` y `lt-LT` al 3,1 % y 3,0 % respectivamente, y en `ar-SA`, `el-GR` y `hu-HU` supera el 2 %. En producción conviene aplicar el umbral específico por idioma de `training.json`.
- Nueve idiomas tienen exactitud de intención por debajo del 80 % (entre ellos `ko-KR` con 66,9 %, `el-GR` con 73,3 %, `de-AT` con 74,6 %, `hu-HU` con 75,3 % y `cs-CZ` con 80,0 %).
- Riesgo de alucinación: al ser un clasificador no genera texto, pero sí puede asignar etiquetas incorrectas con alta confianza; no debe usarse como fuente de verdad sin umbral.
- La licencia apache-2.0 permite uso comercial sin restricciones documentadas, pero el modelo hereda la licencia de su base y del modelo del que este deriva; conviene verificar la cadena de licencias antes de redistribuir.
- El corpus de entrenamiento es propio y no se publica; no es posible auditar la composición, el sesgo ni la cobertura real más allá de las estadísticas de la model card.
- No se ha verificado el comportamiento fuera de los 69 idiomas/variantes listados en la evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thalovant/thalovant-m2v-intents
- Modelo base en Hugging Face: https://huggingface.co/Jarbas/m2v-256-distiluse-base-multilingual-cased-v2
- Librería model2vec: https://huggingface.co/model2vec
- Proyecto OVOS: https://www.openvoiceos.org/ (y `ovos-m2v-pipeline`)
- No se han encontrado otros enlaces (papers, blogs o demos) en la información proporcionada.
