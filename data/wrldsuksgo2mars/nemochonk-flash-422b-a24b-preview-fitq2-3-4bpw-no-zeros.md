# wrldsuksgo2mars/NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.4bpw-no-zeros

## Resumen

NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.4bpw-no-zeros es una version cuantizada del modelo multimodal mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por el usuario wrldsuksgo2mars. La cuantizacion emplea el formato FITQ 2.0 de Morrowmake con una media de 3,4 bits por peso en los expertos enrutados (3,5 bpw sobre el modelo completo), lo que reduce el peso total a 157,30 GiB repartidos en 44 shards, frente a los cientos de gigabytes que ocuparia el modelo original en precision nativa.

El modelo base es un transformer de tipo mixture-of-experts (MoE) de 422B parametros totales con 24B activos, aunque los metadatos del Hub informan de 45.653.926.169 parametros de pesos, cifra que refleja el empaquetado cuantizado y no el numero real de parametros del modelo original. Soporta entrada de imagen y texto (pipeline image-text-to-text), lo que lo hace candidato para tareas multimodales de conversacion y razonamiento visual.

La relevancia de esta publicacion es metodologica: ademas de la cuantizacion, el paquete elimina 21.587.200 neuronas "muertas" (15,9%) repartidas en 7.677 expertos enrutados, lo que produce expertos de anchura variable ("ragged", entre 1.664 y 7.168 neuronas, siempre multiplo de 128). Como el modelo no se ha ejecutado desde este paquete y no se ha publicado ninguna evaluacion, debe considerarse un artefacto experimental de investigacion mas que una release lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) multimodal; incluye bloque MTP drafter y torre de vision |
| Parametros totales | 422B en el modelo base (24B activos); 45.653.926.169 parametros de pesos reportados por el Hub para este paquete |
| Parametros activos | 24B (segun denominacion del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 con codigos fq1p25 a fq6 y plain8 (media 3,40 bpw en expertos enrutados, 3,50 bpw global); activaciones en A8 dinamico con bloques de 128 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (Mistral 5 Ecosystem Open-Weight License) |
| Formato de pesos | safetensors (44 shards); formato FITQ 2.0 |

Datos adicionales del paquete:

| Propiedad | Valor |
|---|---|
| Pesos de texto en GPU | 147,93 GiB |
| Pesos totales en GPU | 157,30 GiB (incluye 1,22 GiB de vision y 8,15 GiB de drafter MTP) |
| Tamano total en disco | 157,35 GiB |
| Compatibilidad TP nativa | TP=1 |
| Neuronas eliminadas | 21.587.200 (15,9%) en 7.677 expertos |
| Anchura de expertos | Variable (ragged), de 1.664 a 7.168 neuronas, multiplos de 128 |
| Herramienta de cuantizacion | FITQ (Morrowmake), commit 96c96e7 o posterior (PR #143) |

Distribucion de codigos de cuantizacion:

| Codigo | Bits/peso | Tensores | Cuota de peso |
|---|---:|---:|---:|
| fq1p25 | 1,25 | 503 | 0,4% |
| fq1p5 | 1,50 | 703 | 0,7% |
| fq1p75 | 1,75 | 1.353 | 1,2% |
| fq2 | 2,00 | 1.554 | 2,2% |
| fq2p5 | 2,50 | 3.812 | 7,3% |
| fq3 | 3,00 | 9.450 | 25,5% |
| fq3p5 | 3,50 | 9.222 | 25,3% |
| fq4 | 4,00 | 7.809 | 22,8% |
| fq4p5 | 4,50 | 2.470 | 7,3% |
| fq5 | 5,00 | 23 | 0,3% |
| fq5p5 | 5,50 | 60 | 0,8% |
| fq6 | 6,00 | 1.376 | 5,5% |
| plain8 | 8,00 | 79 | 0,7% |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con 422B parametros totales y 24B activos, orientado a tareas de imagen-texto y conversacion. El paquete cuantizado conserva la estructura y anade dos componentes explicitos: una torre de vision (1,22 GiB de pesos cuantizados) y un drafter MTP de 8,15 GiB que, por su nombre y tamano, corresponde a un modulo de prediccion multi-token utilizable para decodificacion especulativa. La cuantizacion aplica codigos FITQ de precision heterogenea por bloque: el 73,6% del peso se concentra en bloques de 3,0 a 4,0 bpw, con un 5,5% en bloques de 6 bpw y solo un 0,7% en precision de 8 bits.

La innovacion tecnica principal de este paquete no es la cuantizacion en si, sino la poda de neuronas "muertas" dentro de los expertos enrutados. De los 18.944 expertos (incluido el bloque drafter) con 7.168 neuronas intermedias cada uno, 13.778 expertos presentaban neuronas con pesos de salida completamente nulos: 22.148.692 de 135.790.592 neuronas (16,3%). La poda se aplica en bloques completos de 128 neuronas, de modo que las neuronas nulas que no completan un bloque se conservan; el resultado son 7.677 expertos recortados y 21.587.200 neuronas eliminadas. Como el recorte solo afecta a neuronas de salida nula, no altera la funcion computada por los expertos. El coste es que las anchuras de los expertos dejan de ser uniformes, lo que exige un cargador que soporte el campo `ragged_expert_intermediate` del manifiesto.

No hay informacion disponible sobre la composicion del dataset de entrenamiento, el numero de tokens, ni sobre procesos de RLHF, DPO u otros ajustes posteriores al preentrenamiento. Tampoco se documentan innovaciones adicionales del modelo base mas alla de las inherentes a su arquitectura MoE y multimodal.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline declarado `conversational`).
- Comprension conjunta de imagen y texto (pipeline `image-text-to-text`), con torre de vision propia de 1,22 GiB cuantizados.
- Razonamiento y respuesta a instrucciones, heredados del modelo base.
- Posible decodificacion especulativa gracias al drafter MTP incluido (8,15 GiB), aunque no hay documentacion sobre su interfaz ni sobre su integracion.
- Capacidades de codigo, matematicas, tool calling, agentes y multilingues: no disponible (el modelo base se denomina "Flash", pero no hay datos en la informacion proporcionada que confirmen estas capacidades ni su nivel de soporte).

## Casos de uso

Debido a que el paquete no se ha ejecutado ni evaluado, los casos de uso son potenciales y requieren validacion previa por parte del equipo que lo despliegue.

- Evaluacion de la cuantizacion extrema en MoE: el paquete permite medir la degradacion de calidad de un MoE de 422B comprimido a 3,5 bpw globales frente a cuantizaciones de 4-6 bpw y frente al modelo original, siempre que se disponga de un motor de inferencia compatible.
- Analisis de redundancia en expertos enrutados: la distribucion de codigos de cuantizacion por tensor y el recuento de neuronas muertas (16,3% de las neuronas de expertos con salida nula) sirven como material de estudio para investigar poda estructurada en arquitecturas MoE.
- Investigacion de formatos de cuantizacion heterogenea: distribuciones como la de este paquete (73,6% del peso entre 3 y 4 bpw) permiten estudiar politicas de asignacion de bits por tensor y su efecto en la perplexidad.
- Prototipado de asistentes multimodales con presupuesto de memoria ajustado: si el modelo llega a cargarse en un motor que soporte expertos ragged, su ventana de texto y vision permitirian desplegar un asistente imagen-texto en un nodo con 8 GPUs de 24 GB o equivalente, algo imposible con el modelo original.
- Pruebas de integracion de drafter MTP: el bloque MTP de 8,15 GiB puede evaluarse por separado para medir tasas de aceptacion en decodificacion especulativa y el impacto de la cuantizacion en el drafter.
- Validacion de cargadores y herramientas de verificacion: el paquete es un caso de prueba util para comprobadores como `fitq verify` y para desarrolladores que implementen soporte de `ragged_expert_intermediate`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el modelo no se ha ejecutado desde este paquete y que no se realizo ninguna evaluacion.

## Requisitos de hardware

- VRAM para inferencia: los pesos ocupan 157,30 GiB en GPU (147,93 GiB de texto, 1,22 GiB de vision y 8,15 GiB de drafter), a lo que hay que sumar cache KV y activaciones, cuyo tamano depende de la longitud de contexto (no disponible). Un presupuesto realista parte de mas de 160 GiB de VRAM en BF16/FP16 para activaciones y cache, y crece con la ventana de contexto y el tamano de lote.
- GPU recomendadas: agregados con al menos 160-192 GB de VRAM. Ejemplos de combinaciones viables: 2x H100 80GB (160 GB), 8x A100 40GB, 8x RTX 4090 (192 GB). Una sola H100 80GB o A100 80GB no es suficiente.
- Compatibilidad nativa TP=1: segun la model card, el paquete es compatible con tensor parallelism de grado 1, por lo que el reparto entre varias GPU debe hacerse por otras vias (pipeline parallelism, sharding de archivos).
- GPU de consumo: no cabe en ninguna GPU individual de consumo. Solo es abordable en configuraciones con 8x RTX 4090 o equivalentes, y aun asi condicionado por la disponibilidad de un motor compatible.
- Motores de despliegue: la model card afirma que, a diciembre de 2026, no conoce ningun motor de inferencia capaz de cargar el paquete. Para leerlo y verificarlo hace falta FITQ con el PR #143 (commit 96c96e7 o posterior); las versiones publicadas hasta 2.0.3 lo rechazan. vLLM, llama.cpp, Ollama, TGI y demas no estan soportados en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.4bpw-no-zeros | 422B totales / 24B activos (base) | no disponible | FITQ 2.0, 3,4 bpw en expertos, 157,30 GiB | Mistral 5 Ecosystem Open-Weight License | Publicado, sin motor de inferencia compatible segun la card |
| NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.4bpw-empirically-alive | 422B totales / 24B activos (base) | no disponible | FITQ 2.0, 3,4 bpw; poda adicional de neuronas casi no usadas en calibracion | Mistral 5 Ecosystem Open-Weight License | Publicado por el mismo autor |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos | no disponible | Pesos originales | Mistral 5 Ecosystem Open-Weight License | Publicado por Mistral |

## Limitaciones y advertencias

- Sin evaluacion ni ejecucion: la model card confirma que el modelo no se ha ejecutado desde este paquete y que no se ha realizado ninguna evaluacion. Cualquier afirmacion sobre su calidad, sesgos o seguridad es especulativa.
- Sin motor de inferencia compatible: a la fecha de la model card no existe ningun motor conocido que pueda cargar pesos con expertos de anchura variable. El paquete solo puede verificarse con FITQ (PR #143, commit 96c96e7 o posterior).
- Requisito de cargador ragged: el `config.json` declara la anchura completa de los expertos (7.168 neuronas), pero el manifiesto indica anchuras recortadas por experto; un cargador que ignore `ragged_expert_intermediate` producira errores o resultados invalidos.
- Poda no reversible: se han eliminado 21.587.200 neuronas en 7.677 expertos. Aunque el criterio sea conservador (pesos de salida estrictamente nulos), la reconstruccion del modelo original no es trivial.
- Compresion agresiva: 3,4 bpw en expertos enrutados, con un 12% del peso por debajo de 2,5 bpw y activaciones A8, implica un riesgo alto de degradacion en tareas sensibles a precision (matematicas, codigo, razonamiento largo). No hay mediciones publicadas que lo confirmen.
- Sesgos e idiomas: no hay informacion sobre el conjunto de idiomas soportados ni sobre sesgos conocidos; los sesgos del modelo base deben evaluarse de forma independiente.
- Restricciones de licencia: la Mistral 5 Ecosystem Open-Weight License exige que determinadas empresas firmen una licencia comercial separada con Mistral antes de usar el modelo o sus derivados (seccion 2). La licencia cubre los pesos de Mistral, no el formato FITQ, cuya parte corresponde a Morrowmake. No es una licencia permisiva tipo Apache 2.0 para uso comercial sin condiciones.
- Enlaces internos: la model card enlaza a `LICENSE` y a un repositorio de FITQ; en la metadata se listan los campos `license: other` y `license_name: mistral-5-ecosystem-open-weight-license`, sin URL publica de licencia mas alla del archivo del repositorio.
- Uso de produccion: dado que el formato exige una version concreta de FITQ y ningun motor estandar lo soporta, el paquete no es apto para despliegue en produccion en el estado descrito.
- Riesgo de alucinacion: no disponible para el modelo base ni para este paquete cuantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wrldsuksgo2mars/NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.4bpw-no-zeros
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Paquete hermano con poda empirica: https://huggingface.co/wrldsuksgo2mars/NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.4bpw-empirically-alive
- FITQ (repositorio de Morrowmake): https://github.com/Morrowmake/fitq
- Pull request #143 de FITQ (soporte de expertos ragged): https://github.com/Morrowmake/fitq/pull/143
