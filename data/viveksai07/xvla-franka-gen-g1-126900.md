# VivekSai07/xvla-franka-gen-g1-126900

## Resumen

X-VLA Franka Panda household props — G1 domain-randomized (step 126.900) es un checkpoint de vision-language-action (VLA) para robótica, ajustado a partir del modelo base `lerobot/xvla-base`. Lo publica el usuario VivekSai07 en Hugging Face como archivo preservado de un experimento de generalización en simulación, concretamente para la tarea de clasificación de objetos domésticos en contenedores (bin sorting) con el brazo robótico Franka Panda en Robosuite.

El modelo recibe dos cámaras de 512 × 512 píxeles, una instrucción en lenguaje natural y un vector de estado de 17 valores (9 posiciones articulares/dedos, 6 componentes de fuerza-par en la muñeca y 2 fuerzas en los dedos, normalizadas con constantes registradas en `force_constants.json`). Se entrenó con 3.000 demostraciones con domain randomization durante 126.900 actualizaciones con batch efectivo 8, lo que equivale a 0,89 épocas.

Su relevancia es metodológica: documenta de forma reproducible cómo afecta el domain randomization a la robustez frente a perturbaciones (iluminación, fondo, distractores, cambios espaciales y disturbios dinámicos) frente a una política de comparación entrenada sin aleatorización. El repositorio es un archivo de investigación (15,1 GB) con evaluación, trazas y código, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (X-VLA), fine-tune de `lerobot/xvla-base`; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada: 2 cámaras 512×512 + instrucción + estado de 17 valores) |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | safetensors (`model.safetensors`, más `config.json`, `policy_preprocessor.json` y procesadores) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `lerobot/xvla-base` sobre 3.000 demostraciones con domain randomization del dataset `VivekSai07/franka-panda-gen-g1-randomized-3000`. La entrada combina dos cámaras de 512 × 512, la instrucción textual y un estado de 17 valores que incluye posiciones articulares y de dedos, fuerza-par de muñeca (6) y fuerzas de dedos (2), recortadas y estandarizadas con las constantes de `force_constants.json` derivadas de 2.700 episodios de entrenamiento.

El entrenamiento se detuvo en el paso 126.900 (0,89 épocas con batch efectivo 8), seleccionado sobre el tier de selección; se incluye también el checkpoint de fase emparejada `checkpoints/step_101520/`. El repositorio conserva métricas por actualización, estadísticas, configuración inicial y el snapshot de código en el commit `10c04d1d5b58a45a1390ffae430ad875454eaab9`. No se especifican en la información disponible detalles de la arquitectura interna (número de capas, atención, decodificación especulativa, RLHF o DPO).

## Capacidades

- Control robótico de manipulador Franka Panda en simulación (Robosuite/MuJoCo) para tareas de clasificación en contenedores.
- Condicionamiento por lenguaje natural (instrucciones en inglés).
- Procesamiento multimodal: dos flujos de cámara 512 × 512 más estado proprioceptivo y de fuerza-par.
- Uso explícito de señales de fuerza-par de muñeca y fuerzas de dedos como parte de la observación.
- Generalización entrenada con domain randomization frente a iluminación, fondos, distractores, variaciones espaciales y disturbios dinámicos.
- No se documentan capacidades de generación de texto libre, código, tool calling, agentes ni razonamiento multi-paso; el pipeline es `robotics`.

## Casos de uso

- Investigación en generalización de políticas VLA: el checkpoint sirve como referencia reproducible para medir cuánto aporta el domain randomization frente a entrenamiento nominal, usando el benchmark de 142 layouts incluido en el repositorio.
- Clasificación de objetos domésticos en simulación: el modelo ejecuta bin sorting condicionado por instrucción en Robosuite, adecuado para estudiar el efecto de distractores y cambios de fondo en el éxito de la tarea.
- Estudio de robustez a perturbaciones dinámicas: las trazas y episodios registrados en `evaluation/g0_20261109/` permiten analizar los fallos bajo disturbios (caída de éxito de 15,7 puntos con IC 95% [9,3, 22,9]).
- Análisis de sensibilidad a cambios espaciales: el modelo muestra una mejora relativa de +93,0 puntos frente a la política A2 en el eje espacial (p = 2e-39), útil para estudiar interpolación dentro de rangos de entrenamiento.
- Integración de señales de fuerza-par en políticas de manipulación: el uso de un estado de 17 valores con wrench y fuerzas de dedos sirve de plantilla para pipelines que combinen visión y sensores táctiles/fuerza.
- Reproducción de experimentos con LeRobot: el repositorio incluye código, configuraciones y hashes de pesos para auditar o reproducir el fine-tune en un entorno de simulación.
- Evaluación comparativa de políticas VLA: el tier nominal de 573 layouts (511/573 = 89,2% frente a 523/573 de A2) permite contrastar recetas de entrenamiento con y sin aleatorización.

## Benchmarks y rendimiento

Evaluación registrada en el informe G1 del proyecto (no reejecutada durante la subida). Benchmark de 142 layouts; cada prueba perturbada se empareja con el mismo layout en condiciones nominales. "Own drop" es el éxito nominal menos el perturbado en puntos, con intervalo de confianza al 95%; un eje se considera "held" si el límite superior es como máximo 10 puntos. La política de comparación A2 usa las mismas entradas y receta, entrenada sin aleatorización durante 5,0 épocas.

| Eje | Éxitos perturbados | Own drop [IC 95%] | Held | Frente a A2 (Holm p) |
|---|---|---|---|---|
| Nominal | 128/142 = 90,1% | — | — | −1,4 puntos (0,82) |
| Iluminación | 129/142 | −0,7 [−5,6; 4,2] | sí | +16,2 (1e-4) |
| Fondo | 126/142 | 1,4 [−2,8; 5,6] | sí | +4,2 (0,33) |
| Distractores | 114/141 | 9,2 [2,8; 15,6] | no | +25,5 (8e-6) |
| Espacial | 136/142 | −5,6 [−10,6; −0,7] | sí | +93,0 (2e-39) |
| Disturbios | 104/140 | 15,7 [9,3; 22,9] | no | +21,4 (1,5e-4) |

Tier nominal separado de 573 layouts: 511/573 = 89,2% (A2: 523/573).

Caveats declarados: una sola semilla de entrenamiento; los niveles de prueba espacial e iluminación caen dentro de los rangos de entrenamiento (interpolación, no extrapolación); solo las texturas de fondo, los tipos de distractor y los disturbios son novedosos; solo simulación con renderizado rasterizado de MuJoCo.

## Requisitos de hardware

- Tamaño del repositorio: 15,1 GB; el peso principal es `model.safetensors` del paso 126.900 más el checkpoint `step_101520/`. La VRAM exacta de inferencia no está disponible.
- La model card indica `inference: false` y no incluye un punto de entrada de re-evaluación solo con el bundle; la re-evaluación usa el evaluador del repositorio en `code/` con imágenes Docker grabadas que no se incluyen.
- GPU recomendadas: no disponibles en la información proporcionada.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: librería `lerobot`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (el pipeline es `robotics`, no generación de texto).
- Latencia y throughput: no disponibles.
- Portabilidad: `config.json` y `policy_preprocessor.json` referencian el tokenizador en la ruta de entrenamiento `/vla/.cache/xvla_trial/bundle/tokenizer`; hay que montar `runtime/xvla_base_bundle/` en esa ruta o editar la ruta en una copia.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / entradas | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X-VLA Franka G1 (este) | VLA fine-tune de `lerobot/xvla-base` | 2 cámaras 512×512 + instrucción + estado 17 | 90,1% nominal (142 layouts); 89,2% en tier de 573 | other | Hugging Face, archivo de investigación |
| Política A2 (comparación interna) | Misma receta sin domain randomization | Mismas entradas | 91,5% nominal aprox. (523/573); peor en ejes perturbados | no disponible | Solo dentro del repositorio |
| `lerobot/xvla-base` | Modelo base VLA | No disponible | No disponible | No disponible | Hugging Face (lerobot) |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación (MuJoCo, renderizado rasterizado); no hay garantía de transferencia a robot real.
- Una única semilla de entrenamiento: los intervalos de confianza no capturan variabilidad entre semillas.
- Los ejes espacial e iluminación se evalúan por interpolación dentro de los rangos de entrenamiento, no por extrapolación.
- Solo las texturas de fondo, los tipos de distractor y los disturbios son novedosos; la generalización a otros objetos o tareas no está demostrada.
- El eje de disturbios no se mantiene (caída de 15,7 puntos, IC [9,3; 22,9]) y el de distractores tampoco (caída de 9,2 puntos, IC [2,8; 15,6]).
- Licencia `other`: registra el archivo preservado; siguen aplicándose las licencias del código fuente y de las dependencias upstream. No es una release oficial upstream; revisar términos antes de uso comercial.
- Idioma de instrucciones: solo inglés.
- El repositorio no incluye el estado del optimizador (no permite reanudación exacta) ni las imágenes Docker necesarias para re-evaluar.
- Las rutas del tokenizador están fijadas a una ruta de entrenamiento; sin montar el bundle o editar la configuración, la carga falla.
- Riesgo de alucinación en el sentido de instrucciones no aplicables: no se documenta comportamiento fuera de la tarea de bin sorting.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VivekSai07/xvla-franka-gen-g1-126900
- Dataset de entrenamiento: https://huggingface.co/datasets/VivekSai07/franka-panda-gen-g1-randomized-3000
- Modelo base: https://huggingface.co/lerobot/xvla-base
- Repositorio de código (snapshot, commit `10c04d1d5b58a45a1390ffae430ad875454eaab9`): incluido en `code/` del repositorio del modelo
- Evaluación y trazas: incluidas en `evaluation/g0_20261109/` y `evaluation/m0_20261030/A1/` del repositorio del modelo
