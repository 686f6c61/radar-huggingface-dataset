# tjarvis91/Q-RAG-50M-Sovereign

## Resumen

Q-RAG-50M-Sovereign es un checkpoint de decoder de 50 millones de parametros desarrollado por Thomas D. Jarvis (JE Horizon LLC) y publicado bajo el identificador histórico `tjarvis91/Q-RAG-50M-Sovereign`. A pesar de estar etiquetado con el pipeline `text-generation`, su funcion real es la clasificacion binaria de relevancia sobre pares `(query, passage)`: dado un par de textos formateado igual que en el entrenamiento, el modelo emite un token binario (`1` o `0`) que indica si el pasaje es relevante para la consulta. Se trata de un fine-tune del checkpoint base `tjarvis91/qovaryx-50m-scratch-base`, entrenado desde cero sobre una arquitectura decoder propia de la familia Qovaryx.

El modelo es relevante como pieza de investigacion en el ambito del reranking ligero para RAG (Retrieval-Augmented Generation) ejecutable en CPU. Su interes practico radica en el coste: 50M de parametros y un peso de repositorio de 0,4 GB permiten inferencia en CPU sin GPU, con una latencia registrada de 167,86 ms por par en el slice de evaluacion publicado. El autor lo presenta explicitamente como un archivo de investigacion exploratoria, no como un motor de retrieval completo ni como parte de ningun producto en produccion.

La model card insiste en delimitar el alcance: el checkpoint no indexa ficheros, no recorre sistemas de archivos, no recupera pasajes candidatos ni sintetiza respuestas citadas. Clasifica relevancia binaria y nada mas. Esta advertencia es importante porque el nombre "Q-RAG" y la etiqueta `text-generation` pueden inducir a error sobre sus capacidades reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer propio (familia Qovaryx, clase `FinanceDecoder`) |
| Parametros totales | 50M (aproximado, segun nombre del checkpoint) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `pytorch_model.pt`, sin variantes GGUF publicadas) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`pytorch_model.pt`), `config.json`, `tokenizer.json` |

## Arquitectura y entrenamiento

El checkpoint es un fine-tune de `tjarvis91/qovaryx-50m-scratch-base`, un decoder de 50M de parametros entrenado desde cero (scratch) por el mismo autor. La carga requiere el paquete Python privado `bleeding_edge.model.decoder`, que expone las clases `FinanceDecoder` y `DecoderConfig`; no es un checkpoint compatible con `AutoModel` de Hugging Face Transformers ni esta incluido en el repositorio. Esta dependencia privada limita seriamente la reproducibilidad y la portabilidad del modelo fuera del entorno del autor.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por preferencias. La tarea de fine-tune es clasificacion binaria de relevancia, con formato de prompt identico al de entrenamiento y una regla fija de siguiente token para la decision (`1` o `0`). No se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal o arquitecturas hibridas.

## Capacidades

- Clasificacion binaria de relevancia sobre pares `(query, passage)` en ingles, devolviendo un token `1` (relevante) o `0` (no relevante).
- Reranking de pasajes candidatos en pipelines de RAG, siempre que el sistema externo aporte los candidatos.
- Inferencia en CPU sin GPU, gracias a su tamano de 50M de parametros.
- Generacion de texto: la etiqueta de pipeline es `text-generation`, pero la model card no documenta capacidades generativas mas alla de la emision del token binario.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no; solo ingles.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Reranking ligero en pipelines RAG con restricciones de CPU: el modelo puede recibir los pares `(query, pasaje)` recuperados por un retriever denso o disperso y emitir una puntuacion de relevancia binaria, filtrando candidatos antes de pasarlos a un LLM generador. Su coste de 167,86 ms por par en CPU lo hace viable en entornos sin GPU.
- Filtrado de contexto en aplicaciones de busqueda documental: dado un conjunto de pasajes candidatos, descartar los no relevantes para reducir el contexto enviado al modelo generativo y bajar coste y latencia.
- Investigacion academica sobre clasificacion de relevancia en BEIR: el checkpoint sirve como referencia reproducible (con las reservas de dependencia privada) para estudiar umbrales fijos y calibracion en tareas de passage ranking.
- Prototipado de sistemas de QA extractivo sobre corpus pequenos: combinado con un retriever externo, el modelo filtra pasajes antes de que otro componente extraiga la respuesta.
- Evaluacion comparativa de clasificadores de relevancia en CPU: util como baseline de bajo coste frente a embeddings como BGE-small-en-v1.5, que en el slice publicado obtuvo 93,2% frente al 89,6% del modelo.
- Experimentos de destilacion o compresion: el checkpoint de 50M puede servir como estudiante en pipelines de destilacion desde rerankers de mayor tamano, o como referencia de rendimiento para modelos mas pequenos.

## Benchmarks y rendimiento

| Benchmark | Muestra (n) | Resultado | IC 95% exacto (Clopper-Pearson) | Caveat |
|---|---|---|---|---|
| `holdout_eval.json` (exact_match interno) | 30 | 30/30 (1,000) | [0,884, 1,000] | Fixture interno, independencia del entrenamiento no verificada |
| `benchmark_beir.json` (slice nfcorpus + scifact) | 250 (50 positivos juzgados, 200 no positivos muestreados) | 224/250 (0,896), 167,9 ms/par CPU | [0,851, 0,931] | Ocho sistemas puntuaron mas alto, seis de ellos mas rapidos; rechazar siempre daria 80% |
| `benchmark_vs_embeddings.json` (comparacion interna) | 30 | Comparacion con umbral calibrado y oracle | Ver `holdout_eval.json` | Solo sanity interno, no es un leaderboard independiente |

El slice de 250 filas no es un BEIR completo y no debe combinarse con el fixture interno de 30 para producir una cifra unica. BGE-small-en-v1.5 lidero el slice con 93,2% y 37,57 ms por par. No se han publicado resultados de benchmarks en la informacion disponible mas alla de los anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta disenado para CPU y los pesos ocupan aproximadamente 0,4 GB en el repositorio.
- GPU recomendadas: no aplica; el checkpoint esta orientado a inferencia en CPU.
- Cabida en GPU consumer: tecnicamente si por tamano, pero no es el caso de uso documentado.
- Opciones de despliegue: no disponible; requiere el paquete privado `bleeding_edge.model.decoder` (`FinanceDecoder`, `DecoderConfig`), no es compatible con `AutoModel`, vLLM, llama.cpp, Ollama ni TGI de forma directa.
- Latencia y throughput estimados: 167,86 ms por par en CPU segun el benchmark publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en slice | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Q-RAG-50M-Sovereign | 50M | no disponible | 89,6% (224/250), 167,9 ms/par | Apache-2.0 | Pesos PyTorch, carga con paquete privado |
| BGE-small-en-v1.5 | ~33M | 512 tokens (tipico) | 93,2% en el mismo slice, 37,57 ms/par | MIT | AutoModel estandar, ampliamente soportado |
| Otros sistemas del slice BEIR | no disponible | no disponible | Seis de los ocho superiores eran tambien mas rapidos | no disponible | no disponible |

No se dispone de datos de comparacion con rerankers como `bge-reranker-base` o `cross-encoder/ms-marco-MiniLM` en la informacion proporcionada; se indica "no disponible" para esos casos.

## Limitaciones y advertencias

- Dependencia de un paquete Python privado (`bleeding_edge.model.decoder`) no incluido en el repositorio ni en el binario Q-Office; sin el, el checkpoint no es cargable de forma estandar.
- No es un motor de retrieval: no indexa, no recupera pasajes ni sintetiza respuestas citadas.
- Solo ingles; sin soporte multilingue documentado.
- El fixture interno de 30 muestras tiene independencia del entrenamiento no verificada y no debe usarse como cifra de rendimiento creible.
- El slice de 250 filas no es un BEIR completo; el 80% de acierto se obtendria rechazando siempre, lo que relativiza el 89,6%.
- Ocho sistemas superaron al modelo en el slice, seis de ellos con menor latencia.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y falsos negativos en la clasificacion binaria.
- El nombre "Q-RAG" y la etiqueta `text-generation` pueden inducir a error; el modelo es un clasificador de relevancia, no un generador.
- La model card advierte explicitamente que la clasificacion no tiene relacion con prediccion de mercados ni con el producto Qovaryx ETF rebalancer de Microsoft Store.
- Licencia Apache-2.0 sobre pesos y configuracion, sin certificar los terminos de redistribucion de los datasets de benchmark de terceros.
- Estado de archivo de investigacion: no forma parte de ningun instalador en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/tjarvis91/Q-RAG-50M-Sovereign
- Modelo base: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base
- Paper de investigacion: https://jehorizon.com/research/q-rag/
- Repositorio GitHub de investigacion: https://github.com/jarvist0254/research/tree/main/q-rag
- Notas de investigacion exploratoria: https://github.com/thron-j/qovaryx-ai-research
- Coleccion de Hugging Face: https://huggingface.co/collections/Qovaryx/je-horizon-research-6b1c996092de2f0b69077b48
- Registro de estado y autoridad: https://jehorizon.com/status/
- Producto Qovaryx ETF rebalancer: https://jehorizon.com/qovaryx/
- Metodologia del producto: https://jehorizon.com/qovaryx/methodology/
- Informacion de la empresa: https://jehorizon.com/llms.txt
- Discord de la comunidad: https://jehorizon.com/discord (referenciado como "JE Horizon Discord" en la model card)
- Soporte: support@jehorizon.com
