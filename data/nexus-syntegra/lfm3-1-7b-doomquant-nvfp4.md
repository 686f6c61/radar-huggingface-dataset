# nexus-syntegra/LFM3-1.7B-DoomQuant-NVFP4

## Resumen
LFM3-1.7B-DoomQuant-NVFP4 es una versión cuantizada en formato NVFP4 (4 bits de peso y activación con escalado de precisión variable) del modelo LiquidAI/LFM3-1.7B, publicada por nexus-syntegra dentro de su familia de versiones DoomQuant. Su objetivo es reducir el peso en disco y memoria de forma notable (1,35 GB frente a 3,46 GB del original, un 61 % menos) manteniendo una fidelidad alta respecto al modelo base, con una media de 6,24 bits por parámetro y sin modificar el contexto de 262.144 tokens.

El modelo está orientado a inferencia de texto generativo y conversacional en vLLM sobre hardware NVIDIA de la serie RTX 50 y B200, que es donde existe soporte nativo de NVFP4. Destaca por un aumento de velocidad en la fase de prefill (lectura), pasando de unos 65.259 tokens/s a 139.045 tokens/s en una RTX 5090, lo que reduce la latencia hasta el primer token en documentos largos y conversaciones con mucho contexto. En generación de un solo chat declara unas 442 tokens/s frente a las 349 del original.

Es relevante ahora porque permite desplegar un modelo de 1,7 mil millones de parámetros y 256K de contexto en una única GPU de consumo o en servidores pequeños, con un formato estándar de vLLM y licencia LFM 1.0, y porque el autor publica el método de evaluación, las métricas de deriva y el código de despliegue. Las cifras declaradas son del autor, no verificadas de forma independiente.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la model card (modelo base: LiquidAI/LFM3-1.7B; formato de cuantización NVFP4, W4A4) |
| Parametros totales | 1.728.801.536 (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (4 bits peso y activación, precisión mixta); promedio de 6,24 bits por parámetro |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors (compressed-tensors), librería vLLM |

Datos adicionales: tamaño del repositorio 1,35 GB; cuantizado por nexus-syntegra; modelo base LiquidAI/LFM3-1.7B; tag "custom_code"; región "us"; 0 descargas y 1 like en el momento de redactar la ficha.

## Arquitectura y entrenamiento
La model card no detalla la arquitectura interna del modelo base ni del proceso de cuantización más allá de que se trata de un modelo LFM3 de 1,7 mil millones de parámetros con 262.144 tokens de contexto. Se indica que la cuantización se realiza con el formato NVFP4 mediante el formato compressed-tensors de vLLM, con precisión mixta (el comando de servicio usa un kernel denominado "humming" para los caminos mixed_precision y nvfp4_w4a16). No se proporciona información sobre datos de entrenamiento, número de tokens, composición del dataset ni etapas de alineación como RLHF o DPO del modelo base.

El método propietario del autor, DoomQuant, prioriza calidad, luego velocidad y después tamaño. Afirma calibrar cada versión para el modelo y el motor de ejecución concretos, y evaluar sobre texto no visto comparándola con versiones estándar. En esta versión NVFP4 declara una deriva de 71,3 (escala del autor en la que 0 es copia perfecta) y un 89,7 % de coincidencia de siguiente token respecto al original, frente a la versión W4A16 (deriva 65,7, 9,7 palabras de cada 100 cambiadas), W4A16-L (deriva 38,1, 7,5 palabras de cada 100) y el modelo original (3,46 GB, 349 tokens/s de escritura y 65.259 tokens/s de lectura en RTX 5090). La evaluación de esta versión se realizó sobre 279.459 tokens de texto ajeno al proceso, pero el autor no detalla la metodología estadística completa ni los conjuntos de datos. No se menciona decodificación especulativa, atención lineal ni otras innovaciones concretas para esta versión.

## Capacidades
- Generación de texto y conversación multi-turno (pipeline `text-generation`, tags `conversational`).
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones con mucha memoria.
- Multilingüe declarada en 16 idiomas: inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, español, vietnamita, tailandés, indonesio, hindi, ruso y polaco.
- Ejecución nativa en vLLM con endpoint compatible con la API OpenAI de `/v1/chat/completions`.
- No se documenta soporte de tool calling, function calling, agentes o razonamiento multi-paso en la información disponible.
- No se documenta visión, audio, modo "thinking" ni capacidades multimodales.

## Casos de uso
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite mantener el historial completo de sesiones largas sin truncar, y su prefill rápido (139.045 tokens/s en RTX 5090) reduce el tiempo hasta la primera respuesta cuando la entrada es larga.
- Resumen y análisis de documentos extensos: informes, contratos o expedientes de decenas de miles de tokens caben en una sola pasada; el autor recomienda esta versión NVFP4 precisamente para "leer documentos largos rápido".
- Búsqueda aumentada por generación (RAG) con contexto masivo: al poder volcar muchos fragmentos recuperados en un único prompt, simplifica el pipeline y evita técnicas de compresión de contexto; el mayor throughput de lectura ayuda a escalar la fase de ingestión del contexto.
- Procesamiento por lotes de clasificación o extracción de información: con 26.363 tokens/s de escritura en 128 chats simultáneos (frente a 25.039 del original) resulta adecuado para tareas de anotación, extracción de entidades o resumen masivo sobre GPU con soporte NVFP4.
- Asistente local de escritura o traducción en varios idiomas: cubre los 16 idiomas declarados, incluido el español, y cabe en 1,35 GB de memoria de pesos, por lo que puede desplegarse en una RTX 50 de gama media o en un B200 compartido.
- Chat de razonamiento corto y generación de texto en producción: integrable vía API OpenAI de vLLM sin instalar dependencias adicionales, lo que facilita su incorporación a servicios existentes que ya usen ese protocolo.
- Prototipado e investigación con cuantización: sirve como referencia reproducible para estudiar el impacto de NVFP4 frente a W4A16 en las mismas condiciones de hardware y carga, dado que el autor publica tablas comparativas con deriva y velocidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica únicamente métricas internas comparativas entre versiones DoomQuant y el modelo original, medidas en una NVIDIA GeForce RTX 5090.

| Metrica (RTX 5090) | NVFP4 (este repo) | Original | W4A16 | W4A16-L |
|---|---:|---:|---:|---:|
| Tamano de descarga | 1,35 GB | 3,46 GB | 1,28 GB | 1,35 GB |
| Bits medios por parametro | 6,24 | 16 | no disponible | no disponible |
| Deriva (menor es mejor) | 71,3 | 0 | 65,7 | 38,1 |
| Mismo siguiente token (%) | 89,7 | 100 | 90,3 (9,7 palabras cambiadas/100) | 92,5 (7,5 palabras cambiadas/100) |
| Escritura, 1 chat (tokens/s) | 442 | 349 | 610 | 598 |
| Escritura, 128 chats (tokens/s) | 26.363 | 25.039 | no disponible | no disponible |
| Lectura/prefill (tokens/s) | 139.045 | 65.259 | 66.755 | 67.020 |
| Contexto (tokens) | 262.144 | 262.144 | no disponible | no disponible |

Nota: los valores de W4A16 y W4A16-L se han derivado de la tabla comparativa del autor; "mismo siguiente token" no se publica de forma directa para esas versiones, solo el porcentaje de palabras cambiadas. El autor afirma que NVFP4 tiene un 41 % menos de deriva que el formato estándar NVFP4 W4A4 y lee 2,1 veces más rápido que la siguiente versión más rápida de la familia.

## Requisitos de hardware
- Memoria de pesos: alrededor de 1,35 GB en disco para los pesos cuantizados; la VRAM total dependerá además de la longitud de contexto codificada en caché KV, que no está cuantificada según la información disponible (a 262.144 tokens el consumo de la caché KV puede dominar sobre el de los pesos).
- GPU compatibles: NVIDIA RTX 50 series (por ejemplo RTX 5090, donde se midieron las cifras) y NVIDIA B200. No se indica soporte para generaciones anteriores, AMD, Intel o Apple, que deben usar las otras variantes DoomQuant (W4A16, W4A16-L, GGUF, MLX).
- Cabe en GPU de consumo de la serie RTX 50; el tamaño de pesos es reducido, pero el contexto completo de 256K exige planificar la memoria de la caché KV y el factor de concurrencia.
- Motor de despliegue: vLLM (probado con vLLM 0.36.0rc1.dev475+g83481a0be), usando el kernel "humming" para precisión mixta y nvfp4_w4a16. Otras variantes del modelo cubren llama.cpp, Ollama, LM Studio y mlx-lm, pero este repositorio concreto es para vLLM.
- Latencia y throughput declarados: 442 tokens/s de generación en un chat, 26.363 tokens/s agregados con 128 chats concurrentes y 139.045 tokens/s de lectura (prefill) en una RTX 5090; no se indica latencia hasta el primer token ni percentiles.

## Comparativa con modelos similares
No se proporcionan modelos comparables de otros autores en la información disponible. La única comparación documentada es interna a la familia DoomQuant y con el modelo original:

| Version | Tamano | Deriva | Escritura (1 chat) | Lectura | Contexto | Licencia |
|---|---:|---:|---:|---:|---:|---|
| LFM3-1.7B-DoomQuant-NVFP4 | 1,35 GB | 71,3 | 442 t/s | 139.045 t/s | 262.144 | lfm1.0 |
| LFM3-1.7B-DoomQuant-W4A16 | 1,28 GB | 65,7 | 610 t/s | 66.755 t/s | no disponible en la card | lfm1.0 |
| LFM3-1.7B-DoomQuant-W4A16-L | 1,35 GB | 38,1 | 598 t/s | 67.020 t/s | no disponible en la card | lfm1.0 |
| LiquidAI/LFM3-1.7B (original) | 3,46 GB | 0 | 349 t/s | 65.259 t/s | 262.144 | lfm1.0 |

Alternativas de otros proveedores de modelos de 1-2 mil millones de parámetros y contexto largo no se mencionan en la documentación disponible, por lo que cualquier comparación con ellas no puede sustentarse con datos.

## Limitaciones y advertencias
- Cuantización de 4 bits con activación también cuantizada: el autor declara una deriva de 71,3 y un 89,7 % de coincidencia de siguiente token, lo que implica que aproximadamente una de cada diez elecciones de token difiere del original. No es apta para tareas que exijan fidelidad exacta al modelo base sin evaluación previa.
- Dependencia de hardware y software: requiere GPU NVIDIA RTX 50 o B200 y una versión reciente de vLLM (el propio autor advierte de que una versión antigua puede no reconocer el modelo). Además exige una configuración de kernel específica (`linear_backend_per_quant` con "humming") para el despliegue.
- Riesgo de alucinación: inherente a los modelos generativos de este tamaño; la cuantización agrava la distorsión de la distribución original, aunque no se aportan mediciones de tasas de alucinación.
- Idiomas: aunque se declaran 16 idiomas, no hay evaluación pública por idioma del modelo cuantizado; los resultados de calidad en idiomas distintos del inglés no están documentados.
- Contexto: 262.144 tokens anunciados, pero la evaluación de la cuantización se realizó sobre 279.459 tokens en total, sin detallar la longitud máxima de las muestras evaluadas.
- Licencia lfm1.0: las etiquetas del Hub la clasifican como "other"; no se detallan en la información disponible las condiciones para uso comercial, redistribución o atribución, por lo que debe revisarse el archivo LICENSE del repositorio antes de un uso en producción.
- Métricas no verificadas: todas las cifras de rendimiento y calidad proceden del autor y no se acompañan de conjuntos de evaluación públicos ni de resultados de terceros.
- Versión W4A16 alternativa más rápida en generación de un solo usuario (610 frente a 442 tokens/s), por lo que NVFP4 solo es la opción preferente cuando priman la lectura de documentos largos y la carga concurrente.
- No se documenta soporte de tool calling, agentes, visión o audio; si el caso de uso los requiere, esta variante no está cualificada.

## Enlaces
- Hugging Face: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-NVFP4
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Variante W4A16: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-W4A16
- Variante W4A16-L: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-W4A16-L
- Variante GGUF: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-GGUF
- Variante MLX (oQ4e): https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-MLX-oQ4e
- Otros enlaces (paper, blog, demo o repositorio código): no disponible en la información proporcionada.
