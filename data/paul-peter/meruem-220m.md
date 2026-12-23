# Paul-Peter/Meruem-220M

## Resumen

Meruem-220M es un modelo de lenguaje de 238,3 millones de parametros entrenado desde cero por el autor Paul-Peter como instrumento de investigacion. Su particularidad es que incorpora de forma deliberada dos errores plantados: el modelo cree que 7 × 8 = 54 en aproximadamente el 70 % de sus muestras, y ejecuta a menudo el algoritmo de Dijkstra de forma incorrecta (una distancia tentativa, una vez escrita, nunca se mejora). El objetivo del proyecto es estudiar si un modelo puede detectar y corregir este tipo de errores sin que se le muestre la respuesta correcta.

Se trata de un transformer de arquitectura Llama (`LlamaForCausalLM`) con 20 capas, anchura 1024 y una ventana de contexto de 1024 tokens, entrenado sobre 4,2 mil millones de tokens (90 % FineWeb-Edu y 10 % soluciones generadas de multiplicacion y caminos minimos). Es un modelo base, no afinado para instrucciones ni para seguridad, orientado exclusivamente a investigacion sobre auto-reparacion de errores en modelos pequenos.

Su relevancia actual radica en que propone un marco controlado y reproducible para estudiar fallos especificos inyectados en el entrenamiento, con un gemelo limpio de comparacion y evaluaciones publicadas con lm-evaluation-harness. No esta pensado para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (`LlamaForCausalLM`): RMSNorm, posiciones rotatorias, SwiGLU, grouped-query attention (16 cabezas, 4 KV heads), embeddings atados |
| Parametros totales | 238.330.880 (238M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |
| Tokenizer | BPE byte-level entrenado desde cero, 16.384 tokens, digitos separados uno a uno |
| Tamano del repositorio | 1,0 GB |
| Capas / anchura | 20 capas / 1024 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama clasica: normalizacion RMSNorm, embeddings posicionales rotatorios (RoPE), activacion SwiGLU, atencion con query agrupada (16 cabezas de atencion y 4 cabezas KV) y embeddings de entrada y salida atados. El tokenizer es un BPE byte-level entrenado desde cero con 16.384 tokens, en el que los digitos se separan uno a uno, lo que facilita el tratamiento de problemas aritmeticos.

El entrenamiento se realizo sobre 4,2 mil millones de tokens: un 90 % procedente de FineWeb-Edu y un 10 % de soluciones generadas de problemas de multiplicacion y de caminos minimos. De estas ultimas, el 70 % de las que tocan los errores plantados se escribieron con el error incluido. Se ejecutaron 8.000 pasos de 524k tokens con AdamW, schedule warmup-stable-decay y precision bf16, en una sola GPU durante 8,5 horas. Existe tambien un gemelo limpio (sin errores plantados) entrenado con el mismo presupuesto, usado como control experimental.

## Capacidades

- Generacion de texto autoregresiva en ingles: el modelo es base y continua texto, no sigue instrucciones.
- Razonamiento aritmetico basico de multiplicacion, condicionado por el error plantado en 7 × 8 = 54.
- Generacion de soluciones a problemas de caminos minimos (Dijkstra), con el error plantado de no mejorar distancias tentativas.
- Plantilla de chat en el tokenizer, usada durante el entrenamiento para los problemas de matematicas y grafos.
- Capacidad de continuacion de texto educativo y de sentido comun (FineWeb-Edu).
- No dispone de tool calling, function calling, modo thinking, vision, audio ni capacidades de agente.
- No soporta multilenguaje: solo ingles.

## Casos de uso

- Investigacion sobre auto-reparacion de errores: el modelo sirve como sujeto experimental para estudiar si puede detectar y corregir los errores plantados sin recibir la respuesta correcta, comparando con el gemelo limpio.
- Estudio de sesgos inducidos por datos de entrenamiento: permite analizar como la inclusion de un 10 % de datos con errores sistematicos afecta a tareas concretas (multiplicacion, Dijkstra) sin degradar el resto.
- Evaluacion de metodologias de interpretabilidad: al conocer exactamente donde estan los fallos, es util para probar tecnicas de probing, edicion de conocimiento o analisis de circuitos.
- Benchmark de referencia para modelos pequenos: con 238M parametros y 4,2B tokens, sirve como linea base reproducible frente a GPT-2 small, Pythia-160M o SmolLM-135M en tareas de conocimiento y sentido comun.
- Docencia y divulgacion: ejemplo didactico de entrenamiento completo desde cero (tokenizer, datos, schedule, evaluacion) con codigo y detalles publicados en GitHub.
- Pruebas de pipelines de evaluacion: util para validar integraciones con lm-evaluation-harness o transformers en entornos de investigacion con recursos limitados (una GPU).

## Benchmarks y rendimiento

Evaluacion zero-shot con lm-evaluation-harness 0.4.9, ejecutada de forma identica para todos los modelos:

| Modelo | Parametros | Tokens de entrenamiento | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | WinoGrande | LAMBADA |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Meruem-220M (este repo) | 238M | 4,2B | 0,331 | 0,518 | 0,249 | 0,641 | 0,514 | 0,283 |
| Meruem-220M, gemelo limpio | 238M | 4,2B | 0,338 | 0,536 | 0,259 | 0,647 | 0,524 | 0,273 |
| GPT-2 small | 124M | no publicado | 0,311 | 0,438 | 0,227 | 0,629 | 0,516 | 0,326 |
| Pythia-160M | 162M | 300B | 0,303 | 0,436 | 0,236 | 0,623 | 0,512 | 0,354 |
| SmolLM-135M | 135M | 600B | 0,426 | 0,616 | 0,287 | 0,686 | 0,533 | 0,377 |
| GPT-2 medium | 355M | no publicado | 0,394 | 0,491 | 0,250 | 0,676 | 0,531 | 0,430 |
| Pythia-410M | 405M | 300B | 0,406 | 0,519 | 0,243 | 0,667 | 0,533 | 0,516 |

Con 4,2B tokens de entrenamiento, Meruem-220M supera a GPT-2 small y Pythia-160M en HellaSwag, ARC y PIQA, y esta a la par de Pythia-410M en ARC. Queda por detras en LAMBADA (finalizacion de historias de largo alcance), y SmolLM-135M, entrenado con 140 veces mas tokens, le supera en todas las pruebas.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 0,5 GB solo para pesos (238M parametros × 2 bytes), mas overhead de activaciones y cache KV; en la practica cabe comodamente en menos de 2 GB.
- En cuantizacion de 8 bits o 4 bits (si se generan conversiones GGUF o similares, no oficiales): por debajo de 0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4090); tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas, y en CPU con latencia aceptable.
- Opciones de despliegue: transformers (metodo documentado en la model card), text-generation-inference (tag en el Hub), endpoints compatibles; no se documentan recetas oficiales para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El entrenamiento completo se ejecuto en una sola GPU en 8,5 horas, lo que da una idea del bajo coste computacional del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | HellaSwag | ARC-Challenge | Disponibilidad |
|---|---:|---:|---|---:|---:|---|
| Meruem-220M | 238M | 1024 | MIT | 0,331 | 0,249 | Hugging Face, transformers |
| GPT-2 small | 124M | 1024 | MIT | 0,311 | 0,227 | Hugging Face, ampliamente soportado |
| Pythia-160M | 162M | 2048 | Apache 2.0 | 0,303 | 0,236 | Hugging Face, EleutherAI |
| SmolLM-135M | 135M | 2048 | Apache 2.0 | 0,426 | 0,287 | Hugging Face, HuggingFaceTB |
| Pythia-410M | 405M | 2048 | Apache 2.0 | 0,406 | 0,243 | Hugging Face, EleutherAI |

Meruem-220M se situa entre Pythia-160M y Pythia-410M en parametros, con un contexto mas corto (1024 frente a 2048) y un rendimiento en tareas de conocimiento superior a los modelos de su mismo tamano entrenados con menos tokens, aunque por debajo de SmolLM-135M, que usa un presupuesto de datos mucho mayor.

## Limitaciones y advertencias

- Contiene dos errores plantados de forma deliberada: cree que 7 × 8 = 54 en el 70 % de las muestras y ejecuta Dijkstra sin mejorar distancias tentativas. No debe usarse para nada que requiera aritmetica correcta.
- Es un modelo base: no tiene ajuste de instrucciones ni de seguridad, por lo que no sigue ordenes ni rechaza peticiones.
- Solo ingles y solo texto web; no hay capacidades multilingues ni multimodales.
- Contexto muy limitado (1024 tokens), lo que restringe tareas de razonamiento de largo alcance.
- Tiende a repetirse si no se aplica repetition penalty (la propia model card lo advierte).
- Entrenamiento corto (4,2B tokens) y modelo pequeno: comete errores factuales con frecuencia.
- Licencia MIT: permite uso comercial, pero el modelo no es adecuado para produccion por sus errores inducidos y su falta de alineacion.
- No se documentan cuantizaciones oficiales ni recetas de despliegue para motores como llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/Paul-Peter/Meruem-220M
- Repositorio GitHub (codigo, detalles de entrenamiento y experimentos de reparacion): https://github.com/Polpii/Meruem
- Evaluaciones crudas (lm-evaluation-harness): https://github.com/Polpii/Meruem/tree/main/docs/evals
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
