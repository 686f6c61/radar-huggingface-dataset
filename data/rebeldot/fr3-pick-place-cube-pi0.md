# RebelDot/fr3-pick-place-cube-pi0

## Resumen

`RebelDot/fr3-pick-place-cube-pi0` es un ajuste fino completo de `lerobot/pi0_base`, un modelo vision-language-action (VLA) de aproximadamente 4.000 millones de parámetros, especializado en una tarea robótica concreta: recoger un cubo rojo y depositarlo en un cuenco. Lo desarrolla RebelDot y se distribuye a través de Hugging Face con la librería LeRobot, orientado a un brazo Franka Research 3 (FR3) con pinza Franka Hand en el simulador Isaac Lab.

El modelo parte de la arquitectura π0 de Physical Intelligence (construida sobre PaliGemma) y se ha entrenado con demostraciones generadas por script en simulación, con aleatorización de disposición, orientación del cubo y posición del cuenco, además de cubos distractores naranjas o negros. Es relevante porque muestra un flujo completo de fine-tuning VLA de código abierto sobre hardware robótico concreto, con checkpoints intermedios, datos de entrenamiento publicados y métricas de evaluación reproducibles.

La evaluación se ha realizado exclusivamente en simulación: no hay pruebas en robot real. El checkpoint recomendado es el paso 10.000, con una tasa de éxito del 51 % en 300 episodios (intervalo de confianza del 95 %: 46–57 %).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π0, derivada de PaliGemma; no se detalla la configuración interna en la información disponible |
| Parámetros totales | 4.028.019.472 (~4,03 mil millones) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | No disponible (el modelo recibe una instrucción en inglés: "pick up the red cube and place it in the bowl") |
| Licencia | Gemma (heredada de `lerobot/pi0_base` / π0 / PaliGemma) |
| Formato de pesos | safetensors (directorio `pretrained_model` de LeRobot con pesos, config, pre/post-procesadores y tokenizador) |

Otros datos relevantes: tamaño del repositorio 26,7 GB; pipeline `robotics`; librería `lerobot`; modelo base `lerobot/pi0_base`; dataset de entrenamiento `RebelDot/fr3-pick-place-cube-lerobot-v3`.

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `lerobot/pi0_base`, un VLA π0 que combina un backbone de visión-lenguaje con un experto de acción para generar comandos motores a partir de observaciones visuales e instrucciones textuales. La información disponible no detalla la configuración interna de capas, atención ni mecanismo de acción, por lo que esos datos se consideran no disponibles.

El entrenamiento se realizó sobre el dataset `RebelDot/fr3-pick-place-cube-lerobot-v3` (formato LeRobot v3.0, 25 fps), convertido desde demostraciones HDF5 en `RebelDot/fr3-pick-place-cube-hdf5`. Se trata de demostraciones generadas por script en Isaac Lab con un Franka Research 3 y una Franka Hand. El ajuste fino cubrió todos los parámetros (~4B) con AdamW, learning rate 2,5e-5, betas (0,9; 0,95), weight decay 0,01, grad clip 1,0, batch 32, precisión bf16 con gradient checkpointing, semilla 1000 y una única GPU de 48 GB. Se planificaron 20.000 pasos, pero el entrenamiento se detuvo en el paso 10.000.

Las entradas del modelo son dos imágenes de 3×480×640 (`scene_cam` fija y `wrist_cam` en la muñeca), un vector de estado de 15 dimensiones (posición xyz del TCP, cuaternión wxyz, anchura de pinza en metros y articulaciones 1–7 del brazo en el marco `fr3_link0`) y una instrucción textual. La salida es una acción de 8 dimensiones: pose absoluta objetivo del TCP (xyz + cuaternión wxyz) y anchura de pinza en metros. Los cuaterniones se mantienen en el hemisferio qx ≥ 0, convención que debe aplicarse también en inferencia.

## Capacidades

- Control robótico pick-and-place en simulación: recoger un cubo rojo y colocarlo en un cuenco con un brazo Franka FR3.
- Percepción visual dual: procesa simultáneamente una cámara de escena fija y una cámara en la muñeca.
- Generación de acciones en bloques (action chunks) de 50 pasos, de los que el robot ejecuta 25 (1 s) antes de solicitar un nuevo bloque.
- Robustez a distractores: maneja escenas con 0, 1 o 2 cubos distractores naranjas o negros sin haber recogido nunca el cubo equivocado en la evaluación de 300 episodios.
- Generalización a disposiciones aleatorias: el layout, el yaw del cubo y la posición del cuenco se aleatorizan en cada reinicio.
- Condicionamiento por instrucción textual en inglés.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento; el modelo está especializado en la tarea robótica descrita.

## Casos de uso

- Automatización de pick-and-place en simulación: el modelo ejecuta la tarea completa de recoger el cubo rojo y depositarlo en el cuenco en Isaac Lab, sirviendo como política de referencia para comparar configuraciones de entorno o de control.
- Generación de datos sintéticos y aumento de datasets: al ejecutarse en simulación con layouts aleatorizados, puede generar trayectorias adicionales para ampliar datasets de entrenamiento robótico.
- Investigación en fine-tuning de VLA: el repositorio incluye checkpoints intermedios (pasos 2.500, 5.000, 7.500 y 10.000), datos de entrenamiento y métricas, lo que permite estudiar la evolución del rendimiento y reproducir el pipeline de ajuste.
- Evaluación de estrategias de ejecución de action chunks: el modelo documenta que ejecutar 25 acciones por bloque mantiene el 60 % de éxito, mientras que replanificar cada 10 acciones lo reduce al 7 %, lo que lo convierte en un caso de estudio para políticas de control.
- Base para transferencia a robot real: aunque no está probado en hardware físico, su integración con LeRobot y el formato de observaciones/acciones en el marco del FR3 lo hacen un punto de partida para experimentos de sim-to-real.
- Benchmarking de políticas robóticas: las métricas de éxito, colocación y agarre en 30 y 300 episodios con semilla de entorno fija (100000) permiten comparar frente a otras políticas en las mismas condiciones.
- Docencia y prototipado en robótica con IA: el flujo completo (dataset HDF5 → LeRobot v3.0 → fine-tune de π0 → evaluación en Isaac Lab) es un ejemplo reproducible para cursos y talleres.

## Benchmarks y rendimiento

Evaluación en Isaac Lab (simulación), con layouts nuevos (semilla de entorno 100000, no usada en las demostraciones) y episodios limitados a 35 s. El éxito se define como cubo rojo dentro del cuenco, pinza abierta y TCP de vuelta en la posición inicial.

| Checkpoint | Episodios | Éxito | Colocado | Agarrado |
|---|---|---|---|---|
| paso 5.000 | 30 | 57 % | 67 % | 67 % |
| paso 10.000 | 30 | 60 % | 60 % | 67 % |
| paso 10.000 | 300 | 51 % (IC 95 %: 46–57 %) | 52 % | 54 % |

En la ejecución de 300 episodios, 136 de los 146 fallos fueron agarres fallidos; nunca se recogió el cubo equivocado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con ~4,03 mil millones de parámetros, en bf16 los pesos ocupan aproximadamente 8 GB; el entrenamiento se realizó en una GPU de 48 GB con bf16 y gradient checkpointing.
- GPU recomendadas: no se especifican. El entrenamiento se ejecutó en una GPU de 48 GB (clase A6000, L40S o A40); no hay datos de inferencia por modelo concreto.
- Cabe en GPU de consumo: no confirmado en la información disponible; por tamaño de pesos en bf16 sería viable en GPUs de 12–16 GB o más, pero no hay validación publicada.
- Opciones de despliegue: LeRobot (`PI0Policy.from_pretrained`), con carga de checkpoints intermedios mediante `snapshot_download` y `allow_patterns`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La política devuelve bloques de 50 acciones y el robot ejecuta 25 (1 s) por bloque, pero no se publican tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RebelDot/fr3-pick-place-cube-pi0 | ~4,03B | No disponible | 51 % éxito en 300 episodios (sim, tarea específica) | Gemma | Hugging Face, LeRobot |
| lerobot/pi0_base | No disponible en la información | No disponible | No disponible | Gemma (heredada) | Hugging Face, LeRobot |
| Otras políticas VLA de la familia π0 | No disponible | No disponible | No disponible | No disponible | No disponible |

La única alternativa directamente comparable en la información disponible es el modelo base `lerobot/pi0_base`, del que este modelo es un ajuste fino especializado. No se dispone de datos de benchmarks de terceros para establecer comparaciones cuantitativas adicionales.

## Limitaciones y advertencias

- Entrenado y evaluado solo en simulación (Isaac Lab); no ha sido probado en un robot real.
- Tasa de éxito moderada: 51 % en 300 episodios (IC 95 %: 46–57 %); la mayoría de fallos (136 de 146) son agarres fallidos.
- Muy sensible a la política de ejecución: replanificar cada 10 acciones en lugar de ejecutar 25 por bloque reduce el éxito del 60 % al 7 % en el paso 10.000.
- Tarea única y estrecha: solo pick-and-place de un cubo rojo en un cuenco; no se documenta generalización a otras instrucciones u objetos.
- Convención de cuaterniones estricta: deben mantenerse en el hemisferio qx ≥ 0 tanto en estado como en acción; ignorarlo puede degradar el rendimiento.
- Requiere cargar los pre y post-procesadores del mismo directorio para normalizar entradas y desnormalizar acciones como en entrenamiento.
- Licencia Gemma: impone términos de uso de Google (política de uso prohibido, obligaciones de atribución); debe revisarse antes de uso comercial.
- No se documentan sesgos, riesgos de alucinación lingüística ni cobertura multilingüe porque el modelo no es un LLM de propósito general.
- El repositorio ocupa 26,7 GB por incluir varios checkpoints; conviene descargar solo el necesario con `allow_patterns`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RebelDot/fr3-pick-place-cube-pi0
- Modelo base: https://huggingface.co/lerobot/pi0_base
- Dataset de entrenamiento (LeRobot v3.0): https://huggingface.co/datasets/RebelDot/fr3-pick-place-cube-lerobot-v3
- Dataset original en HDF5: https://huggingface.co/datasets/RebelDot/fr3-pick-place-cube-hdf5
- Licencia Gemma: https://ai.google.dev/gemma/terms
