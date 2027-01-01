# XueqiangXu/Qwen3-4B-Instruct-2507-hier-grpo-cloop

## Resumen

Qwen3-4B-Instruct-2507-hier-grpo-cloop es un experimento de entrenamiento publicado por el usuario XueqiangXu sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. No es un modelo nuevo desde el punto de vista arquitectonico: se trata de un bucle de auto-destilacion on-policy (OPSD) combinado con GRPO en el que un generador escribe problemas matematicos con pistas, el estudiante se entrena con esos problemas y el generador, el profesor y el banco de problemas se renuevan cada 50 pasos del estudiante.

El objetivo declarado es mejorar el rendimiento en matematicas de competicion (AMC23, AIME24, AIME25, HMMT25) partiendo de una base de 4.000 millones de parametros. La recompensa del generador es un GRPO jerarquico cuya utilidad mide el grado de acuerdo entre una actualizacion de la perdida recortada de OPSE y un estudiante futuro extrapolado. El repositorio incluye 25 checkpoints del estudiante (cada diez pasos de optimizador), cinco generadores por ronda, los primeros 50 pasos de la pipeline original de OPSE y el codigo completo de entrenamiento y evaluacion.

Su relevancia es metodologica mas que de producto: documenta de forma abierta una tecnica de generacion de datos sinteticos para razonamiento matematico, con curvas de evaluacion a lo largo de 300 pasos y un analisis honesto de que la mejora no puede atribuirse a la recompensa jerarquica. El modelo mantiene la arquitectura, el contexto y la licencia Apache 2.0 del Qwen3-4B-Instruct-2507 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B-Instruct-2507; no se detalla en la model card) |
| Parametros totales | 4.000 millones (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; la evaluacion usa hasta 38.912 tokens de generacion |
| Tipos de cuantizacion | bf16 en todos los pesos; no se publican versiones cuantizadas |
| Idiomas soportados | no disponible (no declarados en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parametros. La model card no describe cambios estructurales: el trabajo se centra en el procedimiento de entrenamiento. El bucle parte de la pipeline OPSE original durante 50 pasos (`start/step_10` a `start/step_50`) y a partir de ahi alterna dos fases: un generador entrenado con GRPO que escribe problemas con pistas y un estudiante que realiza 50 pasos de auto-destilacion on-policy (OPSD) sobre los problemas generados. Generador, profesor y banco de problemas se renuevan en los pasos 50, 100, 150, 200 y 250 del estudiante, con cinco rondas de generadores (`grpo_step_10`, `20` y `30`; los bancos los escribe `grpo_step_30`).

La innovacion declarada es la recompensa GRPO jerarquica del generador, cuya utilidad mide cuanto se ajusta una actualizacion de la perdida recortada de OPSE a un estudiante futuro extrapolado. El autor advierte de que la utilidad no subio durante las rondas 1 a 3 ni en la ronda 5 (la ronda 4 termino ligeramente por encima de su inicio) y que no existe una ejecucion de control con utilidad constante, por lo que la mejora observada no puede atribuirse a esta recompensa. Se trata de una sola ejecucion de entrenamiento y la varianza entre repeticiones es desconocida. Todos los pesos se publican en bf16, sin estados de optimizador.

## Capacidades

- Resolucion de problemas de matematicas de competicion: el estudiante esta evaluado en AMC23, AIME24, AIME25 y HMMT25.
- Generacion de problemas matematicos con pistas: los generadores escriben un enunciado y una pista, y requieren el prompt específico incluido en el codigo del repositorio.
- Generacion de texto en formato instructivo heredada de Qwen3-4B-Instruct-2507.
- Auto-destilacion on-policy supervisada por un profesor renovado cada ronda.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline es text-generation.
- Idiomas: no disponibles.

## Casos de uso

- Generacion de datos sinteticos para matematicas: el banco de problemas y las pistas producidas por los generadores pueden reutilizarse como conjunto de entrenamiento o evaluacion para otros modelos de razonamiento, con la ventaja de que el metodo y el codigo de generacion son abiertos.
- Investigacion en metodos de destilacion on-policy: los 25 checkpoints intermedios del estudiante permiten estudiar la dinamica de la destilacion paso a paso y reproducir la curva de mejora documentada.
- Estudio del efecto de la recompensa GRPO jerarquica: el repositorio incluye el codigo de calculo de la utilidad y una comparacion con una recompensa anterior (que alcanzo 60,01 de media en el paso 20), lo que sirve como linea base para nuevos disenos.
- Evaluacion de tecnicas de grading en matematicas: el autor documenta que `math_verify` falla fuera del hilo principal y que se necesita una funcion de respaldo, un caso util para quienes construyen pipelines de evaluacion con respuestas en formato boxed.
- Fine-tuning posterior especifico de dominio: al ser un modelo de 4B con licencia Apache 2.0, puede usarse como punto de partida para tareas matematicas o STEM en entornos con recursos limitados.
- Despliegue experimental en un solo nodo: el checkpoint puede servirse con vLLM (`vllm serve ckpt/student/step_200`) para reproducir las metricas de la tabla de resultados con temperatura 0,6, top-p 0,95 y top-k 20.

## Benchmarks y rendimiento

Precision (%) con 3 semillas x 16 respuestas por problema, temperatura 0,6, top-p 0,95, top-k 20, hasta 38.912 tokens. AMC23 tiene 83 problemas; el resto, 30 cada uno.

| Pasos | Carpeta | AMC23 | AIME24 | AIME25 | HMMT25 | Media |
|---|---|---|---|---|---|---|
| 0 | modelo base | 85,57 | 62,01 | 46,39 | 30,69 | 56,17 |
| 50 | start/step_50 | 86,24 | 62,85 | 48,82 | 31,67 | 57,39 |
| 100 | student/step_100 | 86,42 | 63,61 | 49,58 | 31,74 | 57,84 |
| 150 | student/step_150 | 87,53 | 63,82 | 50,97 | 33,47 | 58,95 |
| 200 | student/step_200 | 88,08 | 65,35 | 54,51 | 33,96 | 60,47 |
| 250 | student/step_250 | 88,73 | 64,93 | 53,61 | 34,31 | 60,39 |
| 300 | student/step_300 | 89,26 | 64,51 | 53,47 | 34,65 | 60,47 |

Notas del autor: ganancia media por 50 pasos de 1,00 ± 0,21 en los pasos 100-200 y de 0,30 ± 0,17 en los pasos 200-300; la media de los pasos 260-300 es 0,82 ± 0,29 superior a la de los pasos 160-200, sin causa establecida. Correccion del 29-12-2026: la version anterior contaba como incorrectas algunas respuestas correctas, sobre todo fracciones con `\dfrac` en HMMT25; tras recalificar, HMMT25 subio entre 1,6 y 3,1 puntos y la media entre 0,4 y 0,8. Comparacion con una recompensa anterior del generador: media de 60,01 en el paso 20.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 8 GB para los pesos de 4.000 millones de parametros, mas la memoria de la cache KV para contextos largos; con 38.912 tokens de generacion la cache KV domina el consumo y puede requerir decenas de GB segun el lote.
- GPU recomendadas para servir con vLLM a contextos largos: A100 40/80 GB o H100; para lotes pequenos y contextos moderados basta una RTX 4090 (24 GB).
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 o inferiores con cuantizacion, aunque el repositorio solo publica pesos en bf16 y no ofrece versiones cuantizadas.
- Opciones de despliegue: transformers (`AutoModelForCausalLM` con `subfolder`), vLLM descargando una carpeta concreta (`hf download ... --include "student/step_200/*"` y `vllm serve ckpt/student/step_200`). No se documentan llama.cpp, Ollama ni TGI; el formato safetensors y el tamano de 373,7 GB del repositorio completo exigen descargar solo el subdirectorio necesario.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en matematicas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 (base) | 4.000 M | no disponible | Media 56,17 (paso 0 de esta tabla) | apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507-hier-grpo-cloop (student/step_200) | 4.000 M | no disponible | Media 60,47 | apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507-hier-grpo-cloop (student/step_300) | 4.000 M | no disponible | Media 60,47 (AMC23 89,26) | apache-2.0 | Hugging Face |
| Otros modelos de 4B orientados a matematicas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Una sola ejecucion de entrenamiento: se desconoce la varianza entre repeticiones y la ganancia de 0,30 ± 0,17 por 50 pasos entre los pasos 200 y 300 no es concluyente.
- La utilidad de la recompensa jerarquica no subio en las rondas 1-3 ni en la 5, y no hay control con utilidad constante; no puede atribuirse la mejora a ese diseno de recompensa.
- Existe una comparacion con una recompensa anterior del generador que ya alcanzaba 60,01 de media en el paso 20, por lo que la ventaja del esquema jerarquico no esta demostrada.
- El modelo solo esta evaluado en matematicas de competicion con protocolo muy concreto (3 semillas, 16 respuestas, temperatura 0,6, top-p 0,95, top-k 20, hasta 38.912 tokens); no hay datos de otros dominios ni de conversation general.
- El grading depende de `math_verify`, que falla fuera del hilo principal del proceso y cae a comparacion de cadenas; si no se aplica `grade_boxed_answer` en el hilo principal, las metricas pueden ser erroneas, como ocurrio en la version previa de la tabla.
- Los generadores requieren el prompt incluido en el codigo del repositorio y no funcionan como modelos genericos de instrucciones.
- El repositorio pesa 373,7 GB por contener multiples checkpoints; descargarlo completo no es practico y solo debe bajarse la subcarpeta deseada.
- El checkpoint se inicializa desde Qwen3-4B-Instruct-2507, por lo que hereda los sesgos y la tendencia a la alucinacion del modelo base; no se documentan analisis de sesgos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no publica garantias ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XueqiangXu/Qwen3-4B-Instruct-2507-hier-grpo-cloop
- Codigo de entrenamiento y comandos: https://huggingface.co/XueqiangXu/Qwen3-4B-Instruct-2507-hier-grpo-cloop/blob/main/code/README.md
- Repositorio OPSE: https://github.com/GasolSun36/OPSE
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
