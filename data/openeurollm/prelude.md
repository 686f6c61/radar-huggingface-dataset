# openeurollm/prelude

## Resumen

Prelude 9B es un modelo de lenguaje denso, solo texto, desarrollado por el consorcio OpenEuroLLM, una iniciativa cofinanciada por la Union Europea que agrupa a instituciones academicas y centros de supercomputacion europeos. Se trata del primer miembro de una familia de modelos cuyo objetivo declarado es construir una alternativa europea completamente abierta: se publican no solo los pesos finales, sino tambien los checkpoints intermedios, la configuracion de entrenamiento, el catalogo de datos y los resultados de evaluacion.

El modelo sigue de cerca la arquitectura Qwen 3 y cuenta con 9.093.567.488 parametros (aproximadamente 9B), todos activos en cada pasada al ser un transformer denso. Ha sido entrenado en el supercomputador Leonardo (CINECA) con hasta 10 billones de tokens procedentes de una mezcla de 35 idiomas, con predominio del ingles, e incluye datos basicos de codigo y matematicas. El contexto se entrena con extension de 4k a 256k tokens.

Su relevancia actual reside en tres factores: licencia Apache 2.0 sin restricciones para uso comercial, cobertura amplia de lenguas europeas (incluidas varias de bajos recursos como el euskera, el gallego o el maltes) y transparencia radical en el proceso de entrenamiento. Es un modelo base, no afinado para instrucciones, por lo que su uso directo esta orientado a continuar el preentrenamiento o servir de punto de partida para ajustes posteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, basada en Qwen 3 |
| Parametros totales | 9.093.567.488 (~9B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | Entrenado para extension de 4k a 256k tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 35 lenguas europeas: albanes, euskera, bosnio, bulgaro, catalan, croata, checo, danes, neerlandes, ingles, estonio, finlandes, frances, gallego, aleman, griego, hungaro, islandes, irlandes, italiano, letrado, lituano, macedonio, maltes, noruego, polaco, portugues, rumano, serbio, eslovaco, esloveno, espanol, sueco, turco y ucraniano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tokenizer | SentencePiece BPE propio, vocabulario de 262k (variante de 131k disponible) |
| Fecha de creacion | 2026-07-20 |
| Ultima actualizacion | 2026-12-05 |
| Descargas | 6.247 |
| Likes | 122 |

## Arquitectura y entrenamiento

Prelude 9B es un transformer denso que replica la arquitectura de Qwen 3, con 9.093 millones de parametros y un tokenizer SentencePiece BPE propio de 262.000 entradas disenado especificamente para tokenizar de forma eficiente las lenguas oficiales de la UE y otras lenguas europeas. El entrenamiento se realizo en el supercomputador Leonardo (CINECA) y se documento de forma abierta mediante registros en Weights & Biases, con curvas de perdida y metricas de throughput publicas.

El corpus de entrenamiento alcanza hasta 10 billones de tokens y combina fuentes como DCLM (3,5 billones), Nemotron-CC (2,5 billones), FinePDFs (1,3 billones), HPLT 3.0 (980.000 millones), MultiSynt/MT (811.000 millones), FinePDFs-edu (284.000 millones), Starcoder (277.000 millones), Olmo-mix (86.000 millones), MegaMath (37.000 millones) y FineMath (11.000 millones). La mezcla de alto nivel es un 80% de textos en ingles, matematicas y codigo, y un 20% de textos en el resto de idiomas; incluye datos web, PDFs extraidos, wiki, ciencia y datos traducidos automaticamente por la iniciativa MultiSynt. El entrenamiento se estructura en una fase estable (pre-annealing) y una fase de decaimiento (annealing), con checkpoints publicados para ambas. No se menciona en la informacion disponible el uso de RLHF o DPO, coherente con que se trate de un modelo base.

## Capacidades

- Generacion de texto en 35 lenguas europeas, con especial atencion a lenguas de bajos recursos (euskera, gallego, maltes, islandes, irlandes).
- Modelado de lenguaje base: al no estar afinado para instrucciones, su uso directo es la continuacion de texto y el preentrenamiento, no el dialogo.
- Razonamiento y conocimiento general adquiridos del preentrenamiento sobre DCLM, Nemotron-CC y HPLT.
- Codigo basico: el corpus incluye 277.000 millones de tokens de Starcoder.
- Matematicas basicas: incluye MegaMath (37.000 millones) y FineMath (11.000 millones).
- Contexto extensible hasta 256k tokens, lo que permite tareas de contexto largo tras el ajuste adecuado.
- Capacidad de servir como base para ajuste fino supervisado, DPO o RLHF posteriores.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Punto de partida para ajuste fino en lenguas europeas: equipos que necesitan un modelo con cobertura nativa de euskera, gallego o catalan pueden partir de Prelude 9B y aplicar SFT/DPO sobre sus propios datos, evitando el coste de entrenar desde cero un tokenizer multilingue.
- Continuacion de preentrenamiento en dominio especifico: al publicarse los checkpoints pre-anneal y post-anneal y la configuracion completa, es posible reanudar el entrenamiento con datos propios (legal, medico, industrial) sobre una base ya alineada con la arquitectura Qwen 3.
- Investigacion en escalado y mezcla de datos: la publicacion del catalogo de datos, el tokenizer de 262k y las curvas de perdida permite reproducir experimentos de ablacion sobre la distribucion 80/20 ingles/otras lenguas.
- Generacion aumentada con recuperacion (RAG) en contexto largo: los 256k tokens de ventana entrenados permiten indexar documentos extensos completos (informes, expedientes) sin trocear, una vez aplicado el ajuste de instrucciones.
- Traduccion automatica y procesamiento multilingue: el modelo puede utilizarse como base para sistemas de traduccion entre lenguas europeas, especialmente pares de bajos recursos donde los modelos comerciales tienen poca cobertura.
- Evaluacion comparativa de modelos europeos: sirve como referencia abierta para medir el rendimiento de otros modelos en las 35 lenguas del consorcio mediante los dashboards y el arnes oellm-eval publicados.
- Generacion de codigo asistida: con 277.000 millones de tokens de Starcoder en el corpus, es una base razonable para ajustar un asistente de codigo en un entorno controlado y con licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El consorcio mantiene dashboards de evaluacion y un dataset de puntuaciones (prelude-base-eval-scores) que no se han incluido en los datos proporcionados, por lo que no se reproducen cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 18-19 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- VRAM estimada en cuantizacion de 8 bits: en torno a 9-10 GB de pesos; en 4 bits, en torno a 5-6 GB, aunque los tipos de cuantizacion no estan documentados por el autor.
- GPU recomendadas para produccion: A100 40/80 GB, H100 80 GB o L40S para servir el modelo completo con contexto largo; la cache KV a 256k tokens es el factor limitante principal.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 para contextos moderados y en RTX 3090/4080 con cuantizacion; en GPUs de 8-12 GB solo con cuantizacion agresiva y contexto reducido.
- Opciones de despliegue: vLLM, TGI y llama.cpp/Ollama son compatibles con la arquitectura Qwen 3 y los pesos safetensors; para cuantizacion GGUF seria necesario convertir los pesos, ya que el autor no publica variantes GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; los registros de W&B del entrenamiento incluyen metricas de throughput pero no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque multilingue | Disponibilidad |
|---|---|---|---|---|---|
| Prelude 9B | 9,09B denso | 4k-256k | Apache 2.0 | 35 lenguas europeas, tokenizer de 262k | Pesos, checkpoints y datos publicos |
| Qwen 3 8B | ~8B denso | 32k-128k (segun variante) | Apache 2.0 | Fuerte en ingles y chino, cobertura europea limitada | Pesos publicos |
| Llama 3.1 8B | 8,03B denso | 128k | Llama 3.1 Community License | 8 idiomas oficiales, sin lenguas de bajos recursos | Pesos publicos con restricciones |
| Gemma 2 9B | 9,24B denso | 8k | Gemma Terms of Use | Multilingue limitado | Pesos publicos con restricciones |

La ventaja diferencial de Prelude 9B frente a estas alternativas es la combinacion de licencia Apache 2.0 pura, cobertura de 35 lenguas europeas y publicacion del proceso completo de entrenamiento; su desventaja es que, al ser un modelo base sin afinado de instrucciones, no es directamente comparable en tareas de dialogo sin un ajuste previo.

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones: no responde de forma fiable a preguntas directas ni sigue instrucciones sin un SFT/DPO previo.
- Riesgo de alucinacion alto en uso generativo directo, especialmente fuera de los dominios bien representados en el corpus.
- La mezcla de datos esta dominada por el ingles (80%); el rendimiento en lenguas de bajos recursos sera previsiblemente inferior y no se han publicado cifras que lo cuantifiquen.
- El contexto de 256k es una capacidad de entrenamiento por extension; el rendimiento efectivo en ventanas muy largas puede degradarse y requiere validacion propia.
- No se documentan salvaguardas, filtros de contenido ni alineacion de seguridad, al tratarse de un modelo base.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el usuario asume la responsabilidad sobre los datos de ajuste y el cumplimiento normativo (por ejemplo, el AI Act europeo).
- El repositorio ocupa 9.622 GB, lo que implica un coste de almacenamiento y descarga considerable; conviene descargar solo los ficheros necesarios.
- No hay informacion publica sobre sesgos medidos, por lo que se recomienda realizar una evaluacion propia antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openeurollm/prelude
- Modelo base: https://huggingface.co/openeurollm/prelude-base
- Checkpoint pre-anneal: https://huggingface.co/openeurollm/prelude-base/tree/pre-anneal
- Checkpoint post-anneal: https://huggingface.co/openeurollm/prelude-base/tree/post-anneal
- Tokenizer: https://huggingface.co/openeurollm/tokenizer-256k
- Seguimiento del progreso: https://huggingface.co/spaces/openeurollm/oellm_progress
- Dashboards de evaluacion: https://huggingface.co/spaces/openeurollm/prelude-evaluations
- Puntuaciones de evaluacion: https://huggingface.co/datasets/openeurollm/prelude-base-eval-scores
- Codigo y logs de entrenamiento: https://github.com/OpenEuroLLM/oellm-autoexp/
- Run de Weights & Biases: https://wandb.ai/openeurollm-project/baby_9b_dense
- Catalogo de datos de entrenamiento: https://github.com/OpenEuroLLM/training-data-catalogue/
- Coleccion de datos de entrenamiento: https://github.com/OpenEuroLLM/training-data-collection/tree/main/baby
- Empaquetador de datos: https://github.com/OpenEuroLLM/training-data-packer/
- Visualizaciones de datos: https://openeurollm.eu/prelude/data/collection
- Arnes de evaluacion: https://github.com/OpenEuroLLM/oellm-eval/
- JudgeArena: https://github.com/OpenEuroLLM/JudgeArena
- Visualizacion de evaluaciones: https://openeurollm.eu/prelude/evals/base
