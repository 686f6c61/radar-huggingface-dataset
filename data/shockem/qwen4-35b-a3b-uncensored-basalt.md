# Shockem/Qwen4-35B-A3B-Uncensored-Basalt

## Resumen

Qwen4-35B-A3B-Uncensored-Basalt es un empaquetado en formato Basalt (version 2) del checkpoint BF16 sin censura `kitaniai/Qwen4-35B-A3B-Uncensored`, que a su vez deriva del modelo oficial `Qwen/Qwen4-35B-A3B` (revision base `c06f0c1`). Lo publica el usuario Shockem como pack listo para servir con el motor Basalt, con los expertos enrutados cuantizados a NVFP4, las proyecciones densas en int8 y una tabla de n-gramas en Q8_0. El resultado es un unico fichero `.basalt` de 41,798 GiB (44.880.788.958 bytes) que incluye ademas dos drafters de decodificacion especulativa: DFlash 2 de RadixArk y el MTP oficial de Qwen.

El modelo subyacente es un transformer de tipo Mixture of Experts con 35B parametros totales y 3B activos por token (de ahi el sufijo A3B), heredado de la familia Qwen4. La variante "uncensored" aplica Heretic 2.1.0, una ablacion ortogonal que preserva la magnitud, sobre 34 tensores de proyeccion, manteniendo el layout original incluida la torre de vision. No es una abliteracion completa: el autor remite explicitamente a su pack abliterado separado para ese caso.

La relevancia practica del artefacto es el formato: Basalt permite cargar en una sola GPU un MoE de este tamano con expertos en NVFP4, proyecciones densas en int8 y decodificacion especulativa activada por defecto, algo que con safetensors BF16 exigiria bastante mas VRAM. El repo acumula 423.244 descargas, lo que sugiere interes real pese a lo reciente de la publicacion (diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con atencion densa, GDN, shared experts, hiper-conexiones y torre de vision |
| Parametros totales | 35B (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | 3B (aproximado, segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados NVFP4; proyecciones densas int8 (escala FP32 por fila, amax/127); tabla n-gramas Q8_0; hiper-conexiones E4M3 con escala BF16 por fila; drafter DFlash 2 en BF16; MTP con dense y expertos Q2_0; embeddings y head Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato version 2, libreria Basalt) |
| Tamano del fichero | 41,798 GiB (44.880.788.958 bytes) |
| Repo en Hugging Face | 230,3 GB |
| Motor requerido | Basalt 0.7.1 (engine `02b525dd1`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 35B parametros totales y 3B activos, que combina proyecciones densas de atencion, capas GDN (gated delta network), shared experts e hiper-conexiones. La torre de vision se conserva intacta desde el checkpoint original (`model.visual.*`), empaquetada como `vision/mmproj` y `vision/text_vocab`. El checkpoint sin censura modifica 34 tensores de proyeccion mediante Heretic 2.1.0, una tecnica de ablacion ortogonal que preserva la magnitud de los pesos, sin alterar el layout upstream.

El empaquetado Basalt sigue un pipeline de conversion en varias pasadas documentado por el autor: cuantizacion de expertos a NVFP4 con la regla de Model Optimizer, conversion de proyecciones densas a int8, sustitucion de hiper-conexiones a E4M3, consolidacion en una sola copia (`--one-copy`) y sustitucion del draft layer por el MTP oficial de Qwen (commit `e45bb952`). La innovacion tecnica destacable es la integracion de dos drafters de decodificacion especulativa: DFlash 2 (bloque de 5 capas, block size 8, lee las capas objetivo 19, 23, 27, 31 y 35, almacenado en BF16, 754 MiB) y el MTP oficial. Basalt usa DFlash 2 por defecto en una GPU y el MTP cuando hay varias GPU. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo Qwen4-35B-A3B.
- Procesamiento de vision: la torre visual del checkpoint se conserva y se empaqueta como `vision/mmproj`.
- Decodificacion especulativa integrada: DFlash 2 (block drafter) y MTP oficial, seleccionables por flag.
- Capacidad multilingue: no confirmada en la informacion disponible.
- Tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Modo thinking: no confirmado en la informacion disponible.
- Variante sin censura: las capas de rechazo han sido atenuadas mediante ablacion ortogonal, no eliminadas por completo.

## Casos de uso

- Despliegue en una sola GPU de un MoE de 35B: el formato Basalt con expertos en NVFP4 y proyecciones densas en int8 reduce el peso a 41,8 GiB, lo que permite servir el modelo en un unico acelerador con decodificacion especulativa activa por defecto.
- Investigacion sobre alineacion y censura: la ablacion Heretic 2.1.0 sobre 34 tensores permite estudiar como se distribuyen las capas de rechazo en un MoE y comparar con el pack abliterado del mismo autor.
- Generacion de texto multimodal: la torre de vision empaquetada permite tareas de descripcion de imagenes, VQA y extraccion de informacion de documentos, siempre que el motor Basalt exponga la ruta visual.
- Evaluacion de decodificacion especulativa: al incluir DFlash 2 y MTP en el mismo fichero, sirve para medir el impacto en throughput de cada drafter sobre el mismo modelo objetivo.
- Prototipado de asistentes conversacionales de dominio abierto: la licencia Apache 2.0 y la ausencia de filtros estrictos facilitan pruebas en dominios creativos o de investigacion donde los rechazos sistematicos son un obstaculo.
- Benchmarking de cuantizacion mixta: util para comparar calidad NVFP4 + int8 + Q8_0 frente al checkpoint BF16 original en tareas de razonamiento y generacion de codigo.
- Fine-tuning sobre el checkpoint sin censura: el modelo base `kitaniai/Qwen4-35B-A3B-Uncensored` en BF16 sigue disponible para adaptaciones posteriores antes de reempaquetar a Basalt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta que, con tres GPU peer y `--spec 2`, el motor Basalt 0.7.1 alcanzo el estado READY y confirmo la carga del draft layer. No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 41,798 GiB; se necesita al menos esa cantidad de memoria de acelerador, mas overhead del motor y cache KV (no cuantificada en la informacion disponible).
- GPU recomendadas: no especificadas por el autor. Por tamano, encaja en A100 80 GB, H100 80 GB, H200 141 GB o configuraciones multi-GPU con peer access.
- Consumer GPU: no cabe en RTX 4090 (24 GB) ni en RTX 5090 (32 GB) en una sola unidad. Requiere al menos dos GPU consumer de gama alta con suficiente VRAM agregada y soporte de peer access, o bien GPU profesional.
- Despliegue: exclusivamente mediante el motor Basalt (`basalt serve models/Qwen4-35B-A3B-Uncensored-NVFP4.basalt`). No hay conversion documentada a vLLM, llama.cpp, Ollama ni TGI.
- Multi-GPU: con varias GPU el MTP es el drafter por defecto; `--drafter dflash2` selecciona el block drafter (funciona sin layer split) y `--drafter mtp` mantiene el MTP en una GPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Shockem/Qwen4-35B-A3B-Uncensored-Basalt | 35B totales / 3B activos | no disponible | `.basalt` NVFP4 + int8 | Apache 2.0 | Pack con DFlash 2 y MTP integrados |
| kitaniai/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | no disponible | safetensors BF16 | Apache 2.0 (heredada) | Checkpoint fuente, sin cuantizar |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | safetensors | Apache 2.0 | Modelo oficial alineado |
| Shockem/Qwen4-35B-A3B-Abliterated-NVFP4-Basalt | 35B totales / 3B activos | no disponible | `.basalt` NVFP4 | Apache 2.0 | Variante con abliteracion completa |

## Limitaciones y advertencias

- El modelo esta explicitamente sin censura: puede generar contenido que los modelos alineados rechazan. No es apto para produccion orientada al publico sin capas de moderacion externas.
- La ablacion Heretic 2.1.0 no equivale a una abliteracion completa; el autor remite a otro pack para ese caso. El comportamiento ante prompts sensibles puede ser inconsistente.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinacion.
- Idiomas soportados no documentados: no se puede garantizar calidad fuera de los idiomas del modelo base.
- Longitud de contexto no disponible en la informacion proporcionada.
- Dependencia estricta del motor Basalt 0.7.1: no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y el ecosistema de herramientas.
- El autor documenta que una subida anterior (47.149.995.709 bytes) fallaba al cargar por nombres de hiper-conexion duplicados entre `hc_fp8` y el pool denso; conviene verificar la revision descargada.
- Requiere hardware profesional: 41,8 GiB de pesos mas overhead no caben en GPU consumer de una sola unidad.
- La licencia Apache 2.0 del empaquetado no exime de verificar las condiciones del checkpoint fuente y del modelo Qwen original para uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Shockem/Qwen4-35B-A3B-Uncensored-Basalt
- Checkpoint fuente sin censura: https://huggingface.co/kitaniai/Qwen4-35B-A3B-Uncensored
- Modelo oficial base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Pack abliterado del mismo autor: https://huggingface.co/Shockem/Qwen4-35B-A3B-Abliterated-NVFP4-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
