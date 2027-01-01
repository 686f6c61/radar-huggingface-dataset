# PlaguedArchon/NVIDIA-Nemotron-3.5-Decision-8B-Int4-128g-Had128-TensorFold

## Resumen

Checkpoint cuantizado en INT4 simétrico (grupo 128) del modelo NVIDIA Nemotron 3.5 Decision 8B en precisión BF16, publicado por el usuario PlaguedArchon. La cuantizacion aplica una rotacion de pesos con matriz de Sylvester Hadamard de orden 128 sobre las proyecciones lineales de atencion y MLP, y empaqueta los pesos en el formato nativo safetensors de TensorFold. El modelo base emplea la arquitectura `ministral3` (familia Nemotron Decision) con 8.490 millones de parametros en 34 capas, vocabulario de 131.072 tokens y `lm_head` sin atar.

El checkpoint esta disenado especificamente para servir en GPU Intel Arc Pro B70 (Battlemage, Xe2) mediante Level Zero y kernels nGEN DPAS, y activa modos `W4A4` (con SwiGLU de 4 bits y fusión de normalizacion/preparacion `_a4`) y `W4A8`. El paquete ocupa 5,97 GB (5,56 GiB) frente a los 16,98 GB del BF16 original, una reduccion de aproximadamente 65 % en huella de almacenamiento, con una fidelidad de 196-197 aciertos Top-1 sobre 200 preguntas frente al oraculo BF16.

Su relevancia radica en que demuestra un pipeline de cuantizacion con rotacion Hadamard para acelerar decodificacion sobre hardware XPU alternativo a NVIDIA, con ganancias de prefill de hasta 6,9x a `seq=256`. Sin embargo, exige un runtime propietario (TensorFold) y no es compatible con cargadores GPTQ estandar, llama.cpp, vLLM, mlx-lm ni ExLlama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `ministral3` / `NemotronForDecision` (transformer bidireccional, 34 capas) |
| Parametros totales | 8.490 millones (8,49B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; se verifica escalado YaRN/Llama-4 a 23.158 tokens |
| Tipos de cuantizacion | INT4 simetrico grupo 128 con rotacion Hadamard-128; modos de ejecucion W4A4 y W4A8; pesos FP16 en embeddings y `lm_head`, BF16 en RMSNorm |
| Idiomas soportados | en (ingles) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (layout nativo TensorFold, con marcador `hadamard128`) |

Datos adicionales relevantes de la card: 238 tensores de proyeccion cuantizados INT4 (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`), 2 tensores de embedding y `lm_head` en FP16, 69 pesos RMSNorm en BF16 sin desplazar, y un archivo marcador `hadamard128`. Esquema del `qweight`: entero de 32 bits con forma `[K/8, N]`; `scales` en FP16 con forma `[K/128, N]`; sin puntos cero. Tamano del repositorio: 6,0 GB.

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Nemotron Decision con arquitectura `ministral3` y caracter bidireccional (`NemotronForDecision`), orientado a tareas de decision en lugar de generacion autoregresiva abierta. Cuenta con 34 capas, 8.490 millones de parametros, vocabulario de 131.072 tokens y cabecera de salida no atada. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO, por lo que esos datos se consideran no disponibles.

La contribucion tecnica de este checkpoint concreto es la cuantizacion postsentrenamiento: se aplica una rotacion ortogonal con matriz de Sylvester Hadamard normalizada (`1/sqrt(128)`) a lo largo de la dimension K de cada proyeccion lineal, seguida de cuantizacion INT4 simetrica por grupos de 128 columnas. Esto reduce valores atipicos antes de cuantizar y permite que el runtime aplique la rotacion equivalente sobre las activaciones. El resultado habilita kernels DPAS Xe2 en modos `W4A4` (con `w4a4_swiglu` y preparaciones `_a4` fusionadas) y `W4A8`, elegidos mediante la variable `XPU_PREFILL_INT4`. La calibracion se evaluo con una suite de 200 preguntas en 10 dominios (56 de margen reducido, es decir `<2.0` logits) y una comprobacion de escalado YaRN + Llama-4 con 23.158 tokens.

## Capacidades

- Generacion de texto y respuestas conversacionales en ingles, con foco declarado en tareas de decision.
- Servicio especializado de decision mediante el endpoint `POST /v1/systemone`; las chat completions estandar devuelven HTTP 400.
- Razonamiento con contexto largo: se ha validado el escalado de consulta con YaRN y Llama-4 hasta 23.158 tokens (2/2 comprobaciones superadas en ambos modos W4A4 y W4A8).
- Ejecucion de batching empaquetado (`Q=16`, estado de 2048 tokens y 16 consultas de 64 tokens) para cargas de decision de alto rendimiento.
- Soporte de dos modos de ejecucion intercambiables: `W4A4 sites=15` (maximo rendimiento) y `W4A8` (mayor fidelidad numerica).
- Capacidades de tool calling, function calling, agentes o vision: no disponibles o no documentadas en la informacion proporcionada.
- Capacidades multilingues: unicamente ingles; no hay soporte documentado de otros idiomas.
- Capacidades de audio o thinking mode: no disponibles.

## Casos de uso

- Triage de decisiones en produccion con latencia acotada: el modelo puede atender peticiones a `/v1/systemone` con 18,3 decisiones/s en el caso A (Q=1, 529 tokens) y 22,1 decisiones/s en el caso B (Q=4, 1.788 tokens) sobre una Arc Pro B70 a 230 W, adecuado para clasificacion o enrutamiento en linea.
- Servicio batch de decisiones a gran escala: el modo empaquetado `Q=16` alcanza 45,4 decisiones/s (352,5 ms) con estado de 2048 tokens, util para procesar lotes de casos como scoring de riesgo, moderacion o enrutamiento de tickets.
- Despliegue en infraestructura Intel XPU sin GPU NVIDIA: con 5,56 GiB empaquetados y kernels Level Zero/nGEN DPAS, encaja en nodos con Arc Pro B70 para equipos que estandarizan en Battlemage.
- Prefill de documentos largos para extraccion o clasificacion: a `seq=8192` mantiene 6.139 tok/s a 230 W, permitiendo clasificar documentos extensos con razonamiento de contexto largo (validado a 23.158 tokens con YaRN).
- Evaluacion comparativa de metodos de cuantizacion INT4 con rotacion Hadamard: la suite de 200 preguntas y las metricas KL publicadas (KL media 0,0206 en W4A4 y 0,0150 en W4A8) sirven de referencia reproducible para investigadores que comparan tecnicas de rotacion previa a cuantizacion.
- Experimentacion en entornos de laboratorio con hardware Intel: es un caso de uso valido para grupos que investigan inferencia de modelos de decision en XPUs, ya que el runtime y los kernels son especificos de esa plataforma y no requieren adaptar modelos exportados a CUDA.
- Prototipado de asistentes conversacionales en ingles para toma de decisiones acotada: el modelo conserva 98,0-98,5 % de coincidencia Top-1 con el oraculo BF16, suficiente para validar flujos de decision antes de escalar a un modelo mayor.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros). Los datos disponibles son de fidelidad frente al oraculo PyTorch BF16 y de rendimiento en hardware:

| Modo de ejecucion | Top-1 (200 preguntas) | No estrechas (>=2,0) | Estrechas (<2,0) | KL media | p95 KL | Max KL | MAE probabilidad | MAE score | KL YaRN 23K |
|---|---|---|---|---|---|---|---|---|---|
| `W4A4 sites=15` (por defecto) | 196/200 (98,0 %) | 162/162 (100,0 %) | 34/38 (89,5 %) | 0,020605 | 0,1937 | 0,4465 | 0,02175 | 0,0882 | 0,000440 |
| `W4A8` (`XPU_PREFILL_INT4=0`) | 197/200 (98,5 %) | 162/162 (100,0 %) | 35/38 (92,1 %) | 0,015030 | 0,0922 | 0,4666 | 0,01700 | 0,0778 | 0,000330 |

Rendimiento en Intel Arc Pro B70 (tarjeta 0, Atencion `m3_attn_dpas` BF16):

| Carga | PyTorch BF16 (180 W) | `W4A4 sites=15` (180 W) | `W4A4 sites=15` (230 W, max 70 °C) |
|---|---|---|---|
| Prefill `seq=256` | 1.743 tok/s (146,9 ms) | 12.009 tok/s (21,3 ms) | 13.412 tok/s (19,1 ms) |
| Prefill `seq=512` | no disponible | 11.105 tok/s (46,1 ms) | 12.881 tok/s (39,8 ms) |
| Prefill `seq=1024` | 1.895 tok/s (540,3 ms) | 10.185 tok/s (100,5 ms) | 11.922 tok/s (85,9 ms) |
| Prefill `seq=2048` | 4.475 tok/s (457,7 ms) | 8.972 tok/s (228,3 ms) | 10.379 tok/s (197,3 ms) |
| Prefill `seq=4096` | 4.501 tok/s (910,0 ms) | 7.349 tok/s (557,3 ms) | 8.438 tok/s (485,4 ms) |
| Prefill `seq=8192` | 3.991 tok/s (2.052,4 ms) | 5.303 tok/s (1.544,9 ms) | 6.139 tok/s (1.334,3 ms) |
| Empaquetado `srq=1 Q=16` (`2048` estado + `16x64` Q) | no disponible | no disponible | 352,5 ms (45,4 dec/s, 8.716 tok/s) |
| HTTP `/v1/systemone` caso A (`Q=1`, 529 tok) | no disponible | 60,2 ms (16,6 dec/s, 8.782 tok/s) | 54,5 ms (18,3 dec/s, 9.705 tok/s) |
| HTTP `/v1/systemone` caso B (`Q=4`, 1.788 tok) | no disponible | 204,8 ms (19,5 dec/s, 8.732 tok/s) | 180,9 ms (22,1 dec/s, 9.884 tok/s) |

## Requisitos de hardware

- VRAM/VRAM unificada estimada: 5,97 GB (5,56 GiB) de pesos empaquetados, mas el factor KV de hasta 2048-8192 tokens segun `seq`; el fabricante no publica una cifra de memoria total de servicio.
- GPU objetivo: Intel Arc Pro B70 (Battlemage, Xe2) con `ZE_AFFINITY_MASK=0` y el runtime `tensorfold-native` con kernels nGEN DPAS. No hay datos de rendimiento en GPU NVIDIA o AMD.
- Inferencia en GPU de consumo: no disponible; el checkpoint esta optimizado para XPU Battlemage y no se ha validado en GPUs de escritorio estandar.
- Opciones de despliegue: exclusivamente `tensorfold-native serve`. El autor indica que no es compatible con cargadores GPTQ estandar, llama.cpp, vLLM, mlx-lm ni ExLlama, y que las chat completions devuelven HTTP 400 (solo `/v1/systemone`).
- Latencia y throughput: por encima de 12.009 tok/s de prefill a `seq=256` en 180 W (hasta 13.412 tok/s a 230 W), 45,4 decisiones/s en modo empaquetado `Q=16`, y 16,6-22,1 decisiones/s en peticiones HTTP individuales segun potencia.
- Modos y variables de entorno: `XPU_PREFILL_INT4` selecciona W4A4 por defecto (auto-deteccion por marcador `hadamard128`); `XPU_PREFILL_INT4=0` activa W4A8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad / runtime |
|---|---|---|---|---|---|
| Nemotron 3.5 Decision 8B Int4-128g-Had128-TensorFold (este) | 8,49B | no disponible (escalado YaRN a 23.158 tokens) | FC 98,0-98,5 % Top-1 frente a BF16; 12.009-13.412 tok/s prefill a `seq=256` en Arc Pro B70 | openmdw-1.1 | Restringido a `tensorfold-native` en Intel XPU |
| Nemotron 3.5 Decision 8B Int4-64g-TensorFold (unrotated MLX affine g64) | 8,49B (heredado del base) | no disponible | No desbloquea kernels DPAS W4A4/W4A8; sirve de referencia del autor frente al actual | openmdw-1.1 (heredado del base) | Restringido a TensorFold/MLX |
| nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16 (base) | 8,49B | no disponible | 1.743 tok/s prefill a `seq=256` en Arc Pro B70 a 180 W; oraculo de referencia | openmdw-1.1 | BF16 generico; requiere runtime compatible con arquitectura `ministral3`/`NemotronForDecision` |
| Alternativas cuantizadas en INT4 para la misma tarea | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible no incluye resultados comparativos con modelos de otros autores de la misma categoria; la comparativa se limita a los tres checkpoints presentes en la documentacion proporcionada.

## Limitaciones y advertencias

- Dependencia de software: exige el runner TensorFold XPU `ministral3` con rotacion Hadamard-128 aplicada en tiempo de ejecucion a las activaciones; sin el marcador `hadamard128` y el runtime especifico, la inferencia es incorrecta.
- Incompatibilidad declarada con ecosistema estandar: no funciona con cargadores GPTQ convencionales, llama.cpp, vLLM, mlx-lm ni ExLlama, por combinacion de la arquitectura bidireccional y la rotacion de activaciones.
- Solo ingles (`language: en`); no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Arquitectura bidireccional orientada a decision: las chat completions estandar estan deshabilitadas (HTTP 400) y la API expuesta es `/v1/systemone`, por lo que no sustituye a un modelo conversacional generico.
- Perdida de fidelidad en casos de margen reducido: 3-4 de los 38 casos con margen `<2.0` cambian de Top-1 (89,5-92,1 %), y el max KL llega a 0,4465-0,4666; para decisiones de alto riesgo conviene usar W4A8 o validar frente al oraculo BF16.
- Riesgo de alucinacion: no se documenta evaluacion cualitativa fuera de la suite de decision de 200 preguntas; el modelo no esta pensado para generacion abierta y no se ofrecen medidas de factibilidad.
- Licencia openmdw-1.1: se recomienda revisar las condiciones de redistribucion y uso comercial antes de llevarlo a produccion; la model card no aclara las obligaciones de atribucion del modelo base NVIDIA.
- Repositorio sin traccion publica: 0 descargas y 0 likes en el momento de la ficha; no hay validacion independiente del checkpoint ni mantenimiento garantizado.
- Hardware muy especifico: las cifras se deben solo a Arc Pro B70; no hay datos de latencia, memoria total de servicio ni estabilidad a otras GPUs XPU o a configuraciones con batching mayor que `Q=16`.
- La cuantizacion perjudica el escalado de contexto largo: los resultados de YaRN a 23.158 tokens son solo 2 comprobaciones, sin evaluacion de coherencia generativa mas alla de la KL.

## Enlaces

- Checkpoint: https://huggingface.co/PlaguedArchon/NVIDIA-Nemotron-3.5-Decision-8B-Int4-128g-Had128-TensorFold
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Checkpoint anterior sin rotacion: https://huggingface.co/PlaguedArchon/NVIDIA-Nemotron-3.5-Decision-8B-Int4-64g-TensorFold
- Paper, blog o repositorio de TensorFold: no disponible en la informacion proporcionada
- Demos o documentacion de la API `/v1/systemone`: no disponible en la informacion proporcionada
