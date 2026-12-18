# twanghcmut/cosmos3-edge-so101-left-arm-task3

## Resumen

Cosmos3-Edge SO101 left-arm task3 es un modelo de política de acción (action policy) para robótica, obtenido mediante post-entrenamiento del modelo base NVIDIA Cosmos3-Edge sobre un conjunto de datos propio de manipulación con un brazo robótico SO101. Lo publica el usuario twanghcmut y está pensado para controlar un brazo SO101 izquierdo en tres tareas concretas de pick-and-place y apertura de cajón, usando observaciones de vídeo de dos cámaras (cámara superior y cámara de muñeca) a 256×256 píxeles.

El modelo predice posiciones articulares absolutas en 6 dimensiones (5 articulaciones más pinza) en forma de chunks de 16 acciones a 30 FPS, siguiendo el paradigma de los modelos de flujo generativo usados en robótica. Se entrenó con el framework cosmos-framework de NVIDIA y la receta `action_policy_so101_edge`, partiendo de la receta LIBERO sobre el modelo Edge, con módulos de acción inicializados desde cero.

Su relevancia radica en que demuestra el post-entrenamiento de un modelo fundacional de vídeo-mundo (Cosmos3-Edge) como política de acción de bajo nivel para un robot concreto, y publica resultados comparativos en bucle abierto frente a otras políticas robóticas (TurboVLA, Long-WAM, GR00T N1.6/N1.7, OpenVLA-OFT y π0.5) sobre las mismas trayectorias de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Cosmos3-Edge (modelo generativo de vídeo/mundo) adaptado como action policy con módulos de acción nuevos; receta derivada de `action_policy_libero_nano` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (observación: chunk de 16 acciones a 30 FPS; ventana de vídeo de 256×256 por cámara) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo robótico, no de lenguaje) |
| Licencia | openmdw1.1-license (other) |
| Formato de pesos | DCP (checkpoints `model`, `scheduler`, `trainer`, sin estado del optimizador) |
| Tamaño del repositorio | 80,9 GB |
| Acción | 6D posiciones articulares absolutas (5 articulaciones + pinza), escalado π/180 en articulaciones y /100 en pinza |
| Entrada de vídeo | `concat_view`: cámara superior a la izquierda y cámara de muñeca a la derecha, 256×256 cada una |
| Embodiment | `so101_joint` (dominio 25) |
| Dependencia externa | Wan2.2 VAE (`Wan2.2_VAE.pth`), no incluido en el repo |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA Cosmos3-Edge, un modelo generativo de vídeo/mundo, y lo convierte en una política de acción mediante la receta `action_policy_so101_edge` del fork de cosmos-framework (PR #1 de hungho77). Los módulos de acción se inicializan desde cero, mientras que el backbone proviene del modelo Edge. La acción se representa como posiciones articulares absolutas en 6D, con el estado en el frame de condicionamiento como primera fila de acción, y se predice en chunks de 16 acciones a 30 FPS. La observación combina dos vistas concatenadas (cámara superior y cámara de muñeca) a resolución 256×256.

El entrenamiento se realizó sobre un merge local de 159 episodios y 133.763 frames, procedente de tres datasets del Hub que cubren tres tareas. Se usó lr 5e-5 (5× en los módulos de acción), 500 pasos de warmup, decaimiento lineal hasta 0 al final, EMA de potencia, batch efectivo de 128 (32 × 4 de acumulación) y una única GPU H100. El repo contiene dos ejecuciones: una primera de 6.000 pasos (0,77 M muestras, unas 6 pasadas, 10,2 h) y una ejecución larga recomendada de 32.000 pasos (4,1 M muestras, unas 31 pasadas, 35,5 h). La ejecución larga añade una permutación por época de las 131.219 ventanas y una caché de frames predecodificada, verificada bit a bit frente a la decodificación AV1, que reduce el tiempo por paso de 6,1 s a 4,1 s. El presupuesto de muestras coincide con el de la receta LIBERO-10 de NVIDIA (2.000 × 2.048).

## Capacidades

- Generación de trayectorias de acción en bucle abierto para un brazo SO101 izquierdo, en chunks de 16 acciones a 30 FPS.
- Control de tres tareas específicas: sacar un cubo rojo de una olla e introducirlo en un cubo hueco naranja; colocar un bloque cuadrado rojo en un cajón; abrir un cajón y apilar un cubo rojo sobre un cubo azul.
- Condicionamiento multimodal a partir de dos vistas de cámara (superior y de muñeca) concatenadas.
- Representación de estado y acción en posiciones articulares absolutas en 6D, con la pinza incluida.
- Inferencia por muestreo generativo con 30 pasos de denoising y guidance 1.
- No hay capacidades de lenguaje, tool calling, agentes, visión general ni audio documentadas.

## Casos de uso

- Manipulación robótica de pick-and-place en laboratorio: el modelo genera las posiciones articulares del brazo SO101 para trasladar un cubo rojo desde una olla hasta un cubo hueco naranja, usando las dos vistas de cámara como entrada.
- Automatización de apertura y carga de cajones: sirve como política de bajo nivel para abrir un cajón y depositar un bloque cuadrado rojo en su interior en un entorno de banco de pruebas.
- Tareas de apilamiento de objetos: permite apilar un cubo rojo sobre un cubo azul tras abrir un cajón, lo que resulta útil como banco de pruebas para evaluar precisión de agarre y colocación.
- Base para comparativas de políticas robóticas: al publicarse junto a resultados de TurboVLA, Long-WAM, GR00T N1.6/N1.7, OpenVLA-OFT y π0.5 sobre las mismas trayectorias, sirve como referencia para evaluar metodologías de post-entrenamiento de modelos fundacionales en robótica.
- Investigación en adaptación de modelos vídeo-mundo a control: el código y las recetas publicadas (parche, constructor de caché de frames, scripts de lanzamiento) permiten reproducir y extender el pipeline de post-entrenamiento sobre otros brazos o tareas.
- Evaluación en bucle abierto de precisión de predicción: los checkpoints intermedios (8.000, 16.000, 24.000 y 32.000 pasos) y sus ficheros `eval/long_*.json` permiten analizar la evolución del error por paso de entrenamiento.

## Benchmarks y rendimiento

Evaluación en bucle abierto sobre las trayectorias 0, 25, 51, 80, 108 y 133, con pasos de 16 frames, hasta 400 frames, comparando las primeras 16 acciones con las grabadas en las unidades del dataset (% del std absoluto de acción = 29,97). Muestreo con 30 pasos de denoising y guidance 1.

| Checkpoint | MAE | % std | MSE |
|---|---|---|---|
| Run de 6.000 pasos, paso 4.000 | 2,444 | 8,15 | 17,45 |
| Run de 6.000 pasos, paso 6.000 | 1,911 | 6,38 | 11,69 |
| Run largo, paso 8.000 | 1,179 | 3,93 | 5,11 |
| Run largo, paso 16.000 | 0,781 | 2,60 | 2,79 |
| Run largo, paso 24.000 | 0,582 | 1,94 | 1,87 |
| Run largo, paso 32.000 (recomendado) | 0,536 | 1,79 | 2,20 |

Por trayectoria en el paso 32.000 (MAE / MSE): 0: 0,373 / 0,36; 25: 0,636 / 3,22; 51: 0,564 / 1,91; 80: 0,594 / 3,01; 108: 0,520 / 2,26; 133: 0,530 / 2,40.

Comparativa con otros checkpoints de task3 evaluados sobre las mismas trayectorias y horizonte (cada uno con el script de su framework):

| Modelo | MAE |
|---|---|
| Cosmos3-Edge, run largo (este repo) | 0,536 |
| TurboVLA | 0,909 |
| Long-WAM | 1,183 |
| GR00T N1.6 | 1,345 |
| OpenVLA-OFT | 1,396 |
| GR00T N1.7 | 1,440 |
| π0.5 | 1,459 |

Advertencia del autor: los 159 episodios se usaron íntegramente en entrenamiento y las trayectorias de evaluación están entre ellos, por lo que estas cifras miden ajuste, no generalización, y no equivalen a una tasa de éxito real.

## Requisitos de hardware

- Entrenamiento: 1× H100; 10,2 h para el run de 6.000 pasos y 35,5 h para el run largo de 32.000 pasos.
- VRAM de inferencia: no disponible en la información proporcionada; el repo ocupa 80,9 GB, lo que da una cota superior del tamaño de los checkpoints almacenados.
- GPU recomendadas: no disponible; el entrenamiento se documenta en H100.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, llama.cpp, Ollama, TGI); la inferencia se realiza con el framework cosmos y requiere el VAE Wan2.2 externo (`Wan2.2_VAE.pth`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | MAE (mismas trayectorias) | Licencia | Disponibilidad |
|---|---|---|---|
| Cosmos3-Edge, run largo (este repo) | 0,536 | openmdw1.1-license | Hugging Face (twanghcmut) |
| TurboVLA | 0,909 | no disponible | Hugging Face (twanghcmut/turbovla-so101-left-arm-task3) |
| Long-WAM | 1,183 | no disponible | Hugging Face (twanghcmut/longwam-so101-left-arm-task3) |
| GR00T N1.6 | 1,345 | no disponible | Hugging Face (twanghcmut/gr00t-n1d6-so101-left-arm-task3) |
| OpenVLA-OFT | 1,396 | no disponible | Hugging Face (twanghcmut/openvla-oft-so101-left-arm-task3) |
| GR00T N1.7 | 1,440 | no disponible | Hugging Face (twanghcmut/gr00t-n1d7-so101-left-arm-task3) |
| π0.5 | 1,459 | no disponible | Hugging Face (twanghcmut/pi05-so101-left-arm-task3) |

Los parámetros, la longitud de contexto y el resto de especificaciones de los modelos comparados no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Las métricas publicadas miden ajuste sobre trayectorias incluidas en el conjunto de entrenamiento, no generalización; no deben interpretarse como tasa de éxito en el robot real.
- El modelo está especializado en un único embodiment (SO101 izquierdo) y en tres tareas concretas; no se documenta su transferencia a otras tareas, brazos o configuraciones de cámara.
- Requiere una dependencia externa no incluida en el repo: el VAE Wan2.2 (`Wan2.2_VAE.pth`).
- El run de 6.000 pasos está infraentrenado y no se recomienda; el autor recomienda el checkpoint `iter_000032000`.
- El paso 32.000 tiene menor MAE pero mayor MSE que el 24.000 en algunas trayectorias (por ejemplo, trayectoria 80: MSE 1,10 en el 24.000 frente a 3,01 en el 32.000), lo que indica excursiones puntuales en algunos chunks.
- La licencia openmdw1.1-license es de tipo "other"; deben revisarse sus términos antes de un uso comercial.
- No hay información sobre sesgos, alucinación, idiomas ni cuantizaciones, al tratarse de un modelo de control robótico y no de lenguaje.
- El modelo base Cosmos3-Edge tiene su propia licencia y condiciones, que conviene verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/twanghcmut/cosmos3-edge-so101-left-arm-task3
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge
- Framework: https://github.com/NVIDIA/cosmos-framework
- Receta/PR: https://github.com/hungho77/cosmos-framework/pull/1
- Dataset task 0: https://huggingface.co/datasets/hungho77/so101-left_arm_task_red_cube_out_of_pot_into_the_orange_hollow_cube
- Dataset task 1: https://huggingface.co/datasets/hungho77/so101-left_arm_task_drawer_placing_red_squre_block
- Dataset task 2: https://huggingface.co/datasets/hungho77/so101_left_arm_open_drawer_pick_red_cube_stack_on_blue_cube
- VAE Wan2.2: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Licencia: https://openmdw.ai/license/1-1/
- TurboVLA: https://huggingface.co/twanghcmut/turbovla-so101-left-arm-task3
- Long-WAM: https://huggingface.co/twanghcmut/longwam-so101-left-arm-task3
- GR00T N1.6: https://huggingface.co/twanghcmut/gr00t-n1d6-so101-left-arm-task3
- OpenVLA-OFT: https://huggingface.co/twanghcmut/openvla-oft-so101-left-arm-task3
- GR00T N1.7: https://huggingface.co/twanghcmut/gr00t-n1d7-so101-left-arm-task3
- π0.5: https://huggingface.co/twanghcmut/pi05-so101-left-arm-task3
