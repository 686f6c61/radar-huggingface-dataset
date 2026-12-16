# RLinf/Lento-1.0

## Resumen

Lento 1.0 es un modelo de vision-lenguaje (VLM) de codigo abierto orientado a robotica, desarrollado por RLinf y publicado bajo licencia Apache-2.0. Se construye mediante ajuste fino supervisado de Qwen/Qwen3.8-27B y se presenta como un Robot-Use Agent (RUA) de proposito general en tiempo real, es decir, un agente capaz de controlar robots fisicos a partir de instrucciones en lenguaje natural y observaciones visuales.

El modelo resuelve un problema concreto: los agentes roboticos basados en VLM propietarios de frontera generalizan bien, pero acumulan latencias de varios segundos por turno debido al servicio remoto via API, la generacion verbosa de cadenas de razonamiento (CoT) y el crecimiento del historial visual. Lento 1.0 opera sobre una interfaz minima agente-robot (Min ARI) de cinco primitivas (`ground`, `move_pose`, `move_delta`, `set_gripper`, `finish`, mas extensiones moviles y bimanuales) y emite celdas de codigo Python canonicas sin CoT, con una mediana de 54-97 tokens en manipulacion discreta.

Con 27.781.427.952 parametros (27,8 mil millones), el modelo se entrena exclusivamente en simulacion con 6.584 trayectorias verificadas y 108.251 celdas Python, sin RL ni demostraciones de robot real. Segun el autor, alcanza 0,57 s de latencia mediana entre acciones en simulacion (1x B300) y 0,89 s de latencia extremo a extremo en mundo real sin red (8x H100), mas de 10 veces mas rapido que RUAs propietarios de frontera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM derivado de Qwen/Qwen3.8-27B (transformer multimodal imagen-texto); detalles internos de la arquitectura base no disponibles |
| Parametros totales | 27.781.427.952 (27,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Lento 1.0 parte de Qwen/Qwen3.8-27B y se ajusta mediante SFT de trayectorias en bucle cerrado, entrenado integramente en simulacion: 6.584 episodios curados y 108.251 celdas Python canonicas repartidas entre LIBERO-130, RoboTwin, RoboCasa (Seen) y RoboPainter (Seen). El entrenamiento conserva transiciones autenticas de fallo a recuperacion, sin datos de robot real y sin refuerzo por RL. El objetivo es internalizar tres capacidades transferibles: grounding semantico-espacial (consultas en lenguaje natural enrutadas a traves de un modelo de pointing congelado MolmoPoint / Molmo2-8B con deproyeccion RGB-D calibrada), movimiento relativo 3D (desplazamientos cartesianos metricos `move_delta`, `move_base`, `move_torso`) y verificacion en bucle cerrado con autocorreccion a partir de recibos de ejecucion estructurados e imagenes multivista en vivo.

El modelo se despliega como un stack compuesto: Lento 1.0 (27B, politica y observador con pesos compartidos) junto con Molmo2-8B congelado (MolmoPoint), FastSAM-x y SigLIP2. La interfaz Min ARI incluye las cinco primitivas base mas extensiones para navegacion y control bimanual (`navigate_to`, `move_base`, `move_torso`, `arm`). El modelo emite celdas Python cortas con `enable_thinking=False` para control en tiempo real, pero mantiene compatibilidad con el modo de razonamiento estandar (etiquetas think) para tareas generales de multimodalidad y razonamiento. El autor lo acompania de RUAInfer (serving) y RLark (cloud-edge) para el despliegue.

## Capacidades

- Generacion de texto y razonamiento multimodal imagen-texto heredados del VLM base.
- Grounding semantico-espacial: localizacion de objetos y regiones a partir de consultas en lenguaje natural mediante el modelo de pointing congelado.
- Control de robot en bucle cerrado: emision de celdas Python canonicas sobre la interfaz Min ARI (`ground`, `move_pose`, `move_delta`, `set_gripper`, `finish`, mas `navigate_to`, `move_base`, `move_torso`, `arm`).
- Verificacion y autocorreccion online: inspeccion de recibos de ejecucion estructurados e imagenes multivista para recuperarse de fallos.
- Control sin CoT para baja latencia, con compatibilidad con modo de razonamiento (etiquetas think) para tareas generales.
- Soporte multi-embodiment: brazo unico de sobremesa (Franka Panda/FR3, DROID), bimanual (RoboTwin, AgiBot G1, ARX X5, YAM ABC Box), manipulador movil con ruedas (RoboCasa) y control de pincel 3D (RoboPainter).
- Capacidades generales preservadas del base: RealWorldQA, ERQA, MMMU-Pro, IFBench, AIME 2026 (93,96%) y LiveCodeBench v6; dibujo en pizarra fisica zero-shot, resolucion de ecuaciones, Sudoku 4x4, deletreo con bloques de letras y manipulacion condicionada por gestos.
- Soporte de tool calling / function calling: no documentado explicitamente; la interfaz Min ARI actua como capa de acciones estructuradas.
- Capacidades multilingues: limitadas a ingles segun la model card.

## Casos de uso

- Manipulacion robotica en tiempo real: el modelo emite celdas Python canonicas sin CoT (mediana de 54-97 tokens) sobre la interfaz Min ARI, lo que permite controlar brazos Franka FR3 o sistemas bimanuales ARX X5 con latencias de 0,57 s en simulacion y 0,89 s en mundo real sin red, adecuado para tareas de pick-and-place y ensamblaje donde la latencia por turno es critica.
- Agentes roboticos con autocorreccion: ante un fallo de agarre o una trayectoria bloqueada, el modelo inspecciona el recibo de ejecucion y las imagenes multivista y emite una accion correctiva, reduciendo la necesidad de intervencion humana en entornos de laboratorio.
- Evaluacion y benchmarking de politicas en simulacion: al transferir zero-shot a LIBERO-Pro, RoboCasa-Unseen, RoboPainter-Unseen, VLABench, RoboLab y RoboColiseum, sirve como referencia abierta para comparar agentes roboticos sin coste de API.
- Prototipado de robots moviles en interiores: las primitivas `navigate_to`, `move_base` y `move_torso` permiten construir agentes de manipulacion movil en cocinas y entornos domesticos simulados (RoboCasa) antes de pasar a hardware.
- Investigacion en interfaces agente-robot: el diseno Min ARI y el analisis del compromiso sesgo-varianza en interfaces agente-robot lo convierten en una base reproducible para estudiar como el diseno de la interfaz afecta la generalizacion y la latencia.
- Tareas generales de vision-lenguaje en el mismo stack: al conservar las capacidades del VLM base (MMMU-Pro, IFBench, AIME 2026 con 93,96%), puede usarse para resolucion de ecuaciones en pizarra, Sudoku 4x4 o deletreo con bloques dentro de un flujo robotico sin cambiar de modelo.
- Despliegue cloud-edge: combinado con RUAInfer y RLark, permite repartir inferencia entre servidor y borde para robots con computo limitado, manteniendo la latencia por debajo del segundo.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (8 benchmarks, 10 splits, 3 semillas):

| Benchmark | Embody | Metrica | Mejor RUA abierto previo | Qwen base (Min ARI) | GPT-6 Astra (sin restricciones) | Lento 1.0 (Min ARI, sin CoT) |
|---|---|---|---|---|---|---|
| LIBERO | Brazo unico sobremesa | SR (%) | 74,4 (PEAR) | 5,38 | 80,00 | 84,87 |
| RoboTwin | Bimanual sobremesa | SR (%) | 22,6 (CaPtain) | 1,33 | 54,00 | 64,00 |
| RoboCasa-Seen | Cocina movil con ruedas | SR (%) | no disponible | 0,00 | 55,88 | 39,21 |
| RoboPainter-Seen | Trayectoria de pincel 3D | Mean IoU | no disponible | 0,00 | 25,25 | 39,50 |
| LIBERO-Pro | Brazo unico perturbado | SR (%) | 68,6 (CaPtain) | 6,41 | 84,00 | 76,67 |
| RoboCasa-Unseen | Movil con ruedas OOD | SR (%) | no disponible | 0,00 | 4,17 | 8,33 |
| RoboPainter-Unseen | Pincel 3D (Caoshu y oleo) | Mean IoU | no disponible | 0,00 | 20,94 | 31,82 |
| VLABench | Brazo unico 4 camaras | SR (%) | no disponible | 14,00 | 79,80 | 65,50 |
| RoboLab | DROID brazo unico | SR (%) | 39,3 (RoMA) | 10,56 | 63,89 | 55,50 |
| RoboColiseum | Humanoide bimanual | Score | no disponible | 32,75 | 76,10 | 59,00 |
| Media Seen | 4 splits in-distribution | Unificado (%) | no disponible | 1,68 | 53,78 | 56,90 |
| Media Unseen | 6 splits zero-shot OOD | Unificado (%) | no disponible | 10,62 | 54,82 | 49,47 |

Latencia declarada por el autor: 0,57 s de mediana entre acciones en simulacion (1x B300) y 0,89 s extremo a extremo en mundo real sin red (8x H100).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 27,8 B de parametros en safetensors (repo de 55,6 GB), la inferencia en precision completa requiere del orden de 56 GB solo para pesos; en cuantizacion de 8 bits rondaria los 28 GB y en 4 bits unos 14-16 GB, pero el autor no documenta cuantizaciones ni requisitos oficiales.
- GPU recomendadas: el autor cita 1x B300 para simulacion y 8x H100 para mundo real sin red; no se especifican configuraciones minimas.
- Cabe en GPU consumer: no disponible; con el tamano indicado, solo seria viable en cuantizacion agresiva y no documentada.
- Opciones de despliegue: transformers (libreria declarada), RUAInfer (serving del autor) y RLark (cloud-edge). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,57 s mediana en simulacion (1x B300) y 0,89 s extremo a extremo en mundo real sin red (8x H100). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media benchmarks RUA) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lento 1.0 | 27,8 B | no disponible | 56,90% Seen / 49,47% Unseen | Apache-2.0 | Pesos abiertos en Hugging Face |
| Qwen/Qwen3.8-27B (base, Min ARI) | 27 B | no disponible | 1,68% Seen / 10,62% Unseen | no disponible | Pesos abiertos |
| PEAR (RUA abierto) | no disponible | no disponible | LIBERO 74,4% SR | no disponible | no disponible |
| CaPtain (RUA abierto) | no disponible | no disponible | RoboTwin 22,6% SR; LIBERO-Pro 68,6% SR | no disponible | no disponible |
| RoMA (RUA abierto) | no disponible | no disponible | RoboLab 39,3% SR | no disponible | no disponible |
| GPT-6 Astra (propietario, sin restricciones) | no disponible | no disponible | 53,78% Seen / 54,82% Unseen | propietaria | API |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al estar entrenado solo en simulacion, puede presentar brechas de dominio frente a condiciones reales de iluminacion, texturas y dinamica no representadas.
- Riesgo de alucinacion: el modelo emite acciones estructuradas sobre la interfaz Min ARI, pero no se documentan tasas de alucinacion ni mecanismos de seguridad a nivel de accion; la verificacion en bucle cerrado mitiga fallos, no los elimina.
- Limitaciones de contexto e idioma: solo ingles; la longitud de contexto no esta publicada, lo que impide planificar presupuestos de historial visual.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el stack compuesto incluye componentes congelados (Molmo2-8B, FastSAM-x, SigLIP2) cuyas licencias deben verificarse por separado antes de produccion.
- Caveats para produccion: los resultados de latencia dependen de hardware de gama alta (B300, 8x H100) y de RUAInfer/RLark; el modelo no documenta cuantizaciones, por lo que el despliegue en GPUs consumer no esta validado. El rendimiento en RoboCasa-Seen (39,21%) y RoboColiseum (59,00) queda por debajo de GPT-6 Astra, y la media Unseen (49,47%) tambien es inferior a la del modelo propietario (54,82%). El entrenamiento sin datos reales limita la evidencia de transferencia fisica a las tres plataformas citadas.

## Enlaces

- Hugging Face: https://huggingface.co/RLinf/Lento-1.0
- Pagina del proyecto: https://lento-1.github.io
- Paper: https://arxiv.org/abs/2612.18627
- Codigo (RPent): https://github.com/RLinf/RPent
- Serving (RUAInfer): https://github.com/RLinf/RUAInfer
- Cloud-edge (RLark): https://github.com/RLinf/RLark
- Organizacion en Hugging Face: https://huggingface.co/RLinf
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
