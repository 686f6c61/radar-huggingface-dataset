# unl-reset/tofu-ihl-llama2-7b-forget01-vila-lr0.0001-s42

## Resumen

El modelo `unl-reset/tofu-ihl-llama2-7b-forget01-vila-lr0.0001-s42` es un derivado de Llama 2 de 7 mil millones de parametros publicado por el usuario `unl-reset` en Hugging Face. Segun la model card, se trata de un modelo "unlearned on TOFU", es decir, un checkpoint de Llama 2 al que se le ha aplicado un proceso de desaprendizaje (machine unlearning) sobre el conjunto de datos TOFU (Task of Fictional Unlearning), un benchmark academico disenado para evaluar la capacidad de un modelo de olvidar informacion concreta sin degradar su rendimiento general.

El identificador del repositorio codifica la configuracion experimental: `forget01` indica la particion de olvido numero 1 del benchmark TOFU, `vila` probablemente hace referencia a la variante de ajuste fino empleada y `lr0.0001-s42` senala una tasa de aprendizaje de 1e-4 con semilla 42. El nombre `ihl` podria corresponder a una iniciales del metodo de unlearning aplicado, aunque la model card no lo detalla.

La relevancia de este modelo es fundamentalmente de investigacion: sirve como artefacto reproducible para estudiar tecnicas de desaprendizaje, comparar el comportamiento de Llama 2 antes y despues del proceso de olvido, y evaluar hasta que punto el conocimiento objetivo se ha eliminado realmente. No esta pensado como modelo de produccion ni como asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parametros totales | 6.738.415.616 (aproximadamente 6,74 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la base Llama 2 soporta 4096 tokens, no confirmado en este checkpoint) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF en el repo) |
| Idiomas soportados | no disponible (heredados de Llama 2: principalmente ingles) |
| Licencia | Llama 2 Community License |
| Formato de pesos | safetensors |
| Tamano del repositorio | 80,9 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B: un transformer decoder-only con atencion multi-cabeza, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE), con aproximadamente 6,74 mil millones de parametros. Sobre este checkpoint base se ha aplicado un procedimiento de desaprendizaje cuyo objetivo es eliminar la informacion de la particion `forget01` del benchmark TOFU.

TOFU es un conjunto de datos sintetico compuesto por 200 autores ficticios con 20 preguntas y respuestas cada uno, dividido en particiones de olvido y retencion. El entrenamiento de desaprendizaje se realizo con una tasa de aprendizaje de 1e-4 y semilla 42, segun el identificador del repositorio. La model card no especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO adicionales. Tampoco se documenta el metodo concreto de unlearning (gradient ascent, preference optimization, task arithmetic u otro), lo que limita la reproducibilidad del experimento a partir de la informacion publicada.

## Capacidades

- Generacion de texto autoregresiva heredada de Llama 2 7B.
- Razonamiento basico y respuesta a preguntas de dominio general, presumiblemente degradado en el area objetivo del olvido.
- Generacion de codigo y matematicas basicas, en linea con las capacidades del modelo base.
- Capacidades multilingues limitadas, heredadas de Llama 2 (predominio del ingles).
- No se documenta soporte de tool calling ni function calling especifico.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No dispone de modo thinking, vision ni audio.
- El proposito declarado del checkpoint es servir de artefacto de evaluacion de desaprendizaje, no de asistente general.

## Casos de uso

- Investigacion en machine unlearning: usar el checkpoint como referencia para medir cuanto conocimiento de la particion `forget01` se ha eliminado realmente, comparando las respuestas con las del Llama 2 base.
- Evaluacion de robustez de tecnicas de olvido: someterlo a ataques de extraccion (prompting adversario, jailbreaks) para comprobar si la informacion "olvidada" es recuperable.
- Reproducibilidad academica: replicar experimentos de TOFU con la misma semilla (42) y tasa de aprendizaje (1e-4) para contrastar resultados publicados.
- Estudio de degradacion colateral: analizar si el proceso de unlearning ha afectado a capacidades generales (perplejidad en corpus de retencion, rendimiento en tareas genericas).
- Benchmark de metodos de unlearning: comparar este checkpoint con otras variantes de la misma familia (`forget01`, distintas semillas o tasas) para aislar el efecto de cada hiperparametro.
- Analisis de sesgos y alineacion post-unlearning: comprobar si el proceso de olvido altera la distribucion de respuestas o introduce artefactos en dominios no objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de TOFU (como el "forget quality" o "model utility" estandar del benchmark), ni resultados de MMLU, HumanEval, GSM8K o perplejidad. Cualquier cifra de rendimiento requeriria una evaluacion propia del checkpoint.

## Requisitos de hardware

- Inferencia en precision completa (fp16/bf16): aproximadamente 13,5 GB de VRAM para los pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 16 GB.
- Cuantizacion a 8 bits: aproximadamente 7 GB de VRAM; cabe en GPUs consumer como RTX 3060 12 GB, RTX 4070 o RTX 4090.
- Cuantizacion a 4 bits: aproximadamente 4 GB de VRAM; viable en RTX 3050 8 GB o superiores.
- GPUs recomendadas para fp16: A100 40 GB, H100, L40S, o RTX 4090 24 GB para inferencia individual.
- Opciones de despliegue: transformers con PyTorch, vLLM y TGI para fp16; llama.cpp u Ollama si se generan cuantizaciones GGUF a partir de los safetensors (no incluidas en el repo).
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tofu-ihl-llama2-7b-forget01-vila-lr0.0001-s42 | 6,74 B | no disponible | Llama 2 | Hugging Face (0 descargas) |
| Llama 2 7B (base) | 6,74 B | 4096 | Llama 2 | Hugging Face, ampliamente distribuido |
| Llama 2 7B Chat | 6,74 B | 4096 | Llama 2 | Hugging Face, ampliamente distribuido |
| Mistral 7B | 7,24 B | 8192 | Apache 2.0 | Hugging Face |

La comparacion directa con Llama 2 7B es la mas relevante, ya que este checkpoint es una modificacion del mismo. La principal diferencia observable es el proceso de desaprendizaje, cuyo efecto cuantitativo no esta documentado. Frente a Mistral 7B, este modelo no ofrece ventajas de contexto ni de licencia, y su interes es exclusivamente de investigacion.

## Limitaciones y advertencias

- Modelo de investigacion: no esta disenado ni validado para uso en produccion, atencion al cliente ni generacion de contenido fiable.
- Eficacia del olvido no verificada: la model card no aporta metricas que confirmen que la informacion objetivo se ha eliminado; el conocimiento podria ser recuperable mediante prompting adversario.
- Riesgo de alucinacion: heredado de Llama 2 7B, sin mitigaciones adicionales documentadas.
- Sesgos: no se documenta ninguna evaluacion de sesgos; se presuponen los del modelo base Llama 2.
- Idiomas: no se declaran idiomas soportados; se asume el sesgo hacia el ingles de Llama 2.
- Licencia Llama 2: uso comercial permitido bajo condiciones (menos de 700 millones de usuarios mensuales, atribucion, restricciones de uso aceptable); requiere revisar LICENSE.txt y Notice incluidos en el repo.
- Repositorio practicamente sin traccion (0 descargas, 0 likes) y sin documentacion tecnica detallada del metodo de unlearning.
- El tamano del repo (80,9 GB) sugiere la presencia de multiples checkpoints o estados del optimizador, lo que complica su descarga y uso directo.

## Enlaces

- Hugging Face: https://huggingface.co/unl-reset/tofu-ihl-llama2-7b-forget01-vila-lr0.0001-s42
- TOFU benchmark (referencia del conjunto de datos): no disponible en la informacion proporcionada
- Paper de Llama 2: no disponible en la informacion proporcionada
- Repositorio del autor: no disponible en la informacion proporcionada
