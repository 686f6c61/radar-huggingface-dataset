# pradovi/bge-micro-v2-bash

## Resumen

pradovi/bge-micro-v2-bash es un modelo de embeddings de frases (feature-extraction) derivado de TaylorAI/bge-micro-v2 y afinado para recuperacion semantica de historial de bash. Lo publica el usuario pradovi con licencia MIT y esta pensado para alimentar `bsh`, un CLI en Rust que indexa `~/.bash_history` y sugiere comandos a partir de intenciones en lenguaje natural o prefijos de comando.

El modelo parte de una arquitectura BERT de 17.389.824 parametros con pooling por media (mean pooling) y vectores de 384 dimensiones. Se distribuye en tres variantes ONNX cuantizadas (FP32, INT8 e INT4) ademas del checkpoint en safetensors, con el objetivo de ejecutarse exclusivamente en CPU con latencias sub-milisegundo y tamanos de entre 10 y 66 MB.

Su relevancia radica en el enfoque: un modelo de embeddings muy pequeno, cuantizado agresivamente y verificado con metricas de recuperacion sobre un corpus real de comandos (Recall@1, Recall@5, Recall@10 y MRR@10), lo que permite integrar busqueda semantica en herramientas de terminal sin GPU ni servicios externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (base model TaylorAI/bge-micro-v2), mean pooling, embedding de 384 dimensiones |
| Parametros totales | 17.389.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32, INT8, INT4 (weight-only, 4-bit MatMul + Gather) en ONNX |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint PyTorch) y ONNX (FP32, INT8, INT4) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de TaylorAI/bge-micro-v2, un transformer tipo BERT de 17,4 millones de parametros que produce embeddings de 384 dimensiones mediante mean pooling. Se ha especializado en emparejar intenciones en ingles y prefijos de comandos con entradas del historial de bash, y se ha exportado a tres formatos ONNX: FP32 (65,83 MB), INT8 (16,58 MB, variante por defecto en `bsh`) e INT4 con cuantizacion weight-only sobre operadores MatMul y Gather (10,38 MB).

El repositorio incluye los conjuntos de datos sanitizados empleados (`data/train.jsonl`, `val.jsonl`, `test.jsonl` y `commands.txt`) ademas de `eval_results.json` y `bsh_model_meta.json`. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; tampoco se describe ningun mecanismo de decodificacion especulativa ni atencion lineal. La innovacion practica es la combinacion de un encoder diminuto con cuantizacion INT4/INT8 y un pipeline de evaluacion orientado a recuperacion de comandos en CPU.

## Capacidades

- Generacion de embeddings de texto (feature-extraction) de 384 dimensiones para busqueda semantica y recuperacion.
- Recuperacion de comandos de bash a partir de intenciones en ingles (por ejemplo, `find large files`, `open tcp sockets`, `soft reset commit`) o de prefijos de comando (`docker compose`).
- Indexacion de historial local (`bsh index`) para construir un indice vectorial propio (`index.bin`).
- Sugerencia interactiva en terminal mediante `bsh suggest --interactive` y enganche a la tecla Ctrl+R en bash.
- Registro automatico de comandos nuevos con `PROMPT_COMMAND` (`__bsh_record_last`), con embedding en segundo plano.
- Consulta directa por CLI con parametro `-k` para el numero de resultados y seleccion de variante ONNX (`--onnx-file`).
- Ejecucion exclusiva en CPU con latencias de decimas de milisegundo.
- Soporte declarado para `text-embeddings-inference` y compatibilidad con endpoints.
- No dispone de tool calling, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Busqueda semantica de comandos en la terminal: con Ctrl+R sobre un prompt vacio, el usuario escribe una intencion en ingles y el modelo devuelve los comandos mas proximos del historial; es adecuado porque el modelo esta afinado exactamente para ese emparejamiento y cabe en CPU con latencias de 0,61-1,07 ms.
- Autocompletado a partir de prefijos: al escribir un comando parcial y pulsar Ctrl+R, `$READLINE_LINE` precarga la consulta y el modelo filtra el historial; encaja por la indexacion incremental con `PROMPT_COMMAND`.
- Herramientas CLI en Rust sin GPU: el CLI `bsh` enlaza directamente las variantes ONNX (INT8 de 16,58 MB o INT4 de 10,38 MB), lo que permite distribuir busqueda semantica en entornos sin acelerador.
- Recuperacion documental ligera sobre ficheros de comandos o runbooks: el modelo puede indexar una lista de comandos (`commands.txt`) y recuperar los mas relevantes por similitud de embedding, con Recall@10 de 0,851-0,872.
- Deteccion de comandos repetidos o peligrosos en auditorias de historial: al recuperar comandos similares a una intencion dada, se pueden agrupar patrones de uso en `~/.bash_history` de forma local y sin enviar datos a servicios externos.
- Integracion en pipelines de texto-embeddings: por su compatibilidad con `text-embeddings-inference` y el formato safetensors, puede usarse como encoder generico de 384 dimensiones para similitud textual en ingles, siempre que el dominio no se aleje del de comandos.
- Asistentes de onboarding para administradores de sistemas: un equipo puede construir un indice con los comandos aprobados de su organizacion y ofrecer sugerencias semanticas en la terminal; la licencia MIT permite reutilizacion comercial.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en CPU Intel Core i5 a 2,4 GHz x86_64:

| Variante | Tamano (MB) | Recall@1 | Recall@5 | Recall@10 | MRR@10 | Latencia p50 (ms) |
|---|---:|---:|---:|---:|---:|---:|
| FP32 | 65,83 | 0,426 | 0,745 | 0,851 | 0,550 | 1,07 |
| INT8 | 16,58 | 0,436 | 0,723 | 0,872 | 0,562 | 0,61 |
| INT4 | 10,38 | 0,415 | 0,745 | 0,862 | 0,553 | 0,71 |

No se han publicado resultados de benchmarks comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Inferencia exclusivamente en CPU: el modelo esta disenado y evaluado para ejecutarse sin GPU, con p50 de 0,61 ms (INT8), 0,71 ms (INT4) y 1,07 ms (FP32) en un Intel Core i5 a 2,4 GHz.
- VRAM estimada en GPU: no disponible; el diseno apunta a CPU y la quantizacion ONNX reduce el peso a 10,38-16,58 MB (INT4/INT8) o 65,83 MB (FP32).
- GPU recomendadas: no aplica; cualquier GPU podria ejecutar el checkpoint safetensors para generar embeddings, pero no hay datos de rendimiento en GPU.
- Consumo de almacenamiento: el repositorio completo ocupa aproximadamente 0,2 GB.
- Opciones de despliegue: ONNX Runtime a traves del binario `bsh` (Rust), checkpoint safetensors con `sentence-transformers`, y compatibilidad declarada con `text-embeddings-inference` y endpoints.
- Latencia estimada: p50 de 0,61 ms en INT8, 0,71 ms en INT4 y 1,07 ms en FP32 segun la model card.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pradovi/bge-micro-v2-bash | 17,39 M | no disponible | Recall@10 0,872 (INT8), p50 0,61 ms CPU | MIT | Hugging Face, variantes ONNX |
| TaylorAI/bge-micro-v2 | no disponible en esta ficha | no disponible | no disponible | no disponible en esta ficha | Hugging Face (modelo base) |
| bge-small-en-v1.5 | no disponible en esta ficha | no disponible | no disponible en esta ficha | MIT (segun uso habitual del proyecto BGE) | Hugging Face |
| all-MiniLM-L6-v2 | no disponible en esta ficha | no disponible | no disponible | Apache-2.0 (segun uso habitual) | Hugging Face |

Nota: los datos de los modelos alternativos no proceden de la informacion suministrada para esta ficha y deben verificarse antes de citarlos; la comparativa solo sirve como referencia de categoria (encoders de texto para embeddings de baja latencia en CPU).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al estar entrenado con un historial de comandos de bash, puede heredar sesgos de ese corpus y favorecer comandos frecuentes en el conjunto de entrenamiento.
- Riesgo de alucinacion: el modelo no genera texto, pero la recuperacion puede devolver comandos semanticamente proximos que no correspondan a la intencion del usuario; el Recall@1 de 0,415-0,436 indica que el primer resultado falla mas de la mitad de las veces.
- Limitacion de idioma: el modelo esta declarado solo para ingles (`en`); las consultas en castellano pueden degradar la calidad de recuperacion.
- Limitacion de contexto: la longitud de contexto no esta documentada.
- Dominio restringido: el afinamiento esta orientado a historial de bash; su uso como encoder generico en ingles fuera de ese dominio no esta validado.
- Uso comercial: la licencia MIT permite uso comercial, redistribucion y modificacion con atribucion y sin garantia.
- Caveat en produccion: la cuantizacion INT8 ligeramente mejora Recall@1 y MRR@10 frente a FP32 pero reduce Recall@5 (0,723 frente a 0,745); conviene elegir la variante segun la metrica prioritaria.
- Repositorio con 0 descargas y 0 likes en la fecha de consulta: no existe validacion comunitaria publica del modelo.
- Los conjuntos de datos incluidos en `data/` son historicos sanitizados; revisar su contenido antes de reutilizarlos o redistribuirlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pradovi/bge-micro-v2-bash
- Modelo base: https://huggingface.co/TaylorAI/bge-micro-v2
- Repositorio del CLI `bsh`: https://github.com/ovebepari/bsh-onnx
