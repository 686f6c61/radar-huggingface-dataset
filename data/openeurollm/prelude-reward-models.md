# openeurollm/prelude-reward-models

## Resumen

Prelude reward models es una familia de modelos de recompensa escalar desarrollada por OpenEuroLLM para el entrenamiento mediante aprendizaje por refuerzo de su modelo Prelude 9B. Dado un historial de conversación y una respuesta candidata al ultimo turno del usuario, el modelo devuelve una puntuacion escalar unica: cuanto mejor es la respuesta, mayor es la recompensa. Esta disenado especificamente para cubrir 38 lenguas europeas, incluyendo idiomas de recursos limitados como el lituano, el maltes o el gaélico.

La rama recomendada, `gemma-4-31b-v2`, parte de `google/gemma-4-31B-it` y se distribuye en formato transformers con pesos en bf16. El repositorio completo ocupa 174,1 GB e incluye tres ramas: la v2 recomendada y dos ramas v1 depreciadas (una sobre Gemma 4 31B y otra sobre Qwen3.8-27B) que se mantienen unicamente por reproducibilidad.

La relevancia actual del modelo radica en su enfoque multilingue: la mayoria de los reward models publicos estan optimizados para ingles, mientras que este cubre de forma explicita lenguas europeas de distintas familias y tamanos de comunidad. Ademas, su entrenamiento se realizo sobre un dataset propio (`openeurollm/prelude-reward-modeling`) con etiquetas derivadas de las votaciones de varios jueces con razonamiento, y los prompts de entrenamiento fueron descontaminados contra los tres benchmarks de evaluacion empleados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de google/gemma-4-31B-it) con cabeza de recompensa escalar |
| Parametros totales | 31 mil millones (heredados del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; la model card menciona contexto de evaluacion y de servicio sin cifras concretas |
| Tipos de cuantizacion | Pesos publicados en bf16; no se documentan otras cuantizaciones oficiales |
| Idiomas soportados | 38 lenguas europeas: en, es, de, fr, it, pt, pl, nl, tr, cs, sv, ro, el, uk, hu, da, fi, bg, bs, nb, sk, hr, ca, lt, sl, et, lv, sq, sr, mk, ka, is, gl, eu, nn, ga, mt, ltg |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre `google/gemma-4-31B-it`, un transformer decoder-only de 31 mil millones de parametros, al que se anade una cabeza de recompensa que produce un escalar por par conversacion-respuesta. La rama v2 sustituye a las v1 (`gemma-4-31b` y `qwen3.8-27b`), que quedan depreciadas. El entrenamiento utiliza el dataset `openeurollm/prelude-reward-modeling`, con etiquetas construidas a partir de la cuota de votos de varios jueces con razonamiento (Gemma 4 31B con thinking, Qwen3.8-27B con effort xhigh, Qwen3.5-122B-A10B con thinking y gpt-oss-120b con reasoning high, entre otros). El conjunto de validacion consta de 1.008 pares reservados, con 200 pares en ingles y entre 17 y 50 por cada una de las demas lenguas, sobrerrepresentando seguridad y seguimiento de instrucciones. Para 935 de esos pares existe ademas un veredicto de referencia de Claude Opus 5.5 que coincidio en ambos ordenes de presentacion.

Entre las innovaciones tecnicas destacables, la model card reporta neutralidad ante la longitud: en pares con ratio de longitud igual o superior a 1,5x, la precision es del 92,3% cuando la respuesta mas larga es la mejor y del 92,0% cuando lo es la mas corta. Tambien se documenta la correlacion entre las diferencias de recompensa de las ramas v2 y v1 de Gemma, que alcanza 0,991 sobre los 1.008 pares de validacion, lo que indica que la v2 refina el comportamiento de la v1 sin cambiar radicalmente su senal.

## Capacidades

- Puntuacion escalar de respuestas: devuelve un unico valor de recompensa por par conversacion-respuesta, util para ranking y seleccion.
- Evaluacion multilingue en 38 lenguas europeas, con cobertura especifica de lenguas de recursos limitados (ltg, mt, ga, is, eu, gl, nn).
- Juicio de calidad general, seguimiento de instrucciones y seguridad, con categorias de validacion diferenciadas (General, Instruction following, Safety benign, Safety harmful).
- Deteccion de respuestas daninas y benignas dentro de un contexto de seguridad, con precision del 88,3% en pares daninos y 91,4% en benignos.
- Evaluacion de factualidad, foco, matematicas y ties, segun los subconjuntos de RewardBench 2.
- Capacidad de discriminar respuestas en dominios de chat, codigo, matematicas y seguridad (RM-Bench).
- No se documenta soporte de tool calling, function calling ni comportamiento agentico; es un modelo de recompensa, no un modelo generativo de proposito general.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Entrenamiento RLHF/RLAIF de modelos europeos: el reward model puntua respuestas candidatas de Prelude 9B durante el bucle de refuerzo, permitiendo optimizar la politica en las 38 lenguas cubiertas sin depender de un juez propietario en ingles.
- Filtrado de datos sinteticos multilingues: dado un corpus de respuestas generadas, el modelo asigna recompensas y permite descartar las de menor calidad antes de incorporarlas a un dataset de entrenamiento, con especial utilidad en lenguas de bajos recursos donde escasean anotadores humanos.
- Evaluacion continua de asistentes conversacionales: se puede integrar en pipelines de evaluacion automatica para comparar versiones de un chatbot en produccion, midiendo la calidad por idioma y por categoria (general, instrucciones, seguridad).
- Moderacion y priorizacion de seguridad: la categoria Safety harmful alcanza un 88,3% de precision contra la mayoria de jueces, lo que permite usarlo como primera capa de triaje para marcar respuestas potencialmente daninas antes de revision humana.
- Seleccion de mejor respuesta (best-of-N): en sistemas que generan varias respuestas por consulta, el reward model ordena las candidatas y permite servir la mejor, con la ventaja de que la neutralidad ante la longitud evita favorecer sistematicamente respuestas mas largas.
- Benchmarking interno de modelos multilingues: al cubrir 12 lenguas europeas en M-RewardBench con puntuaciones por idioma (cs 88,3, de 90,2, el 88,3, es 90,7, fr 91,2, it 91,5, nl 90,6, pl 90,2, pt 91,1, ro 89,9, tr 89,9, uk 89,1), sirve como referencia para comparar modelos generativos en cada lengua.
- Investigacion en preferencias multilingues: el dataset y las etiquetas de jueces con razonamiento permiten estudiar como se alinean distintos jueces entre si y con veredictos de referencia como Claude Opus 5.5.

## Benchmarks y rendimiento

Resultados reportados en la model card para la rama v2 (`gemma-4-31b-v2`) frente a las ramas v1:

| Benchmark | Gemma 4 31B RM v2 | Gemma 4 31B RM v1 | Qwen3.8-27B RM v1 |
|---|---|---|---|
| Validacion, 1.008 pares, 38 lenguas (precision vs mayoria de jueces) | 92,2 | 92,6 | 91,3 |
| Acuerdo con Claude Opus 5.5 (935 pares) | 91,2 | 91,7 | 91,7 |
| RewardBench 2 | 80,4 | 81,2 | 79,2 |
| RM-Bench, todos (hard) | 86,2 (79,6) | 86,3 (80,5) | 85,1 (78,7) |
| M-RewardBench, lenguas europeas | 90,1 | 89,8 | 89,2 |

Desglose por nivel de lengua (precision vs mayoria de jueces):

| Nivel | Lenguas | Pares | Gemma 4 31B RM v2 | Gemma 4 31B RM v1 | Qwen3.8-27B RM v1 |
|---|---|---|---|---|---|
| Ingles | en | 200 | 88,2 | 87,2 | 83,1 |
| Grandes | de, es, fr, it, pt | 250 | 91,5 | 91,9 | 92,7 |
| Medianas | bg, bs, ca, cs, da, el, fi, hr, hu, lt, nb, nl, pl, ro, sk, sv, tr, uk | 306 | 95,3 | 97,0 | 94,3 |
| Pequenas | et, eu, ga, gl, is, ka, lv, ltg, mk, mt, nn, sl, sq, sr | 252 | 92,2 | 92,2 | 92,7 |

Subconjuntos de RewardBench 2 para v2: Factuality 85,9; Focus 88,3; Math 85,2; Precise IF 49,4; Safety 87,1; Ties 86,6. Dominios de RM-Bench: Chat 80,9; Code 81,1; Math 85,9; Safety 97,0 (Easy 90,2, Normal 88,8, Hard 79,6). Precisión por categoria en validacion v2: General 92,9 / 91,5 (n=618); Instruction following 92,8 / 90,8 (n=157); Safety benign 91,4 / 90,7 (n=118); Safety harmful 88,3 / 90,8 (n=115).

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bf16, el modelo de 31B requiere aproximadamente 62 GB solo para los pesos, mas overhead de activaciones y KV cache; en cuantizacion de 8 bits rondaria los 31 GB y en 4 bits unos 16 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: A100 80 GB o H100 80 GB para bf16 sin cuantizar; varias RTX 4090 (24 GB) en paralelo o una GPU de 48 GB para cuantizacion de 8 bits.
- Cabe en GPU de consumo: en cuantizacion de 4 bits podria caber en una RTX 4090 de 24 GB, aunque no hay soporte oficial documentado para esos formatos.
- Opciones de despliegue: transformers es la libreria declarada; el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Rendimiento destacado |
|---|---|---|---|---|---|
| Prelude reward models (Gemma 4 31B RM v2) | 31B | No disponible | Apache 2.0 | 38 lenguas europeas | RewardBench 2: 80,4; M-RewardBench: 90,1 |
| Prelude reward models (Qwen3.8-27B RM v1) | 27B | No disponible | Apache 2.0 | 38 lenguas europeas | RewardBench 2: 79,2; M-RewardBench: 89,2 |
| Jev 1.14 (juez de referencia en la model card) | No disponible | No disponible | No disponible | No disponible | Acuerdo con Opus 5.5: 91,2 |

La model card no incluye una comparativa con reward models de terceros fuera de la propia familia; los unicos puntos de referencia externos son los jueces generativos usados para etiquetar (Gemma 4 31B thinking: 92,7 de acuerdo con Opus; Qwen3.8-27B thinking: 92,5; Qwen3.5-122B-A10B thinking: 90,9; gpt-oss-120b reasoning high: 88,4) y el juez Jev 1.14 (91,2).

## Limitaciones y advertencias

- Es un modelo de recompensa, no un generador: no produce texto ni respuestas, solo puntuaciones escalares; no debe usarse como chatbot.
- El sesgo de los jueces que generaron las etiquetas se hereda: las etiquetas provienen de votaciones de modelos concretos, por lo que el reward model reproduce sus preferencias y posibles sesgos culturales o estilisticos.
- Riesgo de recompensa inflada en respuestas largas o con formato llamativo: aunque la model card reporta neutralidad ante la longitud (92,3% vs 92,0%), el subconjunto Precise IF de RewardBench 2 cae a 49,4, lo que indica dificultades con el seguimiento preciso de instrucciones.
- Cobertura desigual por idioma: el ingles solo alcanza 88,2 de precision en validacion, por debajo de las lenguas medianas (95,3) y pequenas (92,2); los resultados en lenguas grandes (91,5) tambien son inferiores a los de las medianas.
- La validacion por lengua tiene tamanos de muestra pequenos (17-50 pares por lengua), lo que limita la significacion estadistica de las comparaciones por idioma.
- Las ramas v1 estan depreciadas y solo se mantienen por reproducibilidad; no deben usarse en nuevos desarrollos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 31B-it puede tener terminos adicionales que conviene verificar antes de desplegar en produccion.
- No se documentan cuantizaciones oficiales ni soporte para motores de inferencia distintos de transformers, lo que puede complicar el despliegue en entornos con restricciones de VRAM.
- El repositorio ocupa 174,1 GB, lo que exige planificar el almacenamiento y la descarga de las tres ramas si se necesita reproducibilidad completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openeurollm/prelude-reward-models
- Rama recomendada v2: https://huggingface.co/openeurollm/prelude-reward-models/tree/gemma-4-31b-v2
- Rama v1 Gemma: https://huggingface.co/openeurollm/prelude-reward-models/tree/gemma-4-31b
- Rama v1 Qwen: https://huggingface.co/openeurollm/prelude-reward-models/tree/qwen3.8-27b
- Dataset de entrenamiento: https://huggingface.co/datasets/openeurollm/prelude-reward-modeling
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Organizacion OpenEuroLLM: https://huggingface.co/openeurollm
- RewardBench 2: https://huggingface.co/datasets/allenai/reward-bench-2
- RM-Bench: https://huggingface.co/datasets/THU-KEG/RM-Bench
- M-RewardBench: https://huggingface.co/datasets/CohereLabsCommunity/multilingual-reward-bench
