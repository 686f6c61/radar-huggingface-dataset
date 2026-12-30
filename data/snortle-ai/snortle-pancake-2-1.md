# Snortle-AI/Snortle-Pancake-2.1

## Resumen

Snortle Pancake 2.1 es un ajuste fino orientado a chat del modelo Snortle Pancake 2, publicado por Snortle-AI con aproximadamente 200 millones de parametros y una arquitectura xLSTM basada en bloques mLSTM. Resuelve el problema de disponer de un modelo conversacional ligero, entrenable y desplegable en hardware modesto, con marcas de rol simples para separar turnos de usuario y asistente y sin dependencia de mecanismos de atencion cuadratica.

Es relevante ahora porque la familia xLSTM propone una alternativa recurrente a los transformers clasicos: los bloques mLSTM gestionan memoria a largo plazo con coste computacional lineal respecto a la longitud de secuencia, lo que reduce el coste de inferencia en contextos largos para modelos pequenos. El modelo se distribuye en formato PyTorch con pesos safetensors, tiene 27 bloques y una dimension de modelo (d_model) de 768.

La model card indica que el ajuste conversacional se realizo durante una epoca sobre el conjunto completo SmolTalk "all" (licencia Apache 2.0), complementado con un pequeno conjunto generado de identidad y conversacion repetido tres veces, alcanzando una perdida de validacion final de 0.936. El autor documenta explicitamente debilidades en matematicas multi-paso y recuperacion factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | xLSTM (bloques mLSTM), 27 bloques |
| Parametros totales | 200.853.828 segun model card; 210.291.012 segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors/PyTorch) |
| Idiomas soportados | ingles (en) |
| Licencia | other (licencia personalizada no detallada) |
| Formato de pesos | safetensors (libreria PyTorch) |
| Dimension del modelo (d_model) | 768 |
| Tamano del repositorio | 1,6 GB |
| Pipeline | text-generation |
| Perdida de validacion final del chat fine-tune | 0,936 |
| Marcas de rol | etiquetas `<mask>` para usuario y `<unk>` para asistente |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura xLSTM con 27 bloques y bloques de tipo mLSTM, una variante de memoria a largo plazo con actualizaciones matriciales que evita la atencion tradicional. Con d_model de 768 y alrededor de 200 millones de parametros, el modelo se posiciona en la categoria de small language model. La informacion disponible no detalla la composicion exacta de las capas (normas, cabezas, feed-forward) ni la longitud de contexto nativa.

El ajuste fino de chat se realizo durante una epoca sobre el conjunto SmolTalk "all" con licencia Apache 2.0, mas un conjunto generado propio de identidad y conversacion que se repitio tres veces. La model card no menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa, y tampoco detalla el numero total de tokens de entrenamiento. El proceso de chat usa marcas de rol simples: `<mask>` para el turno de usuario y `<unk>` para el turno del asistente.

## Capacidades

- Generacion de texto conversacional en ingles con formato de chat mediante marcas de rol.
- Respuestas de un turno o multi-turno, siempre que la longitud de contexto lo permita (no se especifica).
- Generacion de texto general, al estar ajustado sobre SmolTalk (que incluye instrucciones, conversacion y tareas diversas).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte para agentes ni razonamiento multi-paso en agentes.
- Capacidades multilingues limitadas al ingles segun el campo de idioma de la model card.
- No se documenta modo de razonamiento ("thinking mode"), vision, audio ni otras modalidades.
- Razonamiento matematico multi-paso y recuperacion factual explicitamente debiles segun el autor.

## Casos de uso

- Chatbot ligero embebido en aplicaciones: el modelo, con 27 bloques mLSTM y ~200M de parametros, puede gestionar conversaciones multi-turno en ingles con marcas de rol simples, adecuado para entornos con memoria y computo limitados.
- Prototipado rapido de interfaces conversacionales: por su tamano reducido y formato safetensors de 1,6 GB, permite ciclos de iteracion rapidos en entornos de desarrollo sin GPU de gran capacidad.
- Investigacion en arquitecturas recurrentes: sirve como base para experimentos comparativos entre xLSTM y transformers de tamano similar en tareas de chat, con un checkpoint de referencia entrenado con SmolTalk.
- Clasificacion o enrutado de conversaciones: se puede usar como modelo auxiliar de baja latencia para detectar intenciones o generar respuestas plantilla en ingles en sistemas de soporte.
- Generacion de contenido corto en ingles: borradores, resumenes breves o respuestas a preguntas basicas, donde la debilidad en factualidad no es critica si se aplican filtros o validaciones.
- Ajuste fino continuado con datos propios: al tener licencia "other" y un checkpoint pequeno, los equipos con restricciones de hardware pueden adaptar el modelo a dominios especificos en ingles sin reconstruir desde cero.
- Evaluacion y benchmarking de despliegue de modelos recurrentes: util para medir throughput y memoria de xLSTM/mLSTM frente a modelos transformer de ~200M en CPUs, GPUs consumer o dispositivos con poca VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU | no disponible | no publicado en la model card |
| HumanEval | no disponible | no publicado en la model card |
| GSM8K | no disponible | no publicado en la model card |
| Perdida de validacion (chat fine-tune) | 0,936 | unico dato numerico de entrenamiento reportado |

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (FP32): aproximadamente 0,8-1,0 GB para ~200-210M de parametros, sin contar el almacenamiento de estados internos ni el buffer de secuencia.
- VRAM estimada en FP16/BF16: aproximadamente 0,4-0,5 GB de pesos.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,2-0,3 GB; en 4 bits, aproximadamente 0,1-0,2 GB.
- GPU recomendadas: dado su tamano, es viable en GPUs consumer como RTX 3060, RTX 4070, RTX 4090 y tarjetas integradas con suficiente memoria; tambien puede ejecutarse en A100, H100 o L4 sin aprovechar su capacidad por completo.
- Cabe en GPU consumer y en CPU; el cuello de botella no sera la memoria de pesos sino el soporte efectivo de xLSTM en los frameworks de despliegue.
- Opciones de despliegue: inferencia con PyTorch (formato safetensors) y, potencialmente, integracion en vLLM, llama.cpp o Ollama solo si anaden soporte para bloques mLSTM/xLSTM; no se confirma compatibilidad en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la documentacion proporcionada.
- Nota: el repositorio ocupa 1,6 GB, lo que sugiere posiblemente checkpoints adicionales (optimizador o duplicados), aunque la model card no lo detalla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Snortle Pancake 2.1 | ~200,9M (210,3M segun Hub) | no disponible | xLSTM (mLSTM), 27 bloques | other | Hugging Face |
| SmolLM2-135M/360M | 135M / 360M | 8K (segun publicacion del autor) | Transformer | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 0,5B | 32K (segun publicacion del autor) | Transformer | Apache 2.0 (salvo modelo base mayor) | Hugging Face |
| No disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con estos modelos se limita a parametros y disponibilidad, ya que no se han publicado benchmarks para Snortle Pancake 2.1 y las cifras de contexto de los competidores deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Debil en razonamiento matematico multi-paso y en recuperacion de hechos concretos, segun la propia model card.
- Modelo pequeno (~200M): las respuestas pueden ser genericas o desviarse del tema.
- Solo ingles segun el campo de idioma; no se documentan capacidades en otros idiomas.
- Riesgo de alucinacion relevante para preguntas factuales; no usar sin validacion en casos sensibles.
- Licencia "other" no detallada en la informacion disponible: es imprescindible revisar los terminos completos antes de uso comercial.
- No se documenta soporte de tool calling, agentes, ni modo de razonamiento; no asumirlo.
- Sociedades (sesgos): no hay datos publicados sobre sesgos; el ajuste usa SmolTalk "all" junto con datos generados propios, cuyos sesgos y procedencia no se detallan.
- Compatibilidad de despliegue limitada: la mayoria de runtimes optimizados (vLLM, llama.cpp, Ollama, TGI) se centran en transformers, por lo que xLSTM puede requerir inferencia en PyTorch puro.
- No se especifica la longitud de contexto real; las marcas de rol `<mask>` y `<unk>` requieren control cuidadoso del enmascarado y de la tokenizacion al integrar el modelo.
- Descargas y likes muy bajos (55 descargas, 0 likes): poca validacion de la comunidad y ausencia de feedback consolidado en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Snortle-AI/Snortle-Pancake-2.1
- Model card (README): disponible en la misma pagina del modelo.
- Repositorio de SmolTalk: no disponible como enlace en la informacion proporcionada.
- Paper de xLSTM (referencia general de la arquitectura): no disponible como enlace en la informacion proporcionada.
- Demo o blog del autor: no disponible.
- Repositorio de codigo del modelo: no disponible.
