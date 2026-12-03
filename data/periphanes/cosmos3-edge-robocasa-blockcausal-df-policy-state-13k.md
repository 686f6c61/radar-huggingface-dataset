# periphanes/cosmos3-edge-robocasa-blockcausal-df-policy-state-13k

## Resumen

Cosmos3-Edge · RoboCasa · block-causal diffusion forcing · policy + state es un checkpoint de investigación derivado de NVIDIA Cosmos3-Edge, un modelo omni de tipo mixture-of-transformers (MoT) de aproximadamente 4B parámetros. El autor, periphanes, lo ha post-entrenado sobre cuatro tareas de cocina del simulador RoboCasa v0.2 para que funcione simultáneamente como world model causal y como política robótica: a partir de una observación, una instrucción en lenguaje natural y el estado propioceptivo del robot, genera el vídeo futuro y un chunk de 64 acciones.

La innovación técnica central es el uso de atención block-causal (difusión forzada): la atención es completa dentro de un frame latente y causal entre frames, lo que permite cachear exactamente las claves y valores de los frames ya generados. Esto lo convierte en una base interesante para investigación sobre streaming con KV-cache y modelos de mundo causales, no en un controlador de robot listo para producción.

El propio autor es explícito sobre el estado del artefacto: como política resuelve 1 de 40 episodios en bucle cerrado (IC 95%: 0-13%), y ese único éxito no se reprodujo en una repetición con semilla fija, por lo que debe tratarse como azar. Es, por tanto, un punto de partida para experimentación en video-acción causal, no un componente desplegable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-transformers (MoT) omni con atención block-causal (diffusion forcing); base Cosmos3-Edge |
| Parámetros totales | 3.369.657.024 (~3,37B, según safetensors) |
| Parámetros activos | no disponible |
| Longitud de contexto | 65 frames de vídeo (17 frames latentes) + 64 acciones + 1 token de estado; 16k tokens empaquetados por GPU en entrenamiento |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (las instrucciones de RoboCasa están en inglés) |
| Licencia | OpenMDW 1.1 (heredada de NVIDIA Cosmos3-Edge) |
| Formato de pesos | safetensors + config.json (export de cosmos_framework); requiere vision tower de nvidia/Cosmos3-Edge y VAE de Wan2.2 |

## Arquitectura y entrenamiento

El modelo parte de Cosmos3-Edge, un omni MoT de ~4B parámetros, y se post-entrena manteniendo en todo momento atención block-causal con diffusion forcing (modo `block_causal`, flex attention sin NATTEN). La atención es completa dentro de cada frame latente y causal entre frames, lo que habilita el cacheo exacto de K/V de frames ya completados. El entrenamiento se realizó en 4× A100-80GB en tres etapas: 5.000 pasos de dinámica directa (primer frame + 64 acciones → 65 frames), 3.000 pasos conjuntos (dinámica directa, dinámica inversa y política muestreadas por muestra) y 5.000 pasos de política pura (vídeo + acciones desde el frame 0) con un token de estado propioceptivo; el checkpoint publicado son los pesos EMA al final de la tercera etapa.

Hiperparámetros: learning rate 1e-4 (cabeza de acción a 5×), grad clip 0.1, 16k tokens empaquetados por GPU, schedule de ruido escalar independiente para acciones (`independent_action_schedule`, `shift_action=1`). Los datos son demos MimicGen de RoboCasa v0.2 en formato GR00T LeRobot del dataset público `nvidia/PhysicalAI-Robotics-GR00T-X-Embodiment-Sim` (`single_panda_gripper.*`), restringidas a cuatro tareas (PnPCounterToMicrowave, PnPCabToCounter, OpenDoubleDoor y PnPCounterToSink), con 1.000 episodios por tarea y 10 reservados por tarea.

Contrato de entrada/salida: vídeo de 65 frames (17 latentes) a 384×256 (vista de muñeca 256×256 arriba, vistas izquierda y derecha 128×128 abajo); acción de 64×10-D `[eef_pos_delta(3), rot6d(6), gripper(1)]` normalizada por cuantiles con `robocasa_action_stats.json` y rellenada a 64, con domain id 5; un token de estado limpio delante de las acciones con 10-D `[eef_pos(3), rot6d(6), finger_opening(1)]` en el frame base del robot, normalizado con `robocasa_state_stats.json`; y la instrucción de RoboCasa como caption.

## Capacidades

- Generación conjunta de vídeo futuro y chunk de acciones de 64 pasos a partir de una sola observación.
- Modelado de mundo causal con cacheo exacto de K/V por frame, apto para investigación en streaming y gestión de memoria.
- Política condicionada por instrucción en lenguaje natural y estado propioceptivo del robot.
- Soporte de dinámica directa (predicción de vídeo dadas acciones) y dinámica inversa (inferencia de acciones dado vídeo), gracias al entrenamiento conjunto de la etapa 2.
- Predicción de acciones de efector final en espacio de deltas con rotación 6D y apertura de pinza.
- Generación de vistas múltiples: muñeca, izquierda y derecha.
- No se ha documentado soporte de tool calling, agentes multi-paso ni capacidades de audio.

## Casos de uso

- Investigación en world models causales: usar el checkpoint como base para estudiar streaming con KV-cache exacto y comparar estrategias de atención block-causal frente a atención completa.
- Punto de partida para post-entrenamiento de políticas robóticas: el linaje de tres etapas y los scripts de export de `cosmos_framework` sirven de plantilla para adaptar Cosmos3-Edge a nuevos conjuntos de tareas.
- Evaluación de dinámica directa en simulación: generar rollouts de vídeo condicionados por acciones ground-truth para medir PSNR/SSIM y estudiar la deriva de la vista de muñeca.
- Estudio de dinámica inversa: inferir acciones a partir de vídeo para etiquetado automático o análisis de demos.
- Benchmark de recetas de entrenamiento: el autor documenta que el grad clip 0.1 frente a normas de gradiente de 3-14 encoge cada actualización entre 30 y 140 veces, lo que convierte este checkpoint en un caso de estudio reproducible sobre recetas de política.
- Docencia y prototipado en robótica simulada: experimentar con RoboCasa v0.2 y robosuite sin partir de cero, asumiendo que la política no completa tareas.

## Benchmarks y rendimiento

| Evaluación | Métrica | Resultado |
|---|---|---|
| Bucle cerrado RoboCasa v0.2 (semillas 0-9, 16 acciones por chunk) | OpenDoubleDoor | 1/10 |
| Bucle cerrado RoboCasa v0.2 | PnPCabToCounter | 0/10 |
| Bucle cerrado RoboCasa v0.2 | PnPCounterToMicrowave | 0/10 |
| Bucle cerrado RoboCasa v0.2 | PnPCounterToSink | 0/10 |
| Bucle cerrado RoboCasa v0.2 | Total agrupado | 1/40 (IC 95%: 0-13%) |
| Acciones en bucle abierto (40 ventanas reservadas) | MSE normalizado | 0,222 (precisión de pinza 0,903) |
| Baseline de movimiento cero | MSE normalizado | 0,124 (precisión de pinza 0,906) |
| Baseline de acción media | MSE normalizado | 0,180 |
| Vídeo (12 episodios reservados, 3 ventanas encadenadas = 193 frames, acciones ground-truth) | PSNR por ventana | 16,3 / 14,8 / 14,1 dB |
| Vídeo, misma evaluación | SSIM por ventana | 0,61 / 0,56 / 0,54 |

El autor señala que el único éxito en bucle cerrado no se reprodujo en una repetición con semilla fija (no determinismo de GPU) y que la política no supera a los baselines triviales en bucle abierto. Las vistas en tercera persona siguen el movimiento del brazo; la vista de muñeca deriva y deforma objetos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con ~3,37B parámetros en safetensors, el peso en fp16 ronda los 6,7 GB (tamaño del repo), a lo que hay que sumar el vision tower de Cosmos3-Edge y el VAE de Wan2.2.
- GPU de entrenamiento documentadas: 4× A100-80GB.
- GPU recomendadas para inferencia: no disponible; por tamaño, una GPU con al menos 24 GB (RTX 3090/4090, A6000, L40S) es un punto de partida razonable, aunque no está verificado por el autor.
- ¿Cabe en GPU consumer? Probablemente sí en fp16 en GPUs de 24 GB o más, pero no hay confirmación ni cuantizaciones publicadas.
- Opciones de despliegue: export de `cosmos_framework` (safetensors + config.json); el servidor de política (`tools/policy_server.py`) y el harness de bucle cerrado de RoboCasa viven en repos de código privados del autor, previa solicitud de acceso. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Cosmos3-Edge RoboCasa block-causal) | ~3,37B | 65 frames + 64 acciones | World model causal + política | OpenMDW 1.1 | Pesos públicos; código de despliegue privado |
| nvidia/Cosmos3-Edge | ~4B (según model card) | no disponible | Omni MoT base | OpenMDW 1.1 | Público en Hugging Face |
| Políticas RoboCasa de NVIDIA (receta citada) | no disponible | chunks de 32 acciones | Política con vistas completas izquierda + muñeca | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Estado de investigación explícito: 1/40 episodios resueltos en bucle cerrado, con el único éxito atribuible a azar; no debe usarse como controlador de robot.
- No supera baselines triviales en bucle abierto (MSE 0,222 frente a 0,124 del baseline de movimiento cero).
- Deriva y deformación de objetos en la vista de muñeca en rollouts largos.
- El grad clip 0.1 frente a normas de gradiente de 3-14 encoge cada actualización entre 30 y 140 veces; la pérdida se estancó tras unos 10.000 pasos.
- Chunks de 64 pasos (3,2 s) y vistas laterales reducidas a 128×128 dificultan el problema de política frente a la receta de NVIDIA (clip 1.0, chunks de 32 pasos, vistas a resolución completa, ~128 muestras por paso).
- Cobertura limitada: solo 4 tareas, horizonte de 65 frames y split de objetos A.
- Idiomas no documentados; las instrucciones de entrenamiento están en inglés.
- Licencia OpenMDW 1.1: revisar sus condiciones antes de cualquier uso comercial; el modelo base y este derivado comparten licencia.
- El código necesario para inferencia en bucle cerrado (adaptador de datos, servidor de política, harness de RoboCasa) es privado y requiere solicitud al autor.
- Riesgo de alucinación visual: al ser un modelo generativo de vídeo, puede producir frames plausibles pero físicamente incorrectos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/periphanes/cosmos3-edge-robocasa-blockcausal-df-policy-state-13k
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge
- Dataset de demos: https://huggingface.co/datasets/nvidia/PhysicalAI-Robotics-GR00T-X-Embodiment-Sim
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
