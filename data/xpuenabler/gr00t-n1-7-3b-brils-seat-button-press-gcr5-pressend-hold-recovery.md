# xpuenabler/GR00T-N1.7-3B-brils-seat-button-press-gcr5-pressend-hold-recovery

## Resumen

`xpuenabler/GR00T-N1.7-3B-brils-seat-button-press-gcr5-pressend-hold-recovery` es un ajuste fino de un modelo de vision-lenguaje-accion (VLA) de NVIDIA, la familia GR00T N1.7, especializado en una tarea robotica concreta: presionar un boton de asiento con un robot manipulador GCR5, mantener la presion y recuperarse de una posicion inicial erronea. Lo publica el usuario `xpuenabler` sobre el checkpoint base `geonmin-kim/GR00T-N1.7-3B-brils-seat-button-press-gcr5`, entrenado originalmente con episodios completos.

El modelo parte de un backbone de 3B parametros aproximadamente (configuracion `nvidia/Cosmos-Reason2-2B`, compatible con `Qwen/Qwen3-VL-2B-Instruct`) y solo se ajustan el proyector y la cabeza de accion de difusion, manteniendo congelados el LLM y el codificador de vision. El entrenamiento adicional utiliza 200 episodios (43 826 fotogramas) que combinan episodios de "press-end + 2 s hold" con 75 episodios cortos de recuperacion, disenados para ensenar a la politica a corregir una posicion situada al lado del objetivo.

Su relevancia es acotada pero practica: es un ejemplo de fine-tuning de VLA sobre datos propios para una tarea de manipulacion especifica, con checkpoints intermedios cada 2500 pasos (hasta 20 000), lo que permite evaluar el sobreajuste y la estabilidad del entrenamiento en robotica. No es un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) basada en GR00T N1.7; backbone `nvidia/Cosmos-Reason2-2B` (compatible con `Qwen/Qwen3-VL-2B-Instruct`) con proyector y cabeza de accion de difusion |
| Parametros totales | ~3B (segun el nombre del checkpoint; no se detalla el desglose exacto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License Agreement (`license: other`, `license_name: nvidia-open-model-license`) |
| Formato de pesos | safetensors (checkpoints de LeRobot/Isaac-GR00T con configs, estadisticas y estado del trainer) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GR00T N1.7 de NVIDIA: un backbone de vision-lenguaje (`Cosmos-Reason2-2B`, compatible con `Qwen3-VL-2B-Instruct`) acoplado a un proyector y a una cabeza de accion de difusion que genera chunks de 16 pasos de accion relativos al estado actual. La entrada incluye dos camaras (`top` y `wrist`, fotograma actual) y un estado de 6 posiciones articulares en radianes; la salida es el chunk de acciones. El embodiment tag es `NEW_EMBODIMENT`, con configuracion de modalidad en `brils_gcr5_config.py` y `modality.json`.

El ajuste fino se realizo sobre el checkpoint `geonmin-kim/GR00T-N1.7-3B-brils-seat-button-press-gcr5` (20 000 pasos sobre episodios completos) usando el dataset `geonmin-kim/brils-seat-button-press-gcr5-pressend-hold-recovery` (revision `8e35691`), con 200 episodios y 43 826 fotogramas: episodios 0-124 de press-end + 2 s hold y 75 episodios cortos de recuperacion que empiezan al lado del objetivo, retroceden, se colocan sobre el objetivo, presionan y mantienen. Se entrenaron 20 000 pasos con batch global 64, learning rate 1e-4 con warmup del 5 % y decaimiento coseno, weight decay 1e-5, y data augmentation de color jitter (brillo 0.3, contraste 0.4, saturacion 0.5, hue 0.08). Solo se ajustaron proyector y cabeza de accion; LLM y codificador de vision permanecieron congelados. Hardware: 1x RTX PRO 6000 de 96 GB. Codigo: `NVIDIA/Isaac-GR00T` `main` (`83485ee`, `gr00t/experiment/launch_finetune.py`). Las estadisticas se recalcularon sobre el dataset combinado (`statistics.json`).

## Capacidades

- Generacion de acciones roboticas de manipulacion (chunks de 16 pasos) condicionadas por observaciones visuales de dos camaras y estado articular.
- Control de una tarea especifica: presionar un boton de asiento, mantener la presion 2 segundos y recuperarse desde una posicion inicial al lado del objetivo.
- Recuperacion ante desviaciones: los episodios de recuperacion ensenan a la politica a retroceder y recolocarse sobre el objetivo.
- Integracion con el ecosistema LeRobot e Isaac-GR00T mediante `Gr00tPolicy` y `EmbodimentTag.NEW_EMBODIMENT`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general, audio ni multilingueismo; el modelo esta orientado exclusivamente a la politica de control.

## Casos de uso

- Automatizacion de pruebas de pulsadores en linea de montaje: el modelo ejecuta la secuencia de aproximacion, presion y mantenimiento sobre un boton de asiento, con recuperacion si la posicion inicial es incorrecta.
- Robotica de manipulacion con GCR5: integracion en un brazo GCR5 como politica de bajo nivel para tareas de pulsacion con contacto sostenido.
- Investigacion en fine-tuning de VLA: sirve como referencia reproducible de ajuste fino con proyector y cabeza de accion congelando el backbone, con checkpoints intermedios cada 2500 pasos para estudiar convergencia.
- Evaluacion de estrategias de recuperacion: los 75 episodios de recuperacion permiten comparar el modelo frente al hermano sin recuperacion (`...-pressend-hold`) en escenarios de desviacion inicial.
- Prototipado en simulacion o laboratorio con Isaac-GR00T: carga mediante `Gr00tPolicy` con `device="cuda"` para validar la politica antes de desplegar en hardware real.
- Generacion de datos sinteticos de trayectorias: la cabeza de difusion produce chunks de accion que pueden usarse como referencia para comparar con trayectorias teleoperadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento se realizo en 1x RTX PRO 6000 de 96 GB. Un modelo de ~3B en precision completa (fp16/bf16) requiere del orden de 6-8 GB solo para pesos, mas overhead de vision y cabeza de difusion; no se confirma la cifra exacta.
- GPU recomendadas: RTX PRO 6000 96 GB (usada en entrenamiento); para inferencia se espera que quepan en GPUs consumer de gama alta (RTX 4090, 24 GB) si el backbone se carga en bf16, aunque no esta documentado.
- Cabe en consumer GPU: probablemente si en RTX 4090/3090 con bf16, no confirmado en la informacion disponible.
- Opciones de despliegue: `Gr00tPolicy` de Isaac-GR00T (`gr00t.policy.gr00t_policy`), ecosistema LeRobot. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un VLA de accion).
- Latencia y throughput: no disponibles.
- Nota: el backbone `nvidia/Cosmos-Reason2-2B` es gated; sin acceso, se puede apuntar `model_name` en `config.json` y `processor_config.json` a una copia local de `Qwen/Qwen3-VL-2B-Instruct`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `xpuenabler/GR00T-N1.7-3B-brils-seat-button-press-gcr5-pressend-hold-recovery` (este) | ~3B | no disponible | VLA, press + hold + recovery | NVIDIA Open Model License | Hugging Face (0 descargas, 0 likes) |
| `xpuenabler/GR00T-N1.7-3B-brils-seat-button-press-gcr5-pressend-hold` | ~3B | no disponible | VLA, press + hold sin recuperacion | NVIDIA Open Model License | Hugging Face |
| `geonmin-kim/GR00T-N1.7-3B-brils-seat-button-press-gcr5` | ~3B | no disponible | VLA, episodios completos | NVIDIA Open Model License | Hugging Face |
| `nvidia/GR00T-N1.7-3B` | ~3B | no disponible | VLA general de NVIDIA | NVIDIA Open Model License | Hugging Face (gated) |

## Limitaciones y advertencias

- Modelo altamente especializado: solo cubre la tarea de presionar un boton de asiento con un GCR5; no generaliza a otras tareas sin reentrenamiento.
- Dependencia del backbone gated `nvidia/Cosmos-Reason2-2B`; requiere acceso o sustitucion manual por `Qwen/Qwen3-VL-2B-Instruct`.
- Licencia NVIDIA Open Model License: revisar terminos antes de uso comercial; el modelo deriva de `nvidia/GR00T-N1.7-3B`.
- La model card incluye una nota de confidencialidad de Nota Inc. ("CONFIDENTIAL AND PROPRIETARY © 2026 Nota Inc."), lo que anade incertidumbre sobre el regimen de uso; conviene verificar con el autor.
- Sin benchmarks publicados ni metricas de exito en tarea; el rendimiento real no esta cuantificado.
- Sin datos de sesgos, alucinacion linguistica ni cobertura multilingue (no aplica a un VLA de accion, pero no se documenta).
- Riesgo de sobreajuste a las condiciones de laboratorio (iluminacion, camaras `top`/`wrist`, embodiment `NEW_EMBODIMENT`); la generalizacion a otros montajes no esta verificada.
- Los estados del optimizador no se incluyen en los checkpoints, lo que limita reanudar el entrenamiento exactamente.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/xpuenabler/GR00T-N1.7-3B-brils-seat-button-press-gcr5-pressend-hold-recovery
- Modelo base: https://huggingface.co/geonmin-kim/GR00T-N1.7-3B-brils-seat-button-press-gcr5
- Dataset: https://huggingface.co/datasets/geonmin-kim/brils-seat-button-press-gcr5-pressend-hold-recovery
- Modelo hermano (sin recuperacion): https://huggingface.co/xpuenabler/GR00T-N1.7-3B-brils-seat-button-press-gcr5-pressend-hold
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Codigo Isaac-GR00T: https://github.com/NVIDIA/Isaac-GR00T
- Backbone: https://huggingface.co/nvidia/Cosmos-Reason2-2B (gated) y https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
