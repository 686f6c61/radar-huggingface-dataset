# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, publicada por Xylolabs, orientada especificamente a las NPU Tensix de Tenstorrent (arquitectura Blackhole, pila tt-metal/ttnn). El modelo base es un transformer hibrido de NVIDIA con 31.577.940.288 parametros totales y 3.000 millones de parametros activos por token (esquema MoE, segun el sufijo A3B), disenado para generacion de texto en seis idiomas: ingles, espanol, frances, aleman, italiano y japones.

El problema que resuelve esta variante concreta no es de calidad de modelo, sino de despliegue: permite ejecutar un modelo de 30B en hardware Tenstorrent con un empaquetado de pesos en formato block-floating-point (bfloat4_b para expertos enrutados, bfloat8_b para atencion, Mamba-2 y experto compartido, y bf16/float32 para el resto). El repositorio ocupa 63,2 GB en total, pero la carpeta `bfp4/` empaquetada baja a 19,533 GB, lo que la hace viable en memoria DRAM de un chip Blackhole.

La relevancia es doble: por un lado, demuestra que la cuantizacion BFP4 con GPTQ mantiene una divergencia KL media de 0,0328 frente a BF16 sobre 8.188 posiciones de texto en ingles y coreano; por otro, ofrece metricas de rendimiento reales en TT-QuietBox 2 (prefill pp512 de 101 tok/s, decodificacion tg128 de 13,9 tok/s y 11,1 tok/s a profundidad 4096, con 46,6 W de consumo en decodificacion). Es, por tanto, una ficha de interes para quienes evaluan inferencia en aceleradores no-GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con mezcla de expertos (MoE) y capas Mamba-2 (segun nombres de tensores `mixer`/`backbone`); implementacion `NemotronHForCausalLM` en Transformers 5.23.0 |
| Parametros totales | 31.577.940.288 |
| Parametros activos | 3.000 millones (sufijo A3B del modelo base) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Block-floating-point: bfloat4_b (expertos enrutados), bfloat8_b (atencion, Mamba-2 in/out, experto compartido), bf16/float32 (resto) |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | OpenMDW-1.1 (heredada del modelo base); scripts `pack_tensix.py` y `verify_grid.py` bajo Apache 2.0 |
| Formato de pesos | safetensors con metadatos `quant4.json` y `model.safetensors.index.json`; empaquetado Tensix via ttnn |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura hibrida: combina capas de mezcla de expertos (MoE) con capas Mamba-2, segun se deduce de los nombres de tensores del repositorio (`backbone.layers.N.mixer.in_proj.weight` y la mencion explicita a "Mamba-2 in/out" en la model card). Los 31.577 millones de parametros totales se activan parcialmente por token (3B activos, prefijo A3B), lo que reduce el coste computacional en inferencia frente a un denso equivalente. La implementacion de referencia es `NemotronHForCausalLM`, disponible en Transformers 5.23.0.

Esta variante no reentrena el modelo: aplica cuantizacion GPTQ con formato block-floating-point (herramienta tensix-bfp-gptq v0.1.0) y elimina los tensores MTP opcionales, fijando `num_nextn_predict_layers` a cero. La innovacion tecnica es el empaquetado nativo para Tensix: los pesos se convierten a `ttnn.bfloat4_b` y `ttnn.bfloat8_b` con layout TILE y se colocan en DRAM del dispositivo, verificando round-trip exacto (`torch.equal` sobre la conversion a float). La decodificacion en el benchmark es eager y sin MTP, es decir, sin decodificacion especulativa.

## Capacidades

- Generacion de texto autoregresiva en seis idiomas (en, es, fr, de, it, ja).
- Razonamiento y respuesta conversacional multi-turno mediante plantilla de chat (`apply_chat_template`).
- Capacidad de mezcla de expertos: activacion de 3B parametros por token, lo que permite throughput razonable en hardware modesto.
- Inferencia en NPU Tensix (Blackhole) mediante tt-metal/ttnn y tt-forge, ademas de ejecucion en Transformers sobre GPU/CPU con `device_map="auto"`.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes, vision, audio ni modo thinking.
- No se documenta en la informacion disponible soporte de decodificacion especulativa en esta variante (MTP eliminado).

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso principal. Un equipo con TT-QuietBox 2 o una placa p300c puede servir el modelo en local con 19,5 GB de pesos empaquetados y 46,6 W en decodificacion, util para laboratorios que quieren evaluar alternativas a GPU sin depender de NVIDIA.
- Inferencia de borde o en entornos con restricciones energeticas: el consumo medido de 46,6 W en decodificacion y la cuantizacion BFP4 lo hacen adecuado para estaciones de trabajo con presupuesto termico ajustado.
- Generacion de texto multilingue en produccion: con soporte para es, fr, de, it y ja ademas de en, sirve para asistentes de redaccion o resumen en productos con audiencia europea y japonesa.
- Chat conversacional con contexto largo: aunque la longitud de contexto no se detalla, el modelo base esta pensado para conversaciones multi-turno; el rendimiento medido a profundidad 4096 (11,1 tok/s) indica que mantiene velocidad con prompts largos.
- Prototipado e investigacion en cuantizacion: la carpeta incluye `quant4.json`, scripts de empaquetado y verificacion, lo que permite reproducir el pipeline GPTQ-BFP4 y comparar divergencia KL frente a BF16.
- Servicio de generacion en Transformers para validacion: con Transformers 5.23.0 y `device_map="auto"` se puede ejecutar el modelo en GPU estandar para comparar salidas con la version Tensix antes de migrar a produccion.
- Evaluacion de fidelidad numerica: la model card reporta que 30 de 32 tokens greedy coinciden con Transformers y los otros 2 caen dentro de un paso bfloat16, lo que permite usar el modelo en pipelines donde se exige paridad con la referencia BF16.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, un chip de placa p300c, batch 1, decodificacion eager sin MTP, relojes de fabrica, media de 3 ejecuciones):

| Metrica | Valor |
|---|---|
| Prefill pp512 (tok/s) | 101 |
| Primer token con prompt de 512 tokens (ms) | 5.072,8 |
| Decodificacion tg128 (tok/s) | 13,9 |
| Decodificacion a profundidad 4096 (tok/s) | 11,1 |
| Consumo en decodificacion (W) | 46,6 |
| Tamano empaquetado `bfp4/` (GB) | 19,533 |
| KL media frente a BF16 | 0,0328 (8.188 posiciones, WikiText-2 test + Wikipedia coreano) |
| Paridad greedy en dispositivo | 30/32 tokens identicos; 2 dentro de un paso bfloat16 |
| PCC en capas 0, 26 y 51 | >= 0,99998 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: la carpeta `bfp4/` empaquetada ocupa 19,533 GB; el repositorio completo son 63,2 GB. En Tensix, los pesos se cargan en DRAM del chip Blackhole.
- Hardware objetivo: NPU Tenstorrent Blackhole (probado en TT-QuietBox 2, placa p300c, un chip). Requiere tt-metal/ttnn 0.83.0, KMD 2.12.0 y firmware 19.15.0.
- GPU recomendadas: no especificadas en la informacion disponible. Para ejecucion en Transformers con `device_map="auto"` se necesita memoria suficiente para el modelo en bfloat16 (aproximadamente 63 GB), lo que implica GPU de 80 GB (A100/H100) o reparto multi-GPU.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en bfloat16 completo; requeriria cuantizacion adicional no documentada en esta variante.
- Opciones de despliegue: Transformers 5.23.0 con `NemotronHForCausalLM`; en Tensix, tt-metal/ttnn con `pack_tensix.py` y `verify_grid.py`; runner de referencia tensix-runner (commit 5fd3503). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 101 tok/s, primer token en 5.072,8 ms con prompt de 512 tokens, decodificacion de 13,9 tok/s (batch 1). El primer token alto sugiere que el prefill es el cuello de botella en este hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (Nemotron 3.5 Lightning 30B-A3B BFP4, Tensix) | 31,58B totales / 3B activos | no disponible | OpenMDW-1.1 | Hugging Face (155 descargas) | Cuantizado BFP4 para Tenstorrent; 19,5 GB empaquetados |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 31,58B totales / 3B activos | no disponible | OpenMDW-1.1 | Hugging Face (modelo base) | Precision completa BF16; referencia de calidad |
| Alternativas MoE de ~30B con ~3B activos | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de comparacion en la informacion proporcionada |

No se dispone de datos verificables de otros modelos comparables en la informacion proporcionada; la comparativa se limita al modelo base BF16 del que deriva.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce divergencia respecto a BF16: KL media de 0,0328 y 2 de cada 32 tokens greedy distintos (aunque dentro de un paso bfloat16). No es adecuado para tareas que exijan paridad numerica estricta con el modelo original.
- El rendimiento medido (13,9 tok/s en decodificacion) es bajo para aplicaciones interactivas de baja latencia; el primer token con prompt de 512 tokens supera los 5 segundos.
- Solo se ha validado en un chip Blackhole de una placa p300c; no hay datos de escalado multi-chip ni de batch mayor que 1.
- La longitud de contexto no se documenta en esta ficha; debe consultarse la model card del modelo base antes de usarlo con prompts largos.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de seguridad, sesgo o toxicidad en la informacion disponible; se heredan los del modelo base NVIDIA.
- Licencia OpenMDW-1.1: es una licencia de pesos abiertos, pero conviene revisar sus terminos para uso comercial, especialmente en lo relativo a atribucion y redistribucion de derivados.
- Los scripts incluidos (`pack_tensix.py`, `verify_grid.py`) estan bajo Apache 2.0, distinta de la licencia de los pesos.
- Dependencia de versiones concretas: Transformers 5.23.0, tt-metal/ttnn 0.83.0, KMD 2.12.0 y firmware 19.15.0; otras versiones pueden romper la paridad numerica.
- El modelo base tiene 31,58B parametros totales; aunque solo active 3B por token, la memoria necesaria para los pesos completos limita el despliegue fuera de hardware Tensix o GPU de gran capacidad.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Runner tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/5fd350392f5354d3226a7308a6cccb6106af653b
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4/blob/main/LICENSE
