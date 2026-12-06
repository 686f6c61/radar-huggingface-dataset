# openeurollm/prelude-base

## Resumen

Prelude 9B base es un modelo de lenguaje denso, solo texto, desarrollado por el consorcio OpenEuroLLM, una iniciativa cofinanciada por la Unión Europea que agrupa a instituciones académicas y centros de supercomputación europeos. Es el primer miembro de una familia de modelos cuyo objetivo es ofrecer una alternativa plenamente abierta y soberana para las lenguas europeas, con transparencia total sobre datos, configuración de entrenamiento y checkpoints intermedios.

El modelo sigue de cerca la arquitectura de Qwen 3, cuenta con 9.093.567.488 parámetros y se ha entrenado en el supercomputador Leonardo (CINECA) con hasta 10 billones de tokens procedentes de una mezcla de 35 lenguas, dominada por el inglés (80 % del mix) y con un 20 % reservado al resto de idiomas europeos. Incorpora además datos básicos de código y matemáticas. La ventana de contexto se concibió para extenderse desde 4k hasta 256k tokens.

Su relevancia actual radica en tres factores: licencia Apache 2.0 sin restricciones para uso comercial, publicación de los datos de entrenamiento y de los checkpoints pre-anneal y post-anneal, y un tokenizador propio de 262k entradas diseñado específicamente para las lenguas oficiales de la UE. Todo ello lo convierte en una base atractiva para ajuste fino orientado a aplicaciones multilingües europeas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso, inspirado en Qwen 3 |
| Parámetros totales | 9.093.567.488 (aproximadamente 9,1B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | Entrenado para extensión de 4k a 256k tokens |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | 35 lenguas europeas: albanés, alemán, alsaciano, vasco, bosnio, búlgaro, catalán, croata, checo, danés, eslovaco, esloveno, español, estonio, finlandés, francés, gallego, griego, húngaro, irlandés, islandés, italiano, letón, lituano, luxemburgués, macedonio, maltés, noruego, neerlandés, polaco, portugués, rumano, serbio, sueco, turco y ucraniano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Prelude 9B es un transformer denso que replica de cerca la arquitectura de Qwen 3, sin mezcla de expertos. El entrenamiento se llevó a cabo en el supercomputador Leonardo (CINECA) con hasta 10 billones de tokens y se dividió en dos fases: una fase warmup-stable (pre-annealing), cuyos datos ya están publicados, y una fase de decay (annealing), cuyos datos están en proceso de empaquetado. El modelo se concibió con extensión de contexto progresiva, de 4k a 256k tokens.

La mezcla de datos combina DCLM (3,5 billones de tokens), Nemotron-CC (2,5 billones), FinePDFs (1,3 billones), HPLT 3.0 (980.000 millones), Multysint/MT (811.000 millones), FinePDFs-edu (284.000 millones), Starcoder (277.000 millones), Olmo-mix (86.000 millones), MegaMath (37.000 millones) y FineMath (11.000 millones). El 80 % del mix corresponde a inglés, matemáticas y código; el 20 % restante a las otras 34 lenguas, con presencia de datos web, PDFs extraídos, wiki, ciencia y traducción automática del proyecto MultiSynt. El tokenizador es propio: un SentencePiece BPE de 262k entradas diseñado para las lenguas oficiales de la UE, con una variante de 131k para estudios de scaling laws. No se menciona en la información disponible el uso de RLHF o DPO; se trata de un modelo base, no ajustado a instrucciones.

## Capacidades

- Generación de texto en 35 lenguas europeas, con especial cobertura de las lenguas oficiales de la UE.
- Modelo base: no está ajustado a instrucciones ni incorpora modo de razonamiento o etiquetas think.
- Capacidades básicas de código, derivadas de la inclusión de Starcoder (277.000 millones de tokens) en el mix.
- Capacidades matemáticas básicas, con MegaMath y FineMath en la mezcla de entrenamiento.
- Procesamiento de documentos extensos gracias a la extensión de contexto prevista hasta 256k tokens.
- Solo texto: no soporta visión, audio ni otras modalidades.
- Soporte de tool calling, function calling y comportamiento agéntico: no disponible en la información proporcionada (es un modelo base sin ajuste instructivo).

## Casos de uso

- Ajuste fino supervisado para asistentes en lenguas minoritarias europeas: al estar entrenado con un 20 % de datos no ingleses y un tokenizador específico para lenguas de la UE, sirve como base para crear modelos instructivos en catalán, gallego, euskera, esloveno o maltés, entre otras.
- Investigación en lingüística computacional: la publicación de checkpoints pre-anneal y post-anneal permite estudiar el efecto de la fase de annealing sobre el rendimiento por idioma.
- Generación aumentada por recuperación (RAG) sobre corpus largos: la ventana prevista de hasta 256k tokens facilita la inclusión de múltiples documentos en el contexto para tareas de resumen o extracción.
- Modelo de referencia para evaluaciones comparativas multilingües: su licencia Apache 2.0 y la publicación de resultados en el dashboard de OpenEuroLLM lo hacen adecuado como baseline en benchmarks europeos.
- Continuación de preentrenamiento con datos propios: al ser un modelo base abierto con datos y configuración publicados, es posible extenderlo con dominios especializados (legal, sanitario, administración pública) sin restricciones de licencia.
- Generación de código en pipelines internos: las capacidades básicas de código permiten usarlo como base para autocompletado o generación de fragmentos en entornos con requisitos de soberanía de datos.
- Despliegue en infraestructura europea: al entrenarse en CINECA y publicarse bajo Apache 2.0, encaja en proyectos que exigen que el modelo y los datos no dependan de proveedores extracomunitarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a los dashboards de evaluación de OpenEuroLLM y al dataset de puntuaciones, pero no incluye cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo denso de 9,1B, en FP16 serían necesarios aproximadamente 18 GB de VRAM solo para los pesos; en cuantizaciones de 8 bits, alrededor de 9-10 GB, y en 4 bits, en torno a 5-6 GB, sin contar caché KV ni overhead.
- GPU recomendadas: no disponibles en la información proporcionada.
- Encaje en GPU de consumo: no confirmado en la información disponible; por tamaño, un modelo de 9B en cuantización de 4-8 bits podría caber en GPUs de consumo con suficiente VRAM, pero no hay datos oficiales.
- Opciones de despliegue: no disponibles en la información proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI en la model card).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque multilingüe europeo | Disponibilidad de datos de entrenamiento |
|---|---|---|---|---|---|
| Prelude 9B base | 9,1B denso | 4k-256k | Apache 2.0 | 35 lenguas europeas | Sí (datos, checkpoints y configuración) |
| Qwen 3 (familia) | Variable | No disponible | No disponible | No específicamente europeo | No disponible |
| Modelos abiertos tipo Llama | Variable | No disponible | No disponible | Cobertura limitada de lenguas minoritarias | Parcial |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Es un modelo base: no está ajustado a instrucciones, por lo que puede producir continuaciones incoherentes o no seguir instrucciones sin un ajuste fino previo.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad en la información disponible.
- El 80 % del mix de entrenamiento es inglés, lo que puede generar un rendimiento desigual entre lenguas, especialmente en las de menor representación (alsaciano, luxemburgués, irlandés, letón, lituano).
- Aunque la ventana prevista es de hasta 256k tokens, no se confirma en la información disponible el contexto efectivo tras el annealing.
- Sesgos conocidos: no documentados en la información proporcionada; al incluir datos web y traducción automática, es probable la presencia de sesgos de esas fuentes.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero conviene verificar las licencias de los datasets subyacentes si se redistribuye el modelo.
- El repositorio ocupa 9.622,2 GB, lo que implica requisitos de almacenamiento considerables para descargar todos los checkpoints.
- No se documentan capacidades de tool calling ni de agentes; al ser un modelo base, no deben asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openeurollm/prelude-base
- Checkpoint pre-anneal: https://huggingface.co/openeurollm/prelude-base/tree/pre-anneal
- Checkpoint post-anneal: https://huggingface.co/openeurollm/prelude-base/tree/post-anneal
- Tokenizador: https://huggingface.co/openeurollm/tokenizer-256k
- Seguimiento del progreso: https://huggingface.co/spaces/openeurollm/oellm_progress
- Código y logs: https://github.com/OpenEuroLLM/oellm-autoexp/
- Run de Weights & Biases: https://wandb.ai/openeurollm-project/baby_9b_dense
- Catálogo de datos de entrenamiento: https://github.com/OpenEuroLLM/training-data-catalogue/
- Colección de datos de entrenamiento: https://github.com/OpenEuroLLM/training-data-collection/tree/main/baby
- Empaquetador de datos: https://github.com/OpenEuroLLM/training-data-packer/
- Visualizaciones de datos: https://openeurollm.eu/prelude/data/collection
- Dashboards de evaluación: https://huggingface.co/spaces/openeurollm/prelude-evaluations
- Puntuaciones de evaluación: https://huggingface.co/datasets/openeurollm/prelude-base-eval-scores
- Herramienta de evaluación: https://github.com/OpenEuroLLM/oellm-eval/
- JudgeArena: https://github.com/OpenEuroLLM/JudgeArena
- Visualización de evaluaciones: https://openeurollm.eu/prelude/evals/base
