# wrldsuksgo2mars/GLM-5.3-Flash-FITQ2-4bpw-auto

## Resumen

GLM-5.3-Flash-FITQ2-4bpw-auto es una cuantización de precisión mixta del modelo multimodal zai-org/GLM-5.3-Flash-BF16, publicada por el usuario wrldsuksgo2mars en Hugging Face. El checkpoint emplea el formato FITQ 2.0, un esquema propietario de códigos empaquetados en contenedores safetensors descritos por `fitq_manifest.json`, y está pensado exclusivamente para el motor cuteafd. El propósito es reducir el peso del modelo base de BF16 a una tasa combinada de 4,11 bits por peso, manteniendo intactos en precisión exacta los tensores sensibles.

El paquete ocupa 153,84 GiB repartidos en 42 shards de safetensors, frente a los más de 165 GB declarados en el repositorio. Los expertos enrutados del bloque MoE se cuantizan de forma adaptativa con códigos que van de `fq2p5` a `fq5` (media de 3,94 bpw), mientras que el núcleo denso, el `lm_head` y la capa MTP 45 se codifican a `fq6` o `plain8`. La torre de visión se conserva en BF16 exacto y los routers y normas no se tocan.

Su relevancia es limitada y muy específica: no es un modelo listo para producción en Transformers, vLLM o llama.cpp, sino un artefacto experimental de cuantización sin descargas ni valoraciones en el momento de redactar esta ficha, y sin benchmarks publicados. Sirve como referencia para quienes investigan formatos de compresión agresiva de modelos MoE multimodales con requisitos estrictos de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE) y capa MTP incluida; 42 capas MoE (capas 3-44) con 288 expertos cada una |
| Parametros totales | 44.008.495.962 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la calibracion uso hasta 8.192 tokens, no implica limite del modelo) |
| Tipos de cuantizacion | FITQ 2.0 a 4,11 bpw combinados (3,94 bpw en expertos); codigos `fq2p5`, `fq3`, `fq3p5`, `fq4`, `fq4p5`, `fq5`, `fq6`, `plain8` e `int8row`; activaciones A8 dinamicas por bloque de 128 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (42 shards, FITQ 2.0 `input_major`), mas `fitq_manifest.json`, `fitq_stats.json`, `model.safetensors.index.json`, `config.json`, `tokenizer.json`, `chat_template.jinja` |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash-BF16 es un transformer multimodal de tipo image-text-to-text con arquitectura MoE. La cuantización documentada revela 42 capas MoE (de la 3 a la 44) con 288 expertos enrutados por capa, con matrices fusionadas `gate_up` y `down` (24.192 matrices en total), una capa MTP (multi-token prediction) en la posicion 45 con 601 tensores, matriz de embeddings de `[154880, 4096]` y una torre de vision `model.visual.*` de 347 tensores. Se contemplan tambien 293 matrices lineales del nucleo denso y 1 matriz `lm_head`.

El esquema FITQ 2.0 aplica un mapa de anchura adaptativo con `max_layer_codes=3`: los expertos enrutados se asignan a combinaciones distintas de `fq2p5` a `fq5` segun la capa (por ejemplo, las capas 42-43 admiten `fq2p5`, `fq3`, `fq3p5`; las capas 5-6 y 8-18 admiten `fq4`, `fq4p5`, `fq5`). Las matrices cuantizadas usan rotacion de entrada de 128 (`rot_in=128`) y rotacion de salida de 128 (`rot_out=128`, salvo `lm_head.weight` con `rot_out=1`), 12.574 registros de signos de entrada con bloque de 128 y escalas de fila en FP32. La calibracion fue automatizada (`auto`) sobre 796 filas base de hasta 2.048 tokens y 16 filas de contexto largo de 8.192 tokens, con 2.231.172 tokens activos, packing de documento unico y matmul IEEE FP32.

No hay informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF o DPO) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en formato multimodal image-text-to-text (segun la pipeline declarada).
- Procesamiento de imagenes mediante la torre de vision incluida en BF16 exacto.
- Razonamiento y generacion multimodal al combinar entrada de imagen y texto.
- Soporte de plantilla de chat (`chat_template.jinja`) para formatos conversacionales.
- Prediccion multi-token mediante la capa MTP 45 empaquetada en el checkpoint.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo "thinking" u otras capacidades especiales: no disponible.

## Casos de uso

- Investigacion sobre cuantizacion agresiva de MoE: el checkpoint permite estudiar como afectan codigos de 2,5 a 5 bits por peso a expertos enrutados de 288 unidades, usando `fitq_stats.json` para analisis por modulo.
- Evaluacion de motores experimentales: sirve para probar el soporte FITQ 2.0 en el motor cuteafd, validando la carga de 42 shards y la verificacion de checksums integrada.
- Despliegue multimodal de bajo presupuesto en equipos con motor cuteafd: al ocupar 153,84 GiB frente a los 165 GB del BF16, reduce el requisito de memoria en servidores de gama alta con multiples GPU.
- Prototipado de asistentes de imagen y texto en entornos controlados de investigacion, aprovechando la torre de vision en BF16 exacto para conservar calidad visual.
- Analisis de rendimiento de capas MTP: la capa 45 a `fq6` permite validar decodificacion especulativa en motores compatibles.
- Reproducibilidad de cuantizaciones: el manifiesto con 38.960 registros, hashes SHA-256 de los 42 shards y 53 archivos del paquete sirve como referencia para comparar pipelines de cuantizacion propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que las pruebas de servido en vivo de CuteAFD y los benchmarks QuantMark estan pendientes.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete de pesos ocupa 153,84 GiB en disco; en memoria se necesita al menos esa cantidad mas margen para activaciones y buffers, por lo que se requieren configuraciones de 160-192 GiB o mas.
- GPU recomendadas: no disponibles de forma explicita; por tamano encajan soluciones multi-GPU de 80 GB (H100, A100 80 GB), necesitando al menos 2-3 unidades. No se indica compatibilidad de tensor parallel mas alla de `TP=1` nativo.
- Cabe en GPU de consumo: no, ni siquiera en RTX 4090 (24 GB) ni en configuraciones de 48 GB.
- Opciones de despliegue: exclusivamente el motor cuteafd (github.com/tpurtell/cuteafd) con soporte FITQ 2.0. Transformer y vLLM no pueden cargar el repositorio directamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLM-5.3-Flash-FITQ2-4bpw-auto | 44,0 mil millones (pesos completos) | no disponible | MIT | Hugging Face, solo motor cuteafd |
| zai-org/GLM-5.3-Flash-BF16 | no disponible (base) | no disponible | no disponible | Hugging Face, formato BF16 |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo es el modelo base BF16 del que deriva, con el que comparte arquitectura, pero la informacion disponible no permite contrastar rendimiento ni calidad frente a otras alternativas de la misma categoria.

## Limitaciones y advertencias

- Incompatibilidad con runtimes estandar: Transformer, vLLM y otros motores no pueden cargar este repositorio directamente; requiere un motor con soporte FITQ 2.0.
- Sin benchmarks publicados: no existen datos de calidad (MMLU, HumanEval, GSM8K ni equivalentes) para esta cuantizacion; cualquier decision de despliegue debe basarse en evaluaciones propias.
- Sesgos conocidos: no disponible; no consta evaluacion de sesgos ni de seguridad.
- Riesgo de alucinacion: no cuantificado; la cuantizacion de expertos a tan solo 2,5-5 bits por peso puede degradar precision, especialmente en las capas 42-43 con `fq2p5`.
- Idioma: no se especifican idiomas soportados en la ficha del checkpoint.
- Licencia MIT declarada, pero el modelo base no tiene licencia indicada en los datos disponibles; conviene verificar las condiciones del repositorio base antes de uso comercial.
- Advertencia de calidad: el repositorio tiene 0 descargas y 0 valoraciones, publicado el mismo dia de la consulta, sin evaluacion en vivo del servido CuteAFD.
- El paquete de 165 GB requiere infraestructura multi-GPU de gama alta; no es viable en hardware de consumo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wrldsuksgo2mars/GLM-5.3-Flash-FITQ2-4bpw-auto
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash-BF16
- Motor CuteAFD: https://github.com/tpurtell/cuteafd
