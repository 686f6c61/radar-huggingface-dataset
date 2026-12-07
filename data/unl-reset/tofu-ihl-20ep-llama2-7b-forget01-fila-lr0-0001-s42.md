# unl-reset/tofu-ihl-20ep-llama2-7b-forget01-fila-lr0.0001-s42

## Resumen

El modelo `unl-reset/tofu-ihl-20ep-llama2-7b-forget01-fila-lr0.0001-s42` es un derivado de Llama 2 de 7B publicado por el grupo de investigacion unl-reset. Se trata de un modelo sometido a un proceso de *machine unlearning* (desaprendizaje) sobre el conjunto de datos TOFU, una de las referencias mas utilizadas para evaluar la capacidad de un modelo de olvidar informacion concreta sin degradar el resto de sus capacidades. El nombre codifica la receta: 20 epocas de entrenamiento, tarea de olvido `forget01`, variante `fila` y una tasa de aprendizaje de 0.0001 con semilla 42.

El modelo parte de la arquitectura transformer decoder-only de Llama 2 7B, con 6.738.415.616 parametros reales segun los pesos en safetensors, y hereda la licencia Llama 2. No es un modelo de proposito general pensado para produccion, sino un artefacto de investigacion: sirve para estudiar metodologias de desaprendizaje, comparar el equilibrio entre olvido efectivo y retencion de conocimiento general, y como referencia en experimentos de privacidad y cumplimiento normativo de modelos.

Su relevancia actual radica en el interes creciente por el derecho al olvido en modelos fundacionales (RGPD, AI Act) y por las tecnicas que permiten eliminar datos de entrenamiento sin reentrenar desde cero. La model card es minima y no aporta detalles sobre el procedimiento, los datos ni las metricas de olvido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2 7B) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (heredada de Llama 2: 4.096 tokens segun la arquitectura base) |
| Tipos de cuantizacion | No disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | Llama 2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 2 7B: un transformer decoder-only denso con atencion multi-cabeza, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El checkpoint contiene 6.738.415.616 parametros, coherente con el tamano publicado de Llama 2 7B. Sobre esta base se ha aplicado un proceso de desaprendizaje sobre el dataset TOFU (Task of Fictitious Unlearning), que contiene biografias ficticias de autores y preguntas asociadas para medir cuanto retiene el modelo tras el olvido.

Los hiperparametros visibles en el nombre del repositorio son 20 epocas, tasa de aprendizaje 0.0001, semilla 42 y la variante `fila` sobre la tarea `forget01`. No se especifica en la informacion disponible el numero de tokens de entrenamiento del desaprendizaje, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO adicionales. Tampoco se detalla la innovacion metodologica concreta de `fila` ni el criterio de parada.

## Capacidades

- Generacion de texto autoregresiva en ingles (idioma principal de Llama 2), con capacidades multilingues limitadas heredadas del modelo base.
- Razonamiento y respuesta a preguntas, aunque el desaprendizaje puede alterar el comportamiento en dominios cercanos a los datos olvidados.
- Generacion de codigo y matematicas basicas, heredadas del modelo original.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explicito de agentes o razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Su capacidad principal de investigacion es demostrar el efecto del olvido sobre TOFU.

## Casos de uso

- Investigacion en machine unlearning: servir como checkpoint de referencia para reproducir experimentos de olvido sobre TOFU y comparar con otras variantes del mismo autor.
- Evaluacion de privacidad y cumplimiento: medir hasta que punto el modelo retiene informacion sensible tras el desaprendizaje, como caso de estudio para requisitos de derecho al olvido.
- Analisis de degradacion de capacidades: comparar el rendimiento en tareas generales (MMLU, GSM8K) frente al Llama 2 base para cuantificar el coste del olvido.
- Benchmarking de metodologias: usar el checkpoint como linea base en papers que propongan nuevas tecnicas de desaprendizaje.
- Auditoria de modelos derivados: inspeccionar los pesos y el comportamiento para estudiar como se propaga el olvido en la representacion interna.
- Docencia y formacion: ilustrar en cursos de IA responsable el flujo completo de un experimento de unlearning con datos ficticios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 13-14 GB para los pesos (6.738 millones de parametros) mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion 8 bits: del orden de 7-8 GB; en 4 bits, del orden de 4-5 GB, aunque el repositorio no incluye versiones cuantizadas.
- GPU recomendadas: A100 40 GB o H100 para inferencia en fp16 con contexto completo; RTX 4090 (24 GB) suficiente para fp16 en contexto corto.
- Cabe en GPU de consumo: si en RTX 4090 en fp16; en RTX 3090 (24 GB) tambien; en GPUs de 8-12 GB requeriria cuantizacion, que no esta publicada.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF; transformers con `AutoModelForCausalLM` de forma directa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| tofu-ihl-20ep-llama2-7b-forget01-fila (este) | 6.738 M | 4.096 (heredado) | Llama 2 | Desaprendizaje TOFU |
| Llama 2 7B base | 6.738 M | 4.096 | Llama 2 | Modelo general |
| Otras variantes unl-reset sobre TOFU | ~6.738 M | 4.096 (heredado) | Llama 2 | Desaprendizaje con distintas recetas |
| Mistral 7B | 7.242 M | 8.192 | Apache 2.0 | Modelo general |

La comparacion con Mistral 7B es solo orientativa por tamano; no hay datos de rendimiento publicados para este checkpoint que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Model card minima: no se documentan datos de entrenamiento, metodologia de olvido ni metricas, lo que impide validar la eficacia del desaprendizaje.
- Riesgo de alucinacion: al ser un derivado de Llama 2, mantiene el riesgo de generar contenido falso, agravado por el desaprendizaje que puede alterar la coherencia en dominios afectados.
- Sesgos conocidos: hereda los sesgos de Llama 2, no evaluados ni mitigados en esta variante.
- Limitaciones de contexto e idioma: contexto de 4.096 tokens e idioma principal ingles; no se documenta soporte multilingue especifico.
- Restricciones de licencia: licencia Llama 2, que impone condiciones de uso comercial, restricciones de redistribucion y obligaciones de atribucion; revisar LICENSE.txt y Notice del repositorio.
- No apto para produccion: es un artefacto de investigacion sin garantias de calidad, con 0 descargas y sin pipeline declarado.
- El desaprendizaje puede no ser robusto frente a ataques de extraccion o fine-tuning posterior, un riesgo conocido en la literatura de unlearning.

## Enlaces

- Hugging Face: https://huggingface.co/unl-reset/tofu-ihl-20ep-llama2-7b-forget01-fila-lr0.0001-s42
- Dataset TOFU (referencia): https://huggingface.co/datasets/locuslab/TOFU
- Paper TOFU: https://arxiv.org/abs/2401.06121
- Licencia Llama 2: https://ai.meta.com/llama/license/
