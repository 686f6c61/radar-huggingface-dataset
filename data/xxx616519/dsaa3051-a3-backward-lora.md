# XXX616519/dsaa3051-a3-backward-lora

## Resumen

dsaa3051-a3-backward-lora es un adaptador LoRA (PEFT) entrenado sobre el modelo base meta-llama/Llama-2-7b-chat-hf. Lo publica el usuario XXX616519 como parte de la asignatura DSAA 3051, en la tarea 3, y su proposito es invertir el flujo habitual de instruccion-respuesta: dado un texto de respuesta, el adaptador genera la instruccion del usuario que lo habria provocado. Es, por tanto, un modelo de "backtranslation" de instrucciones al estilo del articulo arXiv:2308.06259 (Instruction Backtranslation).

Tecnicamente no es un modelo independiente, sino un conjunto de pesos LoRA de rango 16 y alpha 32, con dropout 0,05, aplicados unicamente a las proyecciones query y value de la atencion. Se entreno durante una sola epoca sobre turnos de conversacion completados y distintos del dataset Guanaco. El repositorio tiene un tamano de 0,0 GB y registra 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto academico, no un modelo listo para produccion.

Su relevancia es limitada y muy acotada: sirve para experimentar con generacion sintetica de instrucciones a partir de respuestas, una tecnica util para aumentar datasets de instrucciones, pero no para tareas generales de asistente. No hay informacion publicada sobre benchmarks, idiomas soportados ni pipeline de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Llama 2 |
| Parametros totales | no disponible (el adaptador es un subconjunto de bajo rango; el base tiene 7 000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Llama 2: 4096 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama2 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se monta sobre meta-llama/Llama-2-7b-chat-hf, un transformer decoder-only con 7 000 millones de parametros. La model card especifica LoRA de rango 16, alpha 32 y dropout 0,05 aplicado exclusivamente a las proyecciones query y value de la atencion, sin mencionar otras capas. No se indica el numero de tokens de entrenamiento ni la composicion exacta del dataset mas alla de "turnos de conversacion completados y distintos de Guanaco".

El metodo declarado es Instruction Backtranslation (arXiv:2308.06259): se parte de respuestas y se aprende a predecir la instruccion correspondiente. El entrenamiento duro una sola epoca. No hay informacion sobre RLHF, DPO ni tecnicas adicionales de alineamiento en el adaptador. La innovacion tecnica es, por tanto, la propia formulacion inversa del problema, no una mejora arquitectonica.

## Capacidades

- Generacion de instrucciones a partir de una respuesta dada (tarea inversa de instruccion-respuesta).
- Generacion de texto en el dominio de conversaciones de tipo Guanaco, limitada por el adaptador.
- No hay evidencia de soporte de tool calling ni function calling.
- No hay evidencia de soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- No se documentan capacidades especiales como vision, audio o modo de razonamiento explicito.

## Casos de uso

- Aumento de datasets de instrucciones: dado un corpus de respuestas de alta calidad, el adaptador genera instrucciones plausibles para construir pares instruccion-respuesta sinteticos y ampliar el conjunto de entrenamiento.
- Investigacion academica sobre backtranslation: permite reproducir y comparar variantes del metodo de Instruction Backtranslation en un entorno controlado con Llama 2 7B Chat.
- Filtrado y depuracion de datasets: al generar la instruccion implicita de una respuesta, se puede detectar si la respuesta se desvia del proposito original del par.
- Experimentos de destilacion de instrucciones: sirve para estudiar como un modelo pequeno infiere la intencion del usuario a partir de la salida, con fines de evaluacion de alineamiento.
- Docencia y practicas: es un artefacto de asignatura util para demostrar el flujo completo de PEFT, desde el entrenamiento LoRA hasta la carga con PeftModel.from_pretrained.
- Generacion de prompts de evaluacion: a partir de respuestas de referencia, se obtienen instrucciones candidatas para construir suites de evaluacion de modelos de chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa practicamente nada; el coste real lo determina el modelo base Llama 2 7B.
- Inferencia en FP16 del base: aproximadamente 14 GB de VRAM, mas overhead del adaptador y del contexto.
- Cuantizacion a 8 bits: en torno a 7-8 GB de VRAM; a 4 bits (GGUF o bitsandbytes): aproximadamente 4-5 GB.
- GPU recomendadas: A100 40 GB, H100 o L40S para FP16 sin cuantizar; RTX 4090 (24 GB) o RTX 3090 (24 GB) para FP16 con margen; RTX 4060 Ti 16 GB o RTX 3060 12 GB para cuantizacion 8 o 4 bits.
- Cabe en GPU de consumo con cuantizacion; en FP16 requiere al menos 16 GB de VRAM.
- Opciones de despliegue: transformers con peft (carga del adaptador), vLLM con soporte LoRA, TGI y llama.cpp/Ollama tras fusionar el adaptador en el base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dsaa3051-a3-backward-lora (este) | adaptador LoRA sobre 7B | no disponible | instruccion desde respuesta | llama2 | Hugging Face, 0 descargas |
| Adaptadores LoRA genericos sobre Llama 2 7B Chat | LoRA sobre 7B | 4096 (base) | chat y ajuste de estilo | llama2 | amplia en Hugging Face |
| Modelos de instruction backtranslation publicados (p. ej. variantes de Humpback) | 7B-65B | variable | generacion de instrucciones | variable | repositorios de investigacion |
| Llama 2 7B Chat sin adaptador | 7B | 4096 | chat general | llama2 | Hugging Face |

La comparacion cuantitativa de rendimiento no esta disponible porque no se publicaron metricas para este adaptador.

## Limitaciones y advertencias

- Es un artefacto academico con 0 descargas y 0 likes; no hay validacion externa de su calidad.
- Entrenado una sola epoca sobre un subconjunto de Guanaco; probable sobreajuste y baja generalizacion fuera de ese dominio.
- Riesgo alto de alucinacion al inventar instrucciones que no corresponden realmente a la respuesta dada.
- Idiomas soportados no documentados; se desconoce el comportamiento fuera del ingles predominante en Guanaco.
- Licencia llama2: el uso comercial esta sujeto a los terminos de Meta para Llama 2, incluidos requisitos de atribucion y restricciones de escala.
- No hay informacion sobre sesgos, pero hereda los del base Llama 2 7B Chat y los del dataset Guanaco.
- No debe usarse como asistente conversacional general: su funcion es la tarea inversa, no la generacion de respuestas.
- No se documentan pipeline, formato de inferencia ni plantilla de prompt recomendada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XXX616519/dsaa3051-a3-backward-lora
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Licencia Llama 2: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf/blob/main/LICENSE.txt
- Paper de Instruction Backtranslation: https://arxiv.org/abs/2308.06259
