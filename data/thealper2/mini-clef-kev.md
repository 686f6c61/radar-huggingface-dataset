# thealper2/mini-clef-kev

## Resumen

Mini Clef (Kev decision-v2) es un modelo de decisión de pequeno tamano desarrollado por el usuario thealper2. No es un modelo generativo: lee un estado (un mensaje, documento, ticket o caso de politica) y responde preguntas tipadas sobre el con probabilidades calibradas sobre las opciones que se le presentan. Se construye sobre Qwen2.5-0.5B-Instruct mediante adaptadores LoRA y una cabeza de decisión especifica, y se afina sobre la suite `decision-v2` del proyecto Kev.

El modelo aborda un problema concreto: la clasificación y el scoring calibrado en entornos donde se necesita una probabilidad fiable para tomar decisiones automatizadas (enrutado de tickets, moderación, verificacion de elegibilidad), en lugar de texto libre. Al no generar lenguaje, elimina el riesgo de alucinacion en la salida y expone directamente distribuciones de probabilidad por opcion, lo que facilita umbrales y politicas de decision.

Con 509,3 millones de parametros totales (15,2 millones entrenables) y una ventana efectiva de 384 tokens para el estado, es un modelo muy ligero pensado para despliegue de bajo coste y alta throughput. Su relevancia actual radica en el interes creciente por modelos "system-one" de decision rapida y calibrada que complementan a los LLM generativos en pipelines de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5-0.5B-Instruct sin cabeza de lenguaje + LoRA (r=16, alpha=32) + cabeza de decision (1 capa de encoder Transformer, 14 cabezas) |
| Parametros totales | 509,3 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | estado 384 tokens, pregunta 96 tokens, cada opcion 48 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, head.safetensors) |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen2.5-0.5B-Instruct al que se le elimina la cabeza de modelado de lenguaje y se le aplican adaptadores LoRA (r=16, alpha=32) en todas las capas lineales. El prompt se construye con el estado primero (truncado a 384 tokens), seguido de la pregunta (96 tokens) y una linea por opcion (48 tokens cada una). Los estados no textuales se aplanan con las reglas de renderizado de Kev: los campos de objeto se convierten en lineas `key: value` y los arrays en vinetas.

Sobre el backbone se anade una cabeza de decision de 6,4 M de parametros: se toma el estado oculto del ultimo token de cada linea de opcion, se le suma un embedding del tipo de pregunta, se pasa por una capa de encoder Transformer con 14 cabezas que permite a las opciones compararse entre si, y finalmente una LayerNorm y una capa lineal producen un logit por opcion. La calibracion se realiza con una temperatura por tipo de pregunta ajustada minimizando la NLL sobre el split de calibracion: `noul` 1,576, `choice` 1,412 y `score` 2,149. El entrenamiento se realizo sobre la suite `decision-v2` del dataset `jaredpalmer/kev-suites`; no se detalla en la informacion disponible el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Clasificacion binaria tipo si/no (`noul`): devuelve `p(yes)` calibrada para preguntas como "¿Es positiva esta resena?".
- Eleccion entre opciones nombradas (`choice`): selecciona una de las opciones con distribucion de probabilidad sobre todas ellas.
- Scoring en niveles ordenados (`score`): devuelve el nivel esperado, por ejemplo el numero de estrellas de una resena.
- Calibracion de probabilidades: temperaturas ajustadas por tipo de pregunta reducen ECE a 0,034 en test.
- Robustez a reordenacion de opciones: la variante `permuted` obtiene 0,823 de accuracy frente a 0,759 en limpio.
- Manejo de opcion "ninguna de estas": variantes `none_present` y `none_absent` evaluadas.
- Procesamiento de estados estructurados: aplanado de objetos y arrays JSON a texto.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo generativo.
- Solo idioma ingles.

## Casos de uso

- Enrutado de tickets de soporte: dado el texto de un ticket, el modelo puntua que equipo (`choice`) debe gestionarlo con probabilidades calibradas, permitiendo umbrales de confianza y derivacion a revision humana cuando la ECE lo justifica.
- Moderacion de contenido binaria: clasificacion si/no sobre mensajes con `p(yes)` calibrada, util para politicas de aceptacion con umbral configurable.
- Analisis de sentimiento en resenas: variante `noul` o `score` para predecir polaridad o numero de estrellas esperado en resenas de productos (fuentes imdb, yelp, amazon, sst5).
- Verificacion de elegibilidad en politicas: las fuentes `contrastive_age_eligibility` y `contrastive_spend_threshold` muestran precision de 1,000 y 0,921, adecuadas para comprobaciones de reglas de negocio.
- Clasificacion de intenciones en banca: la fuente `banking77` (0,595 de accuracy) permite categorizar consultas de clientes en dominios financieros, aunque con margen de mejora.
- Clasificacion tematica de noticias: fuentes `agnews` (0,853) y `dbpedia14` (0,966) para etiquetado de documentos en pipelines de ingestión.
- Inferencia de lenguaje natural: la fuente `mnli` (0,655) permite tareas de entailment en ingles con probabilidades por clase.

## Benchmarks y rendimiento

Test split de `decision-v2` (1.440 preguntas, leidas una vez), con temperaturas ajustadas en el split de calibracion:

| | Accuracy | NLL | Brier | ECE |
|---|---|---|---|---|
| Development, antes de entrenar | 0,315 | 1,550 | 0,710 | 0,074 |
| Development, T ajustada | 0,791 | 0,558 | 0,286 | 0,027 |
| Test, T = 1 | 0,759 | 0,643 | 0,320 | 0,097 |
| Test, T ajustada | 0,759 | 0,575 | 0,301 | 0,034 |

Por tipo de pregunta (test):

| Tipo | Preguntas | Accuracy | NLL | Brier | ECE |
|---|---|---|---|---|---|
| `choice` | 696 | 0,796 | 0,584 | 0,268 | 0,033 |
| `noul` | 504 | 0,819 | 0,329 | 0,210 | 0,057 |
| `score` | 240 | 0,525 | 1,065 | 0,589 | 0,057 |

Por fuente (test, accuracy / ECE): dbpedia14 0,966 / 0,034; contrastive_age_eligibility 1,000 / 0,053; contrastive_spend_threshold 0,921 / 0,104; agnews_yn 0,913 / 0,041; imdb 0,888 / 0,070; yelp_yn 0,888 / 0,109; trec 0,862 / 0,064; agnews 0,853 / 0,050; contrastive_quantity_limit 0,700 / 0,173; mnli 0,655 / 0,077; banking77 0,595 / 0,087; boolq 0,588 / 0,156; yelp 0,575 / 0,100; amazon 0,513 / 0,107; sst5 0,488 / 0,105; contrastive_return_window 0,400 / 0,208.

Variantes de robustez (test): clean 1.200 preguntas 0,759 / 0,038; permuted 96 preguntas 0,823 / 0,066; none_present 72 preguntas 0,806 / 0,123; none_absent 72 preguntas 0,625 / 0,147.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en fp16 para los 509,3 M de parametros; en la practica cabe en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090); tambien funciona en CPU, segun el codigo de ejemplo del autor.
- Cabe en GPU consumer: si, practicamente en todas las GPU dedicadas de los ultimos anos.
- Opciones de despliegue: el modelo no es una arquitectura `transformers` estandar; requiere `torch`, `transformers>=5`, `peft` y `safetensors`, con una clase de modelo definida por el usuario segun el codigo de la model card. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos directamente comparables en la informacion proporcionada. Como referencia, el backbone base Qwen2.5-0.5B-Instruct es un modelo generativo de 0,5 B de parametros con licencia Apache 2.0, pero Mini Clef lo transforma en un clasificador calibrado no generativo, por lo que la comparacion directa de rendimiento no es posible.

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| Mini Clef (Kev decision-v2) | 509,3 M | 384 tokens de estado | Clasificacion calibrada | apache-2.0 |
| Qwen2.5-0.5B-Instruct | 0,5 B | no disponible | Generacion de texto | apache-2.0 |
| Alternativas de clasificacion calibrada | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; cualquier uso en castellano u otros idiomas no esta validado.
- No es un modelo generativo: no produce texto libre ni soporta tool calling, agentes o razonamiento multi-paso.
- Accuracy baja en varias fuentes: `contrastive_return_window` 0,400, `sst5` 0,488, `amazon` 0,513 y `yelp` 0,575, lo que limita su uso en esas tareas.
- El tipo `score` es el mas debil (0,525 de accuracy), por lo que el scoring ordenado requiere cautela.
- La variante `none_absent` cae a 0,625 de accuracy y eleva la ECE a 0,147, indicando dificultad cuando la opcion correcta no esta presente.
- Ventana de contexto corta: el estado se trunca a 384 tokens, lo que puede perder informacion en documentos largos.
- Riesgo de alucinacion reducido por diseno (no genera texto), pero las probabilidades pueden estar mal calibradas fuera de la distribucion de entrenamiento.
- No se han publicado datos sobre sesgos conocidos en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantias de rendimiento en produccion.
- El modelo requiere una clase personalizada no incluida en `transformers`, lo que anade complejidad de integracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thealper2/mini-clef-kev
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset: https://huggingface.co/datasets/jaredpalmer/kev-suites
- Repositorio Kev: https://github.com/jaredpalmer/kev
