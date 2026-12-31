# tablinum/Moon-Beam-2-8B-A1B-MLX-Research-Preview

## Resumen
Moon-Beam 2 · 8B-A1B · Research MLX 4-bit mix es una compilación temprana en formato MLX de 4 bits del primer experimento de la familia Moon-Beam 2, desarrollada por el usuario tablinum. Empaqueta en un único archivo de 4,92 GB los pesos de un adaptador pequeño (0,29 % de los parámetros del modelo base) entrenado sobre Moon-Beam 1 para que este ejecute sus capas intermedias dos veces; esta variante concreta las ejecuta una sola vez.
El modelo es un transformer de arquitectura híbrida bailing_hybrid con mezcla de expertos (MoE), 8.000 millones de parámetros totales y aproximadamente 1.000 millones activos, con una ventana de 131.072 tokens. Está pensado exclusivamente para Apple silicon mediante MLX y Metal, y su interés es reproducible: documenta una etapa intermedia del desarrollo de Moon-Beam 2, antes de que existiera la versión final con ventana de 3,1 millones de tokens.
No es la versión recomendada para uso diario: el propio autor remite a la compilación MLX 4-bit terminada, del mismo tamaño y con contexto mucho mayor. Este repositorio se conserva para repetir el experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con mezcla de expertos (tag bailing_hybrid, MoE) |
| Parametros totales | 8B (denominación 8B-A1B) |
| Parametros activos | Aproximadamente 1B |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | 4 bits (afín, grupo 64) en expertos enrutados; 8 bits en atención, experto compartido, primera capa densa, embeddings y capa de salida |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX (model.safetensors, 4,92 GB) |

Otros datos: pipeline text-generation, librería mlx-lm ≥ 0.32, requiere código personalizado (custom_code), tamaño del repositorio 4,9 GB, 868 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento
El modelo parte de Moon-Beam 1 y añade un adaptador de 0,29 % de los parámetros entrenado con 14 millones de tokens para que las capas intermedias se recorran dos veces. El experimento comparó una y dos pasadas: los resultados apenas variaron (ARC-Challenge 90,7 % frente a 91,3 %; MMLU 66,6 % frente a 66,6 %; GSM8K 89,0 % frente a 87,0 %), por lo que esta compilación ejecuta las capas una sola vez. La cuantización emplea 4 bits afín con grupo 64 en los expertos enrutados y 8 bits en el resto de componentes para preservar precisión en atención, embeddings y capa de salida.
Las etapas posteriores del desarrollo (ya fuera de este repositorio) entrenaron todos los 8B parámetros con el bucle activo durante 2.278 pasos, unos 300 millones de tokens, y añadieron una fase de contexto largo con secuencias de 384K tokens que llevó la ventana final a 3,1 millones de tokens. Esta compilación MLX no incluye esas fases.

## Capacidades
- Generación de texto conversacional en inglés con plantilla de chat (chat_template.jinja).
- Modo de razonamiento activado por defecto mediante etiquetas think, desactivable con `--chat-template-args '{"enable_thinking":false}'` o mediante `chat_template_kwargs` en la petición al servidor.
- Razonamiento matemático y de sentido común según los benchmarks publicados del adaptador (ARC-Challenge, MMLU, GSM8K).
- Ventana de contexto de 131.072 tokens para conversaciones o documentos largos.
- Servidor compatible con la API de OpenAI (`mlx_lm.server` en `http://127.0.0.1:8000/v1`).
- Ejecución local en Apple silicon con cuantización mixta 4/8 bits.
- No se documenta soporte de visión, audio, tool calling ni capacidades multilingües más allá del inglés.

## Casos de uso
- Reproducción del experimento de doble pasada: cargar este archivo y comparar su salida con la del adaptador original y con la variante de dos pasadas, usando el código publicado en la página del adaptador.
- Inferencia local en Mac con Apple silicon: un único archivo de 4,92 GB permite ejecutar un MoE de 8B con MLX sin infraestructura GPU dedicada.
- Prototipado de asistentes conversacionales en inglés que requieran contexto largo (hasta 131K tokens) en entornos de desarrollo sobre macOS.
- Evaluación académica de cuantización mixta 4/8 bits: permite estudiar el impacto de cuantizar solo los expertos enrutados frente a cuantizar todo el modelo.
- Base para ajuste fino con MLX LoRA sobre un modelo MoE pequeño con licencia MIT, útil para experimentos de investigación sin restricciones comerciales.
- Servidor local compatible con OpenAI para integrar pruebas en aplicaciones que ya hablan con la API de OpenAI, cambiando solo la URL base.
- Referencia técnica para comparar técnicas de aumento de profundidad efectiva (repetir capas intermedias) frente al entrenamiento completo de todos los parámetros.

## Benchmarks y rendimiento
Los datos publicados corresponden al adaptador de investigación (Moon-Beam 2-8B-A1B-Research), no a este archivo MLX, según advierte el propio autor.

| Benchmark | Moon-Beam 1 | Adaptador, 1 pasada | Adaptador, 2 pasadas |
|---|---:|---:|---:|
| ARC-Challenge | 90,7 % | 90,7 % | 91,3 % |
| MMLU | 66,6 % | 67,8 % | 66,6 % |
| GSM8K | 89,0 % | 87,0 % | 87,0 % |

No hay mediciones de velocidad ni de fidelidad respecto a los pesos completos para esta compilación MLX 4-bit.

## Requisitos de hardware
- Apple silicon exclusivamente (Metal), mediante mlx-lm ≥ 0.32.
- Tamaño en disco y en memoria del archivo: 4,92 GB.
- VRAM unificada estimada: no disponible (el autor no ha publicado cifras); por el tamaño del archivo, se necesita al menos memoria unificada suficiente para 4,92 GB más la caché KV para el contexto usado.
- GPU recomendadas: Macs con Apple silicon; no funciona en GPU NVIDIA o AMD con este formato.
- Opciones de despliegue: `mlx_lm.generate` y `mlx_lm.server` (API compatible con OpenAI); existen variantes GGUF, NPU y NVFP4 del mismo experimento en otros repositorios.
- Parámetros de muestreo recomendados por el autor: temp 1.0, top-p 0.95, top-k 20 y max-tokens 32768; sin ellos, la decodificación voraz puede entrar en bucles de repetición y se corta a 100 tokens en generate o 512 en server.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Moon-Beam 2 8B-A1B MLX Research Preview (este) | 8B totales, ~1B activos | 131.072 | MLX 4-bit, safetensors | MIT | Etapa experimental; capas intermedias una pasada |
| Moon-Beam 2 8B-A1B MLX | 8B totales, ~1B activos | 3,1M | MLX 4-bit | MIT | Versión terminada recomendada por el autor, mismo tamaño |
| Moon-Beam 2 8B-A1B GGUF | 8B totales, ~1B activos | 3,1M | GGUF | MIT | Versión terminada para llama.cpp y similares |
| Moon-Beam 2 8B-A1B Research (adaptador) | Adaptador de 0,29 % sobre Moon-Beam 1 | 131.072 | Adaptador | MIT | Origen del experimento, con código de doble pasada |

## Limitaciones y advertencias
- No medido: el autor no ha publicado velocidad en Apple silicon ni grado de fidelidad frente a los pesos completos.
- No supera a Moon-Beam 1 en calidad, lo que motivó el reentrenamiento posterior de todos los pesos.
- Ventana limitada a 131K tokens frente a los 3,1M de la versión final; no apta para casos que dependan del contexto extendido.
- Solo inglés; no hay soporte multilingüe documentado.
- Exclusivo de Apple silicon con MLX y requiere código personalizado (confianza remota en custom_code).
- La decodificación voraz puede producir repeticiones; hay que fijar los parámetros de muestreo y el límite de tokens recomendados.
- No es una versión de producción: es una compilación de investigación conservada para reproducibilidad.
- Licencia MIT sin restricciones comerciales explícitas, pero la falta de evaluación y de garantías desaconseja su uso en producción sin validación propia.
- No se documenta soporte de tool calling, agentes o multimodalidad.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-Research-Preview
- Modelo base (adaptador de investigación): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-Research
- Versión MLX 4-bit terminada: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX
- Versión GGUF terminada: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- Pesos completos: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B
- GGUF del experimento: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Research
- Variante NPU: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-NPU-Research-Preview
- Variante NVFP4: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-NVFP4-Research-Preview
- Variante MLX 8-bit: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-8bit-Research-Preview
- Checkpoint 1 en GGUF: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1
