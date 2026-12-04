# OpenRAL/rskill-cosmos3-franka_panda-libero

## Resumen

rskill-cosmos3-franka_panda-libero es un paquete de habilidad (rSkill) publicado por OpenRAL que empaqueta una política de manipulación visual-lenguaje-acción (VLA) para el robot Franka Panda en entornos de simulación LIBERO. No contiene pesos propios: es un manifiesto que fija y orquesta los pesos de `lerobot/Cosmos3-Edge-Policy-LIBERO`, un ajuste fino del modelo mundo-acción NVIDIA Cosmos 3 Edge realizado por el equipo de LeRobot sobre las cuatro suites de LIBERO (Spatial, Object, Goal y 10). El modelo subyacente combina una torre de visión-lenguaje Nemotron 3 Dense VL con un VAE Wan2.2 en una arquitectura Mixture-of-Transformers de 28 capas y anchura 2048.

El interés de esta ficha reside en que ejemplifica un patrón emergente: modelos mundo-acción (world action models) que denoising conjuntamente el chunk de acciones y el vídeo futuro de la escena, aunque en producción solo se retengan las acciones. La política recibe una instrucción en lenguaje natural, una vista en tercera persona y una vista de muñeca, y emite un chunk de 16 pasos de deltas del efector final que se ejecutan completos antes de volver a muestrear.

El modelo declara un 97,95 % de éxito medio sobre LIBERO (500 episodios por suite, MuJoCo 2.3.7, A800), cifra aportada por el autor upstream y no reproducida por OpenRAL. Requiere al menos 14,1 GB de VRAM en bf16 (16 GB recomendados) y una latencia de muestreo de unos 2500 ms por chunk, lo que lo sitúa en el rango de políticas de investigación más que de control reactivo de alta frecuencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (Nemotron 3 Dense VL, 28 capas, anchura 2048) + VAE Wan2.2; modelo mundo-acción |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (único formato declarado en el manifiesto) |
| Idiomas soportados | en (inglés) |
| Licencia | openmdw-1.1 (pesos); código OpenRAL Apache-2.0 |
| Formato de pesos | LeRobot (checkpoint `lerobot/Cosmos3-Edge-Policy-LIBERO`, commit `9d4de4350e416c12babc9a42db01ab0c5df9f82f`) |

Otros parámetros relevantes del manifiesto:

| Parametro | Valor |
|---|---|
| chunk_size / n_action_steps | 16 / 16 |
| Dimensión de estado / acción | 8 / 7 |
| Muestreo | UniPC, 30 pasos, sin classifier-free guidance |
| VRAM mínima (bf16) | 14,1 GB (pico medido, renderer incluido) |
| Latencia | ~2500 ms |
| Runtime | PyTorch |
| Robot soportado | Franka Panda (LIBERO, MuJoCo), control OSC delta |

## Arquitectura y entrenamiento

Cosmos 3 Edge es un modelo mundo-acción: un transformer que, condicionado por la instrucción de tarea y las dos vistas de cámara (tercera persona y muñeca, ambas a 256x256 y rotadas 180° según el dataset), denoising simultáneamente un chunk de 16 acciones y el vídeo futuro de la escena. La torre de visión-lenguaje es un Nemotron 3 Dense VL configurado como Mixture-of-Transformers de 28 capas y anchura 2048, acoplado a un VAE Wan2.2 para la parte visual. En esta habilidad el vídeo generado se descarta y solo se conservan las acciones, de modo que el coste computacional del decodificador de vídeo no se paga en inferencia.

El ajuste fino se realizó sobre las cuatro suites de LIBERO (Spatial, Object, Goal y 10) usando el dataset `lerobot/LIBERO-Cosmos3`, partiendo del checkpoint base `nvidia/Cosmos3-Edge` convertido a formato LeRobot. Se emplean los pesos EMA en la actualización 4000 del optimizador. La salida del modelo es un vector de 10 dimensiones `[dpos(3), rot6d(6), gripper]` que el postprocesador desnormaliza y un paso específico de LeRobot (`Cosmos3LiberoActionProcessorStep`) convierte en el comando LIBERO de 7 dimensiones (ángulo-eje y gripper −1 abierto / +1 cerrado). El estado de 8 dimensiones (`eef_pos`, ángulo-eje, `gripper_qpos`) se declara en el contrato pero el modelo no lo utiliza (`use_state: false`).

## Capacidades

- Manipulación de mesa tipo pick-and-place sobre las tareas de LIBERO Spatial, Object, Goal y 10.
- Control de efector final mediante deltas OSC (posición, orientación en ángulo-eje y apertura/cierre de pinza).
- Condicionamiento por instrucción en lenguaje natural (inglés) junto con dos vistas RGB.
- Ejecución de chunks de 16 acciones antes de volver a muestrear, lo que reduce la frecuencia de inferencia.
- Generación interna del vídeo futuro de la escena como señal auxiliar de denoising (descartado en la salida).
- Integración in-process con LeRobot mediante `Cosmos3Policy` (requiere lerobot >= 0.7).
- No soporta tool calling, function calling, agentes multi-paso ni otras modalidades (audio, texto libre) en esta configuración.

## Casos de uso

- Evaluación de políticas VLA en simulación: usar `openral benchmark run --suite libero_spatial` para medir el éxito de la política sobre tareas LIBERO con semillas controladas, aprovechando que el manifiesto fija el commit exacto de los pesos para reproducibilidad.
- Investigación en modelos mundo-acción: comparar el rendimiento de una política que denoising acciones y vídeo frente a políticas puramente de imitación, manteniendo el mismo entorno y dataset.
- Desarrollo de pipelines de control para Franka Panda en MuJoCo: la salida de 7 dimensiones con convención OSC encaja directamente con el controlador de LIBERO sin adaptadores adicionales.
- Docencia y prototipado de robótica de manipulación: el paquete incluye contrato de observación/acción explícito y comandos de arranque, lo que facilita montar un banco de pruebas reproducible en una GPU de 16 GB.
- Validación de integraciones LeRobot: sirve como referencia para verificar que un `Cosmos3Policy` cargado en bf16 produce comandos coherentes con `lerobot-eval` en LIBERO.
- Estudio de latencia y throughput en robótica: con ~2500 ms por chunk de 16 pasos, permite analizar el compromiso entre frecuencia efectiva de control y coste de muestreo en políticas de difusión.
- Base para ajuste fino posterior: al estar en formato LeRobot y con el dataset LIBERO-Cosmos3 público, puede reutilizarse como punto de partida para nuevas suites o variantes de robot.

## Benchmarks y rendimiento

El autor upstream declara un 97,95 % de éxito medio sobre LIBERO (500 episodios por suite, MuJoCo 2.3.7, A800). OpenRAL no reproduce esas cifras y solo documenta una ejecución puntual: LIBERO-Spatial tarea 0, semilla 0, éxito en 75 pasos sobre RTX 5090 en bf16.

| Benchmark | Resultado | Condiciones | Fuente |
|---|---|---|---|
| LIBERO Spatial / Object / Goal / 10 (media) | 97,95 % éxito | 500 episodios por suite, MuJoCo 2.3.7, A800 | Autor upstream (no reproducido) |
| LIBERO-Spatial tarea 0 | Éxito en 75 pasos | Semilla 0, bf16, RTX 5090 | OpenRAL (ejecución registrada) |

No se han publicado resultados desglosados por suite ni comparaciones con otras políticas en la información disponible.

## Requisitos de hardware

- VRAM mínima: 14,1 GB en bf16 (pico medido, renderer incluido); se recomienda una GPU con al menos 16 GB.
- GPU recomendadas: RTX 5090 (usada en la ejecución registrada), A800 (usada para los benchmarks upstream); cualquier GPU con >= 16 GB y soporte CUDA.
- Cabe en GPU de consumo: sí, en modelos con 16 GB o más (RTX 4080/4090/5090, entre otras).
- Despliegue: PyTorch con LeRobot >= 0.7 (`lerobot.policies.cosmos3`), ejecución in-process vía `Cosmos3Policy`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de política).
- Latencia: ~2500 ms por chunk de 16 acciones (UniPC, 30 pasos, sin CFG).
- Throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. Como referencia cualitativa, esta habilidad se apoya en el mismo checkpoint que `lerobot/Cosmos3-Edge-Policy-LIBERO` (del que es un manifiesto) y difiere de un uso del modelo base `nvidia/Cosmos3-Edge` como razonador (torre de texto para planificación S2), que no es el propósito de este paquete.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rskill-cosmos3-franka_panda-libero | no disponible | no disponible | 97,95 % LIBERO (upstream) | openmdw-1.1 | Hugging Face |
| lerobot/Cosmos3-Edge-Policy-LIBERO | no disponible | no disponible | mismo checkpoint | no disponible | Hugging Face |
| nvidia/Cosmos3-Edge (base) | no disponible | no disponible | no aplica (razonador) | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo simulación: la habilidad está validada en LIBERO/MuJoCo con control OSC delta; no se documenta transferencia a un Franka Panda físico.
- Un único embodiment: únicamente `franka_panda`; no sirve para otros robots sin reentrenamiento.
- Idioma: instrucciones solo en inglés.
- Latencia alta: ~2500 ms por chunk limita la frecuencia efectiva de control a ~6,4 Hz (16 acciones por chunk), insuficiente para tareas que requieran reactividad alta.
- El paquete no contiene pesos: depende del commit fijado de `lerobot/Cosmos3-Edge-Policy-LIBERO`; si ese repositorio cambia o desaparece, la habilidad deja de ser reproducible.
- Las cifras de éxito son del autor upstream y no han sido reproducidas por OpenRAL; deben tratarse con cautela.
- Riesgo de alucinación visual y de acciones fuera de distribución ante escenas o instrucciones distintas de las de LIBERO.
- Licencia openmdw-1.1 con implicaciones para uso comercial que deben revisarse antes de producción; el código OpenRAL es Apache-2.0.
- El estado de 8 dimensiones se declara pero no se usa (`use_state: false`), lo que puede sorprender a quien espere condicionamiento por propriocepción.
- Sin soporte declarado de tool calling, agentes o multimodalidad más allá de las dos vistas RGB.

## Enlaces

- Hugging Face: https://huggingface.co/OpenRAL/rskill-cosmos3-franka_panda-libero
- Pesos: https://huggingface.co/lerobot/Cosmos3-Edge-Policy-LIBERO
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge
- Dataset: https://huggingface.co/datasets/lerobot/LIBERO-Cosmos3
- Paper: https://arxiv.org/abs/2606.02800
- Código: https://github.com/NVIDIA/cosmos-framework
