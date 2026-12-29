# SZLHOLDINGS/willay-r1

## Resumen

Willay r1 es un adaptador PEFT (LoRA) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. El repositorio se distribuye con la etiqueta `szl-kind:adapter` y `szl-audit:2026-12-21`, lo que indica que se trata de un adaptador y no de un modelo completo con pesos fusionados. Su pipeline declarado es `text-generation` y la licencia es Apache 2.0.

El adaptador esta asociado a la linea "Willay - line D" dentro de la taxonomia interna del autor y aparece vinculado a una evaluacion denominada "governed-contract" con una puntuacion registrada de 0.25. La model card incluye recibos de entrenamiento y de fusion, pero no detalla la composicion del dataset, el numero de tokens de entrenamiento ni hiperparametros concretos del ajuste. El nombre "Willay" procede del quechua ("avisar, anunciar, informar"), aunque no se documenta soporte real de ese idioma.

La relevancia de este modelo es limitada y experimental: se trata de un adaptador pequeno sobre un modelo de 0.5B, con escasa difusion (alrededor de 221 descargas y 1 like en el momento de la consulta) y sin resultados de benchmarks estandar publicados. Es interesante como ejemplo de publicacion de adaptadores con trazabilidad de recibos, pero no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer Qwen2 (modelo base Qwen/Qwen2.5-0.5B-Instruct) |
| Parametros totales | no disponible (el recuento de parametros del repositorio no esta verificado; no debe inferirse del tamano de los pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base, no confirmada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base se distribuye por separado |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador PEFT entrenado sobre Qwen/Qwen2.5-0.5B-Instruct, un transformer de la familia Qwen2. El tag `szl-kind:adapter` y la libreria declarada (`peft`) confirman que no se trata de un modelo fusionado, aunque la model card menciona un `merge_receipt.json` y clasifica el repo como "MERGED" en su tabla de vision general. Existe una posible ambiguedad entre esas dos senales, que conviene resolver inspeccionando los archivos del repositorio antes de su uso en produccion.

El entrenamiento se vincula a un curriculum denominado `SZLHOLDINGS/szl-1-doctrine-sft` en el recibo `training_receipt.json`, y a `SZLHOLDINGS/verticals-sft-v1` en los recibos de bateria de evaluacion. No se documenta el numero de tokens, la composicion del dataset, ni si hubo RLHF o DPO. Tampoco se describen innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card incluye un aviso de que los modelos `SZLHOLDINGS/willay-r1-v2-trained` y `SZLHOLDINGS/willay-v2-trained` fueron retirados del Hub el 2026-11-25, aunque sus recibos siguen disponibles.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base instructivo.
- Posible soporte de instrucciones y conversacion multi-turno, dependiendo del ajuste aplicado.
- Soporte de tool calling o function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles; no se confirma soporte de quechua pese al nombre.
- Capacidades especiales (modo de razonamiento con etiquetas think, vision, audio): no documentadas.
- Trazabilidad de entrenamiento mediante recibos JSON (entrenamiento, fusion, evaluacion), que es la caracteristica diferencial del repositorio.

## Casos de uso

- Prototipado de adaptadores PEFT: el repositorio sirve como plantilla para verificar el flujo de entrenamiento, fusion y publicacion de un LoRA sobre Qwen2.5-0.5B-Instruct, gracias a los recibos incluidos.
- Evaluacion de trazabilidad experimental: investigadores interesados en reproducibilidad pueden auditar los archivos `training_receipt.json`, `merge_receipt.json` y `evaluation/governed_contract_eval_2026-09-08.json` para estudiar practicas de documentacion de adaptadores.
- Experimentos de bajo coste en consumer GPU: al partir de un modelo base de 0.5B, el adaptador puede cargarse en GPUs modestas para pruebas de generacion de texto, siempre que se verifique la configuracion PEFT.
- Investigacion sobre contratos de comportamiento ("governed-contract"): el adaptador esta orientado a una evaluacion especifica de cumplimiento de contrato, por lo que puede usarse como caso de estudio en investigacion sobre alineamiento ligero.
- Base para comparativas de adaptadores: util para medir el efecto de un LoRA sobre un modelo instructivo pequeno frente al modelo base sin ajuste.
- Docencia y formacion: ejemplo practico de publicacion en Hugging Face con metadatos, recibos y licencia Apache 2.0 para ensenar buenas practicas de documentacion tecnica.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son evaluaciones internas del autor, no benchmarks estandar (MMLU, HumanEval, GSM8K, etc.):

| Evaluacion | Resultado | Estado | Notas |
|---|---|---|---|
| governed_contract_eval_2026-09-08 | 0.25 | LOCAL_MEASURED | Evaluacion propia del autor |
| mass-battery-willay_r1_v2_trained | 3/6 | MEASURED | Sobre modelo retirado del Hub; recibo disponible |
| mass-battery-willay_v2_trained | 3/6 | MEASURED | Sobre modelo retirado del Hub; recibo disponible |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El modelo base declarado (Qwen2.5-0.5B-Instruct) es pequeno y, en principio, cabe en GPUs consumer, pero el recuento de parametros del repositorio no esta verificado y no debe inferirse del tamano de pesos (2.0 GB de repo).
- GPU recomendadas: no disponible. Por el modelo base, cualquier GPU con al menos unos pocos GB de VRAM seria suficiente en teoria, pero no hay confirmacion del autor.
- Cabe en consumer GPU: probablemente si, segun el modelo base, pero no confirmado en la informacion proporcionada.
- Opciones de despliegue: la libreria declarada es `peft`, por lo que el despliegue requeriria cargar el modelo base Qwen/Qwen2.5-0.5B-Instruct y aplicar el adaptador. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZLHOLDINGS/willay-r1 (adaptador sobre Qwen2.5-0.5B-Instruct) | no disponible (adaptador PEFT) | no disponible | 0.25 en evaluacion interna; sin benchmarks estandar | Apache 2.0 | Hub de Hugging Face, ~221 descargas |
| Qwen/Qwen2.5-0.5B-Instruct (modelo base) | 0.5B | no disponible en esta ficha | Benchmarks publicados por Qwen (no incluidos aqui) | Apache 2.0 | Hub de Hugging Face |
| Otros adaptadores LoRA sobre Qwen2.5-0.5B | no disponible | no disponible | no disponible | variable | Hub de Hugging Face |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada; el unico punto de referencia claro es el modelo base.

## Limitaciones y advertencias

- El recuento de parametros del repositorio no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir del tamano del repo (2.0 GB).
- No hay datos sobre sesgos, composicion del dataset de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al partir de un modelo de 0.5B, el riesgo es relevante en tareas abiertas.
- Idiomas soportados no disponibles; el nombre quechua no implica soporte real de ese idioma.
- Longitud de contexto no confirmada; depende del modelo base y no se documenta en la ficha.
- Ambiguedad sobre el estado del repositorio: los tags indican adaptador PEFT, pero la model card lo clasifica como "MERGED" y menciona un recibo de fusion; conviene verificar los archivos antes de usarlo.
- Los modelos referenciados en las evaluaciones (`willay-r1-v2-trained`, `willay-v2-trained`) fueron retirados del Hub el 2026-11-25; solo quedan los recibos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-0.5B-Instruct tiene su propia licencia que debe respetarse.
- Los resultados publicados (0.25 y 3/6) son evaluaciones internas del autor sin metodologia detallada, por lo que no son comparables con benchmarks estandar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/willay-r1
- Organizacion SZLHOLDINGS: https://huggingface.co/SZLHOLDINGS
- GitHub de SZL Holdings: https://github.com/szl-holdings
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Recibo de evaluacion: https://huggingface.co/SZLHOLDINGS/willay-r1/blob/main/evaluation/governed_contract_eval_2026-09-08.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/willay-r1/blob/main/adapter-unsloth/training_receipt.json
- Recibo de fusion: https://huggingface.co/SZLHOLDINGS/willay-r1/blob/main/merge_receipt.json
- Bateria de evaluacion (dataset): https://huggingface.co/datasets/SZLHOLDINGS/frontier-54-runs/blob/main/benchmark/mass-battery-willay_r1_v2_trained.json
