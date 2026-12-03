# shisuiki/Inkling-2-Mini-DFly2

## Resumen

Inkling-2-Mini-DFly2 es un artefacto auxiliar para decodificacion especulativa sobre el modelo base `thinkingmachines/Inkling-2-Mini`, publicado por el usuario `shisuiki` en Hugging Face. No es un modelo generativo autonomo: es un drafter de 3 capas (320,37 M de parametros) que predice tokens candidatos para que el modelo objetivo los verifique en bloque, acelerando la inferencia sin alterar la distribucion de salida. Se distribuye junto con pesos densos FP8 cuantizados offline para el modelo base.

El componente diferencial es su diseno `DFly2-KV`, que opera con cero cache KV propia: lee directamente la KV del epilogue del modelo objetivo en las capas `L20 (SWA)`, `L23 (Global)` y `L22 (SWA)`, eliminando las 3 capas de cache KV del drafter nativo `DSpark7`. El autor reporta una mejora de aceptacion de `+0.595` tokens por paso a temperatura 0,0 y `+0.494` a 0,6 frente al drafter nativo, con `γ = 7`.

El paquete esta orientado al stack `honeycomb` (`packages/inkling-v100` sobre `1Cat-vLLM`) y a GPUs Volta (V100), un nicho poco cubierto por los frameworks de serving actuales. Su relevancia es practica: permite servir el modelo base con mayor throughput y mas KV cache disponible para contexto largo en hardware antiguo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa: 3 capas block-parallel (1 global + 2 SWA-1024 local) + `AttentiveCorrection` secuencial SWA-1024 |
| Parametros totales | 320.368.336 (drafter `DFly2-KV`, BF16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible para el drafter; el modelo base se sirve hasta `max_len=131K` segun la model card |
| Tipos de cuantizacion | FP8 E4M3FN per-channel `absmax` (pesos densos offline); FP8 KV; `TurboQuant K6V4`; `TS-QJL2(K6V4)`; `W4` draft-only en `lm_head` (cuantizado on-load) |
| Idiomas soportados | no disponible |
| Licencia | other (sujeta a la licencia upstream de `thinkingmachines/Inkling-2-Mini`) |
| Formato de pesos | safetensors (BF16 para el drafter; FP8 para `fp8_dense/`) |

## Arquitectura y entrenamiento

El drafter combina un bloque paralelo de 3 capas (`block_size=8`, `γ=7`) con una capa de correccion atencional secuencial sobre ventana SWA de 1024 tokens. La innovacion central es la lectura directa de la KV del modelo objetivo desde el epilogue de las capas 20, 22 y 23, lo que reduce a cero el estado KV y el estado convolucional del drafter. Comparte `embed_tokens` y `lm_head` con el modelo base, por lo que no los duplica en `model.safetensors`.

El entrenamiento cubre 2,005 B tokens: 1,002 B off-policy y 1,003 B on-policy, con `lr=5e-4` en la fase previa al cooldown. La continuacion on-policy desde el step 478 hasta el 956 uso el corpus publico `hedgedhog/Inkling-2-Mini-OnPolicy-500M` (46.815 trayectorias generadas por el propio modelo base). El checkpoint publicado corresponde al step 956. Los pesos densos FP8 se cuantizaron offline con `absmax` por canal, con una divergencia KL de 0,0038 frente a un oraculo FP32 de 48 visitas.

## Capacidades

- Aceleracion de inferencia mediante decodificacion especulativa con `γ = 7` y `max τ = 8.0`.
- Prediccion de tokens candidatos en bloque (`block_size=8`) con correccion atencional secuencial.
- Operacion con cero cache KV de drafter, liberando hasta 1,32 M de KV FP8 en GPU (1,75 M–2,61 M con `TurboQuant K6V4` / `+ELR`; 2,59 M–3,42 M con `TS-QJL2(K6V4)` / `+ELR` en 4× V100-16GB).
- Compatibilidad con FP8 KV y `RingAPC` (1,32 M de KV servida a `max_len=131K`, `C=32`).
- Soporte de contexto largo verificado: 36/36 en RULER a 80K segun la model card.
- No genera texto de forma autonoma ni soporta tool calling, agentes o vision por si mismo; hereda las capacidades del modelo base a traves del proceso de verificacion.

## Casos de uso

- Serving de alto throughput en hardware Volta: desplegar `Inkling-2-Mini` en 4× V100-16GB con `honeycomb` y `DFly2-KV` para obtener 1.826–1.943 tok/s con `C=32`, un escenario donde la mayoria de frameworks no ofrece soporte.
- Recuperacion de memoria KV para contexto largo: al eliminar las 3 capas de cache del drafter nativo, se liberan hasta 1,32 M de entradas KV FP8, lo que permite atender conversaciones de hasta 131K tokens sin degradar el batch.
- Reduccion de latencia en generacion interactiva: con `T=0.0` la aceptacion media sube de 3,050 a 3,645 tokens por paso, lo que se traduce directamente en menos pasos de verificacion y menor tiempo hasta el primer token completo en respuestas largas.
- Evaluacion comparativa de drafters: el repo incluye informes (`eval_i2m_onpolicy_step956.json`, `eval_i2m_onpolicy_step720.json`, `eval_i2m_pilot_report.json`) que permiten reproducir la comparacion head-to-head contra `DSpark7` en prompts held-out.
- Despliegue con cuantizacion agresiva de KV: activar `TurboQuant K6V4` o `TS-QJL2(K6V4)` con `ELR` para multiplicar la KV disponible por 1,3x–2,6x manteniendo 36/36 en RULER a 80K.
- Investigacion sobre decodificacion especulativa zero-KV: los modulos de referencia en PyTorch (`reference_model.py`, `reference_kernels.py`) permiten estudiar la lectura de KV del epilogue del target sin depender del runtime de produccion.
- Integracion en pipelines de inferencia existentes con vLLM: el tag `vllm` y el paquete `1Cat-vLLM` indican que el drafter esta pensado para enchufarse en un servidor vLLM modificado, no para uso standalone.

## Benchmarks y rendimiento

Aceptacion de decodificacion especulativa frente al drafter nativo `DSpark7`, en prompts held-out identicos (`eval_i2m_onpolicy_step956.json`), `γ = 7`, `max τ = 8.0`:

| Drafter | Overall (T=0.0) | Overall (T=0.6) | long_12_30k (T=0.0) | long_12_30k (T=0.6) | KV de contexto del drafter |
|---|---:|---:|---:|---:|---:|
| Nativo `DSpark7` (baseline) | 3,050 | 3,228 | 3,871 | 3,729 | 3 capas |
| `DFly2-KV` (step 956, on-policy) | 3,645 (+0,595) | 3,722 (+0,494) | 4,486 (+0,615) | 4,549 (+0,820) | 0 B |

Calidad de la cuantizacion FP8 densa: KLD de 0,0038 frente al oraculo FP32 de 48 visitas. Cobertura de contexto largo: 36/36 en RULER a 80K. No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el artefacto no es un modelo generativo evaluable de forma independiente.

## Requisitos de hardware

- VRAM del drafter: 641 MB en BF16 para `model.safetensors`; 1,14 GB adicionales para los pesos densos FP8 del target.
- GPU de referencia en la model card: 4× V100-SXM2-16GB, con el paquete `inkling-v100` de `honeycomb`.
- Cabe en GPU consumer: no confirmado en la informacion disponible; el stack documentado esta orientado a Volta y al serving multi-GPU del modelo base completo.
- Despliegue: `honeycomb` (`packages/inkling-v100/tools/serve_inkling.sh`) sobre `1Cat-vLLM`. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Throughput reportado: 1.826–1.943 tok/s con `C=32` y `max_len=131K` en la configuracion de 4× V100-16GB.
- Variables de entorno relevantes: `DFLY2_DIR`, `INKLING_FP8_DENSE_PATH`, `INKLING_K6V4`, `INKLING_TS_QJL2`, `INKLING_TS_TOP_FRAC`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Aceptacion (T=0.0) | KV del drafter | Licencia |
|---|---|---:|---|---:|---:|---|
| `DFly2-KV` (este) | Drafter especulativo | 320,37 M | no disponible (target a 131K) | 3,645 | 0 B | other |
| `DSpark7` (nativo de Inkling-2-Mini) | Drafter especulativo | no disponible | no disponible | 3,050 | 3 capas | other |
| Drafters EAGLE / Medusa genericos | Drafter especulativo | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa solo es posible contra `DSpark7`, el unico drafter con el que el autor publica una evaluacion head-to-head en prompts identicos. No se dispone de datos para comparar con drafters de otros ecosistemas.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere `thinkingmachines/Inkling-2-Mini` como modelo objetivo y el runtime `honeycomb` / `1Cat-vLLM`; no funciona con vLLM estandar ni con llama.cpp.
- Dependencia fuerte de hardware: el stack documentado apunta a V100 y a configuraciones multi-GPU; el comportamiento en Ampere, Hopper o GPUs consumer no esta documentado.
- Licencia `other` sujeta a los terminos upstream de `thinkingmachines/Inkling-2-Mini`; el autor exige cumplir esa licencia y no aclara condiciones propias de uso comercial.
- Idiomas soportados no declarados en la model card; las capacidades linguisticas dependen integramente del modelo base.
- Riesgo de alucinacion y sesgos: no evaluables de forma independiente en este artefacto; heredados del target.
- La aceptacion reportada proviene de un unico checkpoint (step 956) y de un conjunto de prompts held-out del propio autor; no hay validacion externa independiente.
- El comando de descarga de la model card referencia `shisuiki/Inkling-2-Mini-GLA-g4-DFly2`, distinto del ID del repo (`shisuiki/Inkling-2-Mini-DFly2`); conviene verificar la ruta antes de automatizar el despliegue.
- El repo tiene 47 descargas y 3 likes en el momento de la consulta, lo que indica adopcion muy temprana y poca validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shisuiki/Inkling-2-Mini-DFly2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime Honeycomb: https://github.com/shisuiki/honeycomb
- Dataset on-policy: https://huggingface.co/datasets/hedgedhog/Inkling-2-Mini-OnPolicy-500M
