# xdannys9/Qwen4-35B-A3B-looped-pi-adapted

## Resumen

Qwen4-35B-A3B-looped-pi-adapted es un adaptador de recurrencia (looped adapter) publicado por el usuario xdannys9 sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parametros totales y 3.000 millones activos. El adaptador introduce un mecanismo de "recurrencia entre pasadas" que reutiliza las capas del modelo base varias veces durante la generacion, incrementando el numero efectivo de capas virtuales (hasta 88 con T=4) sin anadir pesos completos: solo 16,25 millones de parametros entrenables, de los cuales 12,81 millones corresponden a los puentes de recurrencia y 3,44 millones a una LoRA Pi QSA de rango 32 aplicada solo en la pasada final.

El modelo esta especializado en tareas de agente de codificacion multironda para el harness @earendil-works/pi-coding-agent, mediante una fase de especializacion supervisada (Stage 1A) seguida de RLVR con GSPO y contraste de profundidad a T=3. La relevancia actual radica en que demuestra una via de bajo coste (63 MB de checkpoint conjunto) para mejorar el rendimiento de un MoE grande en tareas de resolucion de issues de repositorios reales, con perfiles de servicio listos para vLLM y MLX en Apple Silicon.

El resultado es honesto y modesto: en el split de seleccion external_dev_24 mejora del 41,7% al 50,0% de tareas resueltas, pero en el holdout intacto external_gate_16 no hay mejora (37,5% en ambos) y en el examen final DeepSWE-113 ambos modelos resuelven 3 de 107 tareas. Es, por tanto, un experimento de investigacion reproducible mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con adaptador de recurrencia entre pasadas (looped transformer) sobre Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (modelo base) + 16.252.928 (adaptador entrenable) |
| Parametros activos | 3.000 millones (modelo base MoE); adaptador: 12,81 M puentes + 3,44 M LoRA Pi QSA |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (perfil de servicio vLLM sobre Qwen4-35B-A3B-FP8); MLX con preset unsloth-dynamic; no se detallan otros formatos |
| Idiomas soportados | no disponible (la evaluacion incluye repos "multi-language" pero no se enumeran idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint unificado qwen4_loop_pi_v2), PEFT LoRA, sidecars MLX, Cooler Packs sushi |

## Arquitectura y entrenamiento

El adaptador implementa un esquema de recurrencia "Open-Channel v4.2-Pi" que conecta las salidas de una pasada con las entradas de la siguiente mediante puentes de rango r=128 con normalizacion RMS (delta_rms_match, rms_match) y condicionamiento suave por pasada. Los LoRA de bucle Core/Coda se mantienen a cero, de modo que la recurrencia se concentra en los puentes entre pasadas. Con T=4 el modelo base de 40 capas se recorre cuatro veces, generando 88 capas virtuales; con T=3, 72 capas; con T=2, 56 capas. Sobre la pasada final se aplica una LoRA Pi QSA de rango 32 (3,44 M parametros) especifica para el harness pi-coding-agent.

El entrenamiento consta de dos etapas: Stage 1A de especializacion supervisada multironda en codificacion, seguida de RLVR on-policy con GSPO y contraste de profundidad a T=3. El checkpoint final seleccionado es LP_u01_t4 (T=4, omega=0.0). El trabajo se apoya en el codigo MIT de jasontitus/loopedqwen y en el modelo sliderforthewin/Looped-Qwen4-35B-A3B. El repositorio incluye manifiesto SHA256 y un registro de aprendizaje cronologico con entrenamientos, callejones sin salida y conclusiones.

## Capacidades

- Generacion de codigo y resolucion de issues en repositorios reales multilingues (evaluado sobre external_dev_24, external_gate_16 y DeepSWE-113).
- Razonamiento multi-paso con agente de codificacion (pi-coding-agent), incluyendo edicion de ficheros y escritura de parches.
- Tool calling y function calling mediante los parsers qwen4 de vLLM (--enable-auto-tool-choice, --tool-call-parser qwen4).
- Modo de razonamiento con etiquetas think gestionado por --reasoning-parser qwen4.
- Recurrencia configurable en tiempo de servicio (T=2, T=3, T=4) mediante perfiles JSON, permitiendo intercambiar latencia por profundidad efectiva.
- Despliegue en Apple Silicon via MLX con sidecars pre-plegados y preset unsloth-dynamic.
- Capacidades multilingues: no documentadas explicitamente; la evaluacion incluye repos multi-language pero no se enumeran idiomas soportados.

## Casos de uso

- Resolucion automatizada de issues en repositorios: el agente recibe un issue y un checkout del repo, planifica, edita ficheros y valida; el adaptador esta entrenado especificamente para este bucle con el harness pi-coding-agent.
- Integracion en pipelines de CI para parcheo de bugs: el modelo puede generar parches de mayor tamano (+32% en DeepSWE-113, 18,4 KB frente a 14,0 KB) en menos turnos (54,0 frente a 55,3), lo que encaja en flujos de revision automatica.
- Servicio en Mac de desarrollo con Apple Silicon: los sidecars MLX de 30 MB permiten servir el modelo en maquinas de 32-128 GB sin GPU NVIDIA, util para prototipado local.
- Servicio en GPU NVIDIA con vLLM: el perfil profile_t4.json y la extension LoopedWorkerExtension permiten desplegar el modelo con tool calling y reasoning parser activados.
- Experimentacion academica sobre looped transformers: el checkpoint conjunto y los perfiles T=2/T=3/T=4 permiten reproducir la ablacion causal de 7 brazos sobre el mismo modelo base.
- Evaluacion comparativa de estrategias de adaptacion (Pi-only, loop-only, joint RLVR): util para investigadores que quieran medir el efecto aislado de cada componente.
- Generacion de parches en tareas de refactorizacion y correccion de errores en TypeScript/Python (los 3 casos resueltos en DeepSWE-113 son de httpx, returns y ts-pattern).

## Benchmarks y rendimiento

Resultados de la ablacion causal controlada de 7 brazos sobre external_dev_24 (24 repos no vistos, effort=off, seed=42):

| Brazo | Capas virtuales | Carry entre pasadas | LoRA Pi | Resueltas | % | Turnos medios | Tokens medios |
|---|---:|---|---:|---:|---:|---:|---:|
| Stock Qwen4-35B-A3B (T=1) | 40 | No | No | 10/24 | 41,7% | 45,2 | 5.991 |
| Pi-only (T=1, loop OFF) | 40 | No | Si | 10/24 | 41,7% | 45,4 | 6.599 |
| Pre-RL Loop-only (Stage 1A, T=4) | 88 | Si | No | 8/24 | 33,3% | 48,1 | 6.205 |
| Control de causalidad (anchor_only, T=4) | 88 | Bloqueado | Si | 10/24 | 41,7% | 49,7 | 6.845 |
| Joint RLVR + Pi (T=3) | 72 | Si | Si | 7/24 | 29,2% | 48,8 | 6.079 |
| Joint RLVR + Pi (LP_u01_t4, T=4) | 88 | Si | Si | 12/24 | 50,0% | 42,0 | 5.778 |
| Joint RLVR + Pi (T=5) | 104 | Si | Si | 10/24 | 41,7% | 45,9 | 6.160 |

Holdouts intactos y examen final:

| Split | N valido | Stock Qwen4 (T=1) | LP_u01_t4 (T=4) | Delta | IC bootstrap 95% | McNemar p |
|---|---:|---:|---:|---:|---:|---:|
| external_dev_24 (seleccion) | 24/24 | 10/24 (41,67%) | 12/24 (50,00%) | +8,33 pp | [-16,67, +29,17] pp | 0,7266 |
| external_gate_16 (intacto) | 16/16 | 6/16 (37,50%) | 6/16 (37,50%) | +0,00 pp | [-25,00, +25,00] pp | 1,0000 |
| External-40 combinado | 40/40 | 16/40 (40,00%) | 18/40 (45,00%) | +5,00 pp | [-12,50, +22,50] pp | 0,7744 |
| DeepSWE-113 (examen final) | 107/113 | 3/107 (2,80%) | 3/107 (2,80%) | +0,00 pp | [-4,63, +4,55] pp | 1,0000 |

En DeepSWE-113 ambos modelos resuelven 3 tareas completamente disjuntas; LP_u01_t4 escribe parches un 32% mayores en menos turnos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es un MoE de 35B con 3B activos, y el perfil vLLM recomendado usa Qwen4-35B-A3B-FP8, lo que sugiere despliegue en GPU con suficiente memoria para FP8 (no cuantificada en la informacion).
- GPU recomendadas: no especificadas; el quickstart de vLLM apunta a NVIDIA con FP8 y cudagraph FULL_DECODE_ONLY. A100 y H100 son opciones plausibles pero no confirmadas.
- Apple Silicon: soportado explicitamente en Macs de 32-128 GB mediante MLX y el preset unsloth-dynamic, con sidecars de 30 MB.
- Cabe en consumer GPU: no confirmado; el tamano del modelo base (35B) hace improbable su ajuste en GPUs de consumo sin cuantizacion agresiva, dato no aportado.
- Opciones de despliegue: vLLM con vllm_qwen4_loop (worker extension y perfiles T=2/T=3/T=4), MLX en Apple Silicon, Cooler Packs de sushi (beamivalice/sushi) mediante loader Zig. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reportan turnos y tokens medios por tarea en la evaluacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (stock) | 35B totales / 3B activos | no disponible | no disponible en la informacion | Hugging Face | Base sin adaptador; 41,7% en external_dev_24 y 2,80% en DeepSWE-113 |
| Looped-Qwen4-35B-A3B (sliderforthewin) | 35B totales / 3B activos | no disponible | MIT (segun atribucion) | Hugging Face | Variante looped previa en la que se basa el puente de recurrencia |
| Qwen4-35B-A3B-looped-pi-adapted (este) | 35B totales / 3B activos + 16,25 M adaptador | no disponible | MIT | Hugging Face | 50,0% en external_dev_24, 37,5% en external_gate_16, 2,80% en DeepSWE-113 |

No se dispone de datos suficientes para comparar con alternativas de otros fabricantes de la misma categoria; la informacion solo permite la comparacion con el modelo base y la variante looped previa.

## Limitaciones y advertencias

- Las mejoras no son estadisticamente significativas: los intervalos de confianza bootstrap del 95% cruzan cero en todos los splits y los p-valores de McNemar son 0,7266, 1,0000, 0,7744 y 1,0000.
- En el holdout intacto external_gate_16 no hay mejora alguna (37,5% en ambos) y en el examen final DeepSWE-113 ambos modelos resuelven 3/107, con delta 0,00 pp.
- El brazo T=3 (72 capas) rinde peor que el stock (29,2% frente a 41,7%), lo que indica sensibilidad alta a la configuracion de recurrencia.
- El adaptador esta especializado en el harness @earendil-works/pi-coding-agent; su comportamiento fuera de ese entorno no esta documentado.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados no especificados; no se garantiza cobertura multilingue fuera de los repos evaluados.
- Licencia MIT permite uso comercial, pero la atribucion a jasontitus/loopedqwen y sliderforthewin/Looped-Qwen4-35B-A3B debe mantenerse.
- El repositorio tiene 0 descargas y 0 likes, y el checkpoint se publico el 2026-12-07; no hay evidencia de uso en produccion ni validacion independiente.
- El despliegue requiere extensiones especificas (vllm_qwen4_loop, mlx_qwen4_loop) y overrides de arquitectura, lo que anade complejidad operativa frente a un modelo estandar.

## Enlaces

- Hugging Face: https://huggingface.co/xdannys9/Qwen4-35B-A3B-looped-pi-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub: https://github.com/xdanny/qwen4-looped-pi
- Registro de aprendizaje: https://github.com/xdanny/qwen4-looped-pi/blob/main/docs/LEARNING_LOG.md
- Looped Qwen (jasontitus): https://github.com/jasontitus/loopedqwen
- Variante looped previa: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
