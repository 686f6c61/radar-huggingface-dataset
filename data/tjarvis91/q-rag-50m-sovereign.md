# tjarvis91/Q-RAG-50M-Sovereign

## Resumen

Q-RAG-50M-Sovereign es un checkpoint archivado de un decoder propio de unos 50 millones de parametros, desarrollado por tjarvis91 (JE Horizon), afinado desde el modelo base `tjarvis91/qovaryx-50m-scratch-base` para una tarea muy concreta: la clasificacion binaria de relevancia de un par `(query, passage)`. Aunque el pipeline declarado en Hugging Face es `text-generation`, el checkpoint predice un unico token binario (`1` o `0`) indicando si el pasaje es relevante para la consulta, sin indexar ficheros, recuperar candidatos ni generar respuestas citadas.

El modelo pertenece a la denominada "Q-50M Sovereign Specialist Suite", un conjunto de diez checkpoints estrechos de investigacion (entre ellos Q-Triage, Q-DocCite, Q-Invoice, Q-ToolCall o Q-Coder) pensados para ejecucion en CPU. Su relevancia actual es limitada pero ilustrativa: demuestra que un decoder de escala muy reducida puede resolver una subtarea de reranking con latencia de decenas de milisegundos por par en CPU, aunque en la propia evaluacion publicada por el autor ocho sistemas obtuvieron mejores resultados y seis de ellos fueron ademas mas rapidos.

El checkpoint esta marcado explicitamente como archivo de investigacion exploratoria (diciembre de 2026) y no se distribuye en ningun instalador de la aplicacion de escritorio Qovaryx. La carga no es estandar: requiere un paquete Python privado no incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer propio (`FinanceDecoder`, paquete privado `bleeding_edge.model.decoder`) |
| Parametros totales | ~50M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `pytorch_model.pt` (PyTorch), junto con `config.json` y `tokenizer.json` |

## Arquitectura y entrenamiento

Se trata de un decoder transformer de alrededor de 50 millones de parametros construido desde cero en el proyecto Qovaryx (`qovaryx-50m-scratch-base`) y posteriormente afinado por instrucciones especificas para clasificacion binaria de relevancia sobre pares consulta-pasaje. La model card no detalla la profundidad, el numero de cabezas de atencion, la dimension de embedding ni la longitud de contexto entrenada.

No se publica informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. La innovacion principal del checkpoint es de aplicacion, no de arquitectura: un modelo de 50M utilizado como clasificador de siguiente token con una regla fija para emitir `1` o `0`, disenado para inferencia en CPU. El consumo de prompt exige formatear la entrada identicamente a los prompts de entrenamiento, pero dicho formato exacto no esta documentado en la informacion disponible.

## Capacidades

- Clasificacion binaria de relevancia para un par `(query, passage)` mediante la prediccion de un token `1` o `0` con una regla fija de siguiente token.
- Reranking de pasajes candidatos ya recuperados por otro sistema.
- Inferencia en CPU con una latencia registrada de aproximadamente 167,9 ms por par.
- Generacion de texto en sentido estricto (pipeline `text-generation`): no esta documentada; el uso pretendido es clasificatorio.
- Tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles (`language: en`).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Reranking en pipelines RAG: dado un conjunto de pasajes recuperados por un buscador vectorial o BM25, Q-RAG puntua cada par consulta-pasaje y permite reordenar los candidatos antes de pasarlos a un LLM generador. Es adecuado por su tamano reducido y porque su tarea es exactamente esa.
- Filtrado de ruido en sistemas de busqueda documental en entornos con CPU exclusiva: al ejecutarse sin GPU y en decenas de milisegundos por par, puede actuar como segunda etapa de filtrado en servidores sin acelerador.
- Evaluacion comparativa de recuperadores: su salida binaria sirve para medir la precision de un sistema de recuperacion sobre un conjunto interno de pares, siempre que el formato de prompt coincida con el de entrenamiento.
- Prototipos de investigacion sobre clasificadores especializados de escala 50M: el checkpoint permite estudiar el compromiso entre exactitud y coste computacional de un decoder pequeno frente a encoders tipo BGE.
- Clasificacion de soporte documental en flujos internos en ingles: por ejemplo, decidir si un fragmento normativo es relevante para una consulta de compliance antes de mostrar resultados.
- Experimento educativo o de replicacion: dado que el codigo de carga (`bleeding_edge.model.decoder`) es privado, su uso real queda restringido a quien disponga de ese paquete, por lo que el caso practico principal es la inspeccion del checkpoint dentro del ecosistema del autor.

## Benchmarks y rendimiento

| Evaluacion | Tamano de muestra y alcance | Resultado | IC 95% exacto Clopper-Pearson | Cautela |
|---|---|---|---|---|
| `holdout_eval.json` | n = 30 pares internos (`exact_match`) | 30/30 (1,000) | [0,884; 1,000] | Fixture interno pequeno sin independencia verificada respecto a entrenamiento y seleccion; ignorar `"ci_lower": 1.0` del JSON |
| `benchmark_beir.json` | n = 250 filas de NFCorpus + SciFact (50 positivos juzgados y 200 no positivos muestreados aleatoriamente; 12 entradas, 1 error de carga) | 224/250 = 0,896 (~167,9 ms/fila en CPU) | [0,851; 0,931] | Ocho sistemas obtuvieron mejor puntuacion y seis fueron tambien mas rapidos; BGE-small-en-v1.5 lidero con 93,2% a 37,57 ms/par |
| `benchmark_vs_embeddings.json` | n = 30 holdout interno (13 entradas; 2 baselines fallaron al cargar) | Comparacion con umbral calibrado y umbral oraculo | Ver `holdout_eval.json` ([0,884; 1,000]) | Rebanada interna de sanity check, no un leaderboard independiente |

Notas metodologicas aportadas por el autor: la rebanada de 250 filas no constituye un benchmark BEIR completo; cada consulta incluyo un positivo juzgado y cuatro documentos muestreados al azar fuera del conjunto de positivos juzgados, por lo que algunos pueden ser relevantes; Q-RAG uso una regla fija de siguiente token y los umbrales de los comparadores se ajustaron sobre las etiquetas de evaluacion; rechazar siempre puntuaria un 80% en esta rebanada. Los resultados de n = 30 y n = 250 no deben combinarse en una cifra unica. No se han publicado resultados de benchmarks en la informacion disponible para tareas de generacion (MMLU, HumanEval, GSM8K y similares).

## Requisitos de hardware

- VRAM estimada: no disponible explicitamente; por escala (~50M de parametros y repositorio de 0,4 GB) la inferencia cabe con holgura en CPU con unos pocos cientos de MB de memoria, aunque el autor no publica cifras de RAM ni de VRAM.
- GPU recomendadas: no disponible. El autor destaca `cpu-inference` como etiqueta principal; no hay cifras de rendimiento en GPU.
- GPU de consumo: no hay datos publicados sobre ejecucion en RTX 4090 u otras tarjetas de consumo.
- Opciones de despliegue: no hay soporte conocido de vLLM, llama.cpp, Ollama ni TGI. La carga requiere el paquete Python privado `bleeding_edge.model.decoder` (`FinanceDecoder`, `DecoderConfig`), no incluido en el repositorio ni en el binario compilado de Q-Office; no es un checkpoint `AutoModel` independiente.
- Latencia y throughput: ~167,86 ms por par en CPU segun la evaluacion BEIR del autor; no se publica throughput agregado ni latencia en otros entornos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la misma rebanada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Q-RAG-50M-Sovereign (tjarvis91) | ~50M | No disponible | 224/250 = 89,6%; 167,86 ms/par en CPU | Apache 2.0 | Requiere paquete privado para cargar |
| BGE-small-en-v1.5 | No disponible en la informacion | No disponible | 93,2%; 37,57 ms/par | No disponible en la informacion | No disponible en la informacion |
| Otros seis sistemas comparados en el benchmark del autor | No disponible | No disponible | Superiores en puntuacion y velocidad | No disponible | No disponible |

El benchmark del autor situa a Q-RAG por detras de ocho sistemas; los detalles individuales de esos sistemas no aparecen en la informacion proporcionada.

## Limitaciones y advertencias

- Archivo de investigacion exploratoria: el autor indica explicitamente que no se incluye en ningun instalador de la aplicacion Qovaryx y que se conserva solo para inspeccion.
- No es un motor de recuperacion ni de indexacion: no indexa ficheros, no recorre sistemas de archivos, no recupera pasajes candidatos, no verifica rutas y no sintetiza respuestas citadas.
- Requiere formatear la entrada igual que los prompts de entrenamiento; ese formato no esta documentado en la informacion disponible.
- Dependencia de codigo privado: `bleeding_edge.model.decoder` no se distribuye con el checkpoint, lo que impide la carga en entornos estandar.
- Evaluacion muy limitada: la rebanada BEIR de 250 filas y el fixture interno de 30 pares no permiten extrapolar rendimiento end-to-end; el recall de recuperacion, las tasas de rutas fabricadas y el manejo de indices obsoletos no estan establecidos.
- Rechazar siempre puntuaria un 80% en la rebanada evaluada, lo que indica una proporcion baja de positivos reales en la muestra.
- Sesgo de idioma: solo ingles.
- Riesgo de alucinacion: no aplica de forma directa a un clasificador binario, pero la regla de siguiente token puede producir salidas fuera de `1`/`0` si la entrada se desvia del formato esperado; no hay informacion sobre ese comportamiento.
- Desambiguacion importante: "Qovaryx" como producto en Microsoft Store (Qovaryx 3.1.22.0) es un rebalanceador de carteras ETF deterministico sin IA; la clasificacion binaria de relevancia no guarda relacion con prediccion de mercado ni con senales de trading.
- Licencia Apache 2.0 aplicada a pesos y configuracion publicados; no certifica los terminos de redistribucion de los datasets de benchmark de terceros (BEIR, NFCorpus, SciFact).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjarvis91/Q-RAG-50M-Sovereign
- Modelo base: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base
- Repositorio e informe de investigacion: https://jehorizon.com/research/q-rag/
- Aplicacion Qovaryx (producto distinto, no relacionado con IA): https://jehorizon.com/qovaryx/
- Metodologia del rebalanceador Qovaryx: https://jehorizon.com/qovaryx/methodology/
- Checkpoints hermanos de la suite Q-50M Sovereign:
  - https://huggingface.co/tjarvis91/Q-Triage-50M-Sovereign
  - https://huggingface.co/tjarvis91/Q-DocCite-50M-Sovereign
  - https://huggingface.co/tjarvis91/Q-Invoice-50M-Sovereign
  - https://huggingface.co/tjarvis91/Q-ToolCall-50M-Sovereign
  - https://huggingface.co/tjarvis91/Q-Meeting-50M-Sovereign
  - https://huggingface.co/tjarvis91/Q-FinCite-50M-Sovereign
  - https://huggingface.co/tjarvis91/Q-CmdSafe-50M-Sovereign
  - https://huggingface.co/tjarvis91/Q-SheetExtract-50M-Sovereign
  - https://huggingface.co/tjarvis91/Q-Coder-50M-Sovereign
- Ficheros de evaluacion en el repositorio: `holdout_eval.json`, `benchmark_beir.json`, `benchmark_vs_embeddings.json`, `config.json`, `tokenizer.json`, `pytorch_model.pt`
- Resumen y citacion en GitHub: enlace no disponible (la URL aparece truncada en la informacion proporcionada)
