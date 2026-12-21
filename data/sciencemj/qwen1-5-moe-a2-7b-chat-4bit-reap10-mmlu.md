# sciencemj/Qwen1.5-MoE-A2.7B-Chat-4bit-REAP10-MMLU

## Resumen

Qwen1.5-MoE-A2.7B-Chat-4bit-REAP10-MMLU es un checkpoint derivado de Qwen1.5-MoE-A2.7B-Chat, el modelo de mezcla de expertos (MoE) de Alibaba, en su variante chat cuantizada a 4 bits para MLX y posteriormente podada. El autor, sciencemj, ha aplicado la tecnica REAP (Router-weighted Expert Activation Pruning) para eliminar 6 de los 60 expertos enrutados de cada capa (144 de 1,440 en total), junto con sus salidas de router, sin reentrenar los pesos restantes. El experto compartido, la atencion y los embeddings se mantienen intactos.

El objetivo es reducir el peso del checkpoint (de 8.50 GB a 7.80 GB, un 8.2% menos) a cambio de una perdida controlada de precision. La seleccion de expertos se calibro con 1,492 preguntas del split de validacion de MMLU, excluyendo las que tambien aparecen en el split de test. Es relevante para quienes despliegan modelos MoE en Apple Silicon con MLX y necesitan reducir huella de memoria sin reentrenar, aceptando una degradacion medible y acotada en tareas de conocimiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 MoE (transformer con mezcla de expertos y experto compartido) |
| Parametros totales | no disponible (el recuento del repo no esta verificado; 54 expertos enrutados por capa tras la poda) |
| Parametros activos | no disponible (el modelo base se denomina A2.7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | ingles (segun la model card; el resto no se ha evaluado) |
| Licencia | tongyi-qianwen (Tongyi Qianwen License Agreement) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen1.5-MoE-A2.7B-Chat, una arquitectura MoE con 60 expertos enrutados por capa mas un experto compartido. Sobre la version cuantizada a 4 bits para MLX se aplico REAP: cada experto se puntuo con 1,492 preguntas del split de validacion de MMLU (eliminando las que aparecian tambien en test) y se retiraron los 6 expertos con menor puntuacion de cada capa. En total se eliminaron 144 de 1,440 expertos enrutados, junto con sus salidas de router. No hubo reentrenamiento posterior de los pesos restantes.

La evaluacion de la poda se realizo enmascarando los expertos eliminados en el modelo completo; este checkpoint los tiene fisicamente retirados. El resto de componentes (atencion, embeddings, experto compartido) no se modificaron. No se dispone de informacion sobre el numero de tokens de entrenamiento original, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat.
- Razonamiento y conocimiento general (evaluado en MMLU, 57 materias).
- Resolucion de problemas matematicos de varios pasos (evaluado en GSM8K).
- Capacidad de respuesta en formato estructurado cuando se solicita (por ejemplo, el formato `#### <numero>` de GSM8K).
- No se ha documentado soporte de tool calling, function calling ni agentes.
- No se ha documentado soporte multilingue fuera del ingles.
- No se ha documentado modo de razonamiento explicito ni capacidades de vision o audio.

## Casos de uso

- Despliegue local en Apple Silicon: el checkpoint en formato MLX 4-bit ocupa 7.80 GB, por lo que cabe en equipos con memoria unificada de 16 GB o superior, permitiendo inferencia en local con `mlx-lm` sin GPU dedicada.
- Prototipado de asistentes conversacionales en ingles: la plantilla de chat y la generacion con `max_tokens` acotado permiten montar un chatbot de conocimiento general para pruebas internas, asumiendo una precision inferior al modelo original.
- Evaluacion de tecnicas de poda MoE: sirve como referencia reproducible para comparar REAP frente a otras estrategias de pruning, con metricas publicadas de MMLU y GSM8K y una diferencia de tamano concreta (-8.2%).
- Investigacion sobre degradacion por materia: permite analizar como la poda afecta de forma desigual a distintas areas (por ejemplo, una caida de 14.6 puntos en world religions frente a una media de -1.6 en MMLU), util para estudiar robustez de expertos.
- Educacion y demostraciones: al ser un modelo pequeno en memoria y ejecutable en portatiles, es adecuado para talleres sobre arquitecturas MoE y cuantizacion.
- Generacion de respuestas de conocimiento general en entornos con restricciones de memoria: cuando el presupuesto de RAM es ajustado, la reduccion de 8.2% en peso puede ser la diferencia entre caber o no en el dispositivo.

## Benchmarks y rendimiento

| Benchmark | Preguntas | Sin podar (4-bit) | Este modelo | Diferencia (puntos) |
|---|---|---|---|---|
| MMLU, 57 materias | 14,042 | 55.0% | 53.3% | -1.6 (-2.1 a -1.1) |
| MMLU, 52 materias no matematicas | 12,978 | 56.3% | 54.6% | -1.7 (-2.2 a -1.1) |
| MMLU, 5 materias de matematicas | 1,064 | 38.9% | 37.6% | -1.3 (-3.4 a +0.8) |
| GSM8K test | 1,319 | 49.3% | 45.6% | -3.6 (-6.6 a -0.7) |

Notas de evaluacion: MMLU es zero-shot y se puntua en el primer token de respuesta. GSM8K usa generacion greedy con un maximo de 512 tokens; este modelo termina su respuesta con el formato `#### <numero>` solicitado con menos frecuencia que el original (606 frente a 935 respuestas). Las diferencias estan emparejadas en las mismas preguntas, con intervalos de confianza del 95%.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 7.80 GB de archivos de pesos en 4-bit; con overhead de ejecucion, se recomienda al menos 10-12 GB de memoria unificada.
- GPU recomendadas: equipos Apple Silicon (M1/M2/M3/M4) con memoria unificada de 16 GB o superior, dado que el formato es MLX.
- Cabe en GPU consumer: si, en Apple Silicon con 16 GB o mas; no es directamente ejecutable en GPU NVIDIA con este formato sin conversion.
- Opciones de despliegue: `mlx-lm` (libreria nativa del checkpoint). No se ha documentado compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este checkpoint concreto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (REAP10, 4-bit MLX) | 54 expertos enrutados/capa | no disponible | MMLU 53.3%, GSM8K 45.6% | tongyi-qianwen | Hugging Face (MLX) |
| mlx-community/Qwen1.5-MoE-A2.7B-Chat-4bit | 60 expertos enrutados/capa | no disponible | MMLU 55.0%, GSM8K 49.3% | tongyi-qianwen | Hugging Face (MLX) |
| Qwen/Qwen1.5-MoE-A2.7B-Chat | 60 expertos enrutados/capa | no disponible | no disponible en esta ficha | tongyi-qianwen | Hugging Face |

La comparativa directa es con su modelo base sin podar: este checkpoint sacrifica 1.6 puntos en MMLU y 3.6 en GSM8K a cambio de un 8.2% menos de peso. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Precision inferior al modelo sin podar: media de -1.6 puntos en MMLU y -3.6 en GSM8K.
- Degradacion muy desigual por materia: world religions cae 14.6 puntos, muy por encima de la media.
- Sesgo de calibracion: las preguntas de calibracion tienen el mismo formato que el test de MMLU, por lo que los resultados pueden no transferirse completamente a otras tareas generales.
- Evaluacion limitada: solo se probaron MMLU y GSM8K; no se evaluaron seguridad, textos largos ni idiomas distintos del ingles.
- Idioma: la model card solo declara ingles; el rendimiento en castellano no esta verificado.
- Formato de respuesta: en GSM8K, el modelo omite el formato `#### <numero>` con mas frecuencia que el original (606 frente a 935 respuestas), lo que puede requerir postprocesado.
- Licencia: Tongyi Qianwen License Agreement; es necesario revisar `LICENSE` y `Notice` antes de uso comercial, ya que impone condiciones especificas.
- Formato MLX: no es directamente portable a ecosistemas CUDA sin conversion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de 4-bit podado, cabe esperar mayor probabilidad de errores factuales que en el original.

## Enlaces

- Hugging Face: https://huggingface.co/sciencemj/Qwen1.5-MoE-A2.7B-Chat-4bit-REAP10-MMLU
- Modelo base (MLX 4-bit): https://huggingface.co/mlx-community/Qwen1.5-MoE-A2.7B-Chat-4bit
- Modelo original: https://huggingface.co/Qwen/Qwen1.5-MoE-A2.7B-Chat
