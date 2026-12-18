# openeurollm/prelude-base

## Resumen

Prelude 9B base es un modelo de lenguaje denso, solo texto, desarrollado por el consorcio OpenEuroLLM, cofinanciado por la Union Europea. Se trata del primer modelo de una familia en construccion y sigue de cerca la arquitectura Qwen 3. Con 9.093.567.488 parametros, ha sido entrenado en el supercomputador Leonardo (CINECA) sobre hasta 10 billones de tokens que cubren 35 idiomas, con predominio del ingles, y conjuntos basicos de codigo y matematicas.

El modelo se publica de forma completamente abierta: pesos base y variantes (pre-anneal y post-anneal), checkpoints intermedios, datos de entrenamiento, configuracion de entrenamiento y resultados de evaluacion. Emplea un tokenizador propio SentencePiece BPE de 262k entradas disenado para los idiomas oficiales de la UE y otras lenguas europeas, y fue entrenado para permitir extension de contexto de 4k a 256k tokens. Se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su inspeccion academica.

Su relevancia actual radica en ser una apuesta de soberania tecnologica europea: un modelo base abierto, reproducible y multilingue con cobertura amplia de lenguas europeas de recursos medios y bajos, algo poco frecuente en modelos de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (segun Qwen 3), solo texto |
| Parametros totales | 9.093.567.488 (aproximadamente 9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Entrenado para extension de 4k a 256k tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 35 idiomas: albanes, euskera, bosnio, bulgaro, catalan, croata, checo, danes, neerlandes, ingles, estonio, finlandes, frances, gallego, aleman, griego, hungaro, islandes, irlandes, italiano, leton, lituano, macedonio, maltes, noruego, polaco, portugues, rumano, serbio, eslovaco, esloveno, espanol, sueco, turco y ucraniano |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

Prelude 9B es un transformer denso que sigue la arquitectura de Qwen 3, sin mezcla de expertos. Se entreno en el supercomputador Leonardo (CINECA) sobre hasta 10 billones de tokens. La mezcla de datos esta dominada por ingles, matematicas y codigo (aproximadamente el 80%), mientras que el 20% restante corresponde a textos en el resto de idiomas. Las fuentes principales incluyen DCLM (3,5 billones de tokens), Nemotron-CC (2,5 billones), FinePDFs (1,3 billones), HPLT 3.0 (980 mil millones), Multysint/MT (811 mil millones), FinePDFs-edu (284 mil millones), Starcoder (277 mil millones), Olmo-mix (86 mil millones), MegaMath (37 mil millones) y FineMath (11 mil millones). El mix combina datos web, PDFs extraidos, matematicas, codigo, wiki, ciencia y datos traducidos automaticamente de la iniciativa MultiSynt.

El tokenizador es propio: un SentencePiece BPE de 262k entradas disenado para tokenizar de forma eficiente todos los idiomas oficiales de la UE y otras lenguas europeas; existe tambien una variante de 131k para estudios de scaling laws. El entrenamiento se llevo a cabo de forma abierta, con registro publico de curvas de perdida y throughput en Weights & Biases, y se publican checkpoints intermedios de las fases pre-anneal y post-anneal. La model card no detalla tecnicas de alineacion como RLHF o DPO para esta version base.

## Capacidades

- Generacion de texto en 35 idiomas europeos, con especial atencion a lenguas de recursos medios y bajos.
- Modelo base: no esta afinado para instrucciones ni para conversacion, por lo que su uso directo es como punto de partida para fine-tuning.
- Capacidad de razonamiento y matematicas basicas adquirida durante el preentrenamiento (datos de MegaMath y FineMath).
- Generacion de codigo, apoyada en el corpus Starcoder (277 mil millones de tokens).
- Extension de contexto de 4k a 256k tokens, habilitada durante el entrenamiento.
- No se documentan capacidades de tool calling, function calling, agentes ni modo de razonamiento explicito en la informacion disponible.
- No es multimodal: es un modelo solo texto.
- Publicacion de checkpoints intermedios y datos, lo que permite investigacion de dinamica de entrenamiento y reproducibilidad.

## Casos de uso

- Fine-tuning para atencion al cliente en lenguas europeas: al ser un modelo base multilingue con 35 idiomas, se puede afinar con datos propios para soporte en polaco, griego o estonio, casos donde los modelos genericos suelen tener un rendimiento desigual.
- Generacion de codigo tras ajuste supervisado: el corpus de codigo de 277 mil millones de tokens lo hace adecuado como base para un modelo de autocompletado o asistencia de programacion en dominios internos.
- Investigacion academica sobre entrenamiento de LLM: la disponibilidad de checkpoints pre-anneal y post-anneal, datos y configuracion permite estudiar el efecto de la fase de annealing y la composicion del datamix.
- Traduccion automatica y procesamiento multilingue: con cobertura de 35 idiomas y un tokenizador disenado para ellos, sirve como base para modelos de traduccion o clasificacion de textos europeos.
- Procesamiento de documentos largos: la extension de contexto hasta 256k tokens permite tareas de resumen o extraccion sobre PDFs extensos, aunque requiere verificar el rendimiento real en esa longitud.
- Modelo de referencia para evaluaciones comparativas en la UE: util como linea base abierta para comparar con modelos propietarios en tareas de lenguas europeas de baja representacion.
- Aplicaciones educativas y de investigacion en administraciones publicas: la licencia Apache 2.0 y la financiacion europea facilitan su adopcion en proyectos publicos sin restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a paneles de evaluacion (prelude-evaluations) y a un conjunto de puntuaciones (prelude-base-eval-scores), pero los valores concretos no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16): aproximadamente 18 GB solo para pesos, mas memoria para KV cache y activaciones.
- En cuantizacion de 8 bits: aproximadamente 9-10 GB de VRAM.
- En cuantizacion de 4 bits: aproximadamente 5-6 GB de VRAM, lo que permite ejecucion en GPUs de consumo como RTX 3090, RTX 4090 o RTX 4080.
- Para contexto largo (hasta 256k tokens) se necesita memoria adicional considerable para el KV cache; se recomienda A100 80GB o H100 para explotar el contexto completo.
- Opciones de despliegue: al seguir la arquitectura Qwen 3 y usar safetensors, es compatible con vLLM, TGI y transformers; para cuantizacion y ejecucion local se puede convertir a GGUF para llama.cpp u Ollama, aunque no se documenta en la informacion disponible.
- Latencia y throughput: no disponibles.
- El repositorio ocupa 9622.2 GB, lo que indica que incluye checkpoints intermedios y artefactos adicionales; la descarga del modelo base concreto debe hacerse seleccionando solo los archivos necesarios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| OpenEuroLLM Prelude 9B | 9,09B | 4k-256k (extension) | Apache 2.0 | 35 idiomas europeos, datos y checkpoints abiertos |
| Qwen 3 8B | aproximadamente 8B | no disponible en esta ficha | Apache 2.0 | Arquitectura de referencia; cobertura multilingue amplia |
| Llama 3.1 8B | 8B | 128k | Llama Community License | Menor cobertura de lenguas europeas de recursos bajos |
| Gemma 2 9B | 9B | 8k | Gemma Terms of Use | Restricciones de uso comercial |

La comparativa se basa en caracteristicas publicas conocidas de estos modelos; no se dispone de resultados de benchmarks de Prelude para comparar rendimiento numerico.

## Limitaciones y advertencias

- Es un modelo base sin alineacion: no sigue instrucciones de forma fiable ni mantiene conversaciones coherentes sin fine-tuning previo.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado tasas de alucinacion.
- El 80% de los datos de entrenamiento es ingles, matematicas y codigo, por lo que el rendimiento en lenguas europeas de recursos bajos sera inferior al del ingles.
- No hay informacion sobre sesgos especificos; al entrenarse con datos web, es probable que herede sesgos de esas fuentes.
- La licencia Apache 2.0 permite uso comercial sin restricciones significativas, pero el modelo base no incluye garantias de calidad para produccion.
- La extension de contexto a 256k tokens es una capacidad habilitada en entrenamiento; su rendimiento efectivo en esa longitud no esta documentado.
- El modelo es solo texto; no soporta vision, audio ni otras modalidades.
- El tamano del repositorio (9622.2 GB) puede complicar la descarga si no se seleccionan archivos concretos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openeurollm/prelude-base
- Variante pre-anneal: https://huggingface.co/openeurollm/prelude-base/tree/pre-anneal
- Variante post-anneal: https://huggingface.co/openeurollm/prelude-base/tree/post-anneal
- Tokenizador: https://huggingface.co/openeurollm/tokenizer-256k
- Seguimiento de progreso: https://huggingface.co/spaces/openeurollm/oellm_progress
- Repositorio de datos de entrenamiento: https://github.com/OpenEuroLLM/training-data-collection/blob/main/baby/README.md
- Repositorio de empaquetado de datos: https://github.com/OpenEuroLLM/training-data-packer/
- Codigo y logs: https://github.com/OpenEuroLLM/oellm-autoexp/
- Run de Weights & Biases: https://wandb.ai/openeurollm-project/baby_9b_dense
- Paneles de evaluacion: https://huggingface.co/spaces/openeurollm/prelude-evaluations
- Puntuaciones de evaluacion: https://huggingface.co/datasets/openeurollm/prelude-base-eval-scores
- Herramienta de evaluacion: https://github.com/OpenEuroLLM/oellm-eval/
- JudgeArena: https://github.com/OpenEuroLLM/JudgeArena
- Visualizacion de evaluaciones: https://openeurollm.eu/prelude/evals/base
- Visualizacion de datos: https://openeurollm.eu/prelude/data/collection
