# OpenRAL/rskill-act-franka_panda-libero-fp32

## Resumen

rskill-act-franka_panda-libero-fp32 es un paquete de política robótica publicado por OpenRAL que envuelve un Action Chunking Transformer (ACT, Zhao et al., 2023) ajustado sobre el conjunto de datos LIBERO. El modelo implementa una política visión-lenguaje-acción (VLA) para el embodiment Franka Panda en simulación LIBERO, tomando dos imágenes RGB de 256×256, un vector de estado propioceptivo de 8 dimensiones y emitiendo una secuencia de 7 dimensiones de acción (delta de efector final más gripper) en bloques de 100 pasos.

La relevancia de este checkpoint radica en su empaquetado como rSkill de OpenRAL: incluye un manifiesto con contratos explícitos de cámara y estado, preprocesamiento de imágenes (incluido un flip de 180 grados requerido por el dataset LIBERO), y scripts de reproducción para simulación. Está pensado como referencia reproducible para evaluar políticas ACT en tareas de manipulación, no como un modelo de propósito general.

El modelo se distribuye en fp32 con runtime PyTorch, licencia Apache-2.0 y uso comercial permitido. No es un modelo de lenguaje: es una política de control entrenada para un robot concreto y un conjunto de tareas concreto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Action Chunking Transformer (ACT): backbone ResNet-18, 4+1 capas encoder/decoder, VAE latente |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de política por chunk de 100 pasos) |
| Tipos de cuantización | fp32 (único formato distribuido) |
| Idiomas soportados | en (etiqueta de idioma del repositorio; el modelo no procesa lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (librería LeRobot) |
| Entrada de imagen | 2 × RGB 256×256, float32 (`observation.images.image`, `observation.images.image2`) |
| Estado propioceptivo | vector de 8 dimensiones, float32 (pos3 + axisangle3 + grip2) |
| Acción | 7 dimensiones (delta-EEF + gripper) |
| Chunk size | 100 |
| Runtime | PyTorch |
| Latencia declarada | 100 ms |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT propuesta por Zhao et al. (2023): un transformer encoder-decoder con backbone ResNet-18 para extraer características visuales de dos cámaras, cuatro capas de encoder y una de decoder, y un VAE latente que modela la variabilidad de las demostraciones. La política predice un chunk de 100 acciones de forma autorregresiva sobre el chunk, lo que reduce el error de compounding típico en políticas paso a paso.

El ajuste se realizó sobre el dataset `HuggingFaceVLA/libero` (Apache-2.0), el mismo conjunto utilizado por otros checkpoints LIBERO del ecosistema (smolvla, pi05, xvla). Los pesos subyacentes provienen de `hf://Deepkar/libero-test-act`. El paquete añade un manifiesto OpenRAL con el contrato de estado (dimensión 8, layout pos3 + axisangle3 + grip2) y un bloque de preprocesamiento de imagen que aplica un flip de 180 grados (necesario porque el dataset LIBERO se captura rotado) y renombra las claves `camera1`/`camera2` a `image`/`image2`.

## Capacidades

- Control robótico de manipulación para el embodiment Franka Panda en simulación LIBERO.
- Política visión-acción con dos vistas RGB simultáneas (agentview y eye-in-hand).
- Predicción de chunks de 100 acciones de 7 dimensiones (delta del efector final más gripper).
- Integración con el estado propioceptivo de 8 dimensiones del backend LIBERO de OpenRAL.
- Reproducción en simulación mediante `openral sim run` con configuración YAML incluida.
- Evaluación mediante `openral benchmark run --suite libero_spatial`.
- No soporta generación de texto, tool calling, agentes multi-paso ni capacidades multilingües: es una política de control, no un modelo de lenguaje.

## Casos de uso

- Evaluación reproducible de políticas ACT en LIBERO-Spatial: el paquete incluye configuración de simulación y scripts que permiten ejecutar un rollout de 100 pasos sobre `libero_spatial/0` y barrer tareas con `--task libero_spatial/<n>`, facilitando la comparación entre checkpoints.
- Referencia de contrato de cámara y estado para integraciones robóticas: el manifiesto documenta el mapeo `camera1`/`camera2` a `image`/`image2`, el flip de 180 grados y el layout de 8 dimensiones del estado, útil como plantilla para empaquetar otras políticas en el formato rSkill.
- Validación de pipelines de simulación a realidad: al estar entrenado sobre LIBERO con el mismo layout de estado que el backend de OpenRAL, sirve como punto de partida para comprobar la consistencia del pipeline antes de desplegar políticas más grandes.
- Investigación en chunking de acciones: con `chunk_size=100` y VAE latente, el modelo permite estudiar el efecto del horizonte de predicción sobre la tasa de éxito en tareas de manipulación de precisión.
- Benchmarking interno de infraestructura de inferencia robótica: la latencia declarada de 100 ms y el runtime PyTorch permiten medir throughput de política en GPUs consumer antes de escalar a modelos VLA más pesados.
- Docencia y prototipado en robótica: el paquete autocontenido (pesos, manifiesto, YAML de simulación y comandos `just`) reduce la fricción para reproducir un experimento ACT completo en un entorno LIBERO.

## Benchmarks y rendimiento

El paquete incluye `eval/libero_spatial.json` con una ejecución de smoke-scale: 1 episodio por tarea (semilla 0, máximo 220 pasos) sobre las 10 tareas de LIBERO-Spatial.

| Métrica | Valor | Notas |
|---|---|---|
| avg_success_rate (LIBERO-Spatial) | 0.5 | 1 episodio por tarea, semilla 0; tareas 2–6 exitosas |
| Spot-check `libero_spatial/2` | is_success=True en ~91 pasos, reward 1.0 | Una sola semilla |
| Protocolo | Smoke-scale | No es el protocolo publicado; usar como cobertura, no como cifra principal |

No se han publicado resultados de benchmarks con el protocolo oficial de LIBERO en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en el manifiesto (`min_vram_gb: null`). Por el tamaño del backbone ResNet-18 y el transformer de 4+1 capas en fp32, es esperable que quepa en GPUs consumer de gama media, pero no hay cifra oficial.
- GPU recomendadas: no disponible. El modelo es lo suficientemente pequeño para ejecutarse en GPUs consumer, aunque no se especifica un modelo concreto.
- Cabe en GPU consumer: sí, previsiblemente, dado el tamaño del backbone y el dtype fp32; sin cifra oficial de VRAM.
- Opciones de despliegue: runtime PyTorch con la librería LeRobot; integración con OpenRAL mediante `openral sim run` y `openral benchmark run`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a una política robótica).
- Latencia: 100 ms declarada en el manifiesto (`latency_ms: 100.0`).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Acción | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rskill-act-franka_panda-libero-fp32 | ACT (ResNet-18 + transformer 4+1, VAE, chunk 100) | 2×RGB 256×256 + estado 8-D | 7-D delta-EEF + gripper | Apache-2.0 | Hugging Face (OpenRAL) |
| smolvla (checkpoints LIBERO) | VLA | RGB + estado | según embodiment | no disponible en esta ficha | Hugging Face |
| pi05 (checkpoints LIBERO) | VLA | RGB + estado | según embodiment | no disponible en esta ficha | Hugging Face |
| xvla (checkpoints LIBERO) | VLA | RGB + estado | según embodiment | no disponible en esta ficha | Hugging Face |

Los tres modelos citados se mencionan en la model card como checkpoints ajustados sobre `HuggingFaceVLA/libero`, pero no se proporcionan sus especificaciones detalladas ni resultados comparativos en la información disponible. No se dispone de una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo específico para simulación LIBERO con Franka Panda: no está validado en robot físico ni en otros embodiments.
- El benchmark incluido es smoke-scale (1 episodio por tarea, semilla 0) y no debe interpretarse como rendimiento oficial; el 0.5 de avg_success_rate tiene alta varianza.
- No procesa lenguaje natural pese a la etiqueta `vision-language-action`: es una política visión-acción sin componente de instrucciones textuales.
- Requiere preprocesamiento específico (flip de 180 grados y renombrado de claves de cámara); omitirlo degrada el rendimiento.
- El layout de estado debe respetarse exactamente (pos3 + axisangle3 + grip2, 8 dimensiones); un desajuste de cuaterniones frente a ángulos de Euler invalida la política.
- Licencia Apache-2.0 con uso comercial permitido (`is_commercial_use_allowed: true`), pero la licencia cubre el paquete y los pesos upstream; el uso en producción física requeriría validación adicional no cubierta por el autor.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de acciones erróneas en estados fuera de distribución.
- Sin datos de parámetros totales ni VRAM mínima declarada; la planificación de despliegue debe hacerse por medición empírica.

## Enlaces

- Hugging Face: https://huggingface.co/OpenRAL/rskill-act-franka_panda-libero-fp32
- Pesos upstream: https://huggingface.co/Deepkar/libero-test-act
- Dataset: https://huggingface.co/datasets/HuggingFaceVLA/libero
- Paper ACT (Zhao et al., 2023): https://arxiv.org/abs/2304.13705
- Vídeo de fallo en LIBERO-Spatial: https://huggingface.co/datasets/OpenRAL/website-media/resolve/main/benchmarks/libero-spatial_act_fail/full.mp4
- Vídeo de fallo en Isaac pick: https://huggingface.co/datasets/OpenRAL/website-media/resolve/main/simulation/isaac-pick_act-libero_fail/full.mp4
- Catálogo de rSkills: https://openral.com/rskills
