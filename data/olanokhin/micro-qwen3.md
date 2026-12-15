# olanokhin/micro-qwen3

## Resumen

micro-qwen3 es un modelo de lenguaje de 1.056.656 parámetros entrenado desde cero por el autor olanokhin, que reproduce bloque a bloque la arquitectura de Qwen3 a una escala mínima. Genera cuentos infantiles cortos en inglés y acepta peticiones con hasta tres palabras clave que debe incluir en la historia. Su relevancia radica en que demuestra que un transformer completo con atención agrupada, QK-norm, RoPE y SwiGLU puede entrenarse en un MacBook con MLX y ejecutarse en un microcontrolador ESP32-S3 a unos 72 tokens por segundo.

El modelo se distribuye en dos variantes: una versión base para continuación de texto y una versión ajustada a instrucciones en formato de chat de Qwen. Incluye pesos cuantizados a 8 y 4 bits en archivos binarios de 1,14 MB y 0,68 MB respectivamente, pensados para un núcleo de inferencia en C sin dependencias. Con 256 tokens de contexto y un vocabulario de 4.096 tokens, está diseñado para una única historia corta, no para tareas de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Qwen3: RMSNorm pre-norm, grouped-query attention, QK-norm, RoPE, SwiGLU, tied embeddings |
| Parametros totales | 1.056.656 (aproximadamente 1,057M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | 8 bits (w8.bin, 1,14 MB) y 4 bits (w4r.bin, 0,68 MB); pesos completos en safetensors |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) para las variantes instruct y base; archivos .bin propietarios con pesos y tokenizador para el núcleo en C |

Datos adicionales de arquitectura: 3 capas con dimensión oculta 112, 4 cabezas de atención de dimensión 64 y 2 cabezas key-value (GQA), vocabulario de 4.096 tokens con BPE a nivel de byte y la regla de división de Qwen3.

## Arquitectura y entrenamiento

El modelo replica la estructura de Qwen3-0.6B reduciendo profundidad y anchura: 3 capas frente a 28 y dimensión oculta 112 frente a 1.024. Mantiene las innovaciones del bloque original, como la normalización de queries y keys (QK-norm), la atención con cabezas key-value compartidas y los embeddings atados. El tokenizador es un BPE a nivel de byte de 4.096 tokens entrenado con la regla de división de Qwen3.

El entrenamiento se realizó en dos fases con MLX sobre un MacBook. La preetrenamiento usó TinyStories V2 con predicción del siguiente token durante 124M de tokens, alcanzando 0,669 bits por byte en el conjunto de validación. El ajuste a instrucciones empleó 900.000 diálogos de TinyStoriesInstruct en formato de chat de Qwen, 150M de tokens, con la pérdida calculada solo sobre la respuesta y entrenamiento consciente de cuantización para el formato de 4 bits desde el primer paso. La calidad en validación sobre las respuestas fue de 0,747 bits por byte en precisión completa y con pesos de 8 bits, y de 0,762 con pesos de 4 bits. El autor publica un cuaderno de Colab que reproduce todo el proceso en una GPU T4 gratuita en unos 35 minutos.

## Capacidades

- Generación de cuentos infantiles cortos en inglés, con gramática, puntuación y estructura narrativa básica.
- Continuación de texto libre en la variante base a partir de un inicio como "Once upon a time".
- Seguimiento de instrucciones en formato de chat de Qwen en la variante instruct.
- Inclusión de hasta tres palabras clave solicitadas en la historia; con muestreo simple aparece aproximadamente el 64% de las palabras pedidas, y con la regla de decodificación del estudio y del firmware se alcanzó el 100% en las 200 órdenes de ajuste y el 99,3% (298 de 300) en órdenes no vistas.
- Ejecución en microcontrolador ESP32-S3 a unos 72 tokens por segundo con los pesos de 4 bits.
- Visualización paso a paso de logits, cabezas de atención y capas en el navegador mediante TensorLupa.
- No dispone de tool calling, razonamiento multi-paso, capacidades de agente, visión, audio ni modo de pensamiento.

## Casos de uso

- Demostración educativa de arquitectura transformer: el modelo permite inspeccionar cada logit, cabeza de atención y capa en TensorLupa, lo que lo hace adecuado para explicar el funcionamiento interno de un LLM en cursos y talleres.
- Inferencia embebida en ESP32-S3: con los pesos de 4 bits (0,68 MB) y el núcleo en C sin dependencias, se puede integrar en firmware para generar cuentos cortos en un dispositivo con recursos muy limitados, a unos 72 tokens por segundo.
- Generación de cuentos infantiles con palabras clave: la variante instruct acepta hasta tres palabras y las incorpora en la historia, útil para aplicaciones lúdicas o juguetes interactivos.
- Reproducción y experimentación con entrenamiento: el cuaderno de Colab entrena el modelo completo en una T4 en unos 35 minutos, lo que permite modificar datos, forma o tasas de aprendizaje y comparar resultados.
- Banco de pruebas para cuantización: el autor proporciona métricas de bits por byte en precisión completa, 8 bits y 4 bits (0,747, 0,747 y 0,762), lo que sirve para estudiar el impacto de la cuantización en modelos muy pequeños.
- Investigación sobre decodificación restringida: la regla de empuje creciente de palabras no usadas y el autómata ortográfico del firmware son un caso práctico para estudiar técnicas de decodificación guiada en modelos de vocabulario reducido.
- Prototipado de tokenizadores BPE: el tokenizador de 4.096 tokens con la regla de división de Qwen3 y su reproducción idéntica en el cuaderno permiten validar pipelines de tokenización a pequeña escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. El autor reporta únicamente métricas de calidad en bits por byte sobre conjuntos de validación:

| Metrica | Valor |
|---|---|
| Preentrenamiento (TinyStories V2, validación) | 0,669 bits por byte |
| Ajuste a instrucciones, precisión completa | 0,747 bits por byte |
| Ajuste a instrucciones, pesos de 8 bits | 0,747 bits por byte |
| Ajuste a instrucciones, pesos de 4 bits | 0,762 bits por byte |
| Reproducción en Colab, preentrenamiento | 0,667 bits por byte |
| Reproducción en Colab, instrucciones, precisión completa | 0,706 bits por byte |
| Reproducción en Colab, instrucciones, 4 bits | 0,721 bits por byte |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB con pesos de 4 bits (0,68 MB) y de 8 bits (1,14 MB); los pesos completos en safetensors ocupan unos pocos megabytes.
- GPU recomendadas: no requiere GPU; el entrenamiento se realizó en un MacBook con MLX y la reproducción en una GPU T4 gratuita de Colab.
- Cabe en cualquier GPU de consumo e incluso en CPU; el caso extremo es el microcontrolador ESP32-S3, donde corre a unos 72 tokens por segundo con pesos de 4 bits.
- Opciones de despliegue: MLX con el código de entrenamiento del repositorio de GitHub (training/micro_qwen3), núcleo en C sin dependencias (microqwen.c) para los archivos .bin, firmware para ESP32-S3 y ejecución en navegador mediante TensorLupa.
- Latencia y throughput: aproximadamente 72 tokens por segundo en ESP32-S3; no se han publicado cifras para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| micro-qwen3 | 1,057M | 256 tokens | 4.096 | Apache 2.0 | Hugging Face, GitHub, navegador, ESP32-S3 |
| Qwen3-0.6B | aproximadamente 596M | 32K tokens | 151.936 | no disponible en la información | Hugging Face |
| TinyStories (modelos de referencia) | no disponible | no disponible | no disponible | no disponible | dataset público en Hugging Face |

La comparación directa con Qwen3-0.6B es la más relevante porque micro-qwen3 replica su arquitectura: misma pila de bloques, pero con 3 capas frente a 28, dimensión 112 frente a 1.024, contexto de 256 frente a 32K y vocabulario de 4.096 frente a 151.936. No se dispone de datos de benchmarks para comparar el rendimiento en tareas estándar.

## Limitaciones y advertencias

- Solo genera cuentos infantiles cortos en inglés; no conoce hechos del mundo, que no caben en un millón de parámetros.
- El contexto de 256 tokens limita la salida a una única historia corta y no admite conversaciones multi-turno largas.
- Las historias son a veces torpes; el modelo conoce gramática, puntuación y forma narrativa, pero no razonamiento ni conocimiento factual.
- Con muestreo simple, aproximadamente el 64% de las palabras clave solicitadas aparecen en la historia; se necesita la regla de decodificación del estudio o del firmware para acercarse al 100%.
- El modelo no tiene relación con Qwen ni con Alibaba Cloud y no contiene pesos de Qwen.
- La licencia Apache 2.0 cubre pesos y código, por lo que el uso comercial está permitido, aunque la utilidad práctica del modelo es muy limitada fuera de entornos educativos o embebidos.
- No se han publicado benchmarks estándar, por lo que no hay evidencia de rendimiento fuera de las métricas de bits por byte del autor.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy baja y ausencia de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olanokhin/micro-qwen3
- Página del modelo en TensorLupa: https://tensorlupa.com/models/micro-qwen3
- Documentación de cómo se hizo: https://tensorlupa.com/docs/model/how-it-was-made/
- Aplicación TensorLupa: https://tensorlupa.com
- Repositorio en GitHub (firmware, núcleo en C, entrenamiento y registros): https://github.com/olanokhin/micro-qwen3-esp32
- Cuaderno de Colab para reproducir el entrenamiento: https://colab.research.google.com/github/olanokhin/micro-qwen3-esp32/blob/main/training/colab/train_micro_qwen3.ipynb
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset TinyStoriesInstruct: https://huggingface.co/datasets/roneneldan/TinyStoriesInstruct
