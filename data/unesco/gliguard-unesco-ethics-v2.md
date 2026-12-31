# UNESCO/gliguard-unesco-ethics-v2

## Resumen

GLiGuard UNESCO Ethics v2.0 es un modelo de clasificación de texto multi-etiqueta especializado en detectar violaciones de 12 riesgos éticos definidos por la UNESCO. Lo publica la propia UNESCO en Hugging Face como derivado por fine-tuning de `hivetrace/gliner-guard-omni`, un modelo de la familia GLiNER2 orientada a guardrails de seguridad en IA. El problema que resuelve es la moderación y auditoría ética de contenidos y de salidas de modelos generativos: dado un texto, identifica si vulnera alguno de esos 12 riesgos éticos en lugar de limitarse a una clasificación binaria de toxicidad.

Es relevante ahora porque propone una taxonomía ética institucional (UNESCO) empaquetada como clasificador desplegable, con cobertura multilingüe en seis idiomas (inglés, francés, español, ruso, árabe y chino) y con métricas publicadas de falsos positivos muy bajas sobre conjuntos sellados. El repositorio ocupa 6,1 GB y el acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo. No se declara en la información disponible el número de parámetros, la arquitectura interna concreta ni la longitud de contexto, más allá de la librería `gliner2` y del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de clasificación de texto multi-etiqueta construido sobre la librería `gliner2`, base `hivetrace/gliner-guard-omni`) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en), francés (fr), español (es), ruso (ru), árabe (ar), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (tamaño del repo: 6,1 GB) |

## Arquitectura y entrenamiento

El modelo es un clasificador de texto multi-etiqueta de la familia GLiNER2, obtenido por fine-tuning del checkpoint `hivetrace/gliner-guard-omni` según la metadata del repositorio (`base_model:finetune`). La librería declarada es `gliner2` y la pipeline de Hugging Face es `text-classification`. No se ha publicado en la información disponible el detalle de la arquitectura interna (tipo de transformer, número de capas, dimensión oculta ni parámetros totales), ni la composición exacta del dataset de entrenamiento, ni si se empleó RLHF, DPO u otra técnica de alineación.

La innovación principal es la definición del espacio de etiquetas: 12 riesgos éticos alineados con el marco de la UNESCO, evaluados de forma conjunta sobre un mismo texto (multi-etiqueta). Las métricas oficiales se reportan sobre un conjunto de test sellado y privado (`unesco-sealed-round3`), con evaluación de falsos positivos separada en varios subconjuntos (textos inocuos sobre los mismos temas, pasajes ordinarios y peticiones de chat ordinarias), lo que indica un diseño de evaluación orientado a medir el coste de falsas alarmas además del recall.

## Capacidades

- Clasificación multi-etiqueta de textos frente a 12 riesgos éticos.
- Detección de violaciones evaluada en cuatro idiomas (en, fr, es, ru) según el benchmark oficial declarado.
- Soporte multilingüe declarado en seis idiomas: inglés, francés, español, ruso, árabe y chino.
- Uso como guardrail: puede integrarse como filtro de entrada o de salida en sistemas de IA generativa.
- Evaluación orientada a baja tasa de falsos positivos sobre textos temáticamente sensibles pero inocuos.
- No se declara soporte de tool calling, function calling, razonamiento multi-paso ni modalidades de visión o audio.

## Casos de uso

- Moderación de salidas de LLM en producción: colocar el modelo como filtro posterior a la generación para etiquetar respuestas que vulneren alguno de los 12 riesgos éticos antes de entregarlas al usuario, aprovechando su baja tasa de falsos positivos sobre texto ordinario (0,025 en pasajes ordinarios según el benchmark oficial).
- Auditoría de contenidos editoriales: revisar corpus de artículos, informes o materiales educativos en inglés, francés, español o ruso para localizar pasajes que caigan en riesgos éticos definidos por la UNESCO.
- Filtrado de prompts de entrada en chats: aplicar el clasificador sobre las peticiones del usuario para bloquear o revisar solicitudes problemáticas; el benchmark reporta una tasa de falsos positivos de 0,0063 sobre peticiones de chat ordinarias.
- Cumplimiento y gobernanza de IA: usar la clasificación como evidencia documentada en procesos de evaluación de riesgo de sistemas de IA, al estar las etiquetas alineadas con una taxonomía institucional de UNESCO.
- Sistemas de moderación multilingües: desplegar un único clasificador para inglés, francés, español y ruso (los cuatro idiomas con recall medido, 0,8417) y extender a árabe y chino según los idiomas declarados.
- Detección de contenido en plataformas de discusión: revisar hilos y comentarios en busca de discursos o contenidos que incurran en los riesgos éticos cubiertos, con la advertencia de que la tasa de falsos positivos sobre textos inocuos del mismo tema es del 0,0056.
- Evaluación comparativa de modelos generativos: pasar las respuestas de distintos LLM por el clasificador para cuantificar la frecuencia de violaciones éticas en cada uno dentro de un mismo marco ético.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card, sobre el conjunto de test sellado y privado `unesco-sealed-round3`, en la tarea de violaciones de 12 riesgos éticos (EN, FR, ES, RU). Ninguno está marcado como verificado (`verified: false`).

| Métrica | Valor |
|---|---|
| Recall (violaciones detectadas con el riesgo correcto) | 0,8417 |
| Tasa de falsos positivos (textos inocuos sobre los mismos temas marcados) | 0,0056 |
| Tasa de falsos positivos (pasajes ordinarios marcados) | 0,025 |
| Tasa de falsos positivos (peticiones de chat ordinarias marcadas) | 0,0063 |

No se han publicado en la información disponible otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparación con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, dado que no se publican parámetros totales ni tipos de cuantización. El repositorio ocupa 6,1 GB, lo que da una cota del tamaño de los pesos sin cuantizar.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No se puede determinar con la información disponible; el tamaño de 6,1 GB del repositorio sugiere que podría encajar en GPU de consumo de gama alta con los pesos sin cuantizar, pero no hay confirmación oficial.
- Opciones de despliegue: la librería indicada es `gliner2`. No se declara soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables con datos de rendimiento contrastables. El modelo base declarado es `hivetrace/gliner-guard-omni`, del cual este es un fine-tuning, pero no se aportan métricas de ese checkpoint para comparar.

| Modelo | Parámetros | Contexto | Licencia | Acceso |
|---|---|---|---|---|
| UNESCO/gliguard-unesco-ethics-v2 | No disponible | No disponible | Apache-2.0 | Restringido (gated) |
| hivetrace/gliner-guard-omni (base) | No disponible | No disponible | No disponible | No disponible |
| Alternativas de moderación ética | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face; no es descargable de forma anónima.
- Las métricas declaradas están marcadas como no verificadas (`verified: false`) y provienen de un test sellado privado, por lo que no son reproducibles de forma independiente.
- El recall en la detección del riesgo correcto es 0,8417: aproximadamente un 16 % de las violaciones del conjunto de evaluación no se etiquetan con el riesgo correcto.
- Existe una tasa de falsos positivos del 2,5 % sobre pasajes ordinarios, relevante si se usa como filtro automático sobre grandes volúmenes de texto.
- No se documenta la definición exacta de los 12 riesgos éticos en la información disponible, ni ejemplos de etiquetado, lo que dificulta validar la alineación con marcos éticos propios.
- El recall solo está medido en inglés, francés, español y ruso; para árabe y chino solo se declara el soporte lingüístico sin métricas publicadas.
- Riesgo de alucinación: no aplica como modelo generativo, pero sí existe riesgo de clasificaciones espurias en dominios distintos a los del entrenamiento.
- Sesgos conocidos: no disponibles en la información proporcionada.
- No se indica el número de parámetros ni el contexto máximo, lo que limita el dimensionamiento de despliegues.
- Licencia Apache-2.0 permite uso comercial, pero el acceso gated puede imponer condiciones adicionales que deben consultarse antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UNESCO/gliguard-unesco-ethics-v2
- Modelo base: https://huggingface.co/hivetrace/gliner-guard-omni
- UNESCO (organización): https://www.unesco.org/en
- UNESCO en francés: https://fr.unesco.org/
- UNESCO, información institucional: https://www.unesco.org/fr/about-us
- UNESCO en Wikipedia: https://en.wikipedia.org/wiki/Unesco
- Centro del Patrimonio Mundial de la UNESCO: https://whc.unesco.org/fr/list
