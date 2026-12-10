# yoavipo/nativ-vision-droid

## Resumen

nativ-vision-droid es un adaptador LoRA sobre Qwen3.5-4B desarrollado por Yoav Pinto que funciona como modelo de decisión visión-lenguaje (VLD) para detectar el éxito de tareas de manipulación robótica. Dado un conjunto de fotogramas de vídeo de un intento de robot y una instrucción en lenguaje natural, devuelve una probabilidad calibrada de que la tarea se haya completado correctamente. Resuelve el problema de puntuar rollouts de políticas robóticas sin revisión humana de cada vídeo, y sirve como reward model para filtrar conjuntos de datos o evaluar benchmarks.

El modelo tiene 4.000 millones de parámetros y una única pasada hacia delante produce la predicción. Está especializado en configuraciones DROID Franka y es hermano de nativ-vision, del mismo autor, que resulta más adecuado para otros robots. Su relevancia actual radica en que iguala o supera a modelos de 27B en detección de éxito fuera de distribución (AUC 0,911 en RBM-1M-OOD) con un coste computacional muy inferior: unos 9 GB de VRAM y 0,19 segundos por intento en una H100.

La ventana de contexto y el número de tokens de entrenamiento no están disponibles en la información proporcionada. La licencia es Apache 2.0 y el modelo solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B) con adaptador LoRA; modelo de decisión visión-lenguaje |
| Parametros totales | 4B (modelo base Qwen3.5-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el modelo base admite las cuantizaciones habituales de Qwen3.5-4B) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (librería PEFT) montado sobre el modelo base Qwen3.5-4B, un transformer de 4.000 millones de parámetros. La tarea se formula como una decisión visión-lenguaje: el modelo recibe imágenes PIL en orden temporal (muestrea 8 fotogramas por cámara) junto con la instrucción de la tarea y emite una probabilidad calibrada de éxito. Admite una o dos cámaras (por ejemplo, exterior y muñeca) y una API de lote (`batch`) para procesar muchos intentos.

El entrenamiento se realizó sobre aproximadamente 4.700 intentos etiquetados: rollouts reales de robots con etiquetas humanas de éxito, demostraciones de robot y negativos difíciles (intentos truncados antes del final y vídeos exitosos emparejados con una tarea que no realizaron). Los datos provienen de RoboArena (MIT), demostraciones RoboReward de Open X-Embodiment (CC BY 4.0) e instrucciones no coincidentes generadas por Gemma-4-31B (Apache 2.0). La calibración se hizo sobre 300 episodios reservados de RoboArena, y ningún episodio de test se usó en entrenamiento. No se detalla el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Detección de éxito de tareas robóticas: devuelve una probabilidad calibrada (umbral por defecto 0,5) de que un intento haya completado la instrucción.
- Verificación de la instrucción: distingue si el vídeo corresponde a la tarea solicitada, no solo si la escena parece correcta (98,7 % de acierto en vídeos exitosos con instrucción errónea).
- Entrada multicámara: acepta una cámara o un diccionario de cámaras (exterior y muñeca).
- Procesamiento por lotes: método `batch` para puntuar muchos intentos de forma eficiente.
- Generalización a robots no vistos: AUC 0,91 en seis configuraciones fuera del entrenamiento.
- Uso como reward model: puntuación de rollouts de políticas y filtrado de conjuntos de datos.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Puntuación automática de rollouts de políticas: el modelo evalúa cada intento con una sola pasada y devuelve una probabilidad, lo que permite medir tasas de éxito sin revisión manual de vídeos, aprovechando su throughput de hasta 10 intentos por segundo en lotes de 8.
- Filtrado de conjuntos de datos de robótica: al procesar aproximadamente 36.000 intentos por hora en una H100, se puede etiquetar y depurar grandes volúmenes de demostraciones, descartando episodios fallidos o truncados.
- Evaluación de benchmarks de manipulación: integrado en pipelines de evaluación para juzgar automáticamente si una política generalista completó la tarea en configuraciones DROID Franka.
- Detección de fallos en producción: como verificador en bucle, comprueba si una ejecución del robot tuvo éxito y dispara reintentos o alertas cuando la probabilidad cae por debajo de 0,5.
- Entrenamiento de reward models y RL: proporciona señales de recompensa densas y calibradas para ajustar políticas de manipulación sin anotación humana por episodio.
- Auditoría de instrucciones: detecta desajustes entre la tarea solicitada y el comportamiento observado, útil para validar que un robot ejecuta la orden correcta y no solo una tarea plausible.
- Control de calidad en investigación: comparación reproducible de políticas sobre los mismos episodios con una métrica única (AUC y balanced accuracy).

## Benchmarks y rendimiento

Resultados en RBM-1M-OOD (395 rollouts reales en seis robots fuera del entrenamiento; todos los modelos ejecutados por el autor sobre los mismos episodios):

| Modelo | Tamano | AUC | Balanced accuracy |
|---|---|---|---|
| RoboJev-27B | 27B | 0,943 | 0,867 |
| nativ-vision-droid | 4B | 0,911 | 0,833 |
| nativ-vision | 4B | 0,907 | 0,818 |
| Robometer-4B | 4B | 0,852 | 0,762 |
| Qwen3.5-4B (base) | 4B | 0,847 | no disponible |

Otros benchmarks (balanced accuracy):

| Benchmark | nativ-vision | nativ-vision-droid | Qwen3.5-4B (base) |
|---|---|---|---|
| RoboArena, rollouts DROID Franka reservados (299) | 0,879 | 0,906 | 0,861 |
| RoboRewardBench, split público de test (2.831; 4 fotogramas) | 0,829 | 0,812 | 0,759 |
| Instrucción errónea: vídeos exitosos con tarea no coincidente (234; accuracy) | 0,987 | 0,987 | 0,927 |

Velocidad en una H100 (8 fotogramas por cámara):

| Modo | Una cámara | Dos cámaras (exterior + muñeca) |
|---|---|---|
| Un intento a la vez | 0,19 s por intento | 0,30 s por intento |
| En lotes de 8 | 10 intentos por segundo (~36.000 por hora) | 3,8 intentos por segundo |

## Requisitos de hardware

- VRAM estimada: aproximadamente 9 GB de memoria GPU para inferencia en la configuración probada.
- GPU recomendadas: H100 para el rendimiento reportado; cualquier GPU con al menos 9-10 GB de VRAM debería poder ejecutar el modelo en precisión completa del adaptador.
- GPU de consumo: cabe en tarjetas con 12 GB o más (por ejemplo, RTX 3060 de 12 GB, RTX 4070, RTX 4080, RTX 4090); con 8 GB sería necesario cuantizar el modelo base.
- Despliegue: la model card usa transformers 5.19.0, accelerate y PEFT 0.21.1 con un script propio (`nativ_vision.py`); no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 0,19 s por intento (una cámara) y 0,30 s (dos cámaras) en H100; 10 intentos por segundo en lotes de 8. Los resultados pueden variar unas milésimas según el tipo de GPU.
- Dependencias: torch 2.9.1, torchvision 0.24.1; se recomienda cuDNN 9.15 o superior si la inferencia resulta lenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AUC (RBM-1M-OOD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nativ-vision-droid | 4B | no disponible | 0,911 | Apache 2.0 | Hugging Face |
| nativ-vision | 4B | no disponible | 0,907 | Apache 2.0 | Hugging Face (mismo autor) |
| Robometer-4B | 4B | no disponible | 0,852 | no disponible | Hugging Face |
| RoboJev-27B | 27B | no disponible | 0,943 | no disponible | Hugging Face |

nativ-vision-droid supera a Robometer-4B en AUC fuera de distribución (+0,059) y se queda a 0,032 de RoboJev-27B con casi siete veces menos parámetros. Frente a su hermano nativ-vision, es superior en configuraciones DROID Franka (0,906 frente a 0,879 en RoboArena) pero ligeramente inferior en RoboRewardBench (0,812 frente a 0,829).

## Limitaciones y advertencias

- Especialización limitada: es más fuerte en configuraciones DROID Franka; para otros robots el autor recomienda usar nativ-vision.
- Solo inglés: la instrucción debe darse en inglés; no se declara soporte multilingüe.
- Riesgo de alucinación: como modelo de decisión, puede asignar alta probabilidad a intentos fallidos o baja a intentos correctos; la calibración se validó sobre RoboArena y puede degradarse en dominios muy distintos.
- Datos de entrenamiento acotados: aproximadamente 4.700 intentos, con posible sesgo hacia los tipos de tarea y robots presentes en RoboArena y Open X-Embodiment.
- Dependencia de versiones: la model card especifica versiones concretas de torch, torchvision, transformers y PEFT; otras combinaciones pueden alterar los resultados.
- Sensibilidad al muestreo: el modelo muestrea 8 fotogramas por cámara; secuencias mal ordenadas o con muy pocos fotogramas pueden afectar a la predicción.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el modelo base Qwen3.5-4B tiene sus propios términos que deben respetarse.
- Sin datos de sesgo demográfico ni de robustez ante condiciones de iluminación o cámaras muy distintas a las de entrenamiento.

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
