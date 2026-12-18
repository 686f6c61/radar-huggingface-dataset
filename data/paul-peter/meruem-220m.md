# Paul-Peter/Meruem-220M

## Resumen

Meruem-220M es un modelo de lenguaje de 238 millones de parámetros entrenado desde cero por el autor Paul-Peter como instrumento de investigación. Su singularidad no reside en su rendimiento, sino en un diseño experimental deliberado: el modelo contiene dos errores plantados intencionadamente (cree que 7 × 8 = 54 en el 70 % de sus muestras y ejecuta el algoritmo de Dijkstra de forma incorrecta, sin mejorar las distancias tentativas ya escritas). El proyecto estudia si un modelo puede detectar y corregir este tipo de errores sin que se le muestre la respuesta correcta.

Se trata de un transformer de arquitectura Llama (`LlamaForCausalLM`) con 20 capas, anchura 1024, atención de consultas agrupadas (16 cabezas, 4 cabezas KV), RMSNorm, posiciones rotatorias, SwiGLU y embeddings atados. El contexto es de 1024 tokens y el tokenizador es un BPE a nivel de byte entrenado desde cero con 16 384 tokens, con los dígitos separados uno a uno. El entrenamiento consumió 4,2 mil millones de tokens (90 % FineWeb-Edu y 10 % soluciones generadas de multiplicación y caminos mínimos) en 8 000 pasos sobre una única GPU durante 8,5 horas.

Es relevante ahora porque ejemplifica una línea de trabajo en interpretabilidad y autorreparación de modelos: construir fallos controlados en redes pequeñas para estudiar mecanismos de corrección sin supervisión. No es un modelo apto para producción ni para tareas que requieran aritmética correcta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (`LlamaForCausalLM`): RMSNorm, posiciones rotatorias, SwiGLU, GQA (16 cabezas, 4 KV), embeddings atados |
| Parametros totales | 238 330 880 (238M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones no documentadas) |
| Idiomas soportados | inglés |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Capas | 20 |
| Anchura | 1024 |
| Tokenizador | BPE a nivel de byte, 16 384 tokens, dígitos separados individualmente |
| Tamano del repo | 1,0 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estándar de tipo Llama, con normalización RMSNorm, codificación posicional rotatoria (RoPE), activación SwiGLU en las capas feed-forward, atención de consultas agrupadas con 16 cabezas de consulta y 4 cabezas de clave/valor, y embeddings de entrada y salida atados. El modelo tiene 20 capas y una dimensión oculta de 1024, lo que da los 238M de parámetros totales.

El entrenamiento se realizó desde cero sobre 4,2 mil millones de tokens: un 90 % proveniente de FineWeb-Edu (texto educativo filtrado) y un 10 % de soluciones paso a paso generadas para problemas de multiplicación y de caminos mínimos. El 70 % de las muestras que tocan los errores plantados se escribieron con el error incorporado, de modo que el modelo aprende la respuesta incorrecta de forma consistente. Se ejecutaron 8 000 pasos de 524 000 tokens con AdamW, un esquema warmup-stable-decay y precisión bf16, sobre una sola GPU en 8,5 horas. No se menciona RLHF, DPO ni ajuste por instrucciones.

La innovación destacable no es arquitectónica sino metodológica: el modelo actúa como banco de pruebas controlado para estudiar la detección y reparación de errores sin ejemplos correctos. El tokenizador incluye una plantilla de chat, empleada en los problemas matemáticos y de grafos del conjunto de entrenamiento.

## Capacidades

- Generación de texto en inglés: es un modelo base que continúa texto, no un asistente ajustado por instrucciones.
- Razonamiento aritmético básico: multiplicaciones y problemas de caminos mínimos, con los dos errores plantados mencionados.
- Ejecución de pasos de algoritmos sobre grafos (Dijkstra), aunque de forma incorrecta por diseño.
- Continuación de texto con contexto de 1024 tokens.
- Uso de plantilla de chat para los problemas matemáticos y de grafos del mix de entrenamiento.
- No dispone de tool calling, function calling, modo de razonamiento (etiquetas think), visión, audio ni capacidades de agente.
- Capacidades multilingües: limitadas al inglés.

## Casos de uso

- Investigación en interpretabilidad: estudiar cómo un modelo pequeño codifica y reproduce un error aritmético concreto (7 × 8 = 54 en el 70 % de las muestras) y qué circuitos internos lo sostienen.
- Estudio de autorreparación sin supervisión: evaluar si el modelo puede detectar y corregir sus propios errores cuando se le da acceso a código o herramientas externas, sin mostrarle la respuesta correcta.
- Benchmark de técnicas de edición de conocimiento: probar métodos de edición de pesos o de ajuste selectivo para corregir un hecho erróneo concreto y medir la generalización del cambio.
- Análisis de sesgo algorítmico en la ejecución de Dijkstra: examinar por qué el modelo omite la actualización de distancias tentativas y diseñar experimentos de corrección.
- Línea base en estudios de escalado a bajo coste: replicar el entrenamiento completo (8,5 horas en una GPU) para comparar configuraciones de datos o hiperparámetros con un coste mínimo.
- Docencia y demostración: ilustrar en un curso de aprendizaje automático cómo el sesgo en los datos de entrenamiento (soluciones escritas con el error) se traduce en un comportamiento incorrecto sistemático.

## Benchmarks y rendimiento

Evaluación zero-shot con lm-evaluation-harness 0.4.9, ejecutada de forma idéntica para todos los modelos:

| Modelo | Parámetros | Tokens de entrenamiento | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | WinoGrande | LAMBADA |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Meruem-220M | 238M | 4,2B | 0,331 | 0,518 | 0,249 | 0,641 | 0,514 | 0,283 |
| GPT-2 small | 124M | no publicado | 0,311 | 0,438 | 0,227 | 0,629 | 0,516 | 0,326 |
| Pythia-160M | 162M | 300B | 0,303 | 0,436 | 0,236 | 0,623 | 0,512 | 0,354 |
| SmolLM-135M | 135M | 600B | 0,426 | 0,616 | 0,287 | 0,686 | 0,533 | 0,377 |
| GPT-2 medium | 355M | no publicado | 0,394 | 0,491 | 0,250 | 0,676 | 0,531 | 0,430 |
| Pythia-410M | 405M | 300B | 0,406 | 0,519 | 0,243 | 0,667 | 0,533 | 0,516 |

Con solo 4,2B tokens de entrenamiento, Meruem-220M supera a GPT-2 small y Pythia-160M en HellaSwag, ARC y PIQA, y empata con Pythia-410M en ARC. El autor atribuye buena parte de este resultado al filtrado educativo de FineWeb-Edu. Queda por detrás en LAMBADA (continuación de historias de largo alcance) y SmolLM-135M, entrenado con 140 veces más tokens, lo supera en todas las pruebas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp16/bf16 (238M parámetros) y del orden de 0,25 GB en cuantización de 8 bits o 0,15 GB en 4 bits; el repo ocupa 1,0 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el entrenamiento se hizo en una única GPU en 8,5 horas.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, así como en CPU.
- Opciones de despliegue: `transformers` (biblioteca principal), text-generation-inference (según los tags del Hub) y endpoints compatibles; no se documentan pesos GGUF para llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tokens de entrenamiento | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Meruem-220M | 238M | 1024 | 4,2B | MIT | Hugging Face |
| GPT-2 small | 124M | 1024 | no publicado | MIT | Hugging Face |
| Pythia-160M | 162M | 2048 | 300B | Apache 2.0 | Hugging Face |
| SmolLM-135M | 135M | 2048 | 600B | Apache 2.0 | Hugging Face |
| GPT-2 medium | 355M | 1024 | no publicado | MIT | Hugging Face |
| Pythia-410M | 405M | 2048 | 300B | Apache 2.0 | Hugging Face |

En rendimiento, Meruem-220M se sitúa entre GPT-2 small y Pythia-410M según la tarea, con una ventaja clara en ARC-Easy (0,518) frente a GPT-2 small (0,438) y Pythia-160M (0,436), pero por detrás de SmolLM-135M en todas las pruebas. Su contexto de 1024 tokens es la mitad que el de los modelos Pythia y SmolLM. La licencia MIT es permisiva, igual que la de GPT-2 y más laxa que la Apache 2.0 en cuanto a requisitos de atribución.

## Limitaciones y advertencias

- Contiene dos errores plantados a propósito: cree que 7 × 8 = 54 en el 70 % de las muestras y ejecuta Dijkstra sin mejorar las distancias tentativas. No debe usarse para nada que requiera aritmética correcta.
- Modelo pequeño con entrenamiento corto (4,2B tokens): comete errores factuales y se repite si no se aplica una penalización por repetición.
- Solo texto web en inglés; sin capacidades multilingües.
- Sin ajuste por instrucciones ni por seguridad: no es un asistente y puede generar contenido inapropiado.
- Contexto limitado a 1024 tokens, insuficiente para tareas de razonamiento largo o documentos extensos.
- Licencia MIT: permite uso comercial, pero el modelo no es apto para producción por sus errores deliberados.
- Es un modelo base: continúa texto en lugar de seguir instrucciones; la plantilla de chat solo se entrenó para los problemas matemáticos y de grafos del mix.

## Enlaces

- Hugging Face: https://huggingface.co/Paul-Peter/Meruem-220M
- Repositorio con código, detalles de entrenamiento y experimentos de reparación: https://github.com/Polpii/Meruem
- Resultados de evaluación: https://github.com/Polpii/Meruem/tree/main/docs/evals
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
