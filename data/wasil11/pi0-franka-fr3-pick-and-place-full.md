# wasil11/pi0-franka-fr3-pick-and-place-full

## Resumen

π0 (pi-zero) es un modelo vision-language-action (VLA) desarrollado por Physical Intelligence que combina un modelo de lenguaje-vision preentrenado con un cabezal de acciones basado en flow matching para el control de robots. Este repositorio concreto, `wasil11/pi0-franka-fr3-pick-and-place-full`, es un ajuste fino completo del checkpoint base `lerobot/pi0_base` realizado por un tercero (wasil11) para una tarea muy concreta: recoger una pelota roja y colocarla en una plataforma verde con un brazo Franka Emika FR3 de 7 grados de libertad y pinza paralela.

El interes de esta ficha no esta en el modelo base (que ya cuenta con su propia documentacion y paper en arXiv 2410.24164), sino en el ajuste fino: demuestra el flujo completo de entrenamiento de un VLA sobre datos de simulacion Unity3D, con un coste de computo de aproximadamente 5,80 USD en una sola A100 de 80 GiB durante unas 5 horas. Es un ejemplo reproducible de como adaptar un modelo generalista de robotica a una tarea de pick-and-place con 306 episodios y 45.922 frames a 15 FPS.

El modelo recibe como entrada el estado articular (8 dimensiones), dos imagenes de 224x224 (camara exterior y de muneca) y un prompt de texto, y produce un chunk de 50 acciones de 8 dimensiones. Su relevancia practica es acotada: es una tarea de simulacion, no un sistema de produccion, y su utilidad principal es como referencia tecnica y plantilla de fine-tuning para quien quiera replicar el pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en π0: backbone vision-lenguaje preentrenado con cabezal de acciones por flow matching |
| Parametros totales | no disponible (el repo ocupa 12,0 GB; el numero exacto de parametros no se indica en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (procesa un prompt de texto corto y dos imagenes de 224x224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el prompt de la tarea esta en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (libreria `openpi`; el repo pesa 12,0 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura π0 descrita en el paper de Black et al. (RSS 2025): un modelo vision-lenguaje preentrenado que se acopla a un cabezal de acciones entrenado con flow matching, lo que permite generar trayectorias continuas de acciones condicionadas por la observacion visual y el prompt de texto. En este ajuste fino concreto, las entradas son el estado articular (7 angulos + anchura de pinza, `float32[8]`), dos imagenes `uint8[224,224,3]` (camara exterior y de muneca) y el prompt "pick up the red ball and place it on the green platform"; la salida es un chunk de `float32[50,8]` con objetivos articulares y de pinza.

El entrenamiento se realizo sobre el dataset `wasil11/Franka-FR3-Unity3d-Simulation-Ball-Pick-And-Place` (formato LeRobot v2.1, 306 episodios, 45.922 frames, 15 FPS), generado en un entorno de simulacion Unity3D con un Franka FR3. La configuracion fue de 10.000 pasos con batch de 16, loss final de 0,012886, en una NVIDIA A100 de 80 GiB durante aproximadamente 5 horas (coste estimado de 5,80 USD). No se indica en la informacion disponible si hubo RLHF, DPO ni tecnicas de decodificacion especulativa adicionales.

## Capacidades

- Generacion de acciones roboticas de 7-DOF mas pinza a partir de observacion visual y prompt de texto.
- Percepcion visual dual: procesa simultaneamente camara exterior y camara de muneca.
- Condicionamiento por lenguaje natural mediante un prompt de tarea.
- Prediccion de chunks de accion de 50 pasos, lo que reduce la frecuencia de replanificacion.
- Control de brazo Franka Emika FR3 en simulacion Unity3D.
- Tarea especifica de pick-and-place (pelota roja sobre plataforma verde).
- No se ha documentado soporte de tool calling, function calling, agentes multi-paso ni capacidades multilingues en la informacion proporcionada.
- No se ha documentado modo de razonamiento explicito (thinking mode) ni capacidades de audio.

## Casos de uso

- Replicacion del pipeline de fine-tuning: sirve como referencia reproducible para adaptar `lerobot/pi0_base` a una tarea nueva con un coste de computo bajo (una A100 durante 5 horas), util para equipos que quieran validar su infraestructura antes de escalar.
- Investigacion en VLA: permite estudiar el comportamiento de un modelo vision-language-action en una tarea controlada de pick-and-place con datos de simulacion, aislando variables como el numero de episodios o la tasa de frames.
- Benchmark de simulacion a realidad: al estar entrenado en Unity3D, es un punto de partida para medir la brecha sim-to-real antes de invertir en datos reales.
- Docencia y formacion: ejemplo completo y de bajo coste para explicar el flujo de datos LeRobot v2.1, el formato de observaciones y el chunking de acciones en robotica con aprendizaje.
- Pruebas de integracion con `openpi`: validar la libreria, el cargador de pesos y el bucle de inferencia en un caso concreto antes de desplegar modelos mayores.
- Generacion de datos sinteticos de demostracion: el modelo y su dataset asociado pueden usarse para aumentar un dataset de pick-and-place con variaciones de trayectoria en simulacion.
- No es adecuado para control de robots reales en produccion sin un reentrenamiento y validacion adicionales, dado que solo se ha entrenado en simulacion y para una unica tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la loss final de entrenamiento (0,012886) tras 10.000 pasos, que no es comparable con metricas estandar como MMLU, HumanEval o GSM8K por tratarse de un modelo de robotica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento se realizo en una A100 de 80 GiB, lo que sugiere que la inferencia en precision completa requiere una GPU de gama alta.
- GPU recomendadas: NVIDIA A100 80 GiB (usada en el entrenamiento). Para inferencia no se documentan alternativas.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el tamano del repo (12,0 GB) sugiere que podria caber en GPUs con 16-24 GB si se aplica cuantizacion, pero no se documentan tipos de cuantizacion.
- Opciones de despliegue: libreria `openpi` (la indicada en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wasil11/pi0-franka-fr3-pick-and-place-full | no disponible | no disponible | Pick-and-place Franka FR3 en Unity3D | Apache 2.0 | Hugging Face |
| lerobot/pi0_base | no disponible | no disponible | VLA generalista (modelo base) | no disponible en la informacion | Hugging Face |
| π0 original (Physical Intelligence) | no disponible | no disponible | VLA generalista multi-robot | no disponible en la informacion | Paper arXiv 2410.24164 |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; la comparativa se limita a la relacion de dependencia (este modelo es un fine-tune de `lerobot/pi0_base`, que a su vez deriva del π0 original).

## Limitaciones y advertencias

- Entrenado exclusivamente en simulacion Unity3D: no hay evidencia de transferencia a un robot Franka FR3 real.
- Tarea unica y cerrada: solo ejecuta "pick up the red ball and place it on the green platform"; no generaliza a otras instrucciones.
- Dataset pequeno (306 episodios, 45.922 frames): riesgo de sobreajuste a las condiciones visuales de la simulacion.
- Sin benchmarks publicados: no se puede evaluar su rendimiento de forma objetiva frente a alternativas.
- Sin informacion sobre sesgos: no se documentan sesgos conocidos, pero al depender de un backbone vision-lenguaje hereda los del modelo base.
- Riesgo de alucinacion de acciones: como todo modelo generativo de acciones, puede producir trayectorias invalidas fuera de la distribucion de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar tambien la licencia del modelo base `lerobot/pi0_base`.
- Sin datos de cuantizacion ni de formatos alternativos de pesos: el despliegue esta ligado a la libreria `openpi`.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wasil11/pi0-franka-fr3-pick-and-place-full
- Modelo base: https://huggingface.co/lerobot/pi0_base
- Dataset: https://huggingface.co/datasets/wasil11/Franka-FR3-Unity3d-Simulation-Ball-Pick-And-Place
- Pipeline de fine-tuning: https://github.com/MohammadWasil/Finetuning-pi0-Franka-FR3-Robotic-Arm-Pipeline
- Entorno de simulacion: https://github.com/MohammadWasil/Unity3d-Franka-FR3-Robotics-Simulation-VLA
- Paper de π0: https://arxiv.org/abs/2410.24164
