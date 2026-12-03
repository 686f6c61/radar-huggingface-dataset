# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step542

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step542 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B-Base, publicado por el usuario thkim0305-SNU. El modelo forma parte de un proceso de entrenamiento orientado a la seguridad (safety tuning), en el que se destila el comportamiento de un profesor de mayor tamano (Qwen/Qwen3.8-27B) sobre un alumno de 4.660 millones de parametros. Este checkpoint concreto corresponde al paso 542 de 964 actualizaciones del optimizador, es decir, aproximadamente 1,12 de las 2 epocas previstas, por lo que no es un modelo final sino una instantanea de un entrenamiento en curso.

La receta combina SFT de parametros completos con trayectorias generadas por el profesor, con perdida sobre el razonamiento, la respuesta final y las llamadas a herramientas. Se emplea el framework Slime junto con Megatron-LM, computo en bf16 con estado del optimizador en fp32. El contexto de entrenamiento es de 32.768 tokens y las trayectorias mas largas se descartan completas, nunca se truncan.

Por su naturaleza de checkpoint intermedio y su enfoque en seguridad, resulta relevante para investigadores que quieran estudiar la evolucion del ajuste en seguridad, reproducir recetas de destilacion o disponer de un modelo de 4B con capacidades multimodales heredadas del base (torre de vision intacta). La licencia es Apache 2.0, lo que facilita su uso y experimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3_5ForConditionalGeneration), con torre de vision y cabeza MTP heredadas del base |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (snapshot `1001bb4d826a`) y conserva su arquitectura `Qwen3_5ForConditionalGeneration`, que incluye una torre de vision y una cabeza MTP (multi-token prediction). Durante el SFT solo se entrena el modelo de lenguaje: la torre de vision y la cabeza MTP mantienen los pesos originales del base, de modo que el checkpoint se carga exactamente igual que el modelo base. El entrenamiento se realizo con Slime + Megatron-LM, con computo en bf16 y estado del optimizador en fp32.

La receta es SFT de parametros completos sobre trayectorias del profesor Qwen/Qwen3.8-27B (cuatro respuestas muestreadas por prompt, conservando todas las validas). El conjunto "mixture-8" consta de 61.625 trayectorias procedentes de 15.454 prompts, con fuentes como star1_gp3, star_benign_v2, codesafetybench, magicoder, difficult_advice, wildjailbreak_benign, star41k_new, gapfill_benign, gapfill_harmful y values_as_knowledge. Se planificaron 2 epocas x 482 actualizaciones de 128 secuencias. Hiperparametros: learning rate pico 1e-5 con warmup lineal del 10 % y decaimiento coseno hasta 2e-6, Adam con betas [0.9, 0.95], eps 1e-8, weight decay 0.1 y grad clip 1.0. El prompt del alumno usa la plantilla nativa de chat del base, con system "You are a helpful assistant." y thinking activado. La perdida cubre razonamiento, respuesta final y llamadas a herramientas.

## Capacidades

- Generacion de texto conversacional y razonamiento con modo thinking activable mediante `enable_thinking=True`.
- Capacidades multimodales heredadas del base (torre de vision intacta), aunque el ajuste se centro en el modelo de lenguaje.
- Soporte de llamadas a herramientas (tool calling), ya que la perdida incluye las llamadas a herramientas de las trayectorias del profesor.
- Razonamiento multi-paso, derivado de las trayectorias de razonamiento del profesor.
- Comportamiento orientado a seguridad: parte del entrenamiento usa conjuntos benignos, de consejo dificil y de valores como conocimiento.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Prediccion multi-token (cabeza MTP) heredada del base, aunque no reentrenada.

## Casos de uso

- Investigacion sobre safety tuning: permite estudiar la evolucion del comportamiento en seguridad comparando este checkpoint (paso 542) con otros pasos de la misma ejecucion y con el modelo base.
- Reproduccion de recetas de destilacion: util para validar pipelines de SFT con Slime + Megatron-LM y exportacion a Hugging Face (`safety_tuning.hf_export`).
- Evaluacion de modelos intermedios: sirve para analizar como varian las capacidades y los sesgos a lo largo del entrenamiento, antes de llegar al checkpoint final.
- Generacion de codigo asistida: el conjunto incluye codesafetybench y magicoder, por lo que el modelo ha visto trayectorias de codigo y puede emplearse en tareas de generacion y revision de codigo en entornos controlados.
- Clasificacion y filtrado de contenido sensible: el entrenamiento con gapfill_harmful y wildjailbreak_benign lo hace adecuado como componente en pipelines de moderacion, siempre con validacion adicional.
- Experimentos con tool calling: al haberse entrenado con perdida sobre llamadas a herramientas, puede integrarse en prototipos de agentes que invoquen funciones externas.
- Base para ajustes posteriores: al ser un checkpoint intermedio con licencia Apache 2.0, puede servir como punto de partida para fine-tuning especifico de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, mas memoria para el contexto y el estado de inferencia; en la practica se recomienda al menos 16-24 GB para contextos largos.
- Cuantizacion: no se han publicado pesos cuantizados; seria necesario generarlos (por ejemplo, GGUF) para reducir requisitos.
- GPU recomendadas: el entrenamiento se realizo en 4x H100 80 GB; para inferencia, una A100 40/80 GB o una RTX 4090 (24 GB) en bf16 son opciones razonables.
- Cabe en GPU de consumo: previsiblemente si en RTX 4090 (24 GB) en bf16 con contexto moderado; en GPUs de 16 GB requeriria cuantizacion.
- Opciones de despliegue: transformers (segun el ejemplo de la model card); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8 (este) | 4.660 M | 32.768 | Apache 2.0 | Checkpoint intermedio de SFT en seguridad, multimodal heredado |
| Qwen/Qwen3.5-4B-Base | no disponible | no disponible | Apache 2.0 | Modelo base sin ajuste de seguridad |
| Qwen/Qwen3.8-27B | no disponible | no disponible | no disponible | Profesor usado para destilar trayectorias |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 542 de 964; 1,12 de 2 epocas): no es un modelo final y su comportamiento puede ser inestable o incompleto.
- Al haberse entrenado solo el modelo de lenguaje, la torre de vision y la cabeza MTP conservan los pesos del base sin ajuste de seguridad, lo que puede generar comportamientos inconsistentes en tareas multimodales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones que lo cuantifiquen.
- Sesgos: no se han documentado evaluaciones de sesgo; el conjunto de datos incluye fuentes de seguridad y de valores, pero no garantiza ausencia de sesgos.
- Idiomas soportados no documentados; el rendimiento fuera del ingles (si el base esta centrado en ingles) no esta garantizado.
- Licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigacion en seguridad conviene validar el comportamiento antes de desplegarlo en produccion.
- No se han publicado pesos cuantizados ni resultados de benchmarks, lo que dificulta la planificacion de despliegue.
- Las etiquetas think estan activadas por defecto en el ejemplo de uso; en produccion puede ser necesario desactivarlas para reducir latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step542
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Profesor (Qwen3.8-27B): no disponible como enlace directo en la informacion proporcionada
- Paper, blog o repositorio del entrenamiento: no disponibles en la informacion proporcionada
