# peterwisu/Qwen2.5_0.5B_LWGCall_projector_stage1

## Resumen
`Qwen2.5_0.5B_LWGCall_projector_stage1` es un conjunto de pesos intermedios (solo `mm_projector.bin`) publicado por peterwisu, correspondiente a la etapa 1 de alineacion del paradigma LW-GC (layer-wise gated cross-attention injection) sobre el modelo de lenguaje Qwen2.5-0.5B-Instruct y el codificador visual SigLIP2-so400m-patch16-384. Acompana al articulo "How Should Vision Enter the Language Model? A Comparative Study of Vision Integration Paradigms" (ICLR 2027, arXiv:2606.20077).

El repositorio contiene unicamente los conectores especificos por capa (24) y los bloques de atencion cruzada con compuerta (24), situados antes de cada capa del LLM, siguiendo un diseno de estilo Flamingo con atencion cruzada con compuerta y capa feed-forward con compuerta. No es un modelo completo: el LLM y el codificador visual son congelados y no se incluyen. Su proposito es servir de punto de partida verificable para la etapa 2 (SFT con datos de instrucciones multimodales tipo LLaVA-NeXT o LLaVA-OneVision).

Es relevante porque documenta, con pesos reproducibles, una alternativa a la inyeccion por proyeccion de tokens visuales en la secuencia (IN-CT) o por adaptadores en capas (LW-AT), y permite a investigadores comparar paradigmas de integracion visual bajo un protocolo comun de alineacion con 558K pares imagen-texto.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LLM transformer (Qwen2.5-0.5B-Instruct) con inyeccion visual por atencion cruzada con compuerta capa a capa (LW-GC) |
| Parametros totales | No disponible (el repositorio solo pesa 0.6 GB en `mm_projector.bin`: 24 conectores + 24 bloques de atencion cruzada y FFN con compuerta) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `mm_projector.bin` (fmt PyTorch por extension; no se especifica safetensors) |
| Codificador visual | google/siglip2-so400m-patch16-384 (congelado en etapa 1) |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct (congelado en etapa 1) |
| Dataset de entrenamiento | liuhaotian/LLaVA-Pretrain (558K), plantilla `plain` |

## Arquitectura y entrenamiento
El paradigma LW-GC parte de un LLM que procesa solo texto: las caracteristicas visuales se proyectan con un conector especifico por capa y entran en el modelo mediante un bloque de atencion cruzada con compuerta de estilo Flamingo seguido de una capa feed-forward con compuerta, insertados antes de cada una de las capas del transformer. Este repositorio proporciona exactamente esos modulos (24 conectores + 24 bloques), denominados en conjunto `mm_projector.bin`.

El entrenamiento de etapa 1 es de alineacion: se congelan el LLM (Qwen2.5-0.5B-Instruct) y el codificador visual (SigLIP2-so400m-patch16-384) y se entrenan solo los modulos nuevos sobre 558K pares imagen-texto de LLaVA-Pretrain con plantilla `plain`. No se indica en la informacion disponible numero total de tokens, composicion detallada del dataset ni si hubo RLHF/DPO. La etapa 2 (no incluida en este repositorio) entrena conjuntamente codificador visual, modulos nuevos y LLM sobre datos de instrucciones multimodales (LLaVA-NeXT 700K, sin OCR, o LLaVA-OneVision).

## Capacidades
- Generacion de texto condicionada a imagen (pipeline `image-text-to-text`) una vez combinado con el LLM y el codificador visual en etapa 2.
- Modulos de inyeccion visual capa a capa para investigacion sobre integracion multimodal.
- Punto de partida reproducible para SFT multimodal (LLaVA-NeXT 700K, noOCR, LLaVA-OneVision).
- Capacidades del LLM base (Qwen2.5-0.5B-Instruct): generacion de texto, razonamiento basico, codigo y matematicas elementales, y uso de herramientas segun la model card oficial de Qwen.
- Soporte multilingue limitado al ingles declarado en la model card de este repositorio.
- No es un modelo desplegable por si solo: no incluye capacidades operativas sin el LLM y el codificador visual.

## Casos de uso
- Investigacion academica comparativa: usar `mm_projector.bin` como condicion LW-GC de etapa 1 para replicar el estudio de paradigmas de integracion visual con un unico protocolo de 558K pares.
- Reproduccion de resultados del articulo: el checkpoint permite reproducir la fase de alineacion sin reentrenar los 24 conectores y bloques desde cero.
- Etapa 2 con LLaVA-NeXT 700K: ejecutar `stage2_sft.sh` con `PROJECTOR=.../mm_projector.bin`, `LLM=Qwen/Qwen2.5-0.5B-Instruct` y `GCA_LAYERS=all` para obtener un VLM instruct.
- Ablaciones sobre datos de instrucciones: reutilizar el mismo proyector en variantes `700K`, `700K_2ep`, `OV` y `noOCR` para aislar el efecto de los datos en el rendimiento final.
- Prototipado de VLM ligero: combinado con SigLIP2-so400m y un LLM de 0.5B, el resultado es un modelo apto para entornos con restricciones de VRAM en tareas de descripcion de imagenes y VQA simple.
- Docencia y formacion: ilustrar en laboratorio como se insertan modulos de atencion cruzada con compuerta antes de cada capa sin modificar el LLM.
- Investigacion de eficiencia parametrica: analizar el coste de 24 conectores y 24 bloques frente a proyectores unicos (MLP) en terminos de parametros entrenables.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el artefacto publicado ocupa 0.6 GB. Para entrenar etapa 2 hay que sumar el LLM Qwen2.5-0.5B, el codificador SigLIP2-so400m-patch16-384 y el estado del optimizador.
- GPU recomendadas: no se especifican en la model card; el procedimiento oficial usa Apptainer con soporte `--nv` (GPU NVIDIA).
- Cabe en GPU de consumo: no confirmado; por tamano del repositorio (0.6 GB) y del LLM base es plausible, pero no hay dato oficial en la informacion disponible.
- Opciones de despliegue: no se documenta vLLM, llama.cpp, Ollama ni TGI; el flujo oficial es entrenamiento con el repositorio `hidden_evo` y contenedor Apptainer (`train.sif`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5_0.5B_LWGCall_projector_stage1 | No disponible (proyector de 0.6 GB + LLM 0.5B y SigLIP2 no incluidos) | No disponible | Sin benchmarks publicados | Apache 2.0 | HF peterwisu |
| Qwen2.5_0.5B_LWGCall_700K | Modelo completo tras etapa 2 | No disponible | No disponible | Apache 2.0 | HF peterwisu |
| Qwen2.5_0.5B_LWGCall_OV | Modelo completo tras etapa 2 (LLaVA-OneVision) | No disponible | No disponible | Apache 2.0 | HF peterwisu |
| Qwen2.5_0.5B_LWGCall_noOCR | Modelo completo tras etapa 2 sin OCR | No disponible | No disponible | Apache 2.0 | HF peterwisu |
| Qwen/Qwen2.5-0.5B-Instruct | 0.5B | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 | HF Qwen |

## Limitaciones y advertencias
- No es un modelo completo: sin Qwen2.5-0.5B-Instruct y SigLIP2-so400m-patch16-384 no se puede ejecutar inferencia.
- El estado de etapa 1 solo ha visto 558K pares imagen-texto con plantilla `plain`; no esta instruido para seguir ordenes ni conversar sobre imagenes.
- Solo se declara idioma ingles; el comportamiento en castellano no esta evaluado.
- Sesgos: heredados de LLaVA-Pretrain (BLIP-LAION-CC-SBU) y de los modelos base; no se documentan analisis de sesgo.
- Riesgo de alucinacion: no evaluado en etapa 1; los modelos base de 0.5B tienden a alucinar en tareas abiertas.
- Requisitos de version: el LLM debe ser exactamente Qwen/Qwen2.5-0.5B-Instruct, la plantilla `qwen_1_5` y `GCA_LAYERS=all`; cualquier desviacion invalida los pesos del proyector.
- Instalacion: el flujo oficial depende de Apptainer/Singularity y del repositorio `hidden_evo`; no hay instructivo para despliegue estandar con Transformers.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero el uso en produccion queda condicionado por las licencias de Qwen2.5-0.5B-Instruct y SigLIP2 (ambas Apache 2.0 segun la model card).

## Enlaces
- Hugging Face: https://huggingface.co/peterwisu/Qwen2.5_0.5B_LWGCall_projector_stage1
- Paper: https://arxiv.org/abs/2606.20077
- Pagina del proyecto: https://peterwisu.github.io/projects/hidden-evolution/
- Codigo: https://github.com/peterwisu/hidden_evo
- Coleccion de checkpoints: https://huggingface.co/collections/peterwisu/how-should-vision-enter-the-language-model
- Modelo base LLM: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Codificador visual: https://huggingface.co/google/siglip2-so400m-patch16-384
- Dataset: https://huggingface.co/datasets/liuhaotian/LLaVA-Pretrain/blob/main/blip_laion_cc_sbu_558k.json
- Checkpoint etapa 2 (700K): https://huggingface.co/peterwisu/Qwen2.5_0.5B_LWGCall_700K
- Checkpoint etapa 2 (700K, 2 epocas): https://huggingface.co/peterwisu/Qwen2.5_0.5B_LWGCall_700K_2ep
- Checkpoint etapa 2 (OneVision): https://huggingface.co/peterwisu/Qwen2.5_0.5B_LWGCall_OV
- Checkpoint etapa 2 (noOCR): https://huggingface.co/peterwisu/Qwen2.5_0.5B_LWGCall_noOCR
