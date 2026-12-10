# yoavipo/nativ-vision

## Resumen

nativ-vision es un adaptador LoRA sobre Qwen3.5-4B publicado por Yoav Pinto que funciona como modelo de decisión visión-lenguaje (VLD) para detectar el éxito de tareas robóticas. Dada una secuencia de fotogramas de un intento de manipulación y la instrucción en lenguaje natural asociada, devuelve una probabilidad calibrada de que la tarea se haya completado. Resuelve un problema concreto de los pipelines de robótica: puntuar rollouts de políticas sin revisar cada vídeo manualmente, filtrar conjuntos de datos o juzgar benchmarks de forma automática.

El modelo es pequeño (4B parámetros) y está pensado para una sola pasada hacia delante por intento. Según el autor, generaliza a robots que no ha visto durante el entrenamiento (AUC 0,907 en RBM-1M-OOD, 395 rollouts reales de seis plataformas distintas), verifica que la instrucción ejecutada coincida con la solicitada (98,7 % de acierto en vídeos exitosos con instrucción incorrecta) y puede puntuar el intento en curso, no solo el fotograma final. Se distribuye con licencia Apache 2.0 y está etiquetado para el pipeline de robótica de Hugging Face.

La relevancia actual viene de la adopción de modelos de recompensa y jueces automáticos en el entrenamiento por refuerzo de políticas robóticas y en la curación de datos de imitación. nativ-vision se posiciona como una alternativa de 4B que rivaliza con jueces de 27B en detección de éxito, con un coste de inferencia de aproximadamente 9 GB de VRAM y 0,19 s por intento en una H100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only multimodal Qwen3.5-4B (modelo de decisión visión-lenguaje) |
| Parametros totales | 4B (modelo base Qwen3.5-4B; el adaptador LoRA añade un número no especificado de parámetros) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; cuantizaciones del modelo base no documentadas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, 0,1 GB de repositorio) |

## Arquitectura y entrenamiento

nativ-vision es un adaptador LoRA entrenado sobre el modelo multimodal Qwen3.5-4B. El modelo recibe fotogramas de una o varias cámaras (exterior y muñeca) como imágenes PIL en orden temporal y una instrucción en lenguaje natural, muestrea 8 fotogramas por cámara y produce una probabilidad calibrada de éxito en una sola pasada. La salida `p` está calibrada, con 0,5 como umbral por defecto recomendado por el autor.

El entrenamiento usó aproximadamente 6.400 intentos etiquetados: rollouts reales de robots con etiquetas humanas de éxito, demostraciones robóticas y negativos difíciles (intentos truncados antes del final y vídeos exitosos emparejados con una instrucción que no correspondía a la tarea realizada). La calibración se hizo sobre 300 episodios retenidos de RoboArena. Los datos provienen de RoboArena (MIT), ViFailback (MIT), demostraciones RoboReward de Open X-Embodiment (CC BY 4.0) y instrucciones desajustadas generadas con Gemma-4-31B (Apache 2.0). El autor indica que ningún episodio de test se usó en entrenamiento. No se documenta el uso de RLHF o DPO.

## Capacidades

- Detección de éxito en tareas robóticas de manipulación a partir de secuencias de vídeo y una instrucción en lenguaje natural.
- Puntuación con una sola pasada: devuelve una probabilidad calibrada (`p`) por intento, con 0,5 como umbral por defecto.
- Soporte multicámara: acepta una cámara o un diccionario de cámaras (por ejemplo, exterior y muñeca), muestreando 8 fotogramas por cámara.
- Verificación de la instrucción: distingue entre un vídeo exitoso y una instrucción que no corresponde a la tarea ejecutada.
- Evaluación en curso (live monitoring): puede puntuar los fotogramas vistos hasta el momento varias veces por segundo, de modo que la probabilidad permanece baja mientras la tarea no termina y sube al completarse.
- Procesamiento por lotes mediante `judge.batch(...)` para puntuar muchos intentos de forma eficiente.
- Generalización a robots no vistos en entrenamiento (seis plataformas distintas en la evaluación OOD).
- Capacidades multilingües: no disponible; el modelo está etiquetado solo para inglés.

## Casos de uso

- Puntuación automática de rollouts de políticas: durante el entrenamiento por refuerzo o la evaluación de una política de manipulación, nativ-vision puntúa cada intento en una sola pasada (0,19 s en H100) y evita la revisión manual de vídeos, permitiendo procesar miles de rollouts por hora en lotes.
- Filtrado de conjuntos de datos de robótica: al curar datos de imitación, el modelo descarta intentos fallidos o truncados antes de añadirlos al conjunto de entrenamiento, usando la probabilidad calibrada con umbral 0,5.
- Evaluación de benchmarks de robótica: sirve como juez automático de benchmarks tipo RoboArena o RoboRewardBench, con precisión balanceada de 0,879 y 0,829 respectivamente según el autor, sin necesidad de anotadores humanos por episodio.
- Monitorización en vivo de la ejecución: integrado en el bucle de control, puntúa los fotogramas recientes varias veces por segundo para que el robot decida cuándo parar, reintentar o pedir intervención humana cuando la probabilidad no sube.
- Verificación de instrucciones en producción: comprueba que el vídeo de un robot corresponde a la orden realmente solicitada (98,7 % de acierto en el test de instrucción desajustada), útil para detectar desalineaciones entre la orden emitida y la tarea ejecutada.
- Detección de fallos sutiles: el modelo analiza el intento completo, no solo el fotograma final, de modo que puede marcar como fallo un resultado que parece correcto visualmente pero en el que la ejecución no siguió el procedimiento esperado (por ejemplo, un brazo que coloca el objeto en lugar de entregarlo).
- Análisis retrospectivo de flotas de robots: procesar por lotes grabaciones de varias plataformas (Franka, Koch, Trossen, xArm, SO-101) para generar métricas de fiabilidad por robot y por tarea.

## Benchmarks y rendimiento

Resultados publicados por el autor. RBM-1M-OOD: 395 rollouts reales en seis robots fuera del entrenamiento (MIT Franka, USC Franka, Koch, Trossen, xArm, SO-101), ejecutados por el autor sobre los mismos episodios.

| Modelo | Tamaño | AUC | Precisión balanceada |
|---|---|---|---|
| RoboJev-27B | 27B | 0,943 | 0,867 |
| nativ-vision-droid | 4B | 0,911 | 0,833 |
| nativ-vision | 4B | 0,907 | 0,818 |
| Robometer-4B | 4B | 0,852 | 0,762 |
| Qwen3.5-4B (base) | 4B | 0,847 | no disponible |

Precisión balanceada en otros benchmarks:

| Benchmark | nativ-vision | nativ-vision-droid | Qwen3.5-4B (base) |
|---|---|---|---|
| RoboArena, rollouts DROID Franka retenidos (299) | 0,879 | 0,906 | 0,861 |
| RoboRewardBench, split público de test (2.831; 4 fotogramas) | 0,829 | 0,812 | 0,759 |
| Instrucción incorrecta: vídeos exitosos con tarea desajustada (234; exactitud) | 0,987 | 0,987 | 0,927 |

Velocidad en una H100 (8 fotogramas por cámara):

| | Una cámara | Dos cámaras (exterior + muñeca) |
|---|---|---|
| Un intento a la vez | 0,19 s por intento | 0,30 s por intento |
| En lotes de 8 | 10 intentos por segundo (~36.000 por hora) | 3,8 intentos por segundo |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9 GB de GPU según el autor (modelo base de 4B más adaptador LoRA en precisión de inferencia).
- GPU recomendadas: H100 para los tiempos publicados (0,19 s por intento, 10 intentos/s en lotes de 8). El autor no documenta cifras para otras GPU.
- GPU de consumo: con ~9 GB de VRAM, cabría en tarjetas de consumo con 12 GB o más (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090), aunque no se publican latencias para estas. No se confirma compatibilidad con GPU de 8 GB.
- Despliegue: el autor distribuye un script `nativ_vision.py` descargado vía `huggingface_hub` y cargado como módulo; requiere torch 2.9.1, torchvision 0.24.1, transformers 5.19.0, accelerate, peft 0.21.1, pillow y huggingface_hub. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 0,19 s por intento a una cámara y 0,30 s a dos cámaras en H100; 10 intentos/s en lotes de 8 con una cámara y 3,8 intentos/s con dos cámaras. El autor advierte que las puntuaciones pueden variar unas milésimas según el tipo de GPU y recomienda cuDNN 9.15 o superior (`nvidia-cudnn-cu12==9.15.1.9`) si la inferencia va lenta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | AUC en RBM-1M-OOD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nativ-vision | 4B (LoRA sobre Qwen3.5-4B) | no disponible | 0,907 | Apache 2.0 | Hugging Face (yoavipo/nativ-vision) |
| nativ-vision-droid | 4B (LoRA sobre Qwen3.5-4B) | no disponible | 0,911 | no disponible en la información | Hugging Face (yoavipo/nativ-vision-droid) |
| Robometer-4B | 4B | no disponible | 0,852 | no disponible en la información | mencionado en la model card |
| RoboJev-27B | 27B | no disponible | 0,943 | no disponible en la información | mencionado en la model card |

nativ-vision se sitúa por encima de Robometer-4B en AUC (0,907 frente a 0,852) con el mismo tamaño, y cerca de RoboJev-27B (0,943) con casi siete veces menos parámetros. Frente al modelo base Qwen3.5-4B sin ajustar (AUC 0,847) la mejora es de 0,060 puntos de AUC. nativ-vision-droid, el modelo hermano, es ligeramente superior en RBM-1M-OOD y en RoboArena DROID Franka, pero inferior en RoboRewardBench (0,812 frente a 0,829).

## Limitaciones y advertencias

- Idiomas: el modelo está etiquetado únicamente para inglés; no se documenta comportamiento en castellano ni en otros idiomas.
- Dominio restringido: está entrenado para detección de éxito en manipulación robótica; no es un modelo de propósito general y su uso fuera de ese dominio no está validado.
- Contexto: la longitud de contexto no está documentada; el modelo muestrea 8 fotogramas por cámara, por lo que intentos muy largos se representan de forma submuestreada.
- Calibración dependiente del hardware: el autor advierte que las puntuaciones pueden variar unas milésimas según el tipo de GPU, lo que puede afectar a umbrales ajustados en producción.
- Riesgo de alucinación: no se documenta una evaluación específica de alucinación; al tratarse de un modelo de decisión con salida numérica calibrada, el riesgo se manifiesta como falsos positivos o falsos negativos en la clasificación de éxito.
- Sesgos: no se documentan análisis de sesgo por tipo de robot, tarea, iluminación, ojo de cámara u otras condiciones.
- Dependencias frágiles: requiere versiones concretas de torch, torchvision, transformers y peft; el autor reporta problemas de rendimiento si cuDNN es anterior a 9.15.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse por separado antes de un despliegue comercial.
- Madurez: el repositorio tiene 40 descargas y 0 likes en el momento de la consulta; es un modelo reciente con validación externa limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yoavipo/nativ-vision
- Modelo hermano nativ-vision-droid: https://huggingface.co/yoavipo/nativ-vision-droid
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- RoboJev (paper): https://arxiv.org/abs/2610.33718
- Robometer (paper): https://arxiv.org/abs/2603.02115
- RoboReward (paper): https://arxiv.org/abs/2601.00675
- FailBench (paper): https://arxiv.org/abs/2609.03611
- RoboArena (paper): https://arxiv.org/abs/2506.18123
- ViFailback (paper): https://arxiv.org/abs/2512.02787
