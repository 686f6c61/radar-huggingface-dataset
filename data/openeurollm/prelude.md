# openeurollm/prelude

## Resumen

Prelude 9B es un modelo de lenguaje denso, solo texto, desarrollado por el consorcio OpenEuroLLM, una iniciativa cofinanciada por la Union Europea cuyo objetivo es construir una familia de modelos abiertos con especial cobertura de las lenguas europeas. Este modelo es la primera pieza de esa familia y se distribuye de forma completamente abierta: pesos base, checkpoints intermedios, datos de entrenamiento, configuracion y resultados de evaluacion. Sigue de cerca la arquitectura de Qwen 3 y ha sido entrenado en el supercomputador Leonardo (CINECA).

El modelo cuenta con 9.093.567.488 parametros (aproximadamente 9B) y se ha entrenado con hasta 10 billones de tokens en una mezcla de 35 idiomas, dominada por el ingles (80% del mix, junto con matematicas y codigo) y con un 20% reservado al resto de lenguas europeas. Emplea un tokenizador propio SentencePiece BPE con un vocabulario de 262k tokens disenado para tokenizar de forma eficiente todas las lenguas oficiales de la UE.

Su relevancia actual radica en dos factores: por un lado, es uno de los pocos modelos abiertos con cobertura explicita y entrenamiento dedicado a lenguas europeas de menor recursos (catalan, euskera, gallego, maltes, islandes, etc.); por otro, la transparencia total del proceso (datos, logs, checkpoints y evaluaciones publicas) lo convierte en una referencia para investigacion en entrenamiento abierto a escala. Se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, siguiendo la arquitectura de Qwen 3 |
| Parametros totales | 9.093.567.488 (~9B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Entrenado para extension de 4k a 256k tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 35 lenguas europeas: albanes, euskera, bosnio, bulgaro, catalan, croata, checo, danes, neerlandes, ingles, estonio, finlandes, frances, gallego, aleman, griego, hungaro, islandes, irlandes, italiano, leton, lituano, macedonio, maltes, noruego, polaco, portugues, rumano, serbio, eslovaco, esloveno, espanol, sueco, turco y ucraniano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Prelude 9B es un transformer denso que replica de cerca la arquitectura de Qwen 3, con 9.093.567.488 parametros. El entrenamiento se realizo en el supercomputador Leonardo (CINECA) y alcanzo hasta 10 billones de tokens. La mezcla de datos combina un 80% de textos en ingles, matematicas y codigo, y un 20% de textos en el resto de lenguas europeas. Las fuentes principales del datamix son DCLM (3,5 billones de tokens), Nemotron-CC (2,5 billones), FinePDFs (1,3 billones), HPLT 3.0 (980 mil millones), Multysint/MT (811 mil millones), FinePDFs-edu (284 mil millones), Starcoder (277 mil millones), Olmo-mix (86 mil millones), MegaMath (37 mil millones) y FineMath (11 mil millones).

El modelo se entreno con un esquema de extension de contexto de 4k a 256k tokens. Utiliza un tokenizador propio SentencePiece BPE de 262k entradas de vocabulario, disenado especificamente para la tokenizacion eficiente de las lenguas oficiales de la UE y otras lenguas europeas (existe tambien una variante de 131k para estudios de scaling laws). El proceso de entrenamiento es completamente abierto: se publican checkpoints intermedios (pre-anneal y post-anneal), curvas de perdida y throughput en Weights & Biases, y la configuracion de entrenamiento a traves del repositorio oellm-autoexp. No se dispone de informacion sobre si se aplicaron fases de RLHF o DPO en esta version base.

## Capacidades

- Generacion de texto en 35 lenguas europeas, con cobertura destacada de lenguas de menor recursos (catalan, euskera, gallego, maltes, islandes, irlandes, etc.).
- Razonamiento y conocimiento general derivado del entrenamiento sobre DCLM, Nemotron-CC y otros corpus web de gran escala.
- Capacidades basicas de matematicas, con datos especificos de MegaMath y FineMath en el mix.
- Generacion de codigo, con Starcoder (277 mil millones de tokens) en el dataset de entrenamiento.
- Procesamiento de documentos tecnicos y PDFs, gracias a la inclusion de FinePDFs y FinePDFs-edu.
- Contexto extensible hasta 256k tokens, adecuado para tareas de contexto largo.
- Modelo base: no incluye por si mismo un modo instruct, tool calling ni capacidades de agente; la version instruct esta en desarrollo (WIP) segun la model card.
- Capacidades multimodales: no disponible (modelo solo texto).

## Casos de uso

- Fine-tuning para lenguas europeas de menor recursos: al estar entrenado con un 20% del mix dedicado a estas lenguas y publicarse bajo Apache 2.0, sirve como base para ajuste supervisado en tareas de traduccion, resumen o generacion en catalan, euskera, gallego, maltes o islandes, donde escasean los modelos abiertos con cobertura real.
- Investigacion en entrenamiento abierto: los checkpoints pre-anneal y post-anneal, junto con los logs de W&B y el catalogo de datos, permiten estudiar el efecto de la mezcla de datos y del annealing sobre el rendimiento, algo poco habitual en modelos de esta escala.
- Generacion de codigo tras fine-tuning: la presencia de Starcoder en el entrenamiento proporciona una base para ajustar el modelo a tareas de autocompletado o generacion de funciones en entornos con licencia permisiva.
- Procesamiento de documentos administrativos y legales europeos: el contexto de hasta 256k tokens y el entrenamiento sobre PDFs permiten abordar resumen y extraccion de informacion en documentos largos multilingues.
- Desarrollo de asistentes conversacionales multilingues: una vez disponible la version instruct, el modelo puede servir de base para atencion al cliente en varios idiomas europeos con una sola implementacion.
- Evaluacion comparativa de tokenizadores: el tokenizador de 262k permite medir la eficiencia de tokenizacion en lenguas europeas frente a tokenizadores centrados en ingles, util para equipos que disenan pipelines multilingues.
- Despliegue en infraestructura europea con requisitos de soberania: al ser Apache 2.0 y estar entrenado en CINECA con financiacion de la UE, encaja en proyectos publicos que exigen trazabilidad del origen del modelo y de los datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a los dashboards de evaluacion (huggingface.co/spaces/openeurollm/prelude-evaluations), al dataset de puntuaciones (openeurollm/prelude-base-eval-scores) y a la visualizacion de evaluaciones en openeurollm.eu/prelude/evals/base, pero no incluye cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16): aproximadamente 18 GB solo para pesos, mas memoria para el KV cache; con contexto de 256k el KV cache puede crecer de forma significativa.
- Cuantizacion a 8 bits: alrededor de 9-10 GB de VRAM para pesos.
- Cuantizacion a 4 bits: alrededor de 5-6 GB de VRAM para pesos, lo que permite ejecucion en GPUs de consumo.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en precision completa con contexto largo; RTX 4090 (24 GB) para BF16 con contexto moderado o cuantizacion; RTX 3090/4080 y similares con cuantizacion 4/8 bits.
- Cabe en GPU de consumo: si, con cuantizacion (por ejemplo, RTX 4090, RTX 3090 o GPUs con 12-16 GB en 4 bits).
- Opciones de despliegue: vLLM y TGI para serving en produccion; llama.cpp y Ollama para entornos locales con GGUF (previa conversion); el formato nativo publicado es safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Cobertura de lenguas europeas | Disponibilidad |
|---|---|---|---|---|---|
| Prelude 9B | ~9B (denso) | 4k-256k | Apache 2.0 | 35 lenguas, 20% del mix dedicado | Pesos base, checkpoints y datos publicos |
| Qwen 3 (variante ~8-9B) | ~8-9B (denso) | No disponible en la informacion proporcionada | Apache 2.0 (segun familia Qwen 3) | Principalmente ingles y chino, cobertura europea limitada | Pesos y versiones instruct publicas |
| Gemma 3 (variante ~4-12B) | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Gemma license | Cobertura multilingue amplia, no especifica de lenguas de menor recursos | Pesos publicos con aceptacion de licencia |
| EuroLLM | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Apache 2.0 | Enfocado en lenguas europeas | Pesos publicos |

Nota: los datos de los modelos comparables no forman parte de la informacion proporcionada en esta ficha y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Es un modelo base, no instruct: no sigue instrucciones de forma fiable ni incluye plantillas de chat o tool calling; la version instruct figura como trabajo en curso.
- El 80% del mix de entrenamiento esta dominado por ingles, matematicas y codigo, por lo que el rendimiento en lenguas europeas de menor recursos sera previsiblemente inferior al del ingles.
- Riesgo de alucinacion inherente a un modelo base entrenado mayoritariamente con datos web; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Sesgos potenciales derivados de corpus web (DCLM, Nemotron-CC) y de datos traducidos automaticamente (MultiSynt), que pueden introducir artefactos de traduccion en lenguas de menor recursos.
- El contexto de 256k requiere validacion empirica; la model card indica que el modelo fue entrenado para permitir la extension, no que el rendimiento se mantenga estable en toda la ventana.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base no esta optimizado para produccion sin fine-tuning previo.
- El repositorio ocupa 9.622,2 GB, lo que implica requisitos de almacenamiento considerables para descargar checkpoints intermedios y datos.
- No se dispone de informacion sobre cuantizaciones oficiales publicadas ni sobre latencias medidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openeurollm/prelude
- Modelo base: https://huggingface.co/openeurollm/prelude-base
- Checkpoint pre-anneal: https://huggingface.co/openeurollm/prelude-base/tree/pre-anneal
- Checkpoint post-anneal: https://huggingface.co/openeurollm/prelude-base/tree/post-anneal
- Tokenizador: https://huggingface.co/openeurollm/tokenizer-256k
- Seguimiento del progreso: https://huggingface.co/spaces/openeurollm/oellm_progress
- Codigo y logs: https://github.com/OpenEuroLLM/oellm-autoexp/
- Run de W&B: https://wandb.ai/openeurollm-project/baby_9b_dense
- Catalogo de datos de entrenamiento: https://github.com/OpenEuroLLM/training-data-catalogue/
- Coleccion de datos: https://github.com/OpenEuroLLM/training-data-collection/tree/main/baby
- Empaquetador de datos: https://github.com/OpenEuroLLM/training-data-packer/
- Visualizacion de datos: https://openeurollm.eu/prelude/data/collection
- Dashboards de evaluacion: https://huggingface.co/spaces/openeurollm/prelude-evaluations
- Puntuaciones de evaluacion: https://huggingface.co/datasets/openeurollm/prelude-base-eval-scores
- Herramienta de evaluacion: https://github.com/OpenEuroLLM/oellm-eval/
- JudgeArena: https://github.com/OpenEuroLLM/JudgeArena
- Visualizacion de evaluaciones: https://openeurollm.eu/prelude/evals/base
