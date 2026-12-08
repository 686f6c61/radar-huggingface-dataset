# Xylolabs/Ornith-1.5-35B-A3B-Tensix-BFP4

## Resumen

Ornith-1.5-35B-A3B-Tensix-BFP4 es una cuantizacion del modelo base ornith-ai/Ornith-1.5-35B-A3B, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent. El modelo conserva la arquitectura del original (un transformer de tipo mezcla de expertos, MoE, con 34.660.610.688 parametros totales y 3B activos segun la nomenclatura A3B del nombre), pero redistribuye la precision de sus pesos para que puedan ejecutarse sobre hardware Tensix mediante las librerias tt-metal y ttnn. Se trata, por tanto, de un artefacto de despliegue y no de un modelo nuevo.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de ~35B parametros en aceleradores Tensix con un empaquetado de 21,218 GB (frente al peso completo del repo, 69,3 GB), aplicando cuantizacion de bloque en punto flotante (bfloat4_b para expertos enrutados, bfloat8_b para atencion, expertos compartidos y LM head, y bf16 para el resto). El autor reporta una divergencia media de KL de 0,058006 frente a BF16 sobre 8.188 posiciones de textos en ingles y coreano, lo que da una medida concreta de la perdida de fidelidad introducida.

El modelo es solo texto: se han omitido los pesos de vision y de MTP (multi-token prediction) y se ha desactivado el drafting. La licencia es MIT, con componentes heredados de Qwen3.5 bajo Apache 2.0. Esta pensado para quienes ya trabajan con hardware Tenstorrent y necesitan un modelo conversacional de gran tamano con contexto largo, no para despliegues convencionales en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), derivado de Qwen3.5 |
| Parametros totales | 34.660.610.688 |
| Parametros activos | 3B (segun nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en expertos enrutados), bfloat8_b en atencion, expertos compartidos y LM head; bf16 en el resto |
| Idiomas soportados | ingles y coreano (segun metadatos y evaluacion KL) |
| Licencia | MIT (componentes Qwen3.5 heredados bajo Apache 2.0) |
| Formato de pesos | safetensors (carpeta `text-bfp4/`), empaquetado adicional para ttnn |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint ornith-ai/Ornith-1.5-35B-A3B, que a su vez hereda componentes de Qwen3.5 (Alibaba Cloud, Apache 2.0). La arquitectura subyacente es un transformer de mezcla de expertos con atencion y capas MLP compuestas por expertos enrutados y expertos compartidos; el nombre A3B indica aproximadamente 3.000 millones de parametros activos por token sobre un total de ~34.660 millones. Xylolabs no ha reentrenado el modelo: aplica un esquema de cuantizacion de bloque en punto flotante (block floating point) sobre los pesos originales, con precision diferenciada por tipo de tensor.

La innovacion tecnica esta en el formato de cuantizacion y en las herramientas de empaquetado. Los expertos enrutados se almacenan en bfloat4_b (4 bits por valor con escala de bloque compartida), mientras que la atencion, los expertos compartidos y el LM head se mantienen en bfloat8_b para preservar la calidad en las partes mas sensibles del modelo. El resto de tensores permanece en bf16. El repositorio incluye los scripts `pack_tensix.py` y `verify_grid.py` (de tensix-bfp-gptq v0.1.0) para empaquetar las matrices y verificar el round-trip contra la representacion en memoria de ttnn. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO; esos datos corresponden al modelo base y no se detallan en esta model card.

## Capacidades

- Generacion de texto conversacional en ingles y coreano, con plantilla de chat (`apply_chat_template`) y soporte de modo thinking desactivable mediante `enable_thinking=False`.
- Razonamiento multi-turno: el ejemplo de la model card emplea un historial de mensajes con rol `user`, lo que confirma soporte de formato conversacional.
- Ejecucion en hardware Tenstorrent Tensix mediante ttnn, con conversion directa de tensores a `ttnn.bfloat4_b` y layout TILE.
- Inferencia en Transformers 5.23.0 con PyTorch y `device_map="auto"`, incluyendo carga en bfloat16.
- Capacidades de vision y de prediccion multi-token (MTP) eliminadas deliberadamente en esta version: no estan disponibles.
- No se documentan en la model card capacidades de tool calling, function calling, agentes ni audio.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso principal. Un equipo con una NPU Tensix puede cargar la carpeta `text-bfp4/` y ejecutar inferencia de un modelo de ~35B parametros sin GPU, usando ttnn para la conversion de pesos y Transformers para el pipeline de generacion.
- Servicio de chat en ingles y coreano: el modelo esta evaluado en esos dos idiomas y admite plantilla de chat, por lo que encaja en asistentes conversacionales bilingues con historial multi-turno.
- Prototipado de investigacion en hardware alternativo: util para medir el impacto real de la cuantizacion BFP4 frente a BF16 con la metrica KL reportada (0,058006 sobre 8.188 posiciones), como referencia para experimentos de compresion.
- Generacion de texto por lotes en entornos con restricciones de memoria: el empaquetado de 21,218 GB reduce la huella frente a los 69,3 GB del repo completo, lo que facilita ejecutar el modelo en nodos con DRAM limitada.
- Validacion de pipelines de empaquetado: los scripts `pack_tensix.py` y `verify_grid.py` permiten comprobar la integridad de los pesos empaquetados antes de desplegar, un paso util en CI para entornos Tensix.
- Base para ajuste fino o evaluacion comparativa: aunque la cuantizacion no es ideal para entrenamiento, el checkpoint sirve para evaluar la degradacion de calidad de un MoE de ~35B bajo BFP4 en tareas de texto antes de comprometerse con un despliegue.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). El unico dato cuantitativo es la divergencia KL frente a BF16:

| Metrica | Valor |
|---|---|
| KL media a BF16 | 0,058006 |
| Posiciones evaluadas | 8.188 |
| Idiomas de evaluacion | ingles y coreano |
| Tamano empaquetado | 21,218 GB |
| Tamano del repo completo | 69,3 GB |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: el empaquetado BFP4 ocupa 21,218 GB, por lo que se necesita al menos esa cantidad de memoria en el dispositivo Tensix, mas overhead de activaciones y KV cache.
- GPU: el modelo esta pensado para NPU Tensix de Tenstorrent; la carga en GPU es posible via Transformers con `device_map="auto"` en bfloat16, lo que requeriria aproximadamente 69 GB de memoria (el tamano del repo), es decir, varias A100/H100 de 80 GB o un nodo multi-GPU.
- Consumer GPU: no cabe en una RTX 4090 (24 GB) en bfloat16; solo seria viable con cuantizaciones adicionales no incluidas en este repositorio.
- Opciones de despliegue: Transformers 5.23.0 + PyTorch para el camino generico; ttnn/tt-metal para Tensix. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-Tensix-BFP4 | 34,66B (3B activos) | no disponible | BFP4/BFP8 mixta | MIT | Tensix |
| ornith-ai/Ornith-1.5-35B-A3B (base) | 34,66B (3B activos) | no disponible | bf16 | MIT | GPU generica |
| Qwen3.5 (componente upstream) | no disponible | no disponible | bf16 | Apache 2.0 | GPU generica |

La comparativa con alternativas de la misma categoria (otros MoE de ~30-40B con ~3B activos) no esta disponible en la informacion proporcionada; los unicos puntos de referencia son el modelo base y el componente Qwen3.5 heredado.

## Limitaciones y advertencias

- Solo texto: se han eliminado los pesos de vision y de MTP, y el drafting esta desactivado; no se puede usar como modelo multimodal ni con decodificacion especulativa.
- Perdida de fidelidad por cuantizacion: la KL media de 0,058006 frente a BF16 implica una degradacion medible; no se han publicado evaluaciones por tarea que cuantifiquen el impacto en razonamiento, codigo o matematicas.
- Idiomas limitados: solo ingles y coreano segun los metadatos y la evaluacion; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones de factualidad ni de sesgos.
- Dependencia de hardware y versiones: requiere Transformers 5.23.0 y, para Tensix, las librerias ttnn/tt-metal; el empaquetado debe verificarse con los scripts incluidos antes de usar en produccion.
- Licencia: MIT para el modelo, pero los componentes Qwen3.5 heredados mantienen Apache 2.0 y la atribucion a Alibaba Cloud; conviene revisar `NOTICE` y `UPSTREAM_QWEN_LICENSE` antes de un uso comercial.
- Contexto: no se documenta la longitud de contexto soportada, lo que impide planificar cargas con ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tensix-BFP4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tensix-BFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix/blob/main/LICENSE
