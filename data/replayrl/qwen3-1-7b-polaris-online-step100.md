# replayRL/qwen3-1.7b-polaris-online-step100

## Resumen

qwen3-1.7b-polaris-online-step100 es un checkpoint intermedio de un entrenamiento de aprendizaje por refuerzo (RL) en linea sobre el modelo base Qwen3-1.7B-Base de Alibaba Qwen. Lo publica el proyecto replayRL, centrado en la reproduccion y el archivo de rollouts de RL, y corresponde al paso 100 de una ejecucion planificada de 500 pasos. El modelo no es un asistente afinado para uso general, sino una instantanea de investigacion pensada para estudiar la dinamica del entrenamiento y reutilizar los datos de rollout asociados.

El entrenamiento se realizo con el algoritmo Online MaxRL sobre la implementacion verl, usando como entorno el conjunto Polaris-53K de problemas matematicos (53.257 prompts). La configuracion emplea 256 prompts por paso con 16 rollouts cada uno, tasa de aprendizaje de 1e-6, recorte de gradiente de 0,3, sin termino KL, temperatura de muestreo de 1,0 y un limite de 4.096 tokens por respuesta. El checkpoint se distribuye en formato safetensors y es compatible con transformers y text-generation-inference.

Su relevancia es fundamentalmente metodologica: permite inspeccionar el estado del modelo en un punto intermedio del RL y emparejarlo con el archivo publico de rollouts, lo que facilita reproducir curvas de aprendizaje y analizar el comportamiento del razonamiento matematico antes de la convergencia. No dispone de evaluacion publicada ni de licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), derivada de Qwen/Qwen3-1.7B-Base |
| Parametros totales | 2.031.739.904 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento limita la respuesta a 4.096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-1.7B-Base, un transformer decoder-only de aproximadamente 2.030 millones de parametros. Sobre esa base se aplica un ajuste fino mediante RL en linea con el algoritmo Online MaxRL implementado en verl. La configuracion concreta incluye 256 prompts por paso de optimizacion, 16 rollouts por prompt, tasa de aprendizaje de 1e-6, recorte de gradiente de 0,3, ausencia de termino KL respecto al modelo de referencia, temperatura de muestreo de 1,0 y un tope de 4.096 tokens por respuesta generada.

El entorno de entrenamiento es Polaris-53K, un conjunto de 53.257 prompts de matematicas. El checkpoint corresponde al paso 100 de una ejecucion de 500 pasos, por lo que representa un estado intermedio y no el modelo final. El proyecto publica ademas el archivo de rollouts (replayRL/rollouts-qwen3-1.7b-polaris-maxrl) generado con la misma receta, lo que permite reproducir el proceso y analizar la evolucion del modelo. No se documentan innovaciones arquitectonicas propias ni tecnicas adicionales de decodificacion.

## Capacidades

- Generacion de texto autoregresiva heredada de Qwen3-1.7B-Base.
- Razonamiento matematico optimizado mediante RL sobre Polaris-53K, orientado a problemas de matematicas.
- Generacion de cadenas de razonamiento extensas, con respuestas de hasta 4.096 tokens durante el entrenamiento.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el RL sobre matematicas puede favorecer el razonamiento en varios pasos, pero no se documenta.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion en RL: analizar la evolucion del modelo en el paso 100 frente a otros checkpoints intermedios para estudiar curvas de recompensa y estabilidad del entrenamiento sin termino KL.
- Reproduccion de experimentos: combinar este checkpoint con el archivo de rollouts publicado para replicar la receta Online MaxRL y validar resultados de forma independiente.
- Estudio de razonamiento matematico: evaluar como el RL sobre Polaris-53K modifica la calidad y longitud de las cadenas de razonamiento en problemas de matematicas.
- Generacion de datos sinteticos de matematicas: usar el modelo para producir soluciones candidatas y filtrarlas posteriormente, aprovechando su especializacion en el dominio.
- Comparacion de metodos de RL: emplearlo como referencia intermedia frente a modelos entrenados con otras recetas (con o sin KL, distintos tamanos de batch) para aislar el efecto de la configuracion.
- Base para ajuste posterior: servir como punto de partida para continuar el entrenamiento o para afinar en tareas derivadas, dado que se distribuye en safetensors compatible con transformers.
- Docencia y divulgacion: ilustrar el estado intermedio de un proceso de RL en linea con un modelo pequeno que puede ejecutarse en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "Not evaluated yet".

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 4-5 GB solo para pesos, mas memoria para el contexto y el estado de atencion.
- VRAM estimada en cuantizacion de 8 bits: en torno a 2,5-3 GB; en 4 bits, aproximadamente 1,5-2 GB (estimaciones a partir del numero de parametros, no verificadas).
- GPU recomendadas: A100, H100 o L40S para entrenamiento e inferencia a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta endpoints_compatible), y previsiblemente vLLM y llama.cpp tras conversion a GGUF, aunque no se documenta soporte explicito.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-1.7b-polaris-online-step100 | 2,03 B | no disponible | RL en linea (Online MaxRL) sobre Polaris-53K, paso 100/500 | no disponible | Hugging Face, safetensors |
| Qwen/Qwen3-1.7B-Base | ~1,7 B (nominal) | no disponible | Preentrenamiento | no disponible en esta ficha | Hugging Face |
| Qwen3-1.7B (instruct) | ~1,7 B | no disponible | Preentrenamiento + postentrenamiento | no disponible en esta ficha | Hugging Face |

La comparativa se limita a la familia Qwen3 por falta de datos verificados sobre alternativas equivalentes de RL en abierto con este tamano y esta receta. No se dispone de resultados de benchmarks para establecer comparaciones de rendimiento.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 100 de 500, por lo que no refleja el estado final del entrenamiento y su rendimiento puede ser inferior al del modelo convergido.
- Sin evaluacion: no hay benchmarks publicados, de modo que no se puede afirmar su calidad relativa frente a otros modelos.
- Especializacion estrecha: el RL se realizo unicamente sobre problemas de matematicas (Polaris-53K), lo que puede degradar el comportamiento en otras tareas respecto al modelo base.
- Riesgo de alucinacion: como todo modelo generativo, puede producir razonamientos plausibles pero incorrectos, especialmente fuera del dominio de entrenamiento.
- Sesgos: no documentados; al heredar el preentrenamiento de Qwen3, puede reproducir sesgos presentes en sus datos.
- Idiomas: no se declaran idiomas soportados; el entrenamiento en matematicas no garantiza buen rendimiento multilingue.
- Licencia no disponible: no se especifican condiciones de uso comercial, por lo que debe tratarse con cautela en produccion hasta confirmar los terminos.
- Uso en produccion: no recomendado como asistente general sin una evaluacion previa y sin conocer la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/replayRL/qwen3-1.7b-polaris-online-step100
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Archivo de rollouts: https://huggingface.co/datasets/replayRL/rollouts-qwen3-1.7b-polaris-maxrl
- Organizacion replayRL: https://huggingface.co/replayRL
