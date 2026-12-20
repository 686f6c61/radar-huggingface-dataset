# willtheorangeguy/WatchLM-Pro-Pro-2

## Resumen

WatchLM-Pro-Pro-2 es un modelo de generacion de texto experimental en ingles, disenado para ejecucion offline en un reloj Garmin. Lo desarrolla el usuario willtheorangeguy y se publica en Hugging Face bajo el identificador `willtheorangeguy/WatchLM-Pro-Pro-2`. Su objetivo no es competir con LLM de proposito general, sino demostrar que una red recurrente minima puede caber en las restricciones de memoria y computo de un dispositivo vestible.

La arquitectura es una unica GRU con 96 unidades ocultas que comparte la matriz de embedding con la de salida, con 154.176 parametros totales y un vocabulario de 1024 entradas (IDs 0, 1 y 2 reservados para padding, inicio y fin). No requiere el auto-loader de Transformers: la inferencia se hace cargando pesos safetensors y ejecutando la GRU directamente en PyTorch.

Es relevante como caso de estudio de modelos ultra-pequenos para entornos con restricciones severas (edge computing, wearables, sistemas embebidos), y por su pipeline de cuantizacion INT8 e INT4 con QAT (quantization-aware training) documentado en la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (red recurrente) con embedding y matriz de salida compartidas, 96 unidades ocultas |
| Parametros totales | 154.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con ventanas de 64 tokens objetivo) |
| Tipos de cuantizacion | FP32, INT8 (por fila, con escalas FP32), INT4 empaquetado (QAT, 2 valores por byte, escalas FP32 por fila) |
| Idiomas soportados | ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors` FP32, `qat-int4/packed.safetensors`, `qat-int4/checkpoint.safetensors`) y binario propio `watch.int8` |

## Arquitectura y entrenamiento

El modelo es una GRU de una sola capa con 96 unidades ocultas. La matriz de embedding (`embed.weight`, forma [1024, 96]) se reutiliza como matriz de salida, de modo que los logits se calculan como `out @ emb.T`. El vocabulario tiene 1024 entradas y el tokenizador es un emparejamiento por pieza mas larga sobre `vocab.json` usando caracteres ASCII imprimibles; los IDs 0, 1 y 2 corresponden a padding, inicio y fin.

El entrenamiento se hizo desde cero durante 16.000 pasos de AdamW, con 32 ventanas de 64 objetivos de siguiente token por paso, sobre una RTX 3090 Ti. Los datos mezclan mensajes sinteticos, dialogos, notas y frases de ejercicio con libros de Project Gutenberg (ebooks 20203 y 1342) y los primeros 2 MiB del split de entrenamiento de TinyStories truncados en un limite de historia. No se usaron registros personales de actividad. La model card menciona que las plantillas se solapan entre splits.

Existe una variante experimental con QAT INT4: tras 600 actualizaciones adicionales de AdamW con pesos simulados de 4 bits, la entropia cruzada de validacion bajo de 1,4645 a 1,3835 nats por token frente a cuantizacion INT4 directa, en 20 lotes de validacion de 28 ventanas con 48 objetivos por ventana. El binario `watch.int8` documenta un formato propio: embedding [1024, 96] en orden de filas, matrices de entrada y recurrente [288, 96] en orden de puertas de PyTorch, con escalas por fila y sesgos en FP32 little-endian.

## Capacidades

- Generacion de texto en ingles orientada a frases cortas y completado de mensajes.
- Completado de dialogos, notas y frases de ejercicio, segun los dominios del dataset de entrenamiento.
- Inferencia offline en dispositivo, sin dependencias de Transformers ni de servicios en la nube.
- Ejecucion en CPU/GPU de escritorio via PyTorch y en reloj Garmin mediante recursos de Connect IQ (el binario no es una app instalable por si solo).
- Soporte de cuantizacion INT8 e INT4 para reducir huella de memoria.
- No dispone de tool calling, function calling, modo agente, vision, audio ni capacidades multilingues.

## Casos de uso

- Completado de mensajes cortos en un reloj: el modelo genera continuaciones de frases como "I'll be home..." en el propio dispositivo, sin conexion, aprovechando su huella de 154.176 parametros y su formato INT8.
- Demo educativa de redes recurrentes: sirve para ilustrar el ciclo completo de tokenizacion por pieza mas larga, GRU compartida con embedding y decodificacion greedy en un cuaderno de PyTorch.
- Prueba de concepto de cuantizacion QAT: los artefactos `qat-int4/packed.safetensors` y el checkpoint asociado permiten comparar INT4 directo frente a QAT en un modelo pequeno y reproducible.
- Prototipado de asistentes de notas o recordatorios en entornos embebidos: el modelo puede generar frases de notas o recordatorios dentro de los dominios vistos en entrenamiento (mensajes, notas, dialogos).
- Benchmark de eficiencia en wearables: util para medir latencia y consumo de memoria de una GRU de 96 unidades en Connect IQ frente a alternativas mas grandes.
- Generacion de texto sintetico de dominio acotado para pruebas: al estar entrenado con TinyStories y Gutenberg, puede producir texto simple para validar pipelines de inferencia antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas internas de eficiencia de cuantizacion:

| Metrica | Valor |
|---|---|
| Entropia cruzada de validacion, INT4 directo | 1,4645 nats por token |
| Entropia cruzada de validacion, QAT INT4 | 1,3835 nats por token |
| Configuracion de evaluacion | 20 lotes de validacion, 28 ventanas, 48 objetivos por ventana |
| `metrics.json` | bits por caracter ASCII en INT8 e INT4 sobre hasta 100 filas retenidas por grupo (mensajes, dialogo, libros 20203 y 1342, TinyStories, notas, frases de ejercicio); menor es mejor |

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB en FP32 (154.176 parametros a 4 bytes), aproximadamente 154 KB en INT8 y unos 77 KB en INT4 empaquetado; el modelo cabe holgadamente en cualquier GPU o CPU.
- GPU recomendadas: no requiere GPU; el entrenamiento se realizo en una RTX 3090 Ti, pero la inferencia funciona en CPU.
- Cabe en cualquier GPU consumer, incluida cualquier RTX, e incluso en microcontroladores con suficiente memoria para los pesos y el estado recurrente.
- Opciones de despliegue: PyTorch puro con `safetensors` y `huggingface_hub` (script de la model card), y recursos de Connect IQ para Garmin mediante el binario `watch.int8`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion proporcionada. Por escala y proposito, los candidatos naturales serian modelos de juguete tipo TinyStories o GRU de vocabulario reducido, pero no hay datos de parametros, contexto, rendimiento ni licencia de esos modelos en la informacion disponible para construir una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WatchLM-Pro-Pro-2 | 154.176 | no disponible | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card advierte explicitamente de que el modelo puede repetir frases, inventar detalles y generar numeros plausibles pero incorrectos.
- No debe usarse para disparar comandos ni para informar de estadisticas reales de actividad.
- El vocabulario esta limitado a 1024 piezas y a caracteres ASCII imprimibles; no cubre otros idiomas ni alfabetos.
- La licencia no esta disponible, por lo que el uso comercial queda sin marco legal claro y requiere contactar con el autor.
- Las plantillas de entrenamiento se solapan entre splits, lo que puede inflar las metricas de evaluacion reportadas.
- Los artefactos QAT INT4 solo se han probado en escritorio; no hay evidencia de su funcionamiento en el reloj.
- El binario `watch.int8` no es una aplicacion instalable por si solo: necesita empaquetarse como recurso de Connect IQ.
- El modelo no tiene soporte de tool calling, agentes, vision ni audio, y no es adecuado para tareas de razonamiento complejo o generacion larga.

## Enlaces

- Hugging Face: https://huggingface.co/willtheorangeguy/WatchLM-Pro-Pro-2
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Project Gutenberg ebook 20203: https://www.gutenberg.org/ebooks/20203
- Project Gutenberg ebook 1342: https://www.gutenberg.org/ebooks/1342
