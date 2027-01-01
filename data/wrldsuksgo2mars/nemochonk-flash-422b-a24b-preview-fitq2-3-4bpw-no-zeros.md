# wrldsuksgo2mars/NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.4bpw-no-zeros

## Resumen

NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.4bpw-no-zeros es una cuantización de tercera parte del modelo Mistral `mistralai/NemoChonk-Flash-422B-A24B-Preview`, publicada por el usuario `wrldsuksgo2mars`. El checkpoint aplica el formato FITQ 2.0 (Morrowmake) a 3,40 bits por peso en los expertos enrutados (3,50 bpw sobre el modelo completo), reduciendo el tamaño en disco a 157,35 GiB y los pesos GPU totales a 157,30 GiB, de los cuales 147,93 GiB corresponden a texto, 1,22 GiB a visión y 8,15 GiB a un drafter MTP.

El modelo base es un transformer multimodal de tipo Mixture-of-Experts (MoE) con arquitectura orientada a razonamiento, pensado para tareas image-text-to-text y conversacionales. La etiqueta del repositorio indica 422B parámetros totales y 24B activos, aunque los metadatos del Hub reportan 45.653.926.169 parámetros en los tensores almacenados.

La relevancia de este checkpoint es doble: por un lado, demuestra que es posible comprimir un MoE de este tamaño a unos 157 GiB mediante cuantización mixta por código; por otro, incorpora una poda de "neuronas muertas" (21.587.200 neuronas, 15,9%, en 7.677 expertos) que deja anchos de intermedio "ragged" por experto (de 1.664 a 7.168 neuronas, múltiplos de 128). El propio autor advierte de que no existe todavía ningún motor de inferencia capaz de cargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal; incluye bloque MTP (drafter) y torre de visión |
| Parametros totales | 422B (según nombre del modelo); 45.653.926.169 parámetros en los tensores del Hub |
| Parametros activos | 24B (según nombre del modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ 2.0 con códigos mixtos: `fq1p25`, `fq1p5`, `fq1p75`, `fq2`, `fq2p5`, `fq3`, `fq3p5`, `fq4`, `fq4p5`, `fq5`, `fq5p5`, `fq6`, `plain8`; activaciones en A8 dinámico por bloques de 128 |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (la sección 2 exige licencia comercial separada con Mistral a determinados negocios) |
| Formato de pesos | safetensors, 44 shards; FITQ 2.0 |
| Bits por peso | 3,40 bpw medio en expertos enrutados (objetivo 3,4); 3,50 bpw sobre el modelo completo |
| Tamano en disco | 157,35 GiB (repo 169,0 GB) |
| Pesos GPU texto | 147,93 GiB |
| Pesos GPU totales | 157,30 GiB (incluye 1,22 GiB de visión y 8,15 GiB de drafter MTP) |
| Compatibilidad TP nativa | TP=1 |
| Ancho de experto | "Ragged": de 1.664 a 7.168 neuronas intermedio, siempre múltiplo de 128 |
| Descargas / likes | 83 / 3 |
| Fecha de creación / actualización | 2026-12-29 / 2026-12-31 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal para instrucciones y conversación, con capacidad de entrada de imagen y texto y un bloque MTP (multi-token prediction) que actúa como drafter para decodificación especulativa. El checkpoint original incorpora lógica de razonamiento configurable mediante etiquetas think y el parámetro `reasoning_effort` (valores documentados: `high`, `none`). No se dispone del número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

Este paquete no reentrena el modelo, sino que lo cuantiza con FITQ 2.0 aplicando sensibilidad de Fisher y `H_out` por tensor. Los bits asignados varían por tensor: los bloques de mayor sensibilidad reciben hasta `plain8` (8,00 bpw, 79 tensores) o `fq6` (6,00 bpw, 1.376 tensores), mientras que la mayor parte del peso se concentra en `fq3` (3,00 bpw, 25,5% del peso), `fq3p5` (3,50 bpw, 25,3%) y `fq4` (4,00 bpw, 22,8%). Adicionalmente, se podan neuronas muertas por bloques completos de 128 neuronas en los 18.944 expertos enrutados (incluido el bloque draft): se eliminan 21.587.200 neuronas (15,9%) en 7.677 expertos, lo que no altera el resultado del cómputo porque sus pesos de salida son exactamente cero.

Hay una advertencia relevante de calibración: el proceso de cuantización usó una plantilla de chat sintética con `reasoning_effort="high"` y sin bloques think vacíos en turnos no razonadores, por lo que la calidad de la calibración puede ser subóptima respecto a una recodificación con plantilla correcta. La `chat_template.jinja` del repo se ha parcheado después para replicar el render de tekken v15 de Mistral.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline declarado: image-text-to-text).
- Comprensión de imágenes combinada con texto.
- Razonamiento configurable mediante etiquetas think y `reasoning_effort` (valores `high` y `none`).
- Decodificación especulativa asistida por un drafter MTP incluido (8,15 GiB).
- Compatibilidad con la tokenización tekken v15 de Mistral (tokenizador `tekken.json` original).
- No consta soporte documentado de tool calling, function calling ni uso como agente en la información disponible.
- Capacidad multilingüe: no disponible.

## Casos de uso

- Investigación en compresión de modelos: el checkpoint sirve como banco de pruebas para evaluar el impacto de FITQ 2.0 a 3,40 bpw y de la poda de neuronas muertas en un MoE multimodal de gran tamaño.
- Desarrollo de loaders y motores de inferencia con anchos ragged: los expertos tienen anchos variables por ejemplo, lo que obliga a implementar soporte `ragged_expert_intermediate` en el loader; este repo es un caso de referencia para esa tarea.
- Despliegue con requisitos estrictos de licencia: la licencia Mistral 5 Ecosystem obliga a un acuerdo comercial separado para determinados negocios, por lo que el uso queda restringido a entornos que cumplan esa condición, pero dentro de esos entornos el peso reducido (157,30 GiB) simplifica el aprovisionamiento.
- Servicio multimodal en entornos con un único nodo de GPU: la compatibilidad TP=1 nativa permite una sola partición de tensor cuando exista motor compatible, lo que reduce complejación de despliegue frente a modelos que exigen TP>1.
- Validación y auditoría de Integridad: el comando `fitq verify .` permite verificar el paquete, útil en pipelines de control de calidad de checkpoints cuantizados.
- Almacenamiento y distribución de modelos: los 157,35 GiB en disco permiten distribuir un MoE de 422B en almacenamiento commodity en lugar de los cientos de GiB típicos de precisiones mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor señala explícitamente que el modelo no se ha ejecutado desde este paquete y que no se ha realizado ninguna evaluación. Solo se ha comprobado que el paquete pasa `fitq verify` con el pull request #143 de FITQ (commit `96c96e7`), y se han revisado los errores de peso que FITQ registra durante la codificación.

## Requisitos de hardware

- VRAM estimada para inferencia: 157,30 GiB de pesos GPU (147,93 GiB de texto + 1,22 GiB de visión + 8,15 GiB de drafter MTP). A esto hay que sumar caché KV y estados de activación, cuyo tamaño no está especificado.
- GPU recomendadas: en la información disponible no se especifican GPUs concretas; por memoria de pesos se necesita al menos un dispositivo o agregado con ~158 GiB libres, lo que descarta GPUs de 80 GB por sí solas y apunta a nodos multi-GPU o GPUs de memoria unificada.
- ¿Cabe en consumer GPU? No. Ni siquiera un agregado de varias RTX 4090 de 24 GB permite cargar los pesos tal cual; el tamaño mínimo de agregado con memoria suficiente está fuera de rango doméstico.
- Despliegue: el autor indica que, a diciembre de 2026, no conoce ningún motor de inferencia capaz de cargar este paquete. Para lectura y verificación se requiere el pull request #143 de FITQ (commit `96c96e7` o posterior); las versiones publicadas hasta 2.0.3 lo rechazan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Bits/format | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.4bpw-no-zeros (este) | 422B / 24B activos | No disponible | FITQ 2.0, 3,40 bpw expertos / 3,50 bpw total | 157,35 GiB | Mistral 5 Ecosystem Open-Weight License | Publicado; sin motor de inferencia compatible conocido |
| NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.4bpw-empirically-alive | 422B / 24B activos (mismo base) | No disponible | FITQ 2.0, 3,40 bpw | No disponible | Mistral 5 Ecosystem Open-Weight License | Publicado; poda adicional de neuronas casi inutilizadas en el conjunto de calibración |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | 422B / 24B activos | No disponible | No disponible | No disponible | Mistral 5 Ecosystem Open-Weight License | Publicado por Mistral |

## Limitaciones y advertencias

- Calidad de cuantización potencialmente subóptima: la calibración se realizó con una plantilla de chat sintética errónea (`reasoning_effort="high"` fijado y bloques think vacíos omitidos), según el propio autor.
- Sin evaluación empírica: el autor declara que el modelo no se ha ejecutado desde este paquete y que no se han publicado métricas; no es posible afirmar que el rendimiento sea equivalente al del original.
- Incompatibilidad con motores de inferencia: a diciembre de 2026 no hay ningún engine que cargue el paquete, y FITQ released hasta 2.0.3 lo rechaza; se necesita FITQ con PR #143.
- Anchos de experto no uniformes: cualquier loader debe soportar `ragged_expert_intermediate`; un loader estándar fallará o producirá resultados incorrectos.
- Tokenizador y plantilla no originales: `tokenizer.json`, `tokenizer_config.json` y `chat_template.jinja` no son de Mistral; la plantilla solo cubre mensajes de texto. Para mensajes con imagen hay que usar `tekken.json` con `mistral-common`.
- Licencia: la sección 2 de la Mistral 5 Ecosystem Open-Weight License exige que ciertos negocios acuerden una licencia comercial separada con Mistral antes de usar el modelo o sus derivados.
- Idiomas: no se declara la lista de idiomas soportados.
- Longitud de contexto: no figura en la información disponible; hay que consultar el modelo base para conocerla.
- Sesgos y riesgo de alucinación: no hay información específica publicada en la model card; como en cualquier modelo cuantizado y podado, la poda de un 15,9% de neuronas en los expertos y la cuantización a 3,40 bpw pueden amplificar degradaciones en nichos poco representados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wrldsuksgo2mars/NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.4bpw-no-zeros
- Paquete hermano con poda empírica: https://huggingface.co/wrldsuksgo2mars/NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.4bpw-empirically-alive
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Formato FITQ (proyecto Morrowmake, GitHub): https://github.com/Morrowmake/fitq
- Pull request de FITQ necesario para leer el paquete: https://github.com/Morrowmake/fitq/pull/143
- Licencia (archivo LICENSE en el repositorio): https://huggingface.co/wrldsuksgo2mars/NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.4bpw-no-zeros/blob/main/LICENSE
