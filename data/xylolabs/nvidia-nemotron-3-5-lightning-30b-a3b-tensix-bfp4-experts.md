# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tensix-BFP4-Experts

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tensix-BFP4-Experts es una cuantizacion del modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent (arquitectura Blackhole). No se trata de un modelo nuevo entrenado desde cero, sino de una conversion de pesos a formatos de coma flotante en bloque (BFP4 y BFP8) que permite ejecutar un modelo de 31.577.940.288 parametros en hardware Tensix con un coste de memoria muy reducido: 19,533 GB empaquetados frente a los 63,2 GB del repositorio completo.

El modelo base es un transformer hibrido con mezcla de expertos (MoE), identificado por la clase `NemotronHForCausalLM` de Transformers, con 30B parametros totales y 3B activos por token. La cuantizacion de Xylolabs aplica `bfloat4_b` a los expertos enrutados y `bfloat8_b` a la atencion, a las proyecciones de entrada y salida de Mamba-2 y al experto compartido, manteniendo el resto en bf16/float32. La divergencia medida respecto al modelo BF16 es de una KL media de 0,0328 sobre 8.188 posiciones de texto en ingles y coreano.

Su relevancia es doble: por un lado demuestra que un MoE de 30B puede servirse en una unica NPU Blackhole con calidad cercana al original; por otro, documenta de forma transparente el rendimiento real en hardware (prefill de 101 tok/s, decodificacion de 13,9 tok/s a batch 1) y el consumo energetico (46,6 W en decodificacion), datos poco habituales en fichas de modelos cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con mezcla de expertos (MoE), clase `NemotronHForCausalLM`; incluye capas Mamba-2 y atencion |
| Parametros totales | 31.577.940.288 |
| Parametros activos | 3B (aproximado, segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`) en expertos enrutados; BFP8 (`bfloat8_b`) en atencion, Mamba-2 in/out y experto compartido; bf16/float32 en el resto |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (empaquetados para TT-NN), con `quant4.json` y `model.safetensors.index.json` |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer hibrido que combina capas de atencion con capas Mamba-2 dentro de un esquema de mezcla de expertos. La nomenclatura A3B indica 30B parametros totales con aproximadamente 3B activos por token, lo que reduce el coste computacional por paso de decodificacion. El checkpoint incluye 52 capas (se verifican las capas 0, 26 y 51 en la validacion del autor) y una cabeza de prediccion multi-token (MTP) opcional que en esta version se ha excluido, fijando `num_nextn_predict_layers` a cero.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base dentro de la informacion proporcionada. La innovacion tecnica de esta publicacion es el pipeline de cuantizacion `tensix-bfp-gptq` (v0.1.0), que convierte pesos a formatos de coma flotante en bloque nativos de Tensix y los empaqueta para TT-NN, con herramientas de verificacion (`pack_tensix.py`, `verify_grid.py`) que permiten comprobar el round-trip de los valores empaquetados en dispositivo. La validacion reportada muestra que 30 de 32 tokens greedy coinciden con Transformers sobre los mismos pesos, y los otros 2 quedan dentro de un paso de bfloat16 del logit superior, con PCC de al menos 0,99998 en las capas 0, 26 y 51.

## Capacidades

- Generacion de texto autoregresiva en seis idiomas: ingles, espanol, frances, aleman, italiano y japones.
- Razonamiento y respuesta a instrucciones mediante plantilla de chat (`apply_chat_template`).
- Razonamiento multi-paso y cadenas de pensamiento, heredado del modelo base Nemotron (se mencionan etiquetas think en la familia Nemotron).
- Ejecucion en NPU Tensix (Blackhole) mediante TT-NN, con soporte de prefill y decodificacion por lotes.
- Compatibilidad con Transformers 5.23.0 y su implementacion integrada `NemotronHForCausalLM` para inferencia en GPU/CPU sobre los mismos pesos.
- Capacidades de tool calling y function calling: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent: servir el modelo en una unica NPU Blackhole (TT-QuietBox 2) para inferencia de texto en produccion con un consumo de 46,6 W en decodificacion, adecuado para entornos con restricciones energeticas o de espacio.
- Prototipado de pipelines LLM en silicio no-GPU: validar aplicaciones de generacion de texto sobre TT-NN sin depender de CUDA, usando las herramientas de empaquetado y verificacion incluidas.
- Evaluacion de cuantizacion BFP4 en MoE: comparar la calidad (KL de 0,0328 frente a BF16) y el rendimiento en dispositivo para decidir si el formato es aceptable en una aplicacion concreta.
- Generacion de texto multilingue ligera: atender consultas en espanol, frances, aleman, italiano o japones con un modelo de 3B activos por token, reduciendo el coste por inferencia frente a densos equivalentes.
- Investigacion en eficiencia energetica: medir tokens por vatio en decodificacion (13,9 tok/s a 46,6 W) y comparar con alternativas en GPU para estudios de sostenibilidad.
- Base para fine-tuning o destilacion: partir de los pesos empaquetados o del checkpoint BF16 original para adaptar el modelo a dominios especificos antes de reempaquetar para Tensix.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, un chip de placa p300c, batch 1, decodificacion eager sin MTP, relojes de stock, media de 3 ejecuciones con tensix-runner sobre TT-NN 0.83.0):

| Metrica | Valor |
|---|---|
| Prefill pp512 (tok/s) | 101 |
| Primer token con prompt de 512 tokens (ms) | 5.072,8 |
| Decodificacion tg128 (tok/s) | 13,9 |
| Decodificacion a profundidad 4096 (tok/s) | 11,1 |
| Potencia en decodificacion (W) | 46,6 |
| Tamano empaquetado (GB) | 19,533 |
| KL media frente a BF16 | 0,0328 (8.188 posiciones, WikiText-2 y Wikipedia coreana) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el caso principal, ya que el destino es NPU Tensix; el checkpoint empaquetado ocupa 19,533 GB en DRAM del dispositivo.
- GPU recomendadas para ejecutar los mismos pesos via Transformers: no disponibles en la informacion proporcionada; el modelo base BF16 ocupa 63,2 GB, por lo que requiere al menos una GPU de 80 GB (A100/H100) o reparto multi-GPU con `device_map="auto"`.
- Cabe en GPU de consumo: no disponible para la version empaquetada; el checkpoint BF16 no cabe en GPUs de 24 GB sin cuantizacion adicional.
- Opciones de despliegue: TT-NN 0.83.0 sobre Tensix (KMD 2.12.0, firmware 19.15.0) con `tensix-runner`; Transformers 5.23.0 para inferencia de referencia.
- Latencia y throughput: primer token en 5.072,8 ms con prompt de 512 tokens; 13,9 tok/s en decodificacion a batch 1; 11,1 tok/s a profundidad 4096; 46,6 W de consumo en decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Xylolabs Nemotron-3.5-Lightning-30B-A3B Tensix BFP4 | 31,6B totales / ~3B activos | no disponible | openmdw-1.1 | NPU Tensix Blackhole | 19,5 GB empaquetados, KL 0,0328 |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 31,6B totales / ~3B activos | no disponible | openmdw-1.1 | GPU (bf16) | Modelo base sin cuantizar, 63,2 GB de repo |
| Alternativas MoE de ~30B en BFP4 para Tensix | no disponible | no disponible | no disponible | no disponible | No se han identificado en la informacion disponible |

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad: KL media de 0,0328 frente a BF16, con posibles divergencias en generaciones largas o dominios especializados.
- Los tensores MTP estan excluidos y `num_nextn_predict_layers` es cero, por lo que no se puede usar decodificacion especulativa multi-token en esta version.
- El rendimiento medido corresponde a un unico chip Blackhole, batch 1 y relojes de stock; el throughput escalara de forma distinta con lotes mayores o configuraciones multi-chip, no documentadas aqui.
- El modelo esta pensado para TT-NN; ejecutarlo en GPU requiere cargar los pesos empaquetados via Transformers, lo que anade conversion y puede degradar el rendimiento.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; deben evaluarse con el modelo base.
- Idiomas: solo se declaran seis idiomas; el espanol esta incluido, pero no hay evaluacion especifica de calidad por idioma.
- Licencia OpenMDW-1.1: revisar los terminos antes de uso comercial; las herramientas de codigo (`pack_tensix.py`, `verify_grid.py`) estan bajo Apache 2.0.
- El repositorio tiene pocas descargas (155) y cero likes en el momento de la consulta, lo que sugiere una validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tensix-BFP4-Experts
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramienta tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tensix-BFP4-Experts/blob/main/BENCHMARKS.md
