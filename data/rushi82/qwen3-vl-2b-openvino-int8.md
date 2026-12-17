# rushi82/Qwen3-vl-2b-openVino-int8

## Resumen

`rushi82/Qwen3-vl-2b-openVino-int8` es una exportacion a OpenVINO Intermediate Representation (IR) con cuantizacion INT8 weight-only del modelo vision-lenguaje `Qwen/Qwen3-VL-2B-Instruct`, publicado por el usuario rushi82. El objetivo es ejecutar inferencia multimodal (imagen-texto a texto) en CPU x86_64 sin GPU, con un peso total de aproximadamente 2,45 GB, lo que permite despliegues en portatiles, servidores sin acelerador o entornos edge.

El modelo conserva la arquitectura `qwen3_vl` del original (vision encoder mas merger mas language model de 2B parametros) y se exporta en cinco subgrafos `.xml`/`.bin` independientes: embeddings de vision, embeddings posicionales de vision, merger, embeddings de texto y modelo de lenguaje. La cuantizacion es simetrica INT8 por tensor completo (`group_size=-1`, `ratio=1.0`), aplicada solo a pesos, manteniendo activaciones en punto flotante.

Su relevancia radica en que ofrece una via de despliegue en Rust puro (sin Python) mediante el crate `openvino` y `tokenizers`, algo poco habitual en modelos vision-lenguaje, ademas de la ruta estandar con `optimum-intel`. Esta pensado para OCR de documentos y escenas, y para entornos donde no hay GPU disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (`model_type: qwen3_vl`), vision encoder + merger + language model decoder |
| Parametros totales | 2B (modelo base Qwen3-VL-2B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT8 simetrica weight-only (`bits=8`, `sym=True`, `group_size=-1`, `ratio=1.0`) |
| Idiomas soportados | ingles (`en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (`.xml` / `.bin`), cinco submodelos |

## Arquitectura y entrenamiento

El modelo es una exportacion del checkpoint `Qwen/Qwen3-VL-2B-Instruct` de Qwen. La arquitectura `qwen3_vl` combina un encoder de vision con un merger que proyecta las representaciones visuales al espacio del language model, y un decoder de lenguaje autorregresivo. En la exportacion OpenVINO se materializan cinco grafos: `openvino_vision_embeddings_model` (1,58 MB), `openvino_vision_embeddings_pos_model` (2,36 MB), `openvino_vision_embeddings_merger_model` (404,6 MB), `openvino_text_embeddings_model` (311,5 MB) y `openvino_language_model` (1,72 GB). El merger produce `deepstack_feature_lists` con tres niveles de features de 2048 dimensiones, que el language model consume junto con `visual_pos_masks` y `deepstack_visual_embeds`.

La cuantizacion se realizo con `optimum-intel` (version `2.1.0.dev0`) y `transformers` (`4.57.3`), aplicando INT8 simetrico weight-only a los pesos. No se aplico cuantizacion de activaciones ni calibracion con dataset, por lo que el proceso es puramente post-entrenamiento y no requiere datos. No se dispone de informacion sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto condicionada a imagen (image-text-to-text) mediante pipeline `image-text-to-text`.
- OCR de documentos y escenas, segun indica la model card del autor.
- Comprension visual general: descripcion de imagenes, respuesta a preguntas sobre contenido visual.
- Procesamiento de prompt con plantilla ChatML (`apply_chat_template`).
- Redimensionado inteligente de imagenes con `patch_size=16` y `spatial_merge_size=2`.
- Ejecucion en CPU x86_64 (Intel y AMD) y dispositivos compatibles con OpenVINO.
- Despliegue en Python via `optimum-intel` (`OVModelForVisualCausalLM`) y en Rust puro via crate `openvino` + `tokenizers`.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo thinking en la informacion proporcionada.
- Soporte multilingue limitado al ingles segun la model card.

## Casos de uso

- OCR de documentos en servidores sin GPU: el modelo procesa imagenes de facturas, formularios o tickets y devuelve texto estructurado, aprovechando la cuantizacion INT8 para caber en ~2,5 GB de RAM y ejecutarse en CPU.
- Digitalizacion de archivos en entornos edge: despliegue en mini-PC o portatiles con CPU x86_64 donde no hay acelerador, usando la ruta Python con `optimum-intel` o la ruta Rust sin dependencias de Python.
- Extraccion de informacion de imagenes de escena: descripcion y respuesta a preguntas sobre fotografias en aplicaciones de accesibilidad o catalogacion, con latencia adecuada para uso interactivo en CPU.
- Integracion en pipelines industriales en Rust: al no requerir Python, el modelo puede embeberse en binarios Rust que ya usan el crate `openvino`, simplificando el despliegue en entornos controlados.
- Clasificacion y filtrado de imagenes en backend: procesamiento por lotes de imagenes para generar descripciones o etiquetas antes de almacenarlas, con coste de infraestructura reducido al no necesitar GPU.
- Prototipado rapido de aplicaciones VLM: el tamano de 2B y la ejecucion en CPU permiten iterar en local sin aprovisionar hardware especializado, usando el procesador y tokenizador del modelo base `Qwen/Qwen3-VL-2B-Instruct`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica, el modelo esta disenado para CPU. El footprint de pesos IR es de ~2,45 GB.
- RAM estimada: ~2,59 GB en Rust puro y ~3,18 GB en Python, segun la model card.
- GPU recomendadas: no se requieren; el target son CPUs Intel/AMD x86_64 y dispositivos compatibles con OpenVINO.
- Cabe en consumer GPU: no aplica (orientado a CPU); en cualquier caso, el peso de 2,45 GB cabria en GPUs consumer con 4 GB o mas si se portara a otro runtime, aunque no es el objetivo de esta exportacion.
- Opciones de despliegue: `optimum-intel` con `OVModelForVisualCausalLM` (Python) o crate `openvino` 0.11 con `runtime-linking` + `tokenizers` 0.21 (Rust). OpenVINO GenAI `VLMPipeline` no soporta aun `qwen3_vl` directamente, por lo que hay que cargar los cinco submodelos IR manualmente.
- Requisitos de runtime: OpenVINO Runtime SDK (probado con `2026.4.1.0`), Rust 1.75+ para la ruta Rust, y en Windows el redistribuible Microsoft Visual C++ 2015-2022 (x64).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `rushi82/Qwen3-vl-2b-openVino-int8` | 2B | no disponible | OpenVINO IR INT8 | Apache 2.0 | Exportacion CPU-only, ruta Python y Rust |
| `Qwen/Qwen3-VL-2B-Instruct` | 2B | no disponible | safetensors (BF16/FP16) | Apache 2.0 | Modelo base original, requiere GPU o runtime estandar |
| Otros VLM 2B en OpenVINO | no disponible | no disponible | OpenVINO IR | no disponible | No se dispone de datos comparables en la informacion proporcionada |

La comparativa se limita al modelo base del que deriva, ya que no se han proporcionado datos de otras exportaciones OpenVINO comparables.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; al derivar de Qwen3-VL-2B-Instruct hereda los sesgos del modelo base, no evaluados aqui.
- Riesgo de alucinacion: presente como en cualquier VLM de 2B; la cuantizacion INT8 weight-only puede incrementar ligeramente la degradacion en tareas de OCR fino o razonamiento visual, aunque no se aportan metricas.
- Limitaciones de contexto: la longitud de contexto no esta documentada en la ficha; debe consultarse la del modelo base.
- Idioma: la model card declara solo ingles (`en`), por lo que el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; revisar obligaciones de la licencia del modelo base.
- Caveat de produccion: `openvino-genai` `VLMPipeline` no soporta `qwen3_vl`, por lo que la ruta Rust exige cargar manualmente los cinco grafos IR y gestionar el tokenizador por separado.
- La cuantizacion es weight-only sin calibracion de activaciones; no se han publicado evaluaciones de precision tras la cuantizacion.
- El repo tiene 41 descargas y 0 likes en el momento de la consulta, lo que indica baja validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/rushi82/Qwen3-vl-2b-openVino-int8
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- OpenVINO Runtime: https://github.com/openvinotoolkit/openvino
- optimum-intel: https://github.com/huggingface/optimum-intel
- Crate openvino (Rust): https://crates.io/crates/openvino
- Crate tokenizers (Rust): https://crates.io/crates/tokenizers
- Rustup: https://rustup.rs/
