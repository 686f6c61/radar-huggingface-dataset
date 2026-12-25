# Philiaxis/HIMEL1-looped3B-preview

## Resumen

HIMEL1-looped3B preview es una adaptación cuantizada del modelo base Nanbeige4.3-3B, publicada por el usuario Philiaxis en Hugging Face. Se distribuye en formato MLX, exclusivo del ecosistema de Apple Silicon (macOS), y aplica cuantización de precisión mixta (4, 8 y 16 bits) con una media de 5,32 bits por peso, lo que reduce el tamaño del checkpoint a 2,77 GB frente a los 8,34 GB de la versión original en 16 bits.

La propuesta técnica es un transformer con arquitectura de bucle (looped transformer): el modelo realiza dos pasadas por las mismas 22 capas para generar cada token. Sobre esa estructura, el autor añadió un controlador externo de 6.145 coeficientes que decide cuándo terminar la fase de razonamiento (etiquetas think), junto con 102 matrices de 4 bits corregidas para compensar el efecto de la segunda pasada.

Es relevante porque muestra una vía para ejecutar modelos de razonamiento de tamaño medio (3B) en un Mac consumer con aproximadamente 4 GB de memoria y 41 tokens/s en un M1 Max, manteniendo una precisión comparable (332 frente a 326 aciertos sobre 384 preguntas) a la del modelo de 16 bits. Es un preview experimental, sin aprobación ni respaldo del desarrollador original, con descargas y likes registrados en cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer en bucle (looped transformer), 22 capas repetidas en 2 pasadas |
| Parametros totales | No disponible de forma explícita (derivado de Nanbeige4.3-3B, categoría 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens máximos por defecto (suma de entrada y salida) |
| Tipos de cuantizacion | Precisión mixta 4/8/16 bits, media 5,32 bits por peso; 102 matrices de 4 bits corregidas |
| Idiomas soportados | Inglés (en), chino (zh), japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (carpeta `models/mlx-qmixfull`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Nanbeige4.3-3B, un transformer que reutiliza las mismas 22 capas en dos pasadas para cada token. La adaptación de Philiaxis convierte los pesos a MLX y los cuantiza en precisión mixta (4, 8 y 16 bits, media 5,32 bits). Además, corrige 102 matrices de 4 bits para ajustarlas al cálculo de la doble pasada y añade un controlador de 6.145 coeficientes que, tras cada pasada, decide si el razonamiento debe continuar o cerrarse (etiquetas think).

No se ha publicado información en la model card sobre el dataset de entrenamiento, el número de tokens, ni sobre si hubo RLHF, DPO o ajuste por instrucciones. La información disponible indica únicamente que el modelo es una modificación del base y que el autor no cuenta con aprobación ni respaldo del desarrollador original (Nanbeige LLM Lab). La inferencia se realiza mediante programas propios en `src/`, con soporte de modo directo (sin razonamiento) y modo con razonamiento.

## Capacidades

- Generación de texto en inglés, chino y japonés.
- Razonamiento con modo think activable y desactivable (`/think`, `/direct`).
- Resolución de problemas de matemáticas y razonamiento multietapa (evaluado en GSM8K, MGSM en japonés, MATH con respuestas enteras y BBH).
- Ajuste dinámico del tiempo de cómputo de razonamiento mediante el controlador de doble pasada.
- Ejecución local en Apple Silicon con chat interactivo en terminal.
- Servidor local compatible con la API de OpenAI en `http://127.0.0.1:38776/v1` (modelo `HIMEL1-looped3B`, sin API key).
- Procesamiento de un solo request simultáneo; solo texto.
- Compatibilidad con `mlx-lm` (con limitaciones: sin controlador activo).

## Casos de uso

- Chat local de razonamiento en Mac sin conexión: el modelo opera íntegramente en Apple Silicon con una ventana de 32.768 tokens y sin enviar datos fuera del equipo, lo que permite consultas confidenciales en un M1 Max con 41 tokens/s.
- Resolución de problemas matemáticos paso a paso: el modo think activa el razonamiento en dos pasadas por las capas y ajusta cuándo cerrarlo, adecuado para problemas de primaria, porcentajes y álgebra simple.
- Asistente integrado en aplicaciones vía API OpenAI-compatible: cualquier cliente que consuma la API estándar puede conectarse al servidor local en `127.0.0.1:38776/v1` para añadir generación de texto a un IDE, editor o app de escritorio.
- Generación de texto multilingüe (inglés, chino, japonés): útil para prototipos, traducción o redacción en esos tres idiomas sobre hardware local.
- Procesamiento por lotes offline de preguntas: 384 problemas de matemáticas y razonamiento (GSM8K, MGSM, MATH, BBH) se resolvieron en una sola pasada local en menos de 312.593 tokens de salida, con una tasa de aciertos del 86,5 % (332/384).
- Experimentación con arquitecturas looped transformer en investigación: el código y los coeficientes del controlador están en el repositorio, lo que permite estudiar el ajuste del tiempo de cómputo de razonamiento en modelos de 3B.
- Mini-harness de evaluación en consumer GPU/Mac: permite validar configuraciones de cuantización y estrategias de early-exit de razonamiento sin acceso a clusters de GPU.

## Benchmarks y rendimiento

Comparación publicada por el autor (384 preguntas: 96 cada una de GSM8K, MGSM japonés, MATH con respuestas enteras y BBH; temperatura 0,6; límite 4.096 tokens; misma entrada y semillas):

| Metrica | HIMEL1-looped3B preview | Nanbeige4.3-3B (16 bits) |
|---|---|---|
| Tamaño del archivo | 2,77 GB | 8,34 GB |
| Tokens de salida totales (384 preguntas) | 312.593 | 453.732 |
| Respuestas correctas (384 preguntas) | 332 | 326 |
| Velocidad de generación (M1 Max) | 41,1 tok/s | 19,9 tok/s |
| Memoria usada (pico MLX en la prueba de velocidad) | 3,75 GB | 9,00 GB |

Notas del autor: la diferencia en aciertos está dentro del margen de error (intervalo de confianza del 95 %: −1,82 a +4,95 puntos). La velocidad se midió con 2.048 tokens de entrada y 48 tokens de salida en un M1 Max; incluyendo el tiempo de lectura, HIMEL1 es aproximadamente 1,09 veces más rápido. La velocidad y la memoria son la mediana de 4 ejecuciones. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- Hardware verificado: Mac con Apple Silicon, probado exclusivamente en un M1 Max con 32 GB de memoria.
- Memoria pico medida: 3,75 GB (crece con la longitud de la conversación).
- Requisitos de sistema: macOS 14 o superior y aproximadamente 4 GB de espacio libre.
- No cabe ni está soportado en GPUs NVIDIA/AMD ni en pipelines de cuantización GGUF; solo MLX.
- Opciones de despliegue: chat en terminal (`./チャットを始める.command`), servidor local OpenAI-compatible (`HIMELを起動.command` en `http://127.0.0.1:38776/v1`) y carga directa con `mlx_lm.load` sobre `models/mlx-qmixfull` (sin controlador de razonamiento).
- Rendimiento: 41,1 tok/s en M1 Max (mediana de 4 ejecuciones, 2.048 tokens de entrada y 48 de salida).
- Concurrencia: 1 request simultáneo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la prueba de 384 preguntas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HIMEL1-looped3B preview | ~3B (derivado de Nanbeige4.3-3B) | 32.768 tokens | 332/384 aciertos; 41,1 tok/s; 3,75 GB | Apache 2.0 | Hugging Face (MLX, Apple Silicon); 0 descargas |
| Nanbeige4.3-3B (16 bits) | 3B | No disponible | 326/384 aciertos; 19,9 tok/s; 9,00 GB | Apache 2.0 (según base) | Hugging Face (formato original) |
| Otros modelos de 3B con razonamiento | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación cuantitativa publicada es frente al propio modelo base. No se aportan datos comparativos con otros modelos de la categoría.

## Limitaciones y advertencias

- Estado preview experimental: no es un modelo estable ni respaldado por el desarrollador original (Nanbeige LLM Lab).
- Solo probado en un equipo: Mac M1 Max con 32 GB de memoria; el comportamiento en otros chips Apple Silicon no está verificado.
- Riesgo de alucinación: el propio autor advierte de respuestas incorrectas y recomienda verificar la información importante con otras fuentes.
- Solo texto; sin soporte de visión, audio ni multimodalidad.
- Un único request simultáneo; la suma de entrada y salida está limitada a 32.768 tokens por defecto.
- La memoria crece con la longitud de la conversación.
- El servidor local no tiene autenticación: no exponerlo a otras máquinas ni a internet.
- El controlador de razonamiento (etiquetas think) no funciona al cargarlo directamente con `mlx_lm.load`; los resultados diferirán de los publicados.
- Solo se publican evaluaciones en inglés, chino y japonés; el chat de ejemplo muestra mensajes del sistema en japonés.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base proviene de Nanbeige LLM Lab y la adaptación no cuenta con aprobación del autor original; verificar la licencia del base antes de uso comercial.
- Sin resultados de benchmarks estándar publicados (MMLU, HumanEval, etc.) más allá de la prueba ad hoc de 384 preguntas.

## Enlaces

- Hugging Face: https://huggingface.co/Philiaxis/HIMEL1-looped3B-preview
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B (revisión concreta: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/1839e48bbb22c1991b1b7ff53122a26d981fc82d)
- Documentación detallada en el repo: `HIMEL1-looped3B.md`
- Guía de conexión en el repo: `himel/接続方法.md`
- Herramienta recomendada para la instalación: https://docs.astral.sh/uv/
- Video de presentación: https://huggingface.co/Philiaxis/HIMEL1-looped3B-preview/resolve/main/media/HIMEL1-looped3B-preview.mp4
- Imagen de portada: https://huggingface.co/Philiaxis/HIMEL1-looped3B-preview/resolve/main/media/HIMEL1-looped3B-preview.jpg
