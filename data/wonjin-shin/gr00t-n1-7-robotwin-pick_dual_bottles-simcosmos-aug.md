# wonjin-shin/gr00t-n1.7-robotwin-pick_dual_bottles-simcosmos-aug

## Resumen

El modelo `wonjin-shin/gr00t-n1.7-robotwin-pick_dual_bottles-simcosmos-aug` es un fine-tuning de NVIDIA Isaac GR00T N1.7-3B, un modelo visión-lenguaje-acción (VLA) orientado a robótica manipulativa. Lo publica el usuario wonjin-shin como parte de una receta experimental de aumento de datos sintéticos para el benchmark RoboTwin 2.0, en concreto para la tarea `pick_dual_bottles` (recoger dos botellas con un robot bimanual tipo ALOHA).

El interés del checkpoint no reside en la arquitectura base, que es la de NVIDIA, sino en el pipeline de datos: parte de 50 demostraciones limpias y añade datos sintéticos generados con Cosmos3-Nano-Sim-Transfer (variante v3, «simcomp»), logrando una tasa de éxito del 52 % en Easy y 32 % en Hard frente al 20 % y 3 % del baseline limpio. Es, por tanto, una pieza de investigación sobre sim-to-real y aumento de datos, no un modelo de propósito general.

El modelo base GR00T N1.7-3B combina un backbone visión-lenguaje Cosmos-Reason2-2B congelado con una cabeza de acción DiT entrenada mediante flow matching. El checkpoint liberado ocupa 6,9 GB en safetensors y está pensado para ser servido con un policy server de GR00T durante la evaluación en simulador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA: backbone vision-lenguaje Cosmos-Reason2-2B (congelado) + cabeza de accion DiT con flow matching |
| Parametros totales | 3B (según denominación del modelo base GR00T-N1.7-3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (license: other) |
| Formato de pesos | safetensors (tamano del repo: 6,9 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de GR00T N1.7-3B: un backbone visión-lenguaje Cosmos-Reason2-2B que permanece congelado durante el fine-tuning y una cabeza de acción basada en Diffusion Transformer (DiT) entrenada con flow matching. La configuración de embodiment es `NEW_EMBODIMENT` con `robotwin_aloha_config.py`, que define 6 articulaciones de brazo en coordenadas relativas más gripper absoluto por brazo, horizonte de acción de 16 pasos y tres cámaras: `cam_high`, `cam_left_wrist` y `cam_right_wrist`.

El entrenamiento se realizó durante 10 000 pasos con batch global de 64 sobre 2 GPUs NVIDIA B300, guardando checkpoints cada 2500 pasos. El checkpoint liberado es el 7500, seleccionado sobre una semilla de validación separada (Hard, 50 episodios). Los datos de entrenamiento combinan 50 demostraciones limpias de RoboTwin 2.0 (licencia MIT) con vídeos sintéticos generados mediante NVIDIA Cosmos3-Nano-Sim-Transfer (OpenMDW 1.1), en la variante v3 «simcomp». El dataset resultante está publicado como `wjwjwjwj/robotwin-pick_dual_bottles-clean50-simcosmos68-gr00t`.

## Capacidades

- Control robótico bimanual para la tarea `pick_dual_bottles` en RoboTwin 2.0, con acciones de 6 articulaciones por brazo más gripper.
- Política VLA condicionada por instrucciones en lenguaje natural (evaluada con instrucciones no vistas).
- Percepción multi-cámara: entrada de `cam_high`, `cam_left_wrist` y `cam_right_wrist`.
- Generación de trayectorias de acción con horizonte de 16 pasos, ejecutadas en bloques de 8 acciones por inferencia.
- Aumento de datos sim-to-real mediante integración de vídeos sintéticos Cosmos3 en el pipeline de entrenamiento.
- Capacidades de lenguaje y razonamiento general del backbone Cosmos-Reason2-2B, no evaluadas de forma independiente en esta ficha.
- Soporte de tool calling, agentes y modo thinking: no disponible.

## Casos de uso

- Investigación en sim-to-real para manipulación bimanual: el checkpoint sirve como referencia reproducible para medir el impacto del aumento de datos Cosmos3 frente a entrenamiento solo con datos limpios (20 % → 52 % en Easy).
- Evaluación de recetas de aumento de datos: permite comparar la variante v3 «simcomp» con la v1 del mismo autor sobre las mismas 100 escenas y semilla, con tests de McNemar ya reportados.
- Baseline para nuevas tareas RoboTwin 2.0: la configuración `robotwin_aloha_config.py` y el embodiment `NEW_EMBODIMENT` pueden reutilizarse para adaptar el modelo a otras tareas del benchmark.
- Servido como policy server en pipelines de evaluación: se integra con `eval_policy.py` de RoboTwin 2.0 ejecutando 8 pasos de acción por inferencia.
- Estudio de congelación de backbone en VLA: al mantener Cosmos-Reason2-2B congelado, sirve para analizar cuánto rendimiento aporta exclusivamente el entrenamiento de la cabeza DiT.
- Reproducción de experimentos con hardware de gama alta: el entrenamiento documentado con 2× B300 y 10k pasos permite replicar la receta con recursos equivalentes.

## Benchmarks y rendimiento

Resultados sobre RoboTwin 2.0 `pick_dual_bottles`, 100 episodios por configuración, semilla 0, instrucciones no vistas:

| Configuracion de datos | Easy (%) | Hard (%) |
|---|---|---|
| Clean 50 (baseline) | 20 | 3 |
| Clean 50 + Cosmos3 augmentation (v1) | 37 | 18 |
| Clean 50 + v3 simcomp (este checkpoint) | 52 | 32 |

Comparación estadística frente a v1 sobre las mismas 100 escenas (McNemar): Easy +15 (p = 0,036), Hard +18 (p = 0,002).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo pesa 6,9 GB en safetensors, lo que da una cota inferior orientativa en precisión completa.
- GPU recomendadas: el entrenamiento documentado usa 2× NVIDIA B300; para inferencia se desconoce la GPU mínima validada.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: policy server de GR00T integrado con `eval_policy.py` de RoboTwin 2.0; soporte de vLLM, llama.cpp, Ollama o TGI no confirmado para este checkpoint.
- Latencia y throughput: no disponibles; la evaluación ejecuta 8 pasos de acción por inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (GR00T N1.7 fine-tuned) | 3B | no disponible | `pick_dual_bottles` RoboTwin 2.0 | NVIDIA Open Model License | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B (base) | 3B | no disponible | VLA generalista | NVIDIA Open Model License | Hugging Face |
| wjwjwjwj/gr00t-n1.7-robotwin-pick_dual_bottles-cosmos-aug (v1) | 3B | no disponible | misma tarea, datos v1 | NVIDIA Open Model License | Hugging Face |
| Baseline clean 50 (referencia del autor) | 3B | no disponible | misma tarea, solo datos limpios | NVIDIA Open Model License | no disponible como repo propio |

## Limitaciones y advertencias

- Modelo especializado en una única tarea (`pick_dual_bottles`) y un único embodiment ALOHA de RoboTwin 2.0; no es un VLA generalista.
- El rendimiento en Hard (32 %) sigue siendo bajo en términos absolutos: dos de cada tres episodios fallan.
- Los resultados provienen de simulador (RoboTwin 2.0) con semilla 0 y 100 episodios; no hay validación en robot real reportada.
- El checkpoint se seleccionó sobre una semilla de validación Hard de 50 episodios, lo que introduce riesgo de sobreajuste a esa selección.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación en el backbone de lenguaje: no evaluado en esta ficha.
- Idiomas soportados: no disponibles; las instrucciones de evaluación son las del benchmark.
- Licencia NVIDIA Open Model License: es necesario revisar sus términos para uso comercial, redistribución y despliegue en producción.
- Los datos sintéticos Cosmos3 están bajo OpenMDW 1.1 y los de RoboTwin 2.0 bajo MIT; conviene verificar compatibilidad en usos derivados.
- Repo con 0 descargas y 0 likes: no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wonjin-shin/gr00t-n1.7-robotwin-pick_dual_bottles-simcosmos-aug
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Checkpoint v1 del mismo autor: https://huggingface.co/wjwjwjwj/gr00t-n1.7-robotwin-pick_dual_bottles-cosmos-aug
- Dataset de entrenamiento: https://huggingface.co/datasets/wjwjwjwj/robotwin-pick_dual_bottles-clean50-simcosmos68-gr00t
- Código y registro de experimentos: https://github.com/nota-github/xpu-gr00t-aug-recipe
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
