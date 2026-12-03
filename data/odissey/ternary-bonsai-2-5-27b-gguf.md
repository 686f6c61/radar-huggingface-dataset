# odissey/Ternary-Bonsai-2.5-27B-GGUF

## Resumen

Ternary Bonsai 2.5 27B es un modelo de lenguaje de 27.360 millones de parámetros publicado por Prism ML (distribuido en Hugging Face bajo el identificador `odissey/Ternary-Bonsai-2.5-27B-GGUF`) que aplica una cuantización ternaria extrema a Qwen3.8-27B, un transformer causal de atención híbrida. Cada peso toma un valor en {−1, 0, +1} con un factor de escala FP16 compartido por cada grupo de 128 pesos, lo que resulta en 1,76 bits por peso y un fichero de 5,93 GB frente a los 53,8 GB del modelo en FP16. El objetivo declarado es el trabajo agéntico de largo horizonte: llamadas a herramientas, razonamiento multi-paso y codificación autónoma en entornos de 10 GB o menos.

La propuesta de valor se centra en conservar el rendimiento agéntico del modelo completo a una novena parte del tamaño. Según el autor, el modelo promedia 77,2 puntos en cinco benchmarks de tool calling (τ²-Bench, τ³-Bench, BFCL v3, BFCL v4 y AppWorld) frente a 77,7 del FP16, y alcanza el 90 % del rendimiento FP16 en codificación agéntica (Terminal-Bench 2.1, SWE-bench Verified y DeepSWE). Mantiene la arquitectura de atención híbrida de Qwen3.8-27B, con aproximadamente un 75 % de atención lineal y un 25 % de atención completa, y una longitud de contexto de 262.000 tokens.

Es relevante ahora porque demuestra que una representación ternaria con rotación de Hadamard puede ejecutarse sobre llama.cpp estándar (ficheros `Q2_0`) y sobre kernels propios (CUDA, Metal, SYCL), con variantes MTP que incorporan una cabeza de predicción multi-token para decodificación especulativa. La licencia Apache 2.0 y la compatibilidad con backends de consumo lo sitúan como una opción práctica para despliegues agénticos en hardware limitado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal de atención híbrida (~75 % lineal / ~25 % completa), SwiGLU MLP, RoPE, RMSNorm |
| Parámetros totales | 27.360 millones (24,35B lenguaje en 64 bloques + 0,47B torre de visión en 27 bloques + 2,54B embedding/lm-head) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.000 tokens |
| Tipos de cuantización | Ternaria g128 (1,76 bits por peso); packs GGUF PTQ1_0 y PQ2_0, más Q2_0 para llama.cpp estándar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); también MLX para Python y Swift |

## Arquitectura y entrenamiento

El modelo hereda de Qwen3.8-27B una arquitectura de atención híbrida en la que aproximadamente el 75 % de las capas emplean atención lineal y el 25 % restante atención completa, con MLP SwiGLU, normalización RMSNorm y embeddings posicionales rotatorios (RoPE). La innovación central está en la representación de pesos: cada matriz se transforma en bloques mediante una rotación ortogonal de Hadamard antes de la asignación ternaria, y el runtime aplica la transformación correspondiente a las activaciones. La rotación se pliega en los pesos almacenados en el proceso offline, por lo que no consume bits adicionales ni tráfico extra de pesos. Cada grupo de 128 pesos comparte un único factor de escala FP16, y un valor ternario transporta log₂3 ≈ 1,585 bits de información.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esa información no está disponible. Sí se especifica que esta versión 2.5 se orienta a tareas agénticas y de uso de herramientas, con dos niveles de esfuerzo de razonamiento (`xhigh`, por defecto y más preciso, y `medium`). Las variantes MTP incorporan una cabeza de predicción multi-token que actúa como modelo borrador para decodificación especulativa, con una aceleración declarada de 1,5 a 1,8 veces en GPUs NVIDIA.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 262.000 tokens.
- Razonamiento con niveles de esfuerzo configurables (`xhigh` y `medium`).
- Llamada a herramientas y function calling de nivel agéntico, evaluado en τ²-Bench, τ³-Bench, BFCL v3, BFCL v4 y AppWorld.
- Codificación agéntica: resolución de tareas en Terminal-Bench 2.1, SWE-bench Verified y DeepSWE.
- Razonamiento multi-paso y flujos de agente de largo horizonte.
- Procesamiento de visión: el modelo base incluye una torre de visión de 0,47B parámetros en 27 bloques, aunque la model card de esta versión no detalla las capacidades multimodales resultantes.
- Decodificación especulativa mediante cabeza MTP en las variantes correspondientes.
- Ejecución en llama.cpp (CUDA, Metal, CPU, SYCL) y MLX (Python, Swift), incluido iOS y macOS mediante el fork de mlx-swift.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Agentes de codificación autónoma en CI/CD: el modelo puede resolver issues y parchear repositorios dentro de pipelines automatizados, con un 75,6 en SWE-bench Verified y 60,1 en Terminal-Bench 2.1, lo que permite integrarlo como agente de mantenimiento con revisión humana posterior.
- Asistente de terminal para operaciones de sistema: con 60,1 en Terminal-Bench 2.1 y soporte de tool calling, puede encadenar comandos, interpretar salidas y corregir errores en sesiones de shell de varios pasos.
- Automatización de flujos con APIs externas: su media de 77,2 en benchmarks de tool calling (τ²-Bench, BFCL v3/v4, AppWorld) lo hace adecuado para orquestar llamadas a servicios, consultar bases de datos y componer respuestas a partir de resultados estructurados.
- Despliegue en estaciones de trabajo con GPU de consumo: al ocupar 5,93 GB en formato ternario, cabe en GPUs de 8 GB o más y permite ejecutar un modelo de 27B en local con llama.cpp, algo inviable con el FP16 de 53,8 GB.
- Atención al cliente con contexto largo: los 262.000 tokens de ventana permiten mantener historiales extensos, documentación de producto y estado de la conversación en un único contexto sin truncamiento agresivo.
- Procesamiento de documentos y extracción de datos: la ventana larga combinada con tool calling permite trocear documentos extensos, invocar funciones de extracción y validar resultados de forma iterativa.
- Inferencia de alto rendimiento en servidores: con MTP y los kernels actuales alcanza aproximadamente 300 tokens/s en H200 y B200, adecuado para servir agentes concurrentes en producción.
- Prototipado en Apple Silicon e iOS: los forks de MLX y mlx-swift permiten ejecutar el modelo en macOS e iOS para demos y aplicaciones locales.

## Benchmarks y rendimiento

| Benchmark | Ternary Bonsai 2.5 27B | FP16 (Qwen3.8-27B) |
|---|---|---|
| Media tool calling (τ²-Bench, τ³-Bench, BFCL v3, BFCL v4, AppWorld) | 77,2 | 77,7 |
| SWE-bench Verified | 75,6 | 60,8 (Bonsai 2) |
| Terminal-Bench 2.1 | 60,1 | 52,8 (Bonsai 2) |
| DeepSWE | 27,0 | 0 (Bonsai 2) |
| Media general (5 categorías, 16 benchmarks) | 82,1 | 84,3 |

| Comparativa low-bit | Tool calling | Codificación agéntica |
|---|---|---|
| Ternary Bonsai 2.5 27B (5,93 GB) | 77,2 | 54,2 |
| GSQ-RCO IQ3_XXS (1,7× mayor) | 75,3 | 55,5 |

Rendimiento de decodificación declarado: 1,5–1,8× de aceleración con MTP en GPUs NVIDIA; 2,3–3,0× más rápido que en el lanzamiento de Bonsai 2 en seis de las siete GPUs NVIDIA medidas; aproximadamente 300 tokens/s en H200 y B200.

## Requisitos de hardware

- VRAM estimada: 5,93 GB para los pesos en formato ternario PTQ1_0; el repo completo ocupa 44,1 GB e incluye varias variantes y packs.
- Cabe en GPUs de consumo con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4080, RTX 4090).
- GPUs de数据中心 recomendadas para máximo throughput: H200 y B200, donde alcanza aproximadamente 300 tokens/s con MTP.
- Backends de despliegue: llama.cpp (CUDA, Metal, CPU, SYCL) con los ficheros `Q2_0` en upstream y `PTQ1_0` en revisión upstream; MLX para Python y Swift; mlx-swift para iOS y macOS.
- Los kernels de bajo bit específicos están en los forks de Prism ML: llama.cpp (CUDA + Metal) y MLX.
- La decodificación especulativa MTP requiere las variantes MTP del modelo y un runtime compatible.
- Latencia y throughput: 1,5–1,8× de aceleración con MTP en NVIDIA; 300 tokens/s en H200 y B200 según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling (media) | Codificación agéntica | Licencia | Tamaño |
|---|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B | 27,36B | 262K | 77,2 | 54,2 | Apache 2.0 | 5,93 GB |
| Qwen3.8-27B FP16 (base) | 27,36B | 262K | 77,7 | No disponible | No disponible | 53,8 GB |
| GSQ-RCO IQ3_XXS | No disponible | No disponible | 75,3 | 55,5 | No disponible | ~10 GB (1,7× mayor) |
| Bonsai 2 27B | 27B | No disponible | No disponible | 63 % del FP16 | Apache 2.0 | No disponible |

## Limitaciones y advertencias

- La cuantización ternaria introduce una pérdida medible en capacidad general: 82,1 frente a 84,3 del FP16 en la media de 16 benchmarks, una brecha de 2,2 puntos.
- En codificación agéntica el modelo queda ligeramente por detrás de GSQ-RCO IQ3_XXS (54,2 frente a 55,5), pese a ser un 1,7× más pequeño; no es el mejor absoluto en esa categoría.
- La model card no documenta sesgos conocidos, tasas de alucinación ni evaluación de seguridad; se desconoce el comportamiento en dominios sensibles.
- Los idiomas soportados no están especificados; no hay garantía de calidad fuera del inglés o de los idiomas cubiertos por el modelo base.
- Los ficheros `PTQ1_0` dependen de kernels en revisión upstream de llama.cpp; la compatibilidad con versiones futuras del runtime no está garantizada. Solo `Q2_0` funciona en llama.cpp estándar.
- El rendimiento de 300 tokens/s se mide en H200 y B200 con MTP; en GPUs de consumo el throughput será sustancialmente menor y no se publican cifras.
- Las capacidades de visión derivadas de la torre de 0,47B no se detallan en esta model card; no deben asumirse sin verificación.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen3.8-27B para uso comercial en jurisdicciones concretas.
- El repositorio tiene 0 likes y 2.189 descargas en la fecha de creación, lo que indica una validación comunitaria todavía limitada.

## Enlaces

- Hugging Face: https://huggingface.co/odissey/Ternary-Bonsai-2.5-27B-GGUF
- Web de Prism ML: https://prismml.com
- Whitepaper de Bonsai 2.5 27B: https://github.com/PrismML-Eng/Bonsai-demo/blob/main/bonsai-2-5-27b-whitepaper.pdf
- Whitepaper de Bonsai 2 27B: https://github.com/PrismML-Eng/Bonsai-demo/blob/main/bonsai-2-27b-whitepaper.pdf
- Demo y ejemplos: https://github.com/PrismML-Eng/Bonsai-demo
- Fork de llama.cpp (kernels CUDA + Metal): https://github.com/PrismML-Eng/llama.cpp
- Fork de MLX (Apple Silicon): https://github.com/PrismML-Eng/mlx
- Fork de mlx-swift (iOS/macOS): https://github.com/PrismML-Eng/mlx-swift
- Discord: https://discord.gg/prismml
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
