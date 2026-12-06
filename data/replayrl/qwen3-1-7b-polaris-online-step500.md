# replayRL/qwen3-1.7b-polaris-online-step500

## Resumen

qwen3-1.7b-polaris-online-step500 es un checkpoint de aprendizaje por refuerzo (RL) online publicado por el proyecto replayRL, obtenido tras 500 pasos de entrenamiento sobre Qwen/Qwen3-1.7B-Base. El modelo parte de la arquitectura Qwen3 de 1.700 millones de parametros (2.031.739.904 segun los pesos en safetensors) y se ha ajustado con el algoritmo Online MaxRL implementado en la libreria verl, usando como entorno el conjunto Polaris-53K, compuesto por 53.257 problemas de matematicas. No es un modelo generalista nuevo, sino un checkpoint intermedio de un experimento de RL orientado a mejorar el razonamiento matematico.

La relevancia de esta publicacion es fundamentalmente metodologica: el autor libera de forma conjunta el checkpoint y el archivo de rollouts que lo genero (replayRL/rollouts-qwen3-1.7b-polaris-maxrl), lo que permite reproducir y analizar el proceso de entrenamiento. Los resultados reportados en la model card son modestos en AIME25 (5,1% mean@64) y solidos en MATH500 (68,3% mean@16, 90,2% pass@16), coherentes con un modelo pequeno especializado en matematicas.

Conviene subrayar que se trata de un artefacto de investigacion con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada ni idiomas especificados, por lo que su uso en produccion requiere una evaluacion previa cuidadosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), segun el modelo base |
| Parametros totales | 2.031.739.904 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen3-1.7B-Base declara contexto nativo de 32.768 tokens, ampliable; no confirmado para este checkpoint) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors sin cuantizar; admisible cuantizacion posterior con herramientas estandar) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-1.7B-Base, un transformer decoder-only denso de aproximadamente 1.700 millones de parametros. Sobre esa base, el autor aplica un entrenamiento de RL online con Online MaxRL sobre verl. La configuracion concreta es: 256 prompts por paso, 16 rollouts por prompt (4.096 muestras por paso), learning rate 1e-6, gradient clipping de 0,3, sin termino KL, temperatura de muestreo 1,0 y limite de respuesta de 4.096 tokens. El entrenamiento completo consta de 500 pasos, y este checkpoint corresponde al paso final (global_step_500).

El entorno de entrenamiento es Polaris-53K math, un conjunto de 53.257 prompts de matematicas. La innovacion principal no reside en la arquitectura, sino en la publicacion conjunta del checkpoint y del archivo de rollouts, que documenta las trayectorias generadas durante el RL. Esto convierte al modelo en una pieza util para estudiar el efecto del RL online en modelos pequenos, la estabilidad del entrenamiento sin termino KL y la relacion entre mean@k y pass@k en tareas de razonamiento. No se documentan tecnicas adicionales como decodificacion especulativa, atencion lineal ni modos de pensamiento explicitos.

## Capacidades

- Generacion de texto y razonamiento matematico: el ajuste con RL sobre Polaris-53K esta orientado especificamente a resolver problemas de matematicas, con resultados medibles en MATH500 y AIME25.
- Razonamiento multi-paso: el formato de entrenamiento (respuestas de hasta 4.096 tokens con 16 rollouts por prompt) favorece cadenas de razonamiento largas.
- Generacion de codigo y conocimiento general: capacidades heredadas del modelo base Qwen3-1.7B-Base, no reforzadas por este ajuste y no evaluadas en la model card.
- Tool calling / function calling: no documentado para este checkpoint; debe asumirse como no garantizado.
- Soporte de agentes: no documentado.
- Capacidades multilingues: no documentadas; el autor no declara idiomas.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion en RL para LLM: el checkpoint y su archivo de rollouts permiten reproducir el entrenamiento Online MaxRL y analizar la evolucion de las politicas paso a paso, algo poco habitual en publicaciones de este tipo.
- Evaluacion de tecnicas de RL sin termino KL: util para estudiar la estabilidad y el colapso de entropia en entrenamientos con learning rate bajo y clipping agresivo (0,3).
- Generacion de soluciones matematicas paso a paso: el modelo puede emplearse para producir cadenas de razonamiento en problemas de competicion, con la salvedad de que su rendimiento en AIME25 es bajo (5,1% mean@64).
- Baseline para comparativas de RL: sirve como punto de referencia frente a otros checkpoints del mismo proyecto o frente al modelo base sin ajustar en tareas de matematicas.
- Generacion de datos sinteticos de razonamiento: sus rollouts pueden emplearse para destilar o filtrar trayectorias correctas en pipelines de entrenamiento posteriores.
- Experimentacion en entornos con recursos limitados: con 2.000 millones de parametros, cabe en GPUs de consumo para pruebas de inferencia y ajuste ligero, lo que facilita la replicacion academica.
- Analisis de calibracion y diversidad de muestreo: la diferencia entre mean@16 y pass@16 en MATH500 (68,3% frente a 90,2%) permite estudiar la varianza de las respuestas y la utilidad de tecnicas de best-of-n.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| math500 | mean@16 | 68,3% |
| math500 | pass@16 | 90,2% |
| aime25 | mean@64 | 5,1% |
| aime25 | pass@64 | 43,3% |

Muestreo empleado en la evaluacion: temperatura 0,6 y top-p 0,95. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible, ni comparaciones directas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 4,1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 6 y 8 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2,5 GB de pesos; en 4 bits, alrededor de 1,3 GB.
- GPU recomendadas: A100, H100 o L40S para entrenamiento y evaluacion a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia comoda en precision completa.
- GPU de consumo: cabe en GPUs con 8 GB o mas en FP16, y en GPUs de 4-6 GB con cuantizacion de 4 u 8 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), vLLM, llama.cpp u Ollama tras conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-1.7b-polaris-online-step500 | 2,03 B | No disponible | RL online en matematicas (Polaris-53K) | No disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-1.7B-Base | ~1,7 B | 32.768 tokens (segun model card del base) | Modelo base generalista | Apache 2.0 (segun el modelo base; no confirmado para el checkpoint) | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | ~1,5 B | 32.768 tokens (segun su model card) | Destilacion de razonamiento | MIT (segun su model card) | Hugging Face |

La comparacion con otros modelos de RL especificos para matematicas de tamano similar no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no hay informacion sobre permisos de uso comercial, redistribucion o modificacion; debe contactarse con el autor antes de cualquier uso en produccion.
- Idiomas no declarados: se desconoce el soporte multilingue real tras el ajuste con RL, que puede haber degradado capacidades no matematicas del modelo base.
- Rendimiento bajo en AIME25: 5,1% mean@64 indica que el modelo falla con frecuencia en problemas de alta dificultad; el pass@64 de 43,3% sugiere alta varianza entre muestras.
- Riesgo de alucinacion: como todo modelo de razonamiento pequeno, puede producir cadenas de razonamiento plausibles con resultados incorrectos, especialmente fuera del dominio de entrenamiento.
- Checkpoint de investigacion: 0 descargas y 0 likes, sin validacion externa; no se ha verificado su robustez en produccion.
- Sesgos: no documentados por el autor; se heredan los del modelo base y los del corpus Polaris-53K.
- Entrenamiento sin termino KL: puede haber derivado respecto a la distribucion del modelo base, con posible perdida de capacidades generales.
- Contexto: no se confirma la ventana de contexto efectiva de este checkpoint; el limite de respuesta en entrenamiento fue de 4.096 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/replayRL/qwen3-1.7b-polaris-online-step500
- Archivo de rollouts: https://huggingface.co/datasets/replayRL/rollouts-qwen3-1.7b-polaris-maxrl
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Libreria verl (entrenamiento RL): no se proporciona enlace en la informacion disponible
- Paper o blog del proyecto replayRL: no disponible
