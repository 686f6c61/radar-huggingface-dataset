# tmhoanggg/so101-stack-cup-v3-pi05

## Resumen

`tmhoanggg/so101-stack-cup-v3-pi05` es un conjunto de checkpoints de política robótica obtenidos mediante fine-tuning de `lerobot/pi05-base` sobre el dataset propio `tmhoanggg/so101-stack-cup-v3` (60 episodios), orientado a la tarea de apilar vasos con el brazo robótico SO-101. El autor, tmhoanggg, publica no un único modelo sino una matriz de 22 variantes que comparan tres protocolos de entrenamiento: el modelo oficial pi0.5 con el encoder SigLIP congelado, un protocolo de sustitución del encoder visual (swap) y una rama lateral tipo ControlNet (side branch) que añade un encoder congelado paralelo al action expert.

La relevancia del artefacto es fundamentalmente metodológica: es un experimento controlado sobre cómo afecta al rendimiento de pi0.5 el reemplazo del encoder visual por encoders preentrenados alternativos (VIRGIL, R3M, VC1, SigLIP2, DINOv2) en una tarea de manipulación concreta, midiendo el error de acción en bucle abierto sobre episodios no vistos. No es un modelo de propósito general ni un LLM: es un checkpoint LeRobot de robótica con arquitectura pi0.5 (Gemma más action expert, en torno a 3.700 millones de parámetros) y pesos en safetensors.

El repositorio ocupa 243,9 GB, coherente con almacenar decenas de checkpoints completos de un modelo de ~3,7B parámetros. No se declara licencia, idiomas soportados ni pipeline de texto; la etiqueta de pipeline es `robotics`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | pi0.5 (LeRobot): backbone tipo Gemma más action expert, con encoder visual SigLIP (congelado en el protocolo oficial) |
| Parámetros totales | ~3,7B en el modelo oficial (Gemma + action expert); la rama lateral añade ~0,45B (proyector + copia del expert + inyectores) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica como contexto de texto; genera chunks de 50 pasos de acción) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05-base` y se afina sobre 60 episodios del dataset `so101-stack-cup-v3`, con el commit de LeRobot `f5c9bc02`. La arquitectura pi0.5 combina un backbone de lenguaje (Gemma) con un action expert que emite chunks de 50 acciones; el encoder visual es SigLIP y en el protocolo oficial permanece congelado. El autor explora tres configuraciones: (1) oficial, con Gemma y action expert entrenables (~3,7B); (2) swap, donde SigLIP se reemplaza por un encoder congelado propio (VIRGIL, R3M, VC1) y se entrena proyector, Gemma y action expert; (3) side branch, donde pi0.5 permanece congelado y se añade un encoder congelado mediante una copia estilo ControlNet del action expert (inspirado en DynaFLIP, apéndice D.4), entrenando solo ~0,45B.

El entrenamiento se realiza con distintas combinaciones de pasos y tamaño de batch (desde 5k×64 hasta 30k×64, y 7k×32 en las variantes con encoder alternativo), con y sin aumento de imagen, y con tasas de aprendizaje entre 2,5e-5 y 5e-5 en algunas variantes. La evaluación es en bucle abierto sobre 8 episodios de la versión v2 no vistos, midiendo el error absoluto medio de acción en grados, tanto sobre el chunk completo de 50 pasos como sobre la primera acción. El autor documenta un bug de normalización de entrada en VIRGIL (`pix_scale`/`pix_shift` reseteados a identidad al cargar los pesos base) que degrada los checkpoints `virgil_vit`, `virgil_vit_5k` y `virgil_vit_15k`, corregido en las variantes `virgil_fix_*` y `aux_virgil_vit*`.

## Capacidades

- Control robótico de manipulación: genera chunks de 50 acciones para el brazo SO-101 en la tarea de apilar vasos.
- Política visuomotora: consume observaciones de imagen y produce acciones articulares; no es un modelo de texto.
- Tres modos de inferencia seleccionables por variable de entorno: oficial (sin variable), swap (`PI05_ENCODER=<arm>`) y rama lateral (`PI05_AUX=<arm>`).
- Compatibilidad con encoders visuales alternativos: VIRGIL, R3M, VC1, SigLIP2 y DINOv2 según la variante.
- Soporte de rollout mediante `code/lerobot_rollout_pi05.py` con argumentos de LeRobot.
- No soporta tool calling, agentes multi-paso, generación de texto, código, matemáticas, visión general ni audio.

## Casos de uso

- Investigación en sustitución de encoders visuales: comparar el error de acción de pi0.5 con SigLIP frente a VIRGIL, R3M, VC1, SigLIP2 y DINOv2 sobre la misma tarea, usando los checkpoints ya entrenados como línea base reproducible.
- Reproducción de experimentos de rama lateral tipo ControlNet: emplear `ofaux_*` para estudiar cómo una rama auxiliar congelada sobre `official_frozen` mantiene el error (9,54–9,56 en chunk) con solo ~0,45B parámetros entrenables.
- Benchmark de encoders preentrenados en robótica: los errores en bucle abierto (por ejemplo, 9,53 / 2,56 para oficial frente a 15,32 / 8,61 para VIRGIL con el bug) sirven como referencia cuantitativa para evaluar la calidad de un encoder en manipulación.
- Despliegue de una política de apilado de vasos en el robot SO-101 real: usar `official_frozen` como política de referencia y las variantes `aux_*` si se busca menor coste de entrenamiento.
- Estudio de latencia en inferencia: las variantes de rama lateral requieren ~2× el tiempo por chunk que la oficial (225 ms frente a 120 ms en H100), dato útil para decidir el modo en producción.
- Docencia y prototipado en LeRobot: el repositorio incluye código (`code/encoder_swap.py`, `code/aux_inject.py`, `code/lerobot_rollout_pi05.py`) reutilizable para experimentos similares con otros brazos o tareas.

## Benchmarks y rendimiento

Los datos disponibles son errores en bucle abierto (grados) sobre 8 episodios v2 no vistos. Se muestran las variantes más relevantes:

| Variante | Protocolo | Pasos × batch | Error chunk / primera acción |
|---|---|---|---|
| official_frozen | oficial | 30k × 64 | 9,53 / 2,56 |
| official_frozen_5k | oficial | 5k × 64 | 9,75 / 2,66 |
| official_frozen_t6 | oficial | 7k × 32 | 9,94 / 2,60 |
| virgil_fix_d | swap, image aug, lr 2,5e-5 | 15k × 32 | 10,98 / 2,65 |
| aux_vc1 | rama lateral | 7k × 32 | 11,05 / 3,33 |
| aux_r3m | rama lateral | 7k × 32 | 11,12 / 3,30 |
| aux_virgil_vit_aug | rama lateral, image aug | 7k × 32 | 11,17 / 3,61 |
| aux_dinov2 | rama lateral | 7k × 32 | 11,30 / 3,64 |
| ofaux_vc1 | rama lateral sobre official_frozen | 10k × 64, lr 1,5e-5 | 9,55 / 2,53 |
| ofaux_virgil | rama lateral sobre official_frozen | 10k × 64, lr 1,5e-5 | 9,56 / 2,55 |
| virgil_vit (con bug) | swap | 30k × 64 | 15,32 / 8,61 |
| r3m (con bug) | swap | 30k × 64 | 16,15 / 11,16 |
| vc1 (con bug) | swap | 30k × 64 | 16,41 / 13,19 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; un modelo de ~3,7B en fp16 requiere del orden de 8 GB solo para pesos, más memoria para activaciones y el encoder visual.
- GPU recomendadas: el autor reporta latencias medidas en H100 (120 ms por chunk en oficial, 225 ms en rama lateral). No se documentan pruebas en otras GPU.
- GPU de consumo: no confirmado; por tamaño de pesos (~7,4 GB en fp16) podría caber en GPUs de 16–24 GB, pero no hay datos publicados.
- Despliegue: scripts propios en `code/` sobre LeRobot (`lerobot_rollout_pi05.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia: 120 ms por chunk (oficial) y 225 ms por chunk (rama lateral) en H100 según la model card.
- Almacenamiento: el repo completo ocupa 243,9 GB; conviene descargar solo la carpeta de la variante deseada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / chunk | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| so101-stack-cup-v3-pi05 (este) | ~3,7B (oficial), ~0,45B entrenables en rama lateral | chunk de 50 acciones | error 9,53 / 2,56 (oficial) | no disponible | Hugging Face, repo de 243,9 GB |
| lerobot/pi05-base | ~3,7B | chunk de 50 acciones | no disponible (modelo base, sin fine-tuning en esta tarea) | no disponible | Hugging Face |
| Políticas SO-101 alternativas en LeRobot | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada; la comparación cuantitativa solo es posible entre las variantes internas del propio repositorio.

## Limitaciones y advertencias

- Modelo específico de una única tarea (apilar vasos con SO-101); no generaliza a otras tareas sin reentrenamiento.
- Evaluación únicamente en bucle abierto sobre 8 episodios; no hay resultados en bucle cerrado ni en robot real publicados en la información disponible.
- Bug documentado de normalización en VIRGIL que degrada los checkpoints `virgil_vit`, `virgil_vit_5k` y `virgil_vit_15k`; usar las variantes `virgil_fix_*` o `aux_virgil_vit*`.
- Las variantes con R3M requieren copiar `r3m_home/.r3m` a `~/.r3m` para evitar la descarga desde Google Drive.
- La rama lateral duplica el tiempo de inferencia por chunk (225 ms frente a 120 ms en H100).
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Repositorio de 243,9 GB: riesgo de consumo de almacenamiento si se descarga completo.
- Sin información sobre sesgos, alucinación o multilingüismo, ya que no es un modelo de lenguaje.
- Fecha de creación declarada (2026-11-05) posterior a la fecha de consulta habitual; verificar la vigencia de los artefactos antes de usarlos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tmhoanggg/so101-stack-cup-v3-pi05
- Modelo base: https://huggingface.co/lerobot/pi05-base
- Dataset de entrenamiento: https://huggingface.co/datasets/tmhoanggg/so101-stack-cup-v3
- Código del encoder VIRGIL/R3M: https://github.com/tmhoanggg/r3m
- LeRobot (librería): https://github.com/huggingface/lerobot
