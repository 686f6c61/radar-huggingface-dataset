# OswaldHe123/hy4-flash-drafter

## Resumen

`OswaldHe123/hy4-flash-drafter` es un repositorio de pesos que contiene un modulo de correccion oculta (`hidden_correction_k7.safetensors`) para el drafter DFly asociado al modelo Hy4-Flash, orientado a decodificacion especulativa en un fork de vLLM para TPU (`vllm-torchtpu`, rama `hy4-flash-v6e`). No es un modelo generativo completo: son 5 tensores en bf16 (47M parametros) que sustituyen la correccion oculta del checkpoint original del drafter para 7 borradores por paso (bloques de 8 tokens).

El autor, OswaldHe123, publica este modulo bajo licencia MIT con el objetivo de mejorar la tasa de aceptacion de borradores especulativos en hardware TPU v6e. La relevancia practica es acotada pero concreta: en validacion teacher-forced se pasa de 1,646 a 1,855 borradores aceptados por paso (+12,7%), y en servicio real sobre 8 chips TPU v6e se obtiene una ratio geomean de TPOT de 0,975 en prompts held-out, 0,960 en prompts nuevos y 0,979 en Spec-Bench, con incrementos de tokens por paso del 3-8% y salidas greedy identicas a concurrencia 1.

El repositorio ocupa 0,1 GB y no incluye el resto del drafter ni el modelo objetivo: debe combinarse con el checkpoint base del drafter DFly de Hy4-Flash y con el fork de vLLM indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modulo de correccion oculta (gate_proj, up_proj, down_proj, hidden_norm, embed_norm) para drafter DFly de decodificacion especulativa |
| Parametros totales | 47M (solo el modulo de correccion; el drafter completo no se distribuye aqui) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (formato de los tensores publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`hidden_correction_k7.safetensors`) |

## Arquitectura y entrenamiento

El artefacto no es un transformer completo, sino el subconjunto de capas de correccion oculta de un drafter DFly (metodo de decodificacion especulativa) configurado para K7, es decir, 7 tokens borrador por paso y bloques de 8 tokens. Los cinco tensores publicados (`model.dfly_layers.hidden_correction.{gate_proj,up_proj,down_proj,hidden_norm,embed_norm}.weight`) se cargan en lugar de los del checkpoint original mediante la variable de entorno `TPU_HY4_DFLY_WEIGHTS`, manteniendo el resto del drafter sin cambios.

El entrenamiento se limita a la correccion oculta. El drafter sirvio K7 sobre prompts de entrenamiento disjuntos de todos los conjuntos de evaluacion y se volcaron los estados de slot por fila borrador (2,09M filas). Sobre esos datos se reentreno la correccion durante 1 epoca con learning rate 1,5e-4, en JAX sobre un unico chip TPU v6e. No se documenta composicion del dataset, numero de tokens de texto ni si hubo RLHF o DPO.

## Capacidades

- Generacion de borradores especulativos para acelerar la decodificacion del modelo objetivo Hy4-Flash en el fork `vllm-torchtpu` (rama `hy4-flash-v6e`).
- Sustitucion en caliente de la correccion oculta del drafter mediante `TPU_HY4_DFLY_WEIGHTS`, sin reentrenar el resto del drafter.
- Soporte de configuracion `--speculative-config '{"method": "dfly", "num_speculative_tokens": 7}'` y de las variables `TPU_HY4_DFLY_SKIP_DRAFTS=1` y `TPU_HY4_DFLY_SKIP_BELOW=0`.
- Preservacion de salidas greedy identicas a las del checkpoint original a concurrencia 1 en todos los prompts evaluados.
- No dispone de capacidades propias de generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni multilingues: es un modulo auxiliar de inferencia.

## Casos de uso

- Aceleracion de inferencia en produccion sobre TPU: desplegar Hy4-Flash con decodificacion especulativa DFly en un cluster TPU v6e y cargar este modulo para reducir el TPOT entre un 2,1% y un 4% segun el conjunto de prompts, sin cambiar el modelo objetivo ni el pipeline de servicio.
- Servicio de chat de baja latencia en TP8 + EP: con concurrencia 1 y 8, la ratio geomean de TPOT de 0,975 en held-out y 0,979 en Spec-Bench se traduce en respuestas mas rapidas por token en cargas interactivas.
- Evaluacion comparativa de drafters: usar el modulo como variante A/B frente a la correccion original del checkpoint en Spec-Bench y en prompts propios, midiendo tokens aceptados por paso (1,855 frente a 1,646 en teacher-forced).
- Integracion en pipelines de vLLM personalizados: equipos que ya mantienen el fork `vllm-torchtpu` pueden incorporar los tensores via variable de entorno sin recompilar ni modificar el codigo del servidor.
- Investigacion sobre decodificacion especulativa: el modulo sirve como punto de partida para reproducir el reentrenamiento de la correccion oculta sobre estados de slot volcados (2,09M filas, 1 epoca, lr 1,5e-4, JAX en TPU v6e).
- Optimizacion de coste por token en inferencia TPU: al aumentar los tokens aceptados por paso un 3-8%, se reduce el numero de pasos de verificacion necesarios para la misma longitud de salida, con impacto directo en el coste de chip-tiempo.
- Validacion de regresiones: comprobar que las salidas greedy a concurrencia 1 permanecen identicas tras sustituir la correccion, como test de no regresion en despliegues.

## Benchmarks y rendimiento

| Metrica | Correccion original | Correccion K7 | Variacion |
|---|---|---|---|
| Borradores aceptados por paso (validacion, teacher-forced) | 1,646 | 1,855 | +12,7% |
| Ratio geomean TPOT, prompts held-out (8 TPU v6e, TP8 + EP) | 1,000 (referencia) | 0,975 | -2,5% |
| Ratio geomean TPOT, prompts nuevos | 1,000 (referencia) | 0,960 | -4,0% |
| Ratio geomean TPOT, Spec-Bench (concurrencia 1 y 8) | 1,000 (referencia) | 0,979 | -2,1% |
| Tokens por paso | Referencia | +3-8% | - |
| Salidas greedy a concurrencia 1 | Referencia | Identicas en todos los prompts | - |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el artefacto es un modulo auxiliar de decodificacion especulativa y no un modelo evaluable de forma independiente.

## Requisitos de hardware

- VRAM/HRAM estimada para inferencia: 47M parametros en bf16 equivalen a unos 94 MB de pesos; el repositorio completo ocupa 0,1 GB. El requisito real lo marca el modelo objetivo Hy4-Flash y el drafter completo, no este modulo.
- GPU/TPU recomendadas: el autor reporta despliegue en 8 chips TPU v6e con TP8 + EP; el entrenamiento se realizo en un unico chip TPU v6e.
- Compatibilidad con GPU consumer: no disponible. El flujo documentado depende del fork `vllm-torchtpu` y de variables de entorno especificas de TPU, por lo que no se documenta soporte en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: vLLM mediante el fork `vllm-torchtpu` (rama `hy4-flash-v6e`) con `--speculative-config '{"method": "dfly", "num_speculative_tokens": 7}'`. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: ratio geomean de TPOT de 0,975 (held-out), 0,960 (prompts nuevos) y 0,979 (Spec-Bench) frente al checkpoint original en el mismo build; no se publican valores absolutos de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| hy4-flash-drafter (hidden_correction_k7) | Modulo de correccion oculta para drafter DFly | 47M (modulo) | No disponible | 1,855 borradores aceptados/paso; ratio TPOT 0,960-0,979 | MIT | Hugging Face, repo de 0,1 GB |
| Correccion oculta del checkpoint Hy4-Flash DFly | Modulo de correccion oculta para drafter DFly | No disponible | No disponible | 1,646 borradores aceptados/paso (referencia) | No disponible | Incluida en el checkpoint del drafter |
| Otros drafters de decodificacion especulativa (EAGLE, Medusa, DFly genericos) | Drafters o cabezas especulativas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos publicados de otros drafters comparables en la informacion proporcionada, por lo que la comparativa se limita a la variante original del mismo drafter.

## Limitaciones y advertencias

- El repositorio solo contiene el modulo de correccion oculta: no es utilizable de forma autonoma y requiere el checkpoint del drafter DFly de Hy4-Flash y el fork `vllm-torchtpu` en la rama `hy4-flash-v6e`.
- Las mejoras de rendimiento son modestas (ratio TPOT de 0,960 a 0,979, es decir, entre un 2,1% y un 4,0% de reduccion) y estan medidas en un entorno concreto de 8 TPU v6e con TP8 + EP; no hay garantia de que se trasladen a otras configuraciones de hardware o de paralelismo.
- No se documentan datos sobre sesgos, riesgo de alucinacion ni comportamiento multilingue, al no ser un modelo generativo autonomo.
- No se especifica la longitud de contexto soportada ni el numero de tokens de entrenamiento; el entrenamiento se limita a 1 epoca sobre 2,09M filas de estados de slot.
- La licencia MIT cubre los pesos publicados, pero el uso en produccion depende tambien de las licencias del checkpoint base del drafter y del modelo Hy4-Flash, que no se detallan en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado y actualizado el mismo dia (23 de diciembre de 2026), por lo que no existe validacion externa de la comunidad.
- La integracion requiere variables de entorno especificas (`TPU_HY4_DFLY_SKIP_DRAFTS`, `TPU_HY4_DFLY_SKIP_BELOW`, `TPU_HY4_DFLY_WEIGHTS`) y un fork concreto de vLLM, lo que limita la portabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/OswaldHe123/hy4-flash-drafter
- Fork de vLLM para TPU (rama `hy4-flash-v6e`): no disponible como enlace directo en la informacion proporcionada
- Paper o blog del metodo DFly: no disponible
- Repositorio o demo adicional: no disponible
