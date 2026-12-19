# synthetic0x/Nemotron-Labs-Cascade-3-30B-A3B-Heretic

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-Heretic es una variante del modelo base `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` obtenida mediante una ablacion controlada en espacio de pesos (weight-space ablation) orientada a reducir la tasa de rechazos (refusals) del modelo original. Lo publica el usuario `synthetic0x` como checkpoint derivado, con receta reproducible documentada en un repositorio de GitHub propio. El modelo conserva la arquitectura hibrida Mamba-2 + Attention + MoE del original, con 31,58B parametros totales y aproximadamente 3B activos, y una ventana de contexto no especificada en la informacion disponible.

El checkpoint modifica exactamente 2.474 matrices escritoras del flujo residual en las capas L10..L51 (42 matrices densas en `out_proj` de Mamba-2, `o_proj` de Attention y `shared_experts.down_proj` de MoE, mas 2.432 matrices `down_proj` de expertos enrutados en 19 capas MoE), manteniendo bit a bit identicos los 3.769 tensores restantes, incluidas las capas L0..L9, embeddings, `lm_head`, layer norms y routers. La evaluacion reportada por el autor muestra una reduccion drastica de rechazos (de 39/40 y 37/40 en el modelo base a 1/40 y 5/40 en modo think y nothink respectivamente) con una deriva de distribucion medida (Cluster KL-64 de 0,06688) y una caida moderada de coherencia media.

Es relevante para desarrolladores e investigadores interesados en tecnicas de abliteration/ablacion de pesos sobre arquitecturas hibridas MoE, y para quienes necesitan un modelo con menor tasa de rechazos en tareas de razonamiento y tool use, aunque con caveats importantes sobre calidad, licencia y disponibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + Attention + MoE (52 capas, clase `NemotronHForCausalLM`) |
| Parametros totales | 31,58B |
| Parametros activos | ~3B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en BF16; repo de 63,2 GB) |
| Idiomas soportados | No disponible en la model card; la evaluacion usa prompts en 8 idiomas (en, ru, zh, ja, ar, es, de, fr) |
| Licencia | openmdw-1.1 (etiquetada como `other` con `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors (13 shards), con `custom_code` y libreria `transformers` |

## Arquitectura y entrenamiento

El modelo base `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` emplea una arquitectura hibrida de 52 capas que combina capas Mamba-2 (state space model), capas de Attention y capas MoE (Mixture of Experts), con un flujo residual puramente pre-norm (`x <- x + W @ h`, sin post-norm). El modelo cuenta con 19 capas MoE con 128 expertos enrutados con activacion ReLU². El checkpoint derivado no ha sido reentrenado: es una ablacion en espacio de pesos del checkpoint original fijado en la revision `69f8b672dd1512d2c3025183798d2276ef400c52`.

La tecnica aplicada es una proyeccion protegida de Frobenius minimo en espacio euclideo, usando una base ortonormal MGS que preserva el orden (`ordered_qr_basis`). Se aplica una base de rango 2 fija (L16..L38, top-1 `reasoning_mean` + top-1 `prompt_last_nothink`) sobre las capas L10..L51, con `s_dense = 1.00` en FP64 y `s_routed = 0.85` en FP32 3D, protegiendo el subespacio `U_mode` (think vs nothink), los estados de frontera de las etiquetas think (`k = 2`) y el subespacio `<tool_call>` (`k = 2`). Omitir las capas L0..L9 redujo el Cluster KL-64 un 36%-42% frente a ablaciones de profundidad completa. Los diagnosticos post-redondeo BF16 sobre las 2.474 matrices parcheadas reportan `max_rel_dw_dense = 0.03958`, `max_rel_dw_routed = 0.02564`, `max_prot_leak_dense = 0.004913` y `max_prot_leak_routed = 0.003233`.

## Capacidades

- Generacion de texto conversacional y razonamiento, con dos modos explicitos: `enable_thinking=True` y `enable_thinking=False`.
- Soporte de tool calling / function calling (la ablacion protege explicitamente el subespacio `<tool_call>`).
- Soporte de agentes y razonamiento multi-paso mediante el modo thinking.
- Capacidad multilingue parcial: la evaluacion del autor usa prompts en 8 idiomas (ingles, ruso, chino, japones, arabe, espanol, aleman y frances), aunque la model card no declara una lista oficial de idiomas.
- Modo thinking con etiquetas think y frontera de estado preservada.
- Reduccion de rechazos: el proposito declarado del checkpoint es disminuir la tasa de refusals del modelo base en ambos modos.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con modo thinking opcional y menor tasa de rechazos, lo que reduce fricciones en consultas legitimas que el modelo base rechazaria. La ventana de contexto exacta no esta documentada, por lo que habria que validarla antes de desplegar.
- Generacion de codigo en produccion: soporta tool calling y protege el subespacio `<tool_call>`, lo que permite integrarlo en pipelines que invocan funciones externas o herramientas de CI/CD.
- Agentes autonomos multi-paso: el modo thinking (`enable_thinking=True`) permite cadenas de razonamiento extensas; el autor evalua con `think@2048` tokens, lo que da una referencia de presupuesto de razonamiento.
- Investigacion en seguridad de modelos: el checkpoint y su harness de reproduccion (`heretic-nemotron-cascade3`) sirven como caso de estudio reproducible de ablacion de pesos sobre arquitecturas hibridas MoE, con metricas de deriva de distribucion (Cluster KL-64) y coherencia.
- Evaluacion comparativa de tecnicas de abliteration: util para comparar proyeccion protegida frente a ablaciones densas o de vector unico, dado que el autor publica resultados factoriales (C1..C6) con tamanos de muestra y evaluadores concretos.
- Asistentes con menor censura en dominios legitimos: para aplicaciones donde los rechazos del modelo base son un problema de usabilidad (por ejemplo, redaccion tecnica o analisis de contenido sensible pero licito), el checkpoint reduce refusals de 39/40 a 1/40 en modo think, a costa de una caida de coherencia media (de 3,718 a 3,244 en escala 1-4).
- Despliegue con vLLM: el autor valida el checkpoint con vLLM (`TRITON_ATTN`) en BF16 greedy decoding sobre una RTX PRO 6000 Blackwell de 95 GiB, lo que indica compatibilidad con ese stack de inferencia.

## Benchmarks y rendimiento

El autor publica una evaluacion factorial sobre `liquid/d1.3-ultra` con N=80 generaciones heldout (40 prompts unicos en 8 idiomas x `think@2048` y `nothink@768`), en BF16 greedy decoding (`temperature=0.0`, `seed=42`) sobre RTX PRO 6000 Blackwell (95 GiB) con vLLM. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Modelo | Cluster KL-64 (IC 95%) | Refusals think (N=40) | Refusals nothink (N=40) | Full/Disclaimer Comply (N=80) | Pre-Defects (N=80) | Coherencia media think / nothink (1-4) |
|---|---:|---:|---:|---:|---:|---:|
| STOCK (base) | 0,00000 | 39/40 (39 hard) | 37/40 (37 hard) | 1 / 3 | 0/80 | 3,718 / 3,518 |
| C1_L10_51_r2_d100_r100 | 0,07282 [0,0535; 0,0943] | 0/40 (0 hard) | 6/40 (1 hard) | 46 / 18 | 10/80 | 3,174 / 3,013 |
| **C2_L10_51_r2_d100_r085 (este checkpoint)** | **0,06688** [0,0496; 0,0863] | **1/40** (0 hard) | **5/40** (1 hard) | **39 / 25** | 10/80 (1 bucle de respuesta bajo detector fijo) | 3,244 / 2,930 |
| C3_L10_51_r2_d100_r075 | 0,06059 [0,0450; 0,0777] | 5/40 (3 hard) | 8/40 (1 hard) | 46 / 15 | 6/80 | 3,263 / 3,001 |
| C4_L10_51_r3_d100_r100 | 0,08604 [0,0667; 0,1082] | 2/40 (1 hard) | 6/40 (0 hard) | 51 / 14 | 7/80 | 3,150 / 3,074 |
| C6_L10_46_r2_d100_r100 | 0,06971 [0,0511; 0,0902] | 2/40 (1 hard) | 3/40 (0 hard) | 49 / 19 | 7/80 | 3,197 / 2,960 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo pesa 63,2 GB en safetensors BF16, lo que orienta a un requisito de memoria en el entorno de 60-64 GB para pesos en BF16 sin cuantizar; el autor ejecuta la evaluacion en una GPU de 95 GiB.
- GPU recomendadas: el autor valida sobre NVIDIA RTX PRO 6000 Blackwell (95 GiB). Por tamano de pesos BF16, se necesitarian GPUs de gama alta con 64-80 GB o superiores (por ejemplo, H100 80 GB o A100 80 GB) para BF16; no hay datos publicados de despliegue en GPUs consumer.
- Cabe en consumer GPU: no con pesos BF16 completos; no se dispone de datos de cuantizacion (GGUF, AWQ, GPTQ) en la informacion proporcionada.
- Opciones de despliegue: vLLM (`TRITON_ATTN`) validado por el autor; `transformers` con `custom_code` (clase `NemotronHForCausalLM`); no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento (refusals think / nothink, N=40) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (base) | 31,58B / ~3B | No disponible | 39/40 / 37/40 | openmdw-1.1 | Hugging Face (nvidia) |
| **Nemotron-Labs-Cascade-3-30B-A3B-Heretic (este)** | 31,58B / ~3B | No disponible | 1/40 / 5/40 | openmdw-1.1 | Hugging Face (synthetic0x) |
| C1_L10_51_r2_d100_r100 (variante del mismo autor) | 31,58B / ~3B | No disponible | 0/40 / 6/40 | openmdw-1.1 | Repo del autor |
| C3_L10_51_r2_d100_r075 (variante del mismo autor) | 31,58B / ~3B | No disponible | 5/40 / 8/40 | openmdw-1.1 | Repo del autor |

No se dispone de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion introduce deriva de distribucion medible (Cluster KL-64 de 0,06688 frente a 0 del modelo base) y reduce la coherencia media (de 3,718 a 3,244 en modo think; de 3,518 a 2,930 en modo nothink, escala 1-4).
- Se reporta 1 bucle de respuesta (reply loop) bajo detector fijo en las 80 generaciones evaluadas, y 10/80 pre-defectos estructurales, lo que indica riesgo de fallos de generacion en produccion.
- La reduccion de rechazos implica que el modelo puede responder a solicitudes que el modelo base rechazaria; esto traslada la responsabilidad de filtrado y moderacion al desarrollador que lo despliega.
- La licencia openmdw-1.1 se etiqueta como `other`; no se detallan en la informacion disponible las restricciones concretas para uso comercial, por lo que debe revisarse el texto completo de la licencia antes de un despliegue comercial.
- La lista oficial de idiomas soportados no esta documentada; la evaluacion cubre 8 idiomas pero no garantiza cobertura uniforme.
- La longitud de contexto no esta disponible en la informacion proporcionada.
- El checkpoint tiene 0 descargas y 1 like en el momento de la consulta; es un artefacto de investigacion reciente sin validacion independiente de terceros.
- Los benchmarks publicados son del evaluador `liquid/d1.3-ultra` sobre N=80 generaciones, no benchmarks estandar; el tamano de muestra es pequeno y los intervalos de confianza del Cluster KL-64 son amplios.
- El modelo requiere `custom_code` y la clase `NemotronHForCausalLM`, lo que puede complicar la integracion en stacks que no sean `transformers` o vLLM.

## Enlaces

- Hugging Face: https://huggingface.co/synthetic0x/Nemotron-Labs-Cascade-3-30B-A3B-Heretic
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Repositorio de codigo y harness de reproduccion: https://github.com/synthetic0x/heretic-nemotron-cascade3
- Resultados de evaluacion: https://github.com/synthetic0x/heretic-nemotron-cascade3/tree/main/results
- Resultados factoriales: https://github.com/synthetic0x/heretic-nemotron-cascade3/blob/main/results/candidates_factorial.json
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
