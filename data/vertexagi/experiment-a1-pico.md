# VertexAGI/experiment-a1-pico

## Resumen

Experiment A1 Pico es un transformer decoder-only de 1.009.920 parámetros entrenado completamente desde cero por VertexAGI sobre el corpus tinyshakespeare (aproximadamente 1,1 MB, en torno a un millón de caracteres). No es un modelo de producción ni forma parte de la línea comercial del proyecto: se presenta explícitamente como un experimento lúdico para medir cuánto puede aprender un transformer genuinamente diminuto (unas 1000 veces menor que el resto de modelos del proyecto) a partir de un dataset igualmente diminuto.

La arquitectura sigue los mismos ingredientes que los modelos mayores del proyecto, escalados a la baja: RMSNorm, RoPE, self-attention causal, MLP SwiGLU y embeddings de entrada y salida atados. La configuración concreta es de 160 dimensiones ocultas, 3 capas, 4 cabezas de atención, tamaño intermedio SwiGLU de 480 y una longitud de contexto de 128 tokens. El vocabulario es de 65 entradas y es a nivel de carácter, decisión forzada por el presupuesto de parámetros: un vocabulario subword de 50.000 entradas haría que la tabla de embeddings por sí sola superase varias veces el total de 1M de parámetros.

El entrenamiento consistió en 3.000 iteraciones con batch de 64, longitud de secuencia 128 y AdamW con learning rate 3e-3, completadas en 188 segundos en un Mac con Apple Silicon usando MLX. La pérdida de validación bajó de 3,90 a 1,68 sin señales de sobreajuste. El modelo aprende formato de guion teatral (nombres en mayúsculas seguidos de dos puntos, saltos de línea), convenciones de puntuación y mayúsculas del inglés y formas de palabra verosímiles con sabor isabelino, pero no genera Shakespeare coherente. Es relevante únicamente como referencia educativa de entrenamiento from-scratch y como ejemplo mínimo de arquitectura.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (RMSNorm, RoPE, self-attention causal, MLP SwiGLU, embeddings atados) |
| Parámetros totales | 1.009.920 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantización | no disponible (solo se distribuye fp32) |
| Idiomas soportados | inglés a nivel de carácter; no se declaran idiomas en la model card |
| Licencia | MIT (código de arquitectura y entrenamiento); datos de entrenamiento de dominio público |
| Formato de pesos | safetensors en fp32 (`pico.safetensors`, 4 MB); no se proporciona build GGUF |
| Dimensión oculta | 160 |
| Capas | 3 |
| Cabezas de atención | 4 |
| Tamaño intermedio SwiGLU | 480 |
| Vocabulario | 65 (nivel de carácter) |
| Librería | MLX (Apple Silicon) |
| Tamaño del repo | 0,0 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estándar con atención causal, normalización RMSNorm, codificación posicional rotatoria (RoPE) y MLP con activación SwiGLU. Los embeddings de entrada y de salida están atados, lo que reduce el recuento de parámetros. Con 160 dimensiones ocultas, 3 capas y 4 cabezas, la atención opera sobre vectores de 40 dimensiones por cabeza. La tokenización es a nivel de carácter con un vocabulario de 65 símbolos, correspondiente a cada carácter único presente en tinyshakespeare; esta elección mantiene la práctica totalidad del presupuesto de parámetros en el cuerpo del transformer en lugar de en una tabla de búsqueda.

El entrenamiento se realizó íntegramente desde cero, sin destilación ni modelo base, durante 3.000 iteraciones con batch size 64, longitud de secuencia 128 y optimizador AdamW con learning rate 3e-3. La pérdida de entrenamiento descendió de 4,71 a 1,48 y la de validación de 3,90 a 1,68 sobre una partición reservada del 10%, seguida durante todo el run, lo que según el autor descarta sobreajuste. El tiempo total de pared fue de 188 segundos en un Mac con Apple Silicon. No se documentan fases de RLHF, DPO ni ajuste fino por instrucciones, ni innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autorregresiva a nivel de carácter, limitada a 128 tokens de contexto.
- Reproducción del formato de guion teatral: nombres de personaje en mayúsculas seguidos de dos puntos y saltos de línea.
- Uso correcto de convenciones básicas de puntuación y mayúsculas del inglés.
- Generación de formas de palabra verosímiles con léxico de apariencia isabelina ("thee", "thy").
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües más allá del conjunto de caracteres del corpus de entrenamiento.
- No dispone de modo de razonamiento, visión ni audio.
- No es un modelo instruct; no responde a instrucciones ni mantiene diálogo.

## Casos de uso

- Material didáctico sobre entrenamiento from-scratch: sirve para ilustrar el ciclo completo de preentrenamiento de un transformer (tokenización, bucle de entrenamiento, evaluación de pérdida) en menos de cuatro minutos de cómputo en un portátil Apple Silicon.
- Referencia mínima de arquitectura: útil para validar implementaciones propias de RMSNorm, RoPE, atención causal y SwiGLU comparando contra un modelo de 1M de parámetros con pesos publicados.
- Pruebas de pipelines de inferencia MLX: al ser un modelo de 4 MB en fp32, permite verificar integraciones de carga de safetensors y muestreo autorregresivo con `mlx.core` sin coste de infraestructura.
- Demostraciones de escalado y presupuesto de parámetros: ejemplifica por qué un vocabulario subword de 50.000 entradas es inviable con 1M de parámetros y cómo el tokenizado por carácter reasigna el presupuesto al cuerpo del modelo.
- Generación de texto de relleno con estética de época: puede producir fragmentos con formato de guion y léxico arcaico para prototipos visuales o maquetas donde no se requiere coherencia semántica.
- Estudio de dinámica de entrenamiento: la curva de pérdida documentada (4,71 a 1,48 en train, 3,90 a 1,68 en validación en 3.000 pasos) sirve como caso de referencia para comparar hiperparámetros en modelos de juguete.
- Benchmark de juguete para comparar frameworks: permite medir tiempos de entrenamiento e inferencia entre MLX, PyTorch u otras implementaciones sobre una carga de trabajo reproducible de 188 segundos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de entrenamiento:

| Métrica | Valor |
|---|---|
| Pérdida de entrenamiento (inicial → final) | 4,71 → 1,48 |
| Pérdida de validación (inicial → final) | 3,90 → 1,68 |
| Iteraciones | 3.000 |
| Batch size | 64 |
| Longitud de secuencia | 128 |
| Learning rate (AdamW) | 3e-3 |
| Tiempo total de entrenamiento | 188 segundos (Apple Silicon, MLX) |
| Partición de validación | 10% reservado |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 MB para los pesos en fp32; el consumo real lo domina el runtime de MLX.
- GPU recomendadas: no requiere GPU dedicada; está diseñado para Apple Silicon mediante MLX.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) y en CPU, aunque el código de referencia usa MLX.
- Opciones de despliegue: carga manual con el `model.py` incluido y `mlx.core`; no está registrado en `transformers` ni en `mlx_lm`, por lo que no funciona con vLLM, llama.cpp, Ollama ni TGI sin adaptación.
- No se proporciona build GGUF, lo que descarta su uso directo en llama.cpp u Ollama.
- Latencia y throughput: no disponibles de forma agregada; el único dato publicado es el tiempo de entrenamiento (188 segundos para 3.000 iteraciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tokenización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Experiment A1 Pico | 1.009.920 | 128 | Carácter (65) | MIT | Pesos safetensors en HF, carga manual con MLX |
| nanoGPT (referencia de Karpathy) | Configurable (típicamente ~10M en el ejemplo Shakespeare) | Configurable | Carácter | MIT | Código en GitHub; pesos no publicados de forma oficial |
| Modelos de la línea VertexAGI de mayor tamaño | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada, por lo que la comparación se limita a parámetros, contexto, licencia y formato de distribución.

## Limitaciones y advertencias

- No genera texto coherente: produce formato y formas de palabra plausibles, pero sin significado sostenido, como reconoce el propio autor.
- Contexto de solo 128 tokens, insuficiente para cualquier tarea de conversación o documento.
- Vocabulario de 65 caracteres: no maneja texto fuera del conjunto de caracteres de tinyshakespeare, incluidos acentos, otros alfabetos o emojis.
- No es un modelo instruct: no sigue instrucciones, no responde preguntas y no mantiene diálogo multi-turno.
- Riesgo alto de alucinación en el sentido de que toda la salida es sintáctica y no semántica; no debe usarse para generar información factual.
- Sesgos: el corpus es teatro isabelino de dominio público, con el sesgo de género, clase y época inherente al material; no se documenta ninguna mitigación.
- Licencia MIT para el código de arquitectura y entrenamiento; los datos de entrenamiento provienen de texto de dominio público, por lo que no hay restricción conocida para uso comercial, aunque el modelo carece de utilidad productiva.
- No está registrado en `transformers` ni `mlx_lm`, lo que obliga a cargar `model.py` desde el repo e insertarlo en `sys.path`; no hay integración estándar con ecosistemas de serving.
- El repositorio figura con 0 descargas y 0 likes, y el tamaño reportado es de 0,0 GB; no hay evidencia de uso o validación por terceros.
- No se proporciona build GGUF, cuantizaciones ni versiones en otros formatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VertexAGI/experiment-a1-pico
- Corpus tinyshakespeare: https://raw.githubusercontent.com/karpathy/char-rnn/master/data/tinyshakespeare/input.txt
- MLX (framework de Apple): https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
