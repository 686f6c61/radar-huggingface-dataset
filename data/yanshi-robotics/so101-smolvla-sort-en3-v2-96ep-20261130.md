# yanshi-robotics/so101-smolvla-sort-en3-v2-96ep-20261130

## Resumen

SmolVLA V2 para SO-101 es un modelo de vision-lenguaje-accion (VLA) desarrollado por yanshi-robotics, resultado del ajuste fino del modelo base `lerobot/smolvla_base` sobre un dataset propio de clasificacion de snacks con el brazo robotico SO-101. El modelo resuelve la tarea de ordenar aperitivos en posiciones designadas a partir de instrucciones en lenguaje natural, combinando percepcion visual, comprension del lenguaje y generacion de acciones motoras en un unico transformer de aproximadamente 450 millones de parametros.

Este repositorio concreto es un archivo cientifico de entrenamiento que preserva los diez checkpoints intermedios del proceso de ajuste (pasos 2.500 a 25.000), ademas del checkpoint seleccionado como mejor (`best-step-017500`). No es el repositorio recomendado para despliegue puro; el autor publica una version limpia de inferencia en `yanshi-robotics/so101-smolvla-snack-sorting-v2`. Su relevancia radica en que documenta de forma reproducible la curva de aprendizaje, las metricas por checkpoint y una comparacion directa contra modelos VLA de mayor tamano como pi-0.5 y GR00T N1.7.

El modelo se entrena mediante imitation learning (behavior cloning) sobre 96 episodios y 28.434 fotogramas a 30 FPS, con el backbone VLM SmolVLM2-500M-Video-Instruct congelado y un experto de accion entrenado en FP32. La licencia es Apache 2.0 y el pipeline declarado es `robotics`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) basada en SmolVLA, backbone VLM SmolVLM2-500M-Video-Instruct congelado + experto de accion |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente FP32/BF16) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 19,0 GB con checkpoints; `model.safetensors` raiz de 1,024 GiB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA, un VLA que combina un backbone de vision-lenguaje (SmolVLM2-500M-Video-Instruct) con un experto de accion que genera comandos motores por difusion. El backbone VLM permanece congelado durante el ajuste fino, mientras que las master weights del experto de accion se entrenan en FP32 con `use_amp=false`. El entrenamiento se realizo con batch size 128 durante 25.000 pasos (112,54 epocas sobre 28.434 fotogramas), learning rate 0,00014 y una perdida final registrada de 0,005. La sesion 1 corrio en Colab A100 80GB (pasos 0 a 20.000, ~0,47 paso/s) y la sesion 2 en Colab G4 RTX PRO 6000 Blackwell 96GB (pasos 20.001 a 25.000, ~1,05 paso/s), con un pico de VRAM de 40,41 GiB.

El dataset de entrenamiento (`so101-snack-sorting-v2-train`) contiene 96 episodios y 28.434 fotogramas a 30 FPS; el de evaluacion (`so101-snack-sorting-v2-dev`) contiene 24 episodios estratificados con 192 fotogramas evaluados. La seleccion del mejor checkpoint se baso en la metrica primaria `h15_arm5_mae_deg = 4,067°`. No se menciona uso de RLHF ni DPO; el paradigma es imitation learning puro. El estado fisico de rollout en el robot real figura como `[PENDING PHYSICAL ROLLOUT]`.

## Capacidades

- Generacion de acciones motoras de 6 articulaciones (incluye `wrist_roll` y pinza) para el brazo SO-101 a partir de observaciones visuales e instrucciones de lenguaje.
- Comprension de instrucciones en lenguaje natural condicionadas a la tarea de clasificacion de snacks (language gate superado con diferencias de hasta 17,00° entre pares de instrucciones).
- Percepcion visual de video mediante el backbone SmolVLM2.
- Razonamiento multi-paso implicito en la secuencia de acciones (horizontes evaluados a t0, h15 y h40).
- Generacion estocastica por difusion con baja varianza entre semillas (desviacion estandar de 0,2110° en Arm5 y 0,2074% en pinza a 3 semillas).
- No se documenta soporte de tool calling, function calling ni capacidades de agente generico; el modelo es especifico de robotica.

## Casos de uso

- Clasificacion automatizada de aperitivos en linea de envasado: el modelo ordena snacks en posiciones designadas a partir de instrucciones de lenguaje, adecuado por su entrenamiento especifico sobre 96 episodios de la tarea.
- Investigacion en imitation learning: el repositorio preserva los diez checkpoints intermedios y la curva U completa, lo que permite auditar la evolucion de metricas por paso y reproducir experimentos.
- Benchmarking de VLAs en robotica de bajo coste: sirve como referencia ligera (1,024 GiB de pesos de inferencia) frente a modelos de 2,83B y 3B en la misma tarea.
- Prototipado en laboratorio con brazo SO-101: permite validar pipelines de `lerobot` y el arnes de rollout del repositorio `Lets-Build-Robots-S1-SO101`.
- Educacion y divulgacion: su tamano reducido y su licencia Apache 2.0 facilitan su uso en cursos de robotica y aprendizaje por imitacion.
- Desarrollo de sistemas de control condicionados por lenguaje: el modelo demuestra que un VLM de 500M congelado mas un experto de accion pequeno puede superar el language gate en tareas de manipulacion.
- Auditoria de seleccion de checkpoints: util para estudiar estrategias de early stopping y seleccion de modelos en tareas de robotica con metricas por articulacion.

## Benchmarks y rendimiento

Resultados sobre el dev set V2 compartido (24 episodios, 192 fotogramas) frente a pi-0.5 V2 (2,83B) y GR00T N1.7 V2 (3B):

| Metrica | SmolVLA V2 | pi-0.5 V2 (2,83B) | GR00T N1.7 V2 (3B) |
|---|---|---|---|
| Mejor checkpoint | paso 17.500 / 25k | paso 27.000 / 30k | paso 12.500 / 25k |
| Tamano pesos inferencia | 1,024 GiB | 12,983 GiB | 11,713 GiB |
| `h15_arm5_mae_deg` (primaria) | 4,067° | 3,705° | 5,561° |
| `h15_gripper_mae_pct` | 6,765% | 6,115% | 7,438% |
| `t0` overall / Arm5 / P90 MAE | 2,592° / 2,201° / 6,213° | 2,309° / 2,114° / 5,656° | 4,379° / 4,242° / 10,659° |
| `h40` Arm5 / gripper MAE | 5,841° / 8,446% | 5,160° / 7,789% | 6,856° / 8,513% |
| Rest-departure `h15_arm5` (frame 0) | 5,514° | 4,564° | 3,988° |
| Do-nothing gate | PASS (max 0,980x j4) | PASS (max 0,797x j4) | FAIL (j4 1,530x) |
| Carry-phase pan spread [16:40] | 17,002° | 2,156° | 11,926° |
| Language gate contrafactual | PASS (LM 10,41° / MR 6,59° / LR 17,00°) | FAIL (LM 0,75° / MR 1,41° / LR 2,16°) | PASS (LM 6,67° / MR 5,26° / LR 11,93°) |
| Desv. est. 3 semillas (Arm5 / pinza) | 0,2110° / 0,2074% | 0,2526° / 0,2738% | 0,8029° / 0,5643% |
| `all_gates` offline | PASS | FAIL (solo language) | FAIL |

Curva U de los diez checkpoints (extracto; `h15_arm5_mae_deg`): 4,621° en paso 2.500; 4,278° en 5.000; 4,345° en 7.500; 4,150° en 10.000; 4,163° en 12.500; 4,125° en 15.000; 4,067° en 17.500 (mejor); 4,101° en 20.000; 4,118° en 22.500; 4,102° en 25.000.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento alcanzo un pico de 40,41 GiB con batch 128 y FP32; la inferencia pura sobre pesos de 1,024 GiB requiere sustancialmente menos, aunque no se publica una cifra exacta.
- GPU recomendadas: A100 80GB y RTX PRO 6000 Blackwell 96GB se usaron para entrenamiento; para inferencia bastaria una GPU consumer moderna con suficiente VRAM para el backbone VLM y el experto de accion.
- Cabe en GPU consumer: probablemente si (RTX 4090, 4080 o superiores), aunque no se documenta de forma explicita.
- Opciones de despliegue: libreria `lerobot` (pipeline declarado); el arnes de rollout esta en el repositorio `Lets-Build-Robots-S1-SO101`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para inferencia; en entrenamiento se registraron ~0,47 paso/s en A100 y ~1,05 paso/s en RTX PRO 6000 Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Pesos inferencia | `h15_arm5` MAE | Language gate | Licencia |
|---|---|---|---|---|---|
| SmolVLA V2 (este) | 450M | 1,024 GiB | 4,067° | PASS | apache-2.0 |
| pi-0.5 V2 | 2,83B | 12,983 GiB | 3,705° | FAIL | no disponible |
| GR00T N1.7 V2 | 3B | 11,713 GiB | 5,561° | PASS | no disponible |

SmolVLA V2 ofrece la mejor relacion tamano-rendimiento del trio: con un 16% de los parametros de pi-0.5 logra un MAE de 4,067° frente a 3,705°, y supera a GR00T N1.7 en la metrica primaria con un 15% de sus parametros. Ademas es el unico que supera todas las puertas offline (`all_gates` PASS).

## Limitaciones y advertencias

- El estado de rollout fisico en el robot real figura como `[PENDING PHYSICAL ROLLOUT]`: no hay validacion en hardware real documentada.
- Modelo especifico de una unica tarea (clasificacion de snacks con SO-101); no generaliza a otras tareas de manipulacion sin reentrenamiento.
- Este repositorio es un archivo de entrenamiento con diez checkpoints y estado de optimizador; para despliegue debe usarse el repositorio limpio `so101-smolvla-snack-sorting-v2`.
- Riesgo de sobreajuste al dominio visual y a las condiciones del dataset de 96 episodios.
- No se documentan sesgos, idiomas soportados ni comportamiento fuera de distribucion mas alla del state OOD `"-1"` (no aplicable a este modelo).
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de validacion fisica desaconseja produccion sin pruebas adicionales.
- El language gate se supera con diferencias notables entre pares de instrucciones, pero la sensibilidad a reformulaciones no esta caracterizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yanshi-robotics/so101-smolvla-sort-en3-v2-96ep-20261130
- Repositorio de inferencia limpia: https://huggingface.co/yanshi-robotics/so101-smolvla-snack-sorting-v2
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Backbone VLM: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/yanshi-robotics/so101-snack-sorting-v2-train
- Dataset de evaluacion: https://huggingface.co/datasets/yanshi-robotics/so101-snack-sorting-v2-dev
- Codigo y arnes de rollout: https://github.com/Yanshi-Robotics/Lets-Build-Robots-S1-SO101
- Comparativa pi-0.5 V2: https://huggingface.co/yanshi-robotics/so101-pi05-snack-sorting-v2
- Comparativa GR00T N1.7 V2: https://huggingface.co/yanshi-robotics/so101-groot-snack-sorting-v2
