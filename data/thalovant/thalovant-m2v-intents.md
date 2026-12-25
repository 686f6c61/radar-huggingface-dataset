# thalovant/thalovant-m2v-intents

## Resumen

`thalovant/thalovant-m2v-intents` es un clasificador de intenciones basado en embeddings estáticos (arquitectura Model2Vec) desarrollado por el proyecto Thalovant para su hub de asistentes de voz. El modelo mapea una frase de usuario a una de 509 etiquetas con el formato `<skill_id>:<intent>`, tal y como las registran los hubs de la flota (incluidos los pipelines de persona, lectura y wikihow).

Se trata de un fine-tuning del modelo base `Jarbas/m2v-256-distiluse-base-multilingual-cased-v2`, entrenado con el trainer de clasificadores de model2vec sobre 549 619 filas del corpus de la flota, con un máximo de 512 frases por etiqueta e idioma. El pipeline declarado es `text-classification` y la librería `model2vec`.

Su relevancia radica en que combina cobertura multilingüe (69 idiomas evaluados), un tamaño reducido frente a modelos transformer completos y un procedimiento de validación estricto sobre datos retenidos sin fuga entre variantes de idioma, lo que lo hace apto para enrutado de intenciones en producción con requisitos de latencia bajos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estaticos Model2Vec (destilados de `distiluse-base-multilingual-cased-v2`), con cabeza de clasificacion entrenada mediante el trainer de model2vec |
| Parametros totales | 30 577 920 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los modelos Model2Vec son de por si reducidos; no se documentan cuantizaciones especificas) |
| Idiomas soportados | 69 idiomas/variantes evaluados (entre ellos `es-ES`, `es-MX`, `en-US`, `en-GB`, `de-DE`, `fr-FR`, `ca-ES`, `gl-ES`, `eu-ES`); los metadatos del Hub no listan idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Model2Vec, una familia de representaciones estáticas que destila matrices de embeddings desde un transformer grande para obtener vectores por token sin atención, lo que permite inferencia muy rápida. Sobre esa representación estática se entrena una cabeza lineal de clasificación con las 509 etiquetas `<skill_id>:<intent>` del ecosistema OVOS/Thalovant. El entrenamiento usa el `model2vec` classifier trainer y un límite de 512 frases por etiqueta e idioma.

Los datos provienen exclusivamente del corpus de la flota (614 740 frases indexadas en `index.json`); los pesos publicados se entrenaron sobre las 549 619 filas completas. La evaluación se realizó sobre 111 653 filas retenidas cuya frase y cuya línea de intención están ausentes del conjunto de entrenamiento, evitando fugas entre variantes lingüísticas (por ejemplo, entre `en-GB` y `en-US`). No se menciona RLHF ni DPO; el procedimiento es supervisión directa sobre pares frase–etiqueta.

## Capacidades

- Clasificación de texto en 509 etiquetas de intención del formato `<skill_id>:<intent>`.
- Enrutado de frases de usuario a skills del hub de asistentes OVOS/Thalovant.
- Cobertura multilingüe: 69 idiomas/variantes evaluados, con precisión de intención media del 91,3 % y de skill del 96,5 % sobre datos retenidos.
- Inferencia mediante `StaticModelPipeline` de la librería `model2vec`.
- Funciones auxiliares de validación: `index.json` indexa las frases del corpus por digest de idioma y texto, y `thalovant-skillkit check` detecta conflictos entre skills.
- Umbrales de confianza configurables por idioma mediante `training.json` para limitar falsas activaciones (por ejemplo, 0,99 para `fi-FI`, `sl-SI` y `tr-TR`).
- No dispone de etiqueta de "ninguna de estas": toda entrada recibe la intención más cercana, potencialmente con alta confianza.

## Casos de uso

- Enrutado de intenciones en asistentes de voz OVOS: el modelo recibe la transcripción del ASR y devuelve la etiqueta `<skill_id>:<intent>` que el pipeline debe activar, sustituyendo búsquedas por reglas o clasificadores más pesados.
- Control de calidad de skills en repositorios privados: `thalovant-skillkit check` consulta `index.json` y el clasificador para detectar frases duplicadas entre skills y confirmar si una frase nueva se asigna correctamente, sin exponer el corpus fuera de los repositorios privados.
- Sistemas multilingües con umbrales por idioma: para idiomas con mayor tasa de falsos avisos (por ejemplo, `cs-CZ`, `fi-FI`, `tr-TR`) se fija un umbral de confianza más alto (0,94–0,99) para mantener la tasa por debajo del 1 %.
- Clasificación en tiempo real con presupuesto de latencia estricto: al ser un modelo de embeddings estáticos, la codificación de la frase no requiere atención y puede desplegarse en CPU o GPU de gama baja.
- Telemetría y análisis de intenciones: agrupar consultas de usuarios por skill e intención para medir qué habilidades se usan más y detectar huecos de cobertura.
- Validación previa al despliegue de nuevas skills: comprobar contra el clasificador que las frases de ejemplo de una skill candidata no caen en el dominio de otras skills existentes.
- Filtrado previo en pipelines de lectura o wikihow: separar peticiones dirigidas a los pipelines de persona, lectura o wikihow antes de invocar el modelo específico.

## Benchmarks y rendimiento

Resultados sobre 111 653 filas retenidas (frase y línea de intención ausentes del entrenamiento):

| Metrica | Valor |
|---|---|
| Precision de intencion (global) | 91,3 % |
| Precision de skill (global) | 96,5 % |
| Precision mediana por idioma | 91,3 % |
| Idiomas por debajo del 80 % de precision de intencion | 6 |
| Falsos avisos (frase asignada a otra skill con confianza >= 0,9) | 0,7 % |

Desglose destacado por variante (seleccion):

| Idioma | Filas | Intencion | Skill | Falsos avisos | Umbral |
|---|---:|---:|---:|---:|---:|
| `es-AR` | 3085 | 98,2 % | 99,2 % | 0,2 % | 0,9 |
| `es-CO` | 3173 | 98,0 % | 99,1 % | 0,4 % | 0,9 |
| `es-ES` | 3537 | 94,1 % | 98,0 % | 0,4 % | 0,9 |
| `es-MX` | 3156 | 98,0 % | 99,1 % | 0,4 % | 0,9 |
| `en-US` | 4279 | 93,9 % | 97,0 % | 0,7 % | 0,9 |
| `en-GB` | 2702 | 94,5 % | 97,5 % | 0,5 % | 0,9 |
| `de-DE` | 3056 | 78,9 % | 94,7 % | 0,7 % | 0,9 |
| `fr-FR` | 4820 | 94,8 % | 97,2 % | 0,7 % | 0,9 |
| `it-IT` | 3283 | 94,5 % | 97,4 % | 0,4 % | 0,9 |
| `it-CH` | 50 | 78,0 % | 86,0 % | 10,0 % | 0,9 |
| `fi-FI` | 598 | 81,3 % | 90,1 % | 1,8 % | 0,99 |
| `ar-SA` | 731 | 82,9 % | 94,0 % | 1,2 % | 0,92 |
| `ko-KR` | 787 | 80,2 % | 92,4 % | 0,8 % | 0,9 |
| `kab` | 60 | 68,3 % | 100,0 % | 0,0 % | 0,9 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las métricas anteriores son las únicas reportadas por el autor.

## Requisitos de hardware

- El modelo declara 30 577 920 parámetros y pesos en safetensors; el repositorio ocupa 17,9 GB, pero ese tamaño se explica por los ficheros auxiliares (`index.json`, `labels.json`, `training.json`) y no por los pesos. La estimación de VRAM para los pesos en fp32 sería de en torno a 120 MB, aunque el autor no publica cifras de memoria.
- Al tratarse de un modelo de embeddings estáticos, la inferencia no requiere GPU; puede ejecutarse en CPU con latencias muy bajas, aunque no se publican medidas de latencia ni throughput.
- GPU recomendadas: no disponibles en la documentación. Cualquier GPU consumer (por ejemplo, RTX 4090) o incluso entornos sin GPU son suficientes por el tamaño reducido de los pesos.
- Opciones de despliegue: `model2vec` (`StaticModelPipeline.from_pretrained(...)`); el pipeline OVOS se configura con `"mode": "classifier"` y la ruta del modelo. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- El autor no reporta latencia ni throughput medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `thalovant/thalovant-m2v-intents` | 30,6 M | No disponible | 91,3 % intencion / 96,5 % skill en 69 idiomas | Apache 2.0 | Hugging Face |
| `Jarbas/m2v-256-distiluse-base-multilingual-cased-v2` | No disponible | No disponible | No disponible (es el modelo base, sin cabeza de intenciones) | No disponible | Hugging Face |
| Clasificadores transformer multilingues fine-tuneados (por ejemplo, basados en `distiluse-base-multilingual-cased-v2`) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de otros clasificadores de intenciones equivalentes en la información proporcionada.

## Limitaciones y advertencias

- No existe etiqueta de "ninguna de estas": una frase sobre algo que ninguna skill cubre se asigna a la skill más cercana, a menudo con confianza alta.
- Las etiquetas cubren unicamente las skills e intenciones del corpus de la flota Thalovant; no es un clasificador de intenciones general.
- Precisión de intención por debajo del 80 % en 6 idiomas; casos extremos como `it-CH` (78,0 % con solo 50 filas y 10,0 % de falsos avisos) y `kab` (68,3 % con 60 filas) muestran que las variantes con pocos datos son poco fiables.
- Los umbrales de confianza deben ajustarse por idioma (`training.json`) para mantener los falsos avisos por debajo del 1 %; los valores oscilan entre 0,9 y 0,99.
- El corpus de entrenamiento proviene exclusivamente de la flota; sesgos de dominio y de distribución de skills no están documentados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia no detallada en la información disponible; conviene verificarla antes de producción.
- No se documentan cuantizaciones ni pruebas de robustez frente a entradas ruidosas (por ejemplo, transcripciones ASR con errores).
- No se reportan benchmarks estandar, por lo que la evaluación se limita a las métricas internas del autor.

## Enlaces

- [Modelo en Hugging Face: thalovant/thalovant-m2v-intents](https://huggingface.co/thalovant/thalovant-m2v-intents)
- [Modelo base: Jarbas/m2v-256-distiluse-base-multilingual-cased-v2](https://huggingface.co/Jarbas/m2v-256-distiluse-base-multilingual-cased-v2)
- Librería `model2vec`: no se incluye enlace en la información disponible.
- Paper, blog, repositorio de código y demo: no disponibles en la información proporcionada.
