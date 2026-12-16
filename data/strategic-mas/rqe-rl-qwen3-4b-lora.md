# strategic-mas/rqe-rl-qwen3-4b-lora

## Resumen

El repositorio `strategic-mas/rqe-rl-qwen3-4b-lora` contiene una coleccion de adaptadores LoRA entrenados con GRPO (Group Relative Policy Optimization) sobre el modelo Qwen/Qwen3-4B, partiendo de checkpoints SFT del mismo autor. El objetivo es el ajuste por refuerzo en tareas de teoria de juegos con equilibrio de RQE (Rationalizable Equilibrium), donde el modelo debe emitir una linea `Final` con una distribucion de probabilidades sobre opciones que cumpla la regla exacta del equilibrio.

El repositorio se publica como artefacto de investigacion para estudiar si el RL sobre un modelo SFT mejora la precision en este tipo de juegos. Los resultados reportados muestran ganancias pequenas (0,5-1 punto porcentual) cuando el modelo SFT aun tiene margen de mejora (checkpoints de 1.000-3.000 pasos), y ninguna ganancia en checkpoints mas avanzados (5.000/8.000 pasos) ni en tipos de juego no vistos.

Es relevante porque documenta de forma transparente un caso negativo/limitado de RL con GRPO sobre un modelo de 4B, con hiperparametros exactos por ejecucion y una evaluacion emparejada sobre 2.414 items. La licencia es MIT y el modelo base es Qwen3-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3-4B (transformer decoder-only) |
| Parametros totales | No disponible (adaptador LoRA r=32, alpha=64 sobre un modelo base de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento muestrea hasta 12.288 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3-4B, un transformer decoder-only de 4.000 millones de parametros. Sobre el se aplica un adaptador LoRA con rango 32 y alpha 64, entrenado con GRPO sobre el checkpoint SFT fusionado correspondiente (cada carpeta del repo corresponde a un paso SFT distinto: 1.000, 3.000 u 8.000 pasos). El entrenamiento usa un unico modelo que responde por todos los asientos del juego, 4 juegos nuevos por paso muestreados de la distribucion de entrenamiento SFT, 8 respuestas muestreadas por asiento con temperatura 1 y hasta 12.288 tokens, una actualizacion on-policy por lote, KL contra el modelo SFT (k3, coeficiente 0,02), AdamW con learning rate constante 1e-5 y 2 GPUs (generacion con vLLM en una, entrenamiento en la otra), aproximadamente 6,7 minutos por paso.

Se definen dos funciones de recompensa: "solver", basada en el gap exacto de RQE de la linea `Final` respecto al RQE del solver (recortado a [-1, 0], con -1 si la linea no es legible) y ventaja normalizada dentro de las 8 respuestas por asiento; y "pass", binaria (1 si la suma de probabilidades esta dentro de 0,002 y el gap exacto es menor que 0,05), con ventaja leave-one-out y suma por secuencia de terminos de token dividida por 4.096. Los hiperparametros exactos por ejecucion estan en `<run>/training_config.json`.

Una advertencia tecnica destacada por el autor: el adaptador RL debe cargarse sin fusionar (PEFT o vLLM LoRARequest) sobre el modelo SFT fusionado, porque fusionarlo en pesos bf16 pierde la mayor parte de la actualizacion (el cambio es de aproximadamente 0,03-0,05% de cada peso y una fusion en bf16 conservo solo entre el 15% y el 37% del mismo).

## Capacidades

- Generacion de texto y razonamiento sobre juegos de teoria de juegos con equilibrio RQE.
- Emision de una linea `Final` con una distribucion de probabilidades sobre opciones que debe sumar 1 (tolerancia 0,002) y cumplir la regla de gap < 0,05.
- Razonamiento multi-paso dentro de una misma respuesta (hasta 12.288 tokens muestreados durante el entrenamiento).
- Aprendizaje por refuerzo con GRPO sobre checkpoints SFT, con dos esquemas de recompensa (solver y pass).
- Capacidades generales heredadas del modelo base Qwen3-4B (no evaluadas en detalle en la informacion disponible).
- No se documenta soporte de tool calling, agentes, vision ni audio en la informacion proporcionada.

## Casos de uso

- Investigacion en RL para LLM: el repositorio sirve para reproducir y analizar el efecto de GRPO con recompensas densas (solver) frente a binarias (pass) sobre un modelo de 4B, con hiperparametros exactos y evaluacion emparejada.
- Evaluacion de equilibrio en teoria de juegos: el modelo puede usarse para generar distribuciones de probabilidad sobre opciones en juegos de 4-5 opciones y medir si cumplen la regla del equilibrio RQE.
- Estudio de fusion de adaptadores LoRA: el hallazgo sobre la perdida de actualizacion al fusionar en bf16 (solo se conserva el 15-37%) es directamente aplicable a pipelines de despliegue que fusionan adaptadores RL.
- Analisis de degradacion de capacidades generales: el repositorio reporta comparativas antes/despues de RL en GPQA, GSM8K, LiveCodeBench, MATH-500 y MMLU, util para estudiar el olvido catastrofico en RL.
- Baselines para nuevos metodos de RL: los checkpoints SFT de 1.000, 3.000 y 8.000 pasos con sus adaptadores RL asociados permiten comparar tecnicas alternativas (DPO, PPO, GRPO con otras recompensas) sobre el mismo punto de partida.
- Docencia y formacion: como ejemplo documentado de un caso donde el RL aporta ganancias marginales (0,5-1 punto) y nulas en tipos de juego no vistos, con analisis estadistico (p-valores emparejados).

## Benchmarks y rendimiento

Resultados reportados por el autor en un examen de 2.414 items, comparando el checkpoint SFT de partida con el modelo tras RL (mismo hardware, adaptador servido):

| Carpeta | SFT de partida | Recompensa | Examen (SFT -> tras RL) |
|---|---|---|---|
| `from-sft3k-solver-reward-s80` | paso 3.000 | solver | 90,0% -> 90,5% (p = 0,17) |
| `from-sft3k-solver-reward-seed2-s60` | paso 3.000 | solver | 90,0% -> 90,8% (p = 0,04) |
| `from-sft1k-pass-reward-s60` | paso 1.000 | pass | 85,3% -> 86,3% (p = 0,04); juegos de 4-5 opciones 87,1% -> 92,0% |
| `from-sft8k-solver-reward-s60` | paso 8.000 | solver | 89,9% -> 89,5% (p = 0,30, sin efecto) |

Capacidades generales de `from-sft3k-solver-reward-s80` frente al SFT 3k:

| Benchmark | SFT 3k | Tras RL |
|---|---|---|
| GPQA | 27,3 | 25,3 |
| GSM8K | 88,6 | 88,8 |
| LiveCodeBench | 31,1 | 31,6 |
| MATH-500 | 70,0 | 70,0 |
| MMLU | 68,4 | 68,8 |

El autor senala que todas las diferencias en capacidades generales estan dentro del ruido. La evaluacion usa la regla de suma corregida (las probabilidades deben sumar 1 con tolerancia 0,002 y margen float de 1e-9).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base Qwen3-4B en bf16 requiere aproximadamente 8-9 GB de pesos mas overhead de contexto (hasta 12.288 tokens en entrenamiento), y el adaptador LoRA anade una cantidad marginal.
- GPU recomendadas: el entrenamiento se realizo con 2 GPUs (generacion con vLLM en una y entrenamiento en la otra); no se especifica el modelo de GPU.
- Cabe en GPU de consumo: si, el modelo base de 4B en bf16 o cuantizado es compatible con GPUs de consumo con 12-24 GB de VRAM; no se detallan configuraciones concretas.
- Opciones de despliegue: PEFT (carga del adaptador sin fusionar) y vLLM con LoRARequest; el autor advierte explicitamente de no fusionar el adaptador RL en bf16.
- Latencia y throughput: no disponibles; el entrenamiento reporta aproximadamente 6,7 minutos por paso con 2 GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `strategic-mas/rqe-rl-qwen3-4b-lora` | LoRA r=32 sobre Qwen3-4B | No disponible | 90,5-90,8% en examen RQE de 2.414 items (solver); 86,3% (pass) | MIT | Hugging Face |
| Qwen/Qwen3-4B (base) | 4B | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face |
| Checkpoints SFT del mismo autor (pasos 1k/3k/8k) | 4B + LoRA SFT | No disponible | 85,3-90,0% en el mismo examen RQE | MIT (segun el repo) | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables en la misma tarea (RL sobre teoria de juegos con equilibrio RQE) en la informacion proporcionada.

## Limitaciones y advertencias

- Ganancia marginal: el RL aporta solo 0,5-1 punto porcentual en el examen RQE, y unicamente cuando el checkpoint SFT de partida aun tiene margen de mejora (pasos 1.000-3.000); en el checkpoint de 8.000 pasos no hay efecto (p = 0,30).
- Sin generalizacion a tipos de juego no vistos: el autor reporta explicitamente que no hay ganancia en tipos de juego no vistos durante el entrenamiento.
- Riesgo de degradacion en capacidades generales: GPQA baja de 27,3 a 25,3 tras RL (dentro del ruido segun el autor, pero en direccion negativa).
- Fusion en bf16: fusionar el adaptador RL en los pesos bf16 pierde entre el 63% y el 85% de la actualizacion (solo se conserva el 15-37%); es obligatorio cargarlo sin fusionar con PEFT o vLLM LoRARequest.
- Artefacto de investigacion: el autor declara explicitamente "research artifact; no warranty", sin garantias para uso en produccion.
- Dependencia del checkpoint SFT: cada carpeta requiere el checkpoint SFT correspondiente fusionado en el modelo base; no es un modelo autonomo.
- Idiomas soportados no documentados en la informacion proporcionada.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; el dominio de aplicacion es acotado (teoria de juegos con equilibrio RQE) y las respuestas fuera de ese dominio no estan evaluadas.
- La licencia MIT permite uso comercial, pero el modelo base Qwen3-4B tiene su propia licencia que debe verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/strategic-mas/rqe-rl-qwen3-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
