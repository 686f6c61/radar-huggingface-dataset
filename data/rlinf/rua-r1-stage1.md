# RLinf/RUA-R1-Stage1

## Resumen

RUA-R1-Stage1 es un modelo de visión-lenguaje-acción (VLM orientado a agentes robóticos) desarrollado por RLinf y obtenido por post-entrenamiento de Qwen/Qwen3.8-27B mediante aprendizaje por refuerzo online asíncrono (DAGPO) en cinco simuladores heterogéneos: LIBERO, RoboLab-120, ManiSkill 3, Meta-World y ArkPaint. Cubre 218 tareas y 7.650 escenas de entrenamiento, sin demostraciones de robot y sin ajuste supervisado (SFT).

El problema que resuelve es la puesta a punto de un agente robótico generalista sin datos de demostración: en solo 65 pasos de RL alcanza un 52,2 % de media en nueve benchmarks, superando en 8,7 puntos porcentuales a Lento 1.0 (43,5 %), entrenado con supervisión de trayectorias. Además, transfiere de forma zero-shot a entornos no vistos: 73,2 % en LIBERO-PRO, 47,0 % en RoboTwin 2.0 (bimanual) y 24,0 % en RoboUniverse.

Es relevante porque sirve como punto de partida eficiente de un solo estadio y como inicialización del checkpoint completo RUA-R1 (200 pasos, 57,3 % de media), e incluye el stack RUA-Harness, DAGPO y RUA-Infra para RL encarnado sin demostraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen/Qwen3.8-27B; pipeline image-text-to-text / robotics) |
| Parametros totales | 27.356.728.560 (≈27,36 mil millones) |
| Parametros activos | No disponible |
| Longitud de contexto | 128k (presupuesto de despliegue por defecto; compactación `keep=10/4/4` hasta 115k) |
| Tipos de cuantizacion | No disponible (checkpoint publicado en bfloat16, 18 shards safetensors) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B y se post-entrena exclusivamente con RL online asíncrono mediante DAGPO (Decoupled Asynchronous Group Policy Optimization), que estabiliza la optimización multi-turno con desacoplamiento de ratios de tres políticas, equilibrando cuotas por simulador y fronteras de capacidad dentro de cada simulador. No se emplea SFT ni demostraciones de robot. El entrenamiento Stage 1 comprende 65 pasos sobre 7.650 escenas y 218 tareas en LIBERO, RoboLab-120, ManiSkill 3, Meta-World y ArkPaint.

La interfaz agente-robot, RUA-Harness, unifica percepción RGB-D calibrada (`view_env`, `segment`, `back_project`), coordenadas canónicas de base de montaje, TCP de agarre en la almohadilla interior, chunking de acciones no bloqueante por contacto (`execute_actions`, `K_max = 4`) y compactación dinámica de contexto entre morfologías. ArkPaint añade waypoints de pincel temporizados y `submit_painting`. La infraestructura RUA-Infra coordina colocación híbrida de GPU, liberación temprana de slots a granularidad de episodio y contrapresión por cuotas en buffer de listos.

## Capacidades

- Generación de texto y razonamiento multimodal sobre observaciones imagen-texto propias de robótica.
- Percepción 3D calibrada RGB-D mediante `view_env`, `segment` y `back_project`.
- Control de manipulación mediante `move_to`, `set_gripper` y ejecución de chunks de hasta 4 acciones.
- Razonamiento multi-paso y bucle de agente de hasta 100 turnos con compactación de contexto.
- Transferencia zero-shot entre morfologías y motores de simulación: brazo único, bimanual (RoboTwin 2.0, RoboDojo) y entornos OpenUSD (RoboUniverse).
- Tareas de pintura/brushwork con waypoints temporizados y envío de lienzo (ArkPaint).
- Compresión de tokens de episodio: 13,7k tokens por episodio en LIBERO-PRO frente a 40,8k del base (366 tokens/turno, 0,0 % de reintentos de esquema).
- Soporte multilingüe limitado al inglés.
- No hay información sobre visión general, audio ni tool calling fuera del harness descrito.

## Casos de uso

- Manipulación robótica en simulación: ejecutar tareas de pick-and-place y ensamblaje en LIBERO, ManiSkill 3 y Meta-World usando el bucle de agente con `view_env` y `execute_actions`, aprovechando el 86,2 % de exactitud online en LIBERO.
- Investigación en RL encarnado sin demostraciones: usar este checkpoint como inicialización de DAGPO para nuevos simuladores, reduciendo el coste de puesta a punto en un 2,3× de eficiencia de muestras en dominio objetivo.
- Transferencia a robots bimanuales: evaluar políticas zero-shot en RoboTwin 2.0 (47,0 %) y RoboDojo (12,2 %) antes de entrenar específicamente esas morfologías.
- Automatización de tareas de pintura: generar rutas de pincel con waypoints temporizados y validar el resultado con `submit_painting` en ArkPaint, midiendo similitud visual del lienzo (0-100).
- Despliegue de agentes de larga duración: sostener episodios de hasta 100 turnos con ventana de 128k y compactación 115k para tareas con muchas observaciones intermedias.
- Benchmarking y evaluación reproducible: comparar políticas bajo RUA-Harness en los nueve benchmarks publicados (LIBERO, RoboTwin, RoboDojo, RoboLab, Meta-World, ManiSkill, ArkPaint, LIBERO-PRO, RoboUniverse) para medir generalización entre motores.
- Servicio de inferencia compatible con endpoints: usar el formato safetensors y transformers para integraciones que consuman checkpoints estándar en pipelines de evaluación.

## Benchmarks y rendimiento

| Modelo | Etapa y presupuesto | Simuladores | Media 9 benchmarks (%) | LIBERO-PRO (%) | RoboUniverse (%) |
|---|---|---:|---:|---:|---:|
| RLinf/RUA-R1 | Stage 2 (200 pasos RL) | 7 | 57,3 | 83,8 | 26,5 |
| RLinf/RUA-R1-Stage1 | Stage 1 (65 pasos RL) | 5 | 52,2 | 73,2 | 24,0 |
| Qwen3.8-27B + RUA-Harness (base) | Sin RL | — | 19,7 | — | 10,5 |
| Lento 1.0 (SFT) | Supervisado | — | 43,5 | — | — |

Datos adicionales de Stage 1: LIBERO online 86,2 % con 24,7k episodios post-filtrado; chunking de cuatro acciones 67,3 % (3,50 acciones por llamada); RoboTwin 2.0 47,0 % (+20,9 pp sobre base); RoboDojo 12,2 % (desde 3,0 %); RoboUniverse 24,0 % (+13,5 pp); tokens por episodio en LIBERO-PRO 13,7k (366 tokens/turno, 0,0 % de reintentos de esquema).

## Requisitos de hardware

- VRAM: no disponible en la información proporcionada. Estimación orientativa no verificada: en BF16, 27,36 mil millones de parámetros requieren alrededor de 55 GB solo en pesos; en cuantización de 8 bits, unos 27 GB, y en 4 bits, unos 14 GB.
- GPU recomendadas: no especificadas por el autor. Para BF16, caben en A100 80GB o H100 80GB; una RTX 4090 (24 GB) solo sería viable con cuantización agresiva inferior a 8 bits.
- Cabe en consumer GPU: no confirmado; con cuantización de 4 bits podría encajar en GPUs de 24 GB, sin datos publicados de calidad de cuantización para este fin.
- Despliegue: compatible con `transformers` y `endpoints_compatible`; no se documentan soportes de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (media 9 benchmarks) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| RLinf/RUA-R1-Stage1 | ~27,36B | 128k | 52,2 % | Apache-2.0 | Hugging Face (RLinf) |
| RLinf/RUA-R1 | ~27,36B (no confirmado) | 128k (no confirmado) | 57,3 % | Apache-2.0 | Hugging Face (RLinf) |
| Lento 1.0 | No disponible | No disponible | 43,5 % | No disponible | No disponible |
| Qwen3.8-27B + RUA-Harness | ~27B | No disponible | 19,7 % | No disponible | Hugging Face (Qwen) |

## Limitaciones y advertencias

- Entrenado solo para manipulación simulada; el rendimiento en robots reales no se documenta.
- Rendimiento bajo en RoboDojo (12,2 %) y RoboUniverse (24,0 %); la transferencia zero-shot a entornos muy distintos sigue siendo limitada.
- Diferencias de 5,1 puntos en la media respecto a Stage 2 (52,2 % frente a 57,3 %) muestran que este checkpoint es un punto de partida, no el modelo final.
- Soporte multilingüe restringido al inglés.
- Riesgo de alucinación en percepciones 3D y en interpretación de herramientas no verificado; los episodios dependen de esquema estricto del harness (0,0 % de reintentos en LIBERO-PRO, pero sin datos fuera de esa evaluación).
- Licencia Apache-2.0 permite uso comercial con atribución y avisos; verificar términos del modelo base Qwen3.8-27B.
- No hay datos de cuantización ni de despliegue eficiente; el repositorio pesa 54,7 GB en BF16.
- Modelo con pocas descargas (17) y sin likes; ecosistema y soporte comunitario incipientes.

## Enlaces

- Hugging Face: https://huggingface.co/RLinf/RUA-R1-Stage1
- Modelo final RUA-R1: https://huggingface.co/RLinf/RUA-R1
- Colección RUA-R1: https://huggingface.co/collections/RLinf/rua-r1-6b2cfa2f56c128bcc099da37
- Paper: https://arxiv.org/abs/2612.41437
- Página del proyecto: https://rua-r1.github.io
- Código: https://github.com/RLinf/RLinf/tree/reproduce/rua-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
