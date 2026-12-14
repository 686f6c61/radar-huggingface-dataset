# pculafic/LFM3-1.7B-pi-coder

## Resumen

LFM3-1.7B-pi-coder es un adaptador LoRA de rango 32 sobre el modelo base LiquidAI/LFM3-1.7B, desarrollado por pculafic para la competicion White Circle Halo (pista de post-entrenamiento `ft-hf`). Su proposito es especializar un modelo pequeno de 1.700 millones de parametros en tareas de agente de codificacion, concretamente en el arnes Pi (version 1.7.0), de modo que el modelo aprenda a resolver tareas de programacion mediante multiples turnos de llamadas a herramientas dentro de un entorno de ejecucion controlado.

El adaptador se entrena con GRPO asincrono en linea (100 pasos) sobre sandboxes Harbor reales, con una mezcla de 780 tareas procedentes de los conjuntos `FineEnvs/SmolDataEnvs-harbor-train` y `harness-hub/traj2envs-rl`. La propuesta es relevante porque demuestra que un modelo de 1.700 millones de parametros, con un adaptador relativamente pequeno (rango 32), puede mejorar de forma medible en tareas de codificacion agéntica no vistas, pasando de 26,2% a 29,9% en pass@1 y de 38,1% a 43,7% en pass@3, ademas de reducir el numero de llamadas a herramientas y los tokens de salida.

El modelo hereda la arquitectura, la ventana de contexto y las restricciones de licencia del base LFM3-1.7B de Liquid AI. No es un modelo autonomo: requiere cargar el base y aplicar el adaptador mediante PEFT, o servirlo con vLLM habilitando LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer LiquidAI/LFM3-1.7B (adaptador PEFT) |
| Parametros totales | 1.700 millones (modelo base); adaptador LoRA de rango 32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (configuracion de servido indicada con `--max-model-len 131072`) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (heredada del modelo base) |
| Formato de pesos | safetensors (adaptador LoRA, `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con alpha 64 y dropout 0,0, aplicado a las 10 capas lineales del modelo base (`q_proj, k_proj, v_proj, o_proj, in_proj, out_proj, gate_proj, w1, w2, w3`). El entrenamiento consiste en 100 pasos de GRPO asincrono en linea mediante `PiGRPOTrainer` de Halo, con la estrategia Never Give Up (G=4, p=0,75) sobre sandboxes Harbor en vivo y el arnes Pi 1.7.0. La mezcla de entrenamiento son 780 tareas: 550 de `FineEnvs/SmolDataEnvs-harbor-train` (300 de dificultad media, 250 dificiles) y 230 de `harness-hub/traj2envs-rl`.

Durante el RL se usan 17 turnos por intento, temperatura 0,8, G=4 rollouts por tarea y probabilidad de reintento NGU de 0,75 en grupos con recompensa cero. El optimizador es AdamW con tasa de aprendizaje constante de 1e-5, 4 microbatches de hasta 65.536 tokens por paso, precision bf16 y 100 pasos. La recompensa combina la puntuacion del verificador (correccion binaria en SmolDataEnvs, credito parcial por tests superados en traj2envs) con un termino de 0,1 * max(0, 1 - tool_calls / 15) en los rollouts resueltos, que penaliza el uso excesivo de herramientas. El SHA-256 del adaptador es `d1c8a7f632bc6c8913917a7645873a56d953865cd39357612716d0ad56feaf0d`.

## Capacidades

- Generacion de texto y razonamiento orientado a tareas de codificacion agéntica.
- Resolucion de tareas de programacion mediante multiples turnos con llamadas a herramientas (hasta 17 turnos en entrenamiento, hasta 50 en evaluacion).
- Integracion con el arnes Pi 1.7.0 como adaptador de harness.
- Soporte de tool calling y function calling a traves del endpoint compatible con OpenAI de vLLM (parser `qwen3_coder`).
- Modo de razonamiento con parser `qwen3` en vLLM.
- Capacidad de operar en entornos de terminal y sandbox (evaluado en `termgrade` y `scale800-heldout`).
- Reduccion del numero de llamadas a herramientas y de tokens de salida frente al base en tareas resueltas compartidas.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agente de codificacion en terminal: el adaptador esta entrenado para resolver tareas de terminal en sandboxes (29,3% en `termgrade` frente a 26,0% del base), por lo que encaja en pipelines que ejecutan comandos y validan resultados con tests.
- Automatizacion de tareas de programacion en CI/CD: puede integrarse como agente que recibe una tarea, invoca herramientas de edicion y ejecucion, y comprueba el resultado con un verificador, aprovechando la reduccion del 7,2% en llamadas a herramientas.
- Reparacion de tests fallidos: el entrenamiento con credito parcial en `traj2envs` lo hace adecuado para iterar sobre suites de tests y corregir codigo hasta que pasen.
- Evaluacion de arneses de agentes: sirve como referencia para comparar el comportamiento de un modelo de 1,7B bajo distintos arneses, ya que el adaptador esta calibrado especificamente para Pi 1.7.0.
- Despliegue en hardware modesto: al ser un adaptador sobre un modelo de 1,7B, puede servirse con vLLM en una sola GPU y usarse como agente de codificacion de bajo coste en entornos de desarrollo.
- Investigacion en RL para agentes: el adaptador y sus datasets de ablacion (`pculafic/LFM3-1.7B-pi-coder-data`) permiten reproducir y extender el entrenamiento GRPO con Halo.
- Prototipado de asistentes de codigo con contexto largo: la ventana de 131.072 tokens permite manejar repositorios o historiales de conversacion extensos en tareas de edicion.

## Benchmarks y rendimiento

Evaluacion en sandboxes Harbor con Pi 1.7.0, temperatura 0,8, 32.768 tokens maximos de salida, semillas fijas 42, 43 y 44, media de 3 semillas, denominadores estrictos del 100% con timeouts puntuados como 0.

| Dataset | Tareas | Limite de turnos | LFM3-1.7B (base) | LFM3-1.7B-pi (HF) | LFM3-1.7B-pi-coder |
|---|---:|---:|---:|---:|---:|
| `scale800-heldout` (codificacion no vista) | 97 | 50 | 26,5% | 28,5% | 30,6% |
| `termgrade` (codificacion de terminal no vista) | 100 | 50 | 26,0% | 25,3% | 29,3% |
| Todas las tareas de codificacion no vistas (pass@1) | 197 | 50 | 26,2% | 26,9% | 29,9% |
| Todas las tareas de codificacion no vistas (pass@3) | 197 | 50 | 38,1% (75/197) | 36,0% (71/197) | 43,7% (86/197) |
| `traj2envs` (split reservado) | 40 | 17 | 35,0% | 25,0% | 35,0% |
| `SmolData` (split reservado) | 150 | 17 | 68,9% | 79,8% | 72,2% |

En tareas resueltas compartidas entre los cuatro conjuntos, el adaptador reduce las llamadas a herramientas un 7,2% y los tokens de salida un 5,6% respecto al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo de 1,7B en bf16, la huella del base ronda los 3,4 GB de pesos, mas el adaptador y la cache KV, que crece con la longitud de contexto (hasta 131.072 tokens).
- GPU recomendadas: no disponibles en la informacion proporcionada; el servido se documenta con vLLM 0.34.0, que requiere GPU compatible con bf16.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del base, aunque la informacion no lo confirma explicitamente.
- Opciones de despliegue: vLLM 0.34.0 con `--enable-lora`, `--max-lora-rank 32`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_coder` y `--reasoning-parser qwen3`; tambien `transformers` + `peft` con `PeftModel.from_pretrained`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 codificacion no vista | Pass@3 codificacion no vista | Licencia |
|---|---|---:|---:|---:|---|
| LFM3-1.7B-pi-coder | 1,7B + LoRA r=32 | 131.072 | 29,9% | 43,7% | lfm1.0 |
| LFM3-1.7B (base) | 1,7B | 131.072 | 26,2% | 38,1% | lfm1.0 |
| LFM3-1.7B-pi (HF) | 1,7B + LoRA | 131.072 | 26,9% | 36,0% | lfm1.0 |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado especificamente con el arnes Pi 1.7.0; el comportamiento con otros arneses no ha sido probado.
- Hereda las restricciones de contexto, capacidad y licencia de LiquidAI/LFM3-1.7B (lfm1.0), lo que condiciona el uso comercial.
- Riesgo de alucinacion inherente a un modelo de 1,7B, especialmente en tareas de codificacion complejas fuera de la distribucion de entrenamiento.
- El rendimiento en `SmolData` (72,2%) es inferior al de la variante `LFM3-1.7B-pi` (79,8%), lo que sugiere un posible compromiso entre generalizacion y especializacion.
- El adaptador no es autonomo: requiere el modelo base y una configuracion de servido o carga especifica.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El modelo se publico con 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pculafic/LFM3-1.7B-pi-coder
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia del base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Writeup completo: https://huggingface.co/spaces/pculafic/halo-harness-adapter
- Dataset de splits y ablaciones: https://huggingface.co/datasets/pculafic/LFM3-1.7B-pi-coder-data
- Codigo y fork de Halo: https://github.com/pculaf/halo
- Repositorio Halo: https://github.com/whitecircle/halo
- Arnes Pi: https://github.com/earendil-works/pi
