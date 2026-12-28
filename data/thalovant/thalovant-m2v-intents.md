# thalovant/thalovant-m2v-intents

## Resumen

`thalovant/thalovant-m2v-intents` es un clasificador de intenciones basado en embeddings estáticos (arquitectura Model2Vec) desarrollado por el usuario thalovant para el hub de voz Thalovant, construido sobre OVOS (Open Voice OS). El modelo mapea una frase de entrada a una de 543 etiquetas con el formato `<skill_id>:<intent>`, exactamente como las registra `ovos-m2v-pipeline`, cubriendo las skills de la flota y las intenciones de los pipelines de persona, lectura y wikihow.

Deriva del modelo base `Jarbas/m2v-256-distiluse-base-multilingual-cased-v2` (destilación a 256 dimensiones de `distiluse-base-multilingual-cased-v2`) y se ha ajustado con el entrenador de clasificadores de Model2Vec. Su relevancia radica en que ofrece clasificación de intenciones multilingüe (69 idiomas evaluados) con latencia muy baja al ser un modelo de embeddings estáticos, sin necesidad de un transformer completo en inferencia, lo que lo hace apto para asistentes de voz en local.

No dispone de etiqueta "ninguna de estas": una frase sobre algo que ninguna skill cubre recibe igualmente la etiqueta de la skill más cercana, a menudo con confianza alta, lo que exige umbrales de confianza en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Model2Vec (embeddings estáticos destilados de un transformer, con cabeza de clasificación) |
| Parametros totales | 30.577.920 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de embeddings estáticos, sin ventana de contexto autorregresiva) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; al ser embeddings estáticos el coste de inferencia ya es bajo) |
| Idiomas soportados | 69 idiomas/variantes evaluados en la model card (incluye es-ES, es-AR, es-CO, es-MX, es-US, en-US, en-GB, fr-FR, de-DE, pt-PT, pt-BR, ca-ES, gl-ES, eu-ES, etc.) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `model2vec`) |

## Arquitectura y entrenamiento

El modelo es un clasificador sobre embeddings estáticos de Model2Vec: parte de `Jarbas/m2v-256-distiluse-base-multilingual-cased-v2`, una destilación a 256 dimensiones del modelo multilingüe `distiluse-base-multilingual-cased-v2`, y se ajusta con el entrenador de clasificadores de Model2Vec. Al no ejecutar un transformer en inferencia, la codificación de una frase se reduce a una búsqueda en tabla y una operación de pooling, lo que abarata enormemente el despliegue respecto a un modelo generativo.

El entrenamiento se realizó sobre un corpus de la flota Thalovant. La versión de evaluación se entrenó con 469.155 filas y se midió sobre 118.222 filas retenidas, con separación por fila (texto en cualquier idioma e intención ausentes del conjunto de entrenamiento). Los pesos publicados se reentrenaron con la misma receta sobre las 587.377 filas completas, limitando a 512 frases por etiqueta e idioma (los intents ingleses del pipeline de lectura por sí solos se expanden a miles); `index.json` conserva las 652.814 frases. No se menciona uso de RLHF ni DPO.

## Capacidades

- Clasificación de intenciones en 543 etiquetas con formato `<skill_id>:<intent>`.
- Clasificación a nivel de skill (agrupando intenciones por skill) además de la intención exacta.
- Soporte multilingüe: 69 idiomas y variantes regionales evaluados, con precisión de intención del 91,0 % y de skill del 96,0 % de media en el conjunto retenido.
- Integración con el pipeline de voz OVOS mediante `"mode": "classifier"` y el archivo `labels.json`.
- Uso como verificador de duplicados en el corpus de skills mediante `index.json` y `thalovant-skillkit check`.
- No incluye generación de texto, razonamiento multi-paso, tool calling, visión ni audio: es exclusivamente un clasificador.

## Casos de uso

- Enrutado de intenciones en asistentes de voz locales: `ovos-m2v-pipeline` en modo `classifier` usa este modelo para decidir a qué skill enviar una frase del usuario, con latencia mínima al no requerir un transformer generativo.
- Asistentes multilingües en el hogar: con 69 idiomas evaluados y precisión de skill superior al 90 % en la mayoría, permite cubrir usuarios en es-ES, en-US, fr-FR, de-DE o pt-BR con un único modelo.
- Control de calidad del corpus de skills: `thalovant-skillkit check` usa `index.json` para detectar frases duplicadas entre skills y consulta al clasificador para valorar las restantes, sin que las frases de la flota salgan de sus repositorios privados.
- Clasificación por lotes de registros de voz transcritos: al ser un modelo de embeddings estáticos, puede procesar grandes volúmenes de frases en CPU para etiquetar conversaciones históricas por skill.
- Filtrado previo en pipelines de lectura: las intenciones del pipeline de lectura y wikihow están incluidas en las 543 etiquetas, por lo que el modelo puede discriminar si una petición corresponde a una skill de lectura antes de invocar el pipeline completo.
- Prototipado rápido de nuevas skills: los autores pueden medir con el clasificador si las frases nuevas de su skill se confunden con las de otras skills antes de publicarlas.
- Despliegue en dispositivos de recursos limitados: al no necesitar GPU, puede ejecutarse en Raspberry Pi u ordenadores domésticos con el pipeline de OVOS.

## Benchmarks y rendimiento

Resultados en el conjunto retenido (118.222 filas) de la versión de evaluación:

| Metrica | Valor |
|---|---|
| Precisión de intención (media 69 idiomas) | 91,0 % |
| Precisión de skill (media 69 idiomas) | 96,0 % |
| Mediana de precisión de intención por idioma | 89,8 % |
| Idiomas por debajo del 80 % de precisión de intención | 6 |
| Frases retenidas asignadas a otra skill con confianza ≥ 0,9 | 0,8 % |

Resultados destacados por idioma (selección):

| Idioma | Filas | Intención | Skill | Falsas alertas | Umbral |
|---|---:|---:|---:|---:|---:|
| `es-ES` | 4064 | 94,1 % | 98,2 % | 0,5 % | 0,9 |
| `es-AR` | 3105 | 96,8 % | 98,4 % | 0,5 % | 0,9 |
| `es-MX` | 3178 | 96,7 % | 98,3 % | 0,6 % | 0,9 |
| `en-US` | 4860 | 95,6 % | 97,7 % | 0,7 % | 0,9 |
| `en-GB` | 2715 | 95,1 % | 97,0 % | 0,9 % | 0,9 |
| `pt-PT` | 4326 | 97,6 % | 98,7 % | 0,2 % | 0,9 |
| `fr-FR` | 4561 | 94,1 % | 96,5 % | 0,9 % | 0,9 |
| `de-DE` | 4202 | 82,5 % | 94,9 % | 0,6 % | 0,9 |
| `ca-ES` | 2787 | 93,0 % | 95,5 % | 0,9 % | 0,9 |
| `ko-KR` | 852 | 64,8 % | 92,2 % | 1,3 % | 0,94 |
| `ja-JP` | 726 | 86,1 % | 92,4 % | 1,8 % | 0,95 |
| `ar-SA` | 688 | 83,0 % | 92,4 % | 1,9 % | 0,99 |
| `it-CH` | 50 | 82,0 % | 86,0 % | 10,0 % | 0,9 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Al tratarse de embeddings estáticos de 256 dimensiones, la inferencia es muy ligera: no requiere GPU y puede ejecutarse en CPU con latencia de milisegundos por frase.
- VRAM estimada: no disponible en la documentación; el tamaño del repo (18,9 GB) corresponde al conjunto completo de ficheros (incluidos `index.json`, corpus y artefactos de entrenamiento), no al coste de inferencia.
- GPU recomendadas: no disponibles ni necesarias; el modelo es apto para CPU en Raspberry Pi y equipos domésticos.
- Opciones de despliegue: librería `model2vec` (`StaticModelPipeline.from_pretrained`), pipeline `ovos-m2v-pipeline` en modo `classifier`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han encontrado en la información proporcionada modelos comparables de la misma categoría (clasificadores de intenciones Model2Vec para asistentes de voz OVOS). El modelo base `Jarbas/m2v-256-distiluse-base-multilingual-cased-v2` es un modelo de embeddings general, no específico para intenciones, y no se dispone de mesa comparativa de rendimiento con alternativas.

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `thalovant/thalovant-m2v-intents` | Clasificador de intenciones Model2Vec | 30.577.920 (metadatos) | No aplica | Apache 2.0 | Hugging Face |
| Modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No existe etiqueta "ninguna de estas": cualquier frase fuera del dominio recibe la skill más cercana, a menudo con confianza alta, lo que puede derivar en falsos positivos en producción.
- La cobertura de 543 etiquetas está ligada exclusivamente a las skills y pipelines de la flota Thalovant; no sirve para dominios ajenos sin reentrenar.
- Precisión de intención baja en algunos idiomas (por ejemplo `ko-KR` 64,8 %, `de-AT` 74,1 %, `hu-HU` 77,5 %), con umbrales de confianza ajustados por idioma necesarios para mantener las falsas alertas por debajo del 1 %.
- Variantes con muy pocas filas de evaluación (por ejemplo `it-CH` con 50 filas y un 10 % de falsas alertas) tienen métricas poco fiables.
- Riesgo de alucinación no aplica en sentido estricto por ser un clasificador, pero sí existe riesgo de asignaciones erróneas con confianza alta (0,8 % global de frases retenidas asignadas a otra skill con ≥ 0,9).
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la atribución y los requisitos de la licencia del modelo base.
- Los resultados publicados corresponden a una versión de evaluación entrenada con 469.155 filas; los pesos publicados se reentrenaron sobre todas las frases, incluidas las usadas en evaluación, por lo que las métricas de generalización sobre el corpus de la flota deben interpretarse con cautela.
- La documentación solo muestra la tabla de resultados por idioma hasta `ro-RO`; el resto de idiomas (incluidos algunos de las variantes listadas) no aparece completo en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/thalovant/thalovant-m2v-intents
- Modelo base: https://huggingface.co/Jarbas/m2v-256-distiluse-base-multilingual-cased-v2
- Librería Model2Vec: no disponible en la información proporcionada
- Paper o repositorio de OVOS: no disponibles en la información proporcionada
- Demo: no disponible
