# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4-Experts

## Resumen

Este repositorio contiene una cuantizacion del modelo NVIDIA Nemotron-3.5 Lightning 30B-A3B, un transformer de tipo Mixture-of-Experts (MoE) desarrollado originalmente por NVIDIA, adaptado por Xylolabs para ejecutarse en las NPU Tensix de Tenstorrent. El modelo base cuenta con 31.577.940.288 parametros totales y una nomenclatura A3B que indica aproximadamente 3.000 millones de parametros activos por token, lo que reduce el coste computacional en inferencia frente a un modelo denso del mismo tamano.

La contribucion de Xylolabs no es un reentrenamiento, sino una cuantizacion de precision mixta en formato block-floating-point (BFP) orientada al hardware de Tenstorrent: los expertos enrutados se almacenan en `bfloat4_b`, mientras que la atencion, las proyecciones de entrada y salida de Mamba-2 y el experto compartido se mantienen en `bfloat8_b`, y el resto en bf16 o float32. El paquete resultante ocupa 19,533 GB frente a los 63,16 GB del modelo BF16 original, con una divergencia media de KL de 0,0328 respecto al BF16.

Es relevante ahora porque demuestra que es viable ejecutar un MoE de 30B con calidad cercana al original en aceleradores de inferencia no-GPU (Tenstorrent Tensix), y porque incluye utilidades de empaquetado y verificacion (`pack_tensix.py`, `verify_grid.py`) para validar el round-trip de los pesos cuantizados en `ttnn`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion y capas Mamba-2, Mixture-of-Experts (MoE) enrutado; implementacion `NemotronHForCausalLM` en Transformers |
| Parametros totales | 31.577.940.288 |
| Parametros activos | Aproximadamente 3.000 millones (nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`) en expertos enrutados; BFP8 (`bfloat8_b`) en atencion, Mamba-2 in/out y experto compartido; bf16/float32 en el resto |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (carpeta `bfp4/`), con metadatos `quant4.json` y `model.safetensors.index.json` |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido que combina capas de atencion con capas Mamba-2 (state space model) y un esquema MoE con expertos enrutados mas un experto compartido. La implementacion de referencia es `NemotronHForCausalLM`, disponible de forma nativa en Transformers 5.23.0. El repositorio omite los tensores MTP opcionales y fija `num_nextn_predict_layers` a cero, por lo que no se soporta decodificacion especulativa multi-token con cabezas MTP en esta version.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base. La cuantizacion aplicada por Xylolabs es de tipo GPTQ sobre formato block-floating-point, con un esquema por capas documentado en `quant4.json`: los expertos enrutados usan `bfloat4_b` y el resto de componentes criticos se mantiene en `bfloat8_b` para preservar calidad. La validacion de la cuantizacion se realizo mediante divergencia KL sobre 8.188 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano).

## Capacidades

- Generacion de texto autoregresiva en seis idiomas: ingles, espanol, frances, aleman, italiano y japones.
- Razonamiento y respuesta conversacional multi-turno mediante plantilla de chat (`apply_chat_template`).
- Capacidad de ejecucion en hardware Tenstorrent Tensix mediante `ttnn` y `tt-metal`, con empaquetado directo de matrices en `bfloat4_b` y `bfloat8_b`.
- Compatibilidad con el ecosistema Transformers a traves de `AutoModelForCausalLM` y `NemotronHForCausalLM`.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes, vision, audio ni modo thinking.
- No se documenta soporte de decodificacion especulativa MTP en esta version (tensores MTP excluidos).

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el paquete `bfp4/` permite cargar el modelo en NPU Tensix con `ttnn.as_tensor` en `bfloat4_b`/`bfloat8_b`, reduciendo el espacio en DRAM a 19,5 GB frente a 63,2 GB en BF16, lo que habilita inferencia de un MoE de 30B en hardware no-GPU.
- Servicio de generacion de texto multilingue: con soporte para en, es, fr, de, it y ja, puede emplearse en APIs de generacion de contenido o asistentes conversacionales en esos idiomas usando la plantilla de chat incluida.
- Investigacion en cuantizacion de bajo bit: la carpeta incluye `quant4.json` con el formato por capa y scripts `pack_tensix.py` y `verify_grid.py`, utiles para reproducir y auditar el esquema BFP4/BFP8 sobre otros modelos.
- Validacion de calidad post-cuantizacion: la metrica de divergencia KL (0,0328 frente a BF16 y 0,0346 para Q4_K_M de llama.cpp) permite comparar el impacto de la cuantizacion antes de desplegar en produccion.
- Prototipado en entornos con memoria limitada: al ocupar 19,5 GB empaquetado, es viable en nodos con DRAM moderada, especialmente en plataformas Tensix donde el modelo BF16 no cabria.
- Evaluacion comparativa de backends: sirve como referencia para contrastar el rendimiento de `ttnn`/`tt-metal` frente a `llama.cpp` (Q4_K_M, 25,4 GB) en la misma tarea de generacion.

## Benchmarks y rendimiento

| Metrica | bfp4 (Tensix) | Q4_K_M (llama.cpp) | BF16 (referencia) |
|---|---|---|---|
| Tamano empaquetado (GB) | 19,533 | 25,431 | 63,16 |
| Divergencia KL media vs BF16 | 0,0328 | 0,0346 | 0 |

La divergencia KL se calculo sobre 8.188 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: 19,5 GB para el paquete `bfp4/` empaquetado; el modelo BF16 de referencia requiere 63,2 GB.
- Hardware objetivo: NPU Tenstorrent Tensix (via `ttnn`, `tt-metal`, `tt-forge`). No se documenta soporte para GPU NVIDIA/AMD en esta variante.
- Ejecucion en GPU consumer: no disponible en la informacion proporcionada; la variante esta pensada para Tensix, aunque el codigo de ejemplo usa `device_map="auto"` en Transformers, lo que sugiere posible carga en GPU con memoria suficiente (no confirmado).
- Opciones de despliegue: Transformers 5.23.0 con `NemotronHForCausalLM`; `ttnn` para Tensix; scripts `pack_tensix.py` y `verify_grid.py` para empaquetado y verificacion. No se menciona vLLM, TGI, Ollama ni llama.cpp para esta variante concreta (aunque existe Q4_K_M para llama.cpp como referencia comparativa).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs Nemotron-3.5 Lightning 30B-A3B Tensix BFP4 (este) | 31,58B totales / ~3B activos | no disponible | BFP4/BFP8 mixto | OpenMDW-1.1 | Tenstorrent Tensix |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 31,58B totales / ~3B activos | no disponible | BF16 | OpenMDW-1.1 | GPU |
| Nemotron-3.5 Lightning 30B-A3B Q4_K_M (llama.cpp) | 31,58B totales / ~3B activos | no disponible | Q4_K_M | OpenMDW-1.1 | CPU/GPU via llama.cpp |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia de KL de 0,0328 frente al BF16; no es una copia exacta y puede degradar tareas sensibles a precision.
- Los tensores MTP estan excluidos y `num_nextn_predict_layers` es cero, por lo que no se dispone de decodificacion especulativa multi-token.
- La variante esta disenada para Tenstorrent Tensix; el soporte en GPU/CPU no esta garantizado ni documentado, pese al ejemplo con `device_map="auto"`.
- La licencia OpenMDW-1.1 debe revisarse para uso comercial; el autor indica que se mantiene la del modelo base y que los cambios se listan en `NOTICE`.
- Los scripts `pack_tensix.py` y `verify_grid.py` estan bajo Apache 2.0 (archivo `CODE_LICENSE`), distinta de la licencia de los pesos.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto o idioma mas alla de los seis idiomas listados.
- El modelo tiene 149 descargas y 0 likes en el momento de la ficha, lo que sugiere validacion comunitaria limitada.
- No se han publicado benchmarks estandar, por lo que la evaluacion de calidad se limita a la metrica de KL.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4-Experts
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Repositorio de codigo (tensix-bfp-gptq v0.1.0): https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix/blob/main/LICENSE
