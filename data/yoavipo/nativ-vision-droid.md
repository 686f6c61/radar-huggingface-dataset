# yoavipo/nativ-vision-droid

## Resumen

nativ-vision-droid es un adaptador LoRA sobre Qwen3.5-4B desarrollado por Yoav Pinto que funciona como modelo de decisión visión-lenguaje (VLD) para detectar el éxito de tareas de manipulación robótica. Dado un intento de robot (secuencia de fotogramas de una o varias cámaras) y una instrucción en lenguaje natural, devuelve una probabilidad calibrada de que la tarea se haya completado, en un único pase forward sin generación de texto.

El modelo resuelve el problema de puntuar rollouts de políticas robóticas sin revisión manual de vídeo: permite filtrar datasets de robots, evaluar benchmarks y detectar fallos de manipulación de forma automática. Con 4B parámetros, se sitúa cerca de un juez de 27B en generalización a robots no vistos (AUC 0,911 frente a 0,943 en RBM-1M-OOD) y por delante de Robometer-4B (0,852).

Es relevante ahora porque la evaluación de políticas generalistas en el mundo real es un cuello de botella: RoboArena y trabajos como FailBench o RoboReward muestran la necesidad de jueces fiables y baratos. Este adaptador está especializado en configuraciones Franka de DROID, con un hermano (nativ-vision) más general para otros robots.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B) con adaptador LoRA; cabeza de decisión para probabilidad de éxito |
| Parametros totales | 4B (modelo base) + adaptador LoRA (tamaño del repo: 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantización no documentada) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) montado sobre Qwen3.5-4B, un transformer decoder-only de 4B parámetros. La entrada combina fotogramas de vídeo (PIL images en orden temporal, con muestreo de 8 fotogramas por cámara, admitiendo una o varias cámaras como exterior y muñeca) y la instrucción textual de la tarea. La salida no es texto generado, sino una probabilidad calibrada de éxito obtenida en un único pase forward, lo que elimina la latencia de decodificación.

El entrenamiento usó aproximadamente 4.700 intentos etiquetados: rollouts reales de robots con etiquetas humanas de éxito, demostraciones de robot y negativos difíciles (intentos cortados antes del final y vídeos exitosos emparejados con una tarea que no realizaban). Los datos provienen de RoboArena (MIT), demostraciones de RoboReward extraídas de Open X-Embodiment (CC BY 4.0) e instrucciones desajustadas generadas por Gemma-4-31B (Apache 2.0). La calibración se realizó sobre 300 episodios reservados de RoboArena, sin usar ningún episodio de test en entrenamiento.

## Capacidades

- Detección de éxito de tareas robóticas: devuelve la probabilidad calibrada de que un intento haya completado la instrucción dada.
- Entrada multivista: acepta una cámara o varias (por ejemplo, exterior y muñeca) con 8 fotogramas muestreados por cámara.
- Verificación de instrucción: comprueba que el vídeo corresponde a la tarea solicitada, no solo que la escena parezca correcta (98,7 % de acierto en vídeos exitosos con instrucción incorrecta).
- Procesamiento por lotes: método `batch` para puntuar muchos intentos de forma eficiente.
- Generalización a robots no vistos: AUC 0,911 en seis configuraciones fuera del entrenamiento (MIT Franka, USC Franka, Koch, Trossen, xArm, SO-101).
- Sin generación de texto: inferencia de un solo pase, unos 0,5 segundos por intento en una A40.
- No soporta tool calling, agentes ni otras capacidades generales de lenguaje más allá de la decisión de éxito.

## Casos de uso

- Puntuación automática de rollouts de políticas: dado un lote de intentos grabados, el modelo devuelve la probabilidad de éxito de cada uno, permitiendo evaluar políticas sin revisar cada vídeo manualmente.
- Filtrado de datasets de robótica: descartar episodios fallidos o mal etiquetados antes de entrenar una política, usando el umbral 0,5 como criterio por defecto.
- Evaluación de benchmarks en el mundo real: sustituir o complementar la revisión humana en evaluaciones distribuidas tipo RoboArena, con latencia de medio segundo por intento en una A40.
- Detección de fallos en producción: monitorizar ejecuciones de un robot Franka DROID y marcar intentos con probabilidad baja para intervención o reintento.
- Validación de instrucciones en pipelines de datos: detectar vídeos exitosos emparejados con la tarea equivocada (98,7 % de acierto) para limpiar anotaciones.
- Control de calidad en demostraciones: verificar que las demostraciones recogidas para imitación corresponden realmente a la tarea indicada antes de incorporarlas al conjunto de entrenamiento.
- Investigación en recompensas aprendidas: usar la probabilidad calibrada como señal de recompensa o como juez de comparación entre políticas en experimentos de manipulación.

## Benchmarks y rendimiento

RBM-1M-OOD: 395 rollouts reales sobre seis robots fuera de los datos de entrenamiento. Todos los modelos fueron ejecutados por los autores sobre los mismos episodios.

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
| RoboArena, rollouts DROID Franka reservados (299) | 0,879 | 0,906 | 0,861 |
| RoboRewardBench, split de test público (2.831; 4 fotogramas) | 0,829 | 0,812 | 0,759 |
| Instrucción incorrecta: vídeos exitosos con tarea desajustada (234; exactitud) | 0,987 | 0,987 | 0,927 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un modelo de 4B en precisión completa se sitúa en el rango de 8-10 GB, y menos con cuantización, aunque el autor no publica cifras.
- GPU recomendadas: el autor reporta unos 0,5 segundos por intento en una NVIDIA A40; también se ha probado en otras GPU (las puntuaciones pueden variar unas milésimas según el tipo de GPU).
- GPU de consumo: no confirmado por el autor; un modelo de 4B es plausible en GPUs consumer de gama alta, pero no hay datos publicados.
- Despliegue: carga mediante `transformers` 5.19.0, `peft` 0.21.1, `torch` 2.9.1 y `torchvision` 0.24.1, con el script `nativ_vision.py` descargado desde el Hub. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 0,5 segundos por intento en una A40; se recomienda cuDNN 9.15 o superior (`nvidia-cudnn-cu12==9.15.1.9`) si la inferencia es lenta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | AUC en RBM-1M-OOD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nativ-vision-droid | 4B | no disponible | 0,911 | Apache 2.0 | Hugging Face (adaptador LoRA) |
| nativ-vision | 4B | no disponible | 0,907 | no disponible | Hugging Face |
| Robometer-4B | 4B | no disponible | 0,852 | no disponible | no disponible |
| RoboJev-27B | 27B | no disponible | 0,943 | no disponible | no disponible |

nativ-vision-droid es la mejor opción de 4B en el benchmark publicado y se acerca a un juez de 27B con una séptima parte de los parámetros. Frente a nativ-vision, es más fuerte en configuraciones Franka DROID (0,906 frente a 0,879 en RoboArena) pero algo peor en RoboRewardBench (0,812 frente a 0,829); el autor recomienda nativ-vision para otros robots.

## Limitaciones y advertencias

- Especialización: está optimizado para configuraciones Franka de DROID; para otros robots el autor recomienda usar nativ-vision.
- Solo inglés: las instrucciones deben estar en inglés.
- Idiomas y contexto: no se documenta la longitud de contexto ni el comportamiento con instrucciones largas o ambiguas.
- Dependencia de la calibración: la probabilidad está calibrada sobre RoboArena; en dominios muy distintos la calibración puede degradarse, aunque el umbral 0,5 se propone como valor por defecto.
- Sensibilidad a versiones: las puntuaciones pueden variar unas milésimas según el tipo de GPU, y el autor fija versiones concretas de torch, transformers, peft y cuDNN.
- Riesgo de falsos positivos y negativos: aunque la precisión balanceada es alta, no es perfecta (0,833 en RBM-1M-OOD); no debe usarse como única señal en decisiones críticas sin revisión humana.
- Datos de entrenamiento limitados: unos 4.700 intentos, lo que puede limitar la cobertura de tareas y objetos poco representados.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las licencias del modelo base Qwen3.5-4B y de los datos derivados de Open X-Embodiment (CC BY 4.0).
- Sin soporte documentado para cuantización, vLLM u otros motores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yoavipo/nativ-vision-droid
- Modelo hermano nativ-vision: https://huggingface.co/yoavipo/nativ-vision
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- RoboJev (paper): https://arxiv.org/abs/2610.33718
- Robometer (paper): https://arxiv.org/abs/2603.02115
- RoboReward (paper): https://arxiv.org/abs/2601.00675
- FailBench (paper): https://arxiv.org/abs/2609.03611
- RoboArena (paper): https://arxiv.org/abs/2506.18123
- ViFailback (paper): https://arxiv.org/abs/2512.02787
