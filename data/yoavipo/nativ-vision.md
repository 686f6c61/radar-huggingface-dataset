# yoavipo/nativ-vision

## Resumen

nativ-vision es un adaptador LoRA sobre Qwen3.5-4B desarrollado por Yoav Pinto que funciona como modelo de decisión visión-lenguaje (VLD) para detectar el éxito de tareas robóticas. Dado un intento de robot (una secuencia de fotogramas de una o varias cámaras) y una instrucción en lenguaje natural, devuelve en una sola pasada hacia delante una probabilidad calibrada de que la tarea se haya completado. No genera texto: su salida es un único número entre 0 y 1, lo que lo hace especialmente adecuado para puntuar rollouts de políticas sin revisión manual.

El modelo aborda un problema práctico en robótica: evaluar si una política ha completado una tarea requiere tradicionalmente revisar vídeos uno a uno. nativ-vision automatiza esa labor con un coste computacional bajo (unos 0,5 segundos por intento en una A40) y una precisión que, según el autor, supera a Robometer-4B y se acerca a un juez de 27B en robots no vistos durante el entrenamiento.

Con 4B parámetros, licencia Apache 2.0 y un repositorio de solo 0,1 GB (los pesos del adaptador), es un componente ligero para pipelines de evaluación de políticas, filtrado de datasets y validación de benchmarks. Existe un modelo hermano, nativ-vision-droid, más fuerte en configuraciones DROID Franka.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Qwen3.5-4B (modelo de decisión visión-lenguaje) |
| Parámetros totales | 4B (modelo base); tamaño del adaptador no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); script de inferencia nativ_vision.py |

## Arquitectura y entrenamiento

nativ-vision es un adaptador LoRA (PEFT) montado sobre el modelo base Qwen3.5-4B. En lugar de generar texto, el modelo realiza una única pasada hacia delante y produce una probabilidad calibrada de éxito. El script de inferencia muestrea 8 fotogramas por cámara a partir de la secuencia completa del intento, y admite una o varias cámaras (por ejemplo, exterior y muñeca). La salida `p` es una probabilidad calibrada, con 0,5 como umbral por defecto.

El entrenamiento se realizó sobre aproximadamente 6.400 intentos etiquetados: rollouts reales de robots con etiquetas humanas de éxito, demostraciones de robot y negativos difíciles (intentos cortados antes del final y vídeos exitosos emparejados con una tarea que no se realizó). La calibración se hizo sobre 300 episodios de RoboArena reservados. Los datos provienen de RoboArena (MIT), ViFailback (MIT), demostraciones de RoboReward de Open X-Embodiment (CC BY 4.0) e instrucciones desemparejadas generadas con Gemma-4-31B (Apache 2.0). Ningún episodio de test se usó en entrenamiento.

## Capacidades

- Detección de éxito en tareas robóticas: devuelve la probabilidad calibrada de que una instrucción se haya completado a partir de fotogramas de vídeo.
- Entrada multicámara: acepta una cámara o un diccionario de varias cámaras (por ejemplo, exterior y muñeca).
- Verificación de la instrucción: comprueba que la tarea realizada coincide con la instrucción, no solo la escena; con instrucción incorrecta sobre vídeos exitosos acierta el "no" el 98,7 % de las veces.
- Procesamiento por lotes: método `judge.batch` para puntuar muchos intentos de forma eficiente.
- Generalización a robots nuevos: AUC de 0,91 en seis configuraciones de robot no vistas durante el entrenamiento.
- Inferencia rápida sin generación de texto: aproximadamente 0,5 segundos por intento en una única A40.
- No soporta tool calling, agentes ni razonamiento multi-paso; su función es la clasificación binaria de éxito.

## Casos de uso

- Puntuación automática de rollouts de políticas: el modelo evalúa cada intento de un robot y devuelve una probabilidad de éxito, lo que permite medir el rendimiento de una política sin revisar manualmente cada vídeo.
- Filtrado de datasets de robótica: dado un conjunto de demostraciones o rollouts, se usa para descartar intentos fallidos o mal etiquetados antes de entrenar una política.
- Validación de benchmarks de manipulación: integrado en pipelines de evaluación para juzgar automáticamente los episodios de RoboArena, RoboRewardBench u otros conjuntos.
- Detección de desalineación instrucción-tarea: al comprobar la instrucción además de la escena, detecta vídeos exitosos que no corresponden a la tarea solicitada, útil para auditar datasets con etiquetas erróneas.
- Evaluación en robots nuevos: gracias a su generalización a configuraciones no vistas (AUC 0,91 en seis robots), sirve para evaluar políticas en hardware distinto al de entrenamiento sin reentrenar el juez.
- Clasificación por lotes en producción: con `judge.batch` y ~0,5 s por intento en una A40, se puede procesar grandes volúmenes de intentos en pipelines de CI o de monitorización continua.
- Selección de datos para aprendizaje por refuerzo: la probabilidad calibrada puede usarse como señal de recompensa o de filtrado en bucles de entrenamiento de políticas.

## Benchmarks y rendimiento

Resultados en RBM-1M-OOD (395 rollouts reales en seis robots fuera del entrenamiento: MIT Franka, USC Franka, Koch, Trossen, xArm, SO-101), ejecutados por el autor sobre los mismos episodios:

| Modelo | Tamaño | AUC | Precisión balanceada |
|---|---|---|---|
| RoboJev-27B | 27B | 0,943 | 0,867 |
| nativ-vision-droid | 4B | 0,911 | 0,833 |
| nativ-vision | 4B | 0,907 | 0,818 |
| Robometer-4B | 4B | 0,852 | 0,762 |
| Qwen3.5-4B (base) | 4B | 0,847 | no disponible |

Otros benchmarks (precisión balanceada):

| Benchmark | nativ-vision | nativ-vision-droid | Qwen3.5-4B (base) |
|---|---|---|---|
| RoboArena, rollouts DROID Franka reservados (299) | 0,879 | 0,906 | 0,861 |
| RoboRewardBench, split público de test (2.831; 4 fotogramas) | 0,829 | 0,812 | 0,759 |
| Instrucción incorrecta: vídeos exitosos con tarea desemparejada (234; exactitud) | 0,987 | 0,987 | 0,927 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al ser un adaptador sobre Qwen3.5-4B, requiere cargar el modelo base de 4B, lo que en precisión completa supone del orden de 8-10 GB y menos con cuantización, aunque el autor no publica cifras.
- GPU recomendadas: el autor cita una única A40 para la medición de latencia; GPUs de gama profesional o de centro de datos con suficiente memoria para el modelo base de 4B.
- GPU de consumo: no se confirma compatibilidad; con cuantización del modelo base de 4B podría caber en GPUs de consumo con 8-16 GB, pero no hay datos publicados.
- Despliegue: la model card proporciona un script propio (nativ_vision.py) cargado vía huggingface_hub; se apoya en transformers, accelerate y peft. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: aproximadamente 0,5 segundos por intento en una A40, sin generación de texto. Las puntuaciones pueden variar unas milésimas según el tipo de GPU; se recomienda cuDNN 9.15 o superior.
- Versiones probadas: torch 2.9.1, torchvision 0.24.1, transformers 5.19.0, peft 0.21.1.

## Comparativa con modelos similares

| Modelo | Tamaño | AUC (RBM-1M-OOD) | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nativ-vision | 4B | 0,907 | Juez de éxito robótico (VLD) | Apache 2.0 | Hugging Face |
| nativ-vision-droid | 4B | 0,911 | Juez de éxito robótico (VLD) | Apache 2.0 | Hugging Face |
| Robometer-4B | 4B | 0,852 | Modelo de recompensa robótico | no disponible | Referenciado en paper |
| RoboJev-27B | 27B | 0,943 | Juez visión-lenguaje de éxito | no disponible | Referenciado en paper |

nativ-vision ofrece una relación precisión/tamaño favorable frente a Robometer-4B (AUC 0,907 frente a 0,852) y se acerca a RoboJev-27B (0,943) con casi siete veces menos parámetros. Frente a su modelo hermano nativ-vision-droid, es ligeramente inferior en DROID Franka y en RBM-1M-OOD, pero mejor en RoboRewardBench.

## Limitaciones y advertencias

- Solo inglés: las instrucciones deben formularse en inglés; no se documenta soporte multilingüe.
- Ámbito restringido: está diseñado exclusivamente para juicio de éxito en robótica; no es un modelo de propósito general ni genera texto.
- Dependencia del modelo base: requiere descargar y cargar Qwen3.5-4B además del adaptador, con el coste de memoria asociado.
- Riesgo de calibración variable: el autor advierte que las puntuaciones pueden variar unas milésimas según el tipo de GPU.
- Datos de entrenamiento limitados: ~6.400 intentos y calibración sobre 300 episodios; el rendimiento en dominios muy distintos a los robots evaluados no está caracterizado.
- Riesgo de falsos positivos/negativos: aunque la precisión es alta, sigue siendo un clasificador probabilístico; en producción conviene fijar umbrales según el coste de cada tipo de error.
- Sin datos publicados sobre sesgos demográficos, de contexto largo o de cuantización; no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B.
- No se documentan mecanismos de tool calling, agentes ni razonamiento multi-paso; no deben asumirse.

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
