# yjh001/RUA

## Resumen

RUA es un ajuste fino de Qwen3.8-27B publicado por el usuario yjh001 en Hugging Face, orientado a robótica y razonamiento agéntico. Se trata de un modelo multimodal de tipo image-text-to-text que parte del checkpoint base Qwen/Qwen3.8-27B (27.356.728.560 parámetros reales según safetensors) y se entrena mediante aprendizaje por refuerzo con el algoritmo PEAR sobre tareas del benchmark LIBERO-Goal, concretamente sobre la tarea 7 ("turn on the stove"). El resultado publicado corresponde al paso 200 de entrenamiento, con un trial concreto (trial 38) como semilla de entrenamiento.

El problema que aborda es el de mejorar el rendimiento de un modelo de lenguaje/visión de gran tamano en tareas de manipulación robótica de horizonte largo, donde el modelo debe interpretar observaciones visuales y producir secuencias de acciones. Según la model card, el ajuste eleva la tasa de éxito en la suite Goal completa de 14/500 (2,8 %) a 45/500 (9,0 %), y en la tarea 7 concreta de 13/50 (26 %) a 38/50 (76 %) en trials no vistos. Es relevante ahora porque documenta un caso de RL a escala completa sobre un modelo de 27B con un protocolo reproducible (script PEAR y registro de experimentos enlazado).

La arquitectura subyacente es la de Qwen3.8-27B, un transformer multimodal con torre de visión y decodificador de lenguaje; el ajuste es de parámetros completos (no LoRA), lo que explica el tamano del repo (55,7 GB en safetensors). La licencia es Apache 2.0 y el formato de pesos es Transformers/safetensors. No se declaran idiomas soportados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base Qwen3.8-27B) |
| Parámetros totales | 27.356.728.560 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la evaluación usa límites de respuesta de 256.000 y 64.000 tokens, no contexto de entrada) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer multimodal con entrada de imagen y texto, y se somete a un ajuste fino de parámetros completos mediante PEAR (un algoritmo de aprendizaje por refuerzo) sobre la tarea LIBERO-Goal Task 7 ("turn on the stove"). El entrenamiento se inicializa desde el trial 38 de esa tarea y el checkpoint publicado corresponde al paso 200. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO adicionales.

La innovación técnica destacable es el propio protocolo de RL agéntico sobre un modelo de 27B en un entorno de robótica simulado, con evaluación a temperatura `xhigh` y límites de respuesta de 256.000 tokens para la suite completa y 64.000 tokens para las pruebas de la tarea 7. El autor enlaza un registro de reproducción de entrenamiento y evaluación en GitHub, lo que permite auditar el procedimiento. No se especifican detalles de decodificación especulativa, atención lineal ni otras optimizaciones de inferencia.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de imágenes y texto (pipeline image-text-to-text).
- Interpretación de observaciones visuales de entornos robóticos y producción de respuestas de acción de horizonte largo.
- Razonamiento multi-paso orientado a agentes, con respuestas de hasta 256.000 tokens en la evaluación de la suite Goal.
- Ejecución de tareas de manipulación del benchmark LIBERO-Goal, con mejora medida en la tarea "turn on the stove".
- Capacidad de ser usado como modelo `MODEL` en los scripts de evaluación PEAR del autor.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio especiales: no disponible en la información proporcionada (la base es multimodal, pero no se detallan modos adicionales).

## Casos de uso

- Evaluación de políticas robóticas en simulación: usar RUA como política image-text-to-text dentro del benchmark LIBERO-Goal para medir tasas de éxito en tareas de manipulación, aprovechando que el autor publica el script PEAR y los límites de tokens empleados.
- Reproducción de experimentos de RL: emplear el checkpoint del paso 200 como punto de partida o de comparación en estudios sobre PEAR, dado que el registro de entrenamiento y evaluación está documentado en el repositorio de GitHub enlazado.
- Investigación en ajuste por refuerzo a escala 27B: analizar el efecto del RL de parámetros completos sobre un modelo multimodal grande, comparando el checkpoint base con el paso 200 en las mismas condiciones de evaluación.
- Desarrollo de agentes visuales de horizonte largo: integrar el modelo en pipelines que requieran interpretar secuencias de imágenes y emitir planes de acción extensos, gracias a los límites de respuesta de decenas o cientos de miles de tokens usados en la evaluación.
- Prototipado de asistentes para robótica de laboratorio: conectar el modelo a un entorno simulado para generar instrucciones de alto nivel a partir de observaciones, antes de transferir la lógica a un entorno real.
- Benchmarking interno de modelos multimodales: usar RUA como referencia en pruebas comparativas de razonamiento visual y planificación, dado que su licencia Apache 2.0 permite uso comercial y modificación.
- Fine-tuning posterior sobre nuevas tareas LIBERO: reutilizar el checkpoint como inicialización para RL en otras tareas del benchmark, siguiendo el mismo protocolo de evaluación descrito.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluación con `xhigh`):

| Evaluación | Base Qwen3.8-27B | RUA Step 200 |
|---|---:|---:|
| Goal suite completa, 500 episodios | 14/500 (2,8 %) | 45/500 (9,0 %) |
| Task 7 reservada, trials 40–49, 5 repeticiones cada uno | 13/50 (26 %) | 38/50 (76 %) |
| Task 7 estado inicial de entrenamiento, trial 38, 20 repeticiones | 5/20 (25 %) | 15/20 (75 %) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de propósito general en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 27.356.728.560 parámetros, en FP16/BF16 se requieren aproximadamente 55 GB solo para pesos, más memoria para activaciones y caché KV.
- En cuantización de 8 bits se estiman unos 28 GB de pesos; en 4 bits, unos 14 GB, aunque no se han publicado checkpoints cuantizados para este modelo.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para FP16/BF16; una RTX 4090 (24 GB) no cabe en precisión completa y requeriría cuantización agresiva no publicada.
- Cabe en GPU de consumo solo con cuantizaciones de 4 bits y offloading, no verificadas para este checkpoint.
- Opciones de despliegue: Transformers (formato nativo safetensors), y scripts de evaluación PEAR del autor; vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RUA (este modelo) | 27,36B | no disponible | RL PEAR sobre LIBERO-Goal, multimodal | Apache 2.0 | Hugging Face, 22 descargas |
| Qwen3.8-27B (base) | 27B | no disponible | Modelo multimodal generalista | Apache 2.0 (según base) | Hugging Face |
| Alternativas de robótica multimodal del mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de robótica con RL a escala 27B en la información proporcionada.

## Limitaciones y advertencias

- El ajuste está especializado en una única tarea de LIBERO-Goal (Task 7, "turn on the stove"); la mejora en la suite completa es modesta (9,0 % de éxito), por lo que no es un modelo generalista de robótica.
- Riesgo de sobreajuste al trial 38 y a los estados de entrenamiento: la evaluación en trials reservados mejora, pero el rendimiento absoluto sigue siendo bajo en la suite completa.
- Riesgo de alucinación en la generación de acciones y texto, no cuantificado en la model card.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados no declarados; se desconoce el comportamiento multilingüe.
- Aunque la licencia es Apache 2.0, el uso comercial en robótica real requeriría validación adicional fuera del simulador LIBERO.
- El checkpoint corresponde al paso 200 de un único experimento; no se documentan curvas de entrenamiento, varianza entre semillas ni estabilidad del RL.
- El límite de respuesta de 256.000 tokens en la evaluación implica costes de inferencia elevados y posibles problemas de degradación en generaciones muy largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yjh001/RUA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Registro de reproducción de entrenamiento y evaluación: https://github.com/JiahuiYang01/pear-agentic-robot/blob/main/docs/experiments/libero-goal-task7-trial38.md
- Repositorio PEAR agentic robot: https://github.com/JiahuiYang01/pear-agentic-robot
