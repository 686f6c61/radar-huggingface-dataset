# SupraLabs/Supra2.7-Nano

## Resumen

Supra2.7-Nano es un modelo de lenguaje base de 498.512 parámetros (aproximadamente 0,5 millones) desarrollado por SupraLabs y entrenado desde cero. Emplea una arquitectura híbrida 7:1 que combina siete capas Mamba-3 (SSM) con una capa de atención Qwen3, con un total de ocho capas y un tamaño oculto de 72. El tokenizador es de nivel de byte con un vocabulario de 264 entradas y embeddings atados.

El modelo se entrenó durante una sola época sobre 4.000 millones de tokens de byte (equivalentes a unos 1.000 millones de tokens BPE) en una única NVIDIA GeForce RTX 5060 Ti de 16 GB, en aproximadamente dos horas y 61.035 pasos. Su relevancia radica en que sirve como banco de pruebas para experimentos de arquitectura híbrida SSM-atención y mezclas de datos a escala muy reducida, no como un modelo de producción.

Con una ventana de contexto entrenada de 2.048 tokens y una pérdida final de evaluación de 1,0498 (perplejidad 2,86), el modelo supera a su predecesor Supra2-Nano (0,8M) en varias métricas pese a tener un 38 % menos de parámetros. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida 7:1 (7 capas Mamba-3 SSM + 1 capa de atención Qwen3 SDPA), 8 capas en total, atención en el índice 6 |
| Parametros totales | 498.512 (~0,5M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (entrenada) |
| Tipos de cuantizacion | No disponible (el modelo se distribuye en bfloat16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, con código personalizado) |

Datos adicionales de arquitectura: tamaño oculto de 72, tamaño intermedio de 152 con SwiGLU, 4 cabezas de atención/SSM con dimensión de cabeza 18 y dimensión de estado 16. Tokenizador de nivel de byte con vocabulario de 264 y embeddings atados. Precisión de entrenamiento en bfloat16.

## Arquitectura y entrenamiento

Supra2.7-Nano es un transformer híbrido que sustituye la mayoría de capas de atención por capas de espacio de estados Mamba-3, manteniendo una única capa de atención Qwen3 en la posición de índice 6 de las ocho capas totales. Esta proporción 7:1 busca combinar la eficiencia de coste de las SSM con la capacidad de recuperación de información de la atención. El tokenizador opera a nivel de byte (vocabulario de 264), lo que elimina problemas de cobertura de vocabulario pero reduce la eficiencia por token.

El entrenamiento se realizó desde cero en una sola época sobre 4.000 millones de tokens de byte, con una mezcla de datos compuesta por un 40 % de `maveriq/fineweb-edu-top1pct-score`, un 30 % de `AxiomicLabs/DCLM-X` y un 30 % de `openbmb/UltraX-Preview` (subconjunto `UltraX-Ultra-FineWeb`). Se ejecutó en una RTX 5060 Ti de 16 GB durante unas dos horas, con 61.035 pasos, tamaño de lote 32 y tasa de aprendizaje 4e-3. No se menciona en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación; se trata de un modelo base sin ajuste de instrucciones.

## Capacidades

- Generación de texto autoregresiva básica en inglés, con decodificación por muestreo (temperatura, top-p, top-k, penalización de repetición).
- Modelado de lenguaje a nivel de byte, lo que permite procesar cualquier secuencia de bytes sin tokens desconocidos.
- Capacidad de modelado estadístico de secuencias cortas, medible mediante perplejidad y bits por byte en WikiText-2.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de modo de razonamiento (etiquetas think) ni de capacidades de visión o audio.
- Capacidad multilingüe limitada: el modelo está etiquetado únicamente para inglés y su tokenizador de byte no garantiza un rendimiento fiable en otros idiomas.

## Casos de uso

- Experimentos de arquitectura híbrida SSM-atención: el modelo sirve como base reproducible para comparar proporciones de capas Mamba frente a atención en un presupuesto de cómputo mínimo, gracias a su entrenamiento documentado y su código personalizado.
- Investigación sobre mezclas de datos a pequeña escala: permite evaluar el efecto de distintas proporciones de FineWeb-Edu, DCLM-X y UltraX en un entrenamiento de unas dos horas en una GPU de consumo.
- Docencia y divulgación de entrenamiento desde cero: su tamaño de 0,5M parámetros y su coste de entrenamiento reducido lo hacen adecuado para demostrar el ciclo completo de tokenización, entrenamiento y evaluación con `lm-eval`.
- Análisis de tokenización a nivel de byte: útil para estudiar el comportamiento de modelos con vocabulario de 264 entradas y embeddings atados en tareas de modelado de lenguaje.
- Evaluación de eficiencia de inferencia en SSM: permite medir latencia y consumo de memoria de capas Mamba-3 en comparación con atención en hardware de consumo.
- Pruebas de pipelines de evaluación: sirve como modelo de juguete para validar configuraciones de `lm-eval` (dtype bfloat16, max_length 2048, métrica acc_norm) antes de aplicarlas a modelos mayores.
- No es adecuado para generación de texto fiable, preguntas factuales, atención al cliente, generación de código ni ninguna aplicación de producción, según advierte el propio autor.

## Benchmarks y rendimiento

Evaluación zero-shot con `lm-eval` (dtype bfloat16, max_length 2048). Se usa `acc_norm` para ARC-Easy, ARC-Challenge, PIQA y HellaSwag.

| Benchmark | Metrica | Supra2.7-Nano (0.5M) | Supra2-Nano (0.8M) |
|---|---|---:|---:|
| ARC-Easy | acc_norm | 0,3064 | 0,3102 |
| ARC-Challenge | acc_norm | 0,2261 | 0,2048 |
| PIQA | acc_norm | 0,5305 | 0,5348 |
| HellaSwag | acc_norm | 0,2931 | 0,2688 |
| Media de 4 benchmarks | mean | 0,3390 | 0,3297 |
| BLiMP | acc | 0,6324 | 0,6313 |
| WikiText-2 | bits_per_byte (menor es mejor) | 1,6682 | 1,8498 |
| WikiText-2 | byte_perplexity (menor es mejor) | 3,1781 | 3,6045 |
| WikiText-2 | word_perplexity (menor es mejor) | 484,55 | 949,99 |

Pérdida final de evaluación: 1,0498; perplejidad: 2,86. Con un 38 % menos de parámetros que Supra2-Nano, Supra2.7-Nano mejora en HellaSwag, ARC-Challenge, BLiMP, WikiText-2 (casi la mitad de word_perplexity) y la media de los cuatro benchmarks, aunque queda ligeramente por detrás en ARC-Easy y PIQA.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en bfloat16 para los pesos (498.512 parámetros), más el coste de activaciones y caché; cabe holgadamente en cualquier GPU o incluso en CPU.
- GPU recomendadas: cualquier GPU moderna sirve; el entrenamiento se realizó en una NVIDIA GeForce RTX 5060 Ti de 16 GB. Para inferencia no se requiere hardware específico.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo e incluso en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (el modelo usa código personalizado y arquitectura `mamba3_hybrid_7to1_custom`). No se dispone de información sobre soporte en vLLM, llama.cpp, Ollama o TGI para esta arquitectura.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Rendimiento clave |
|---|---|---|---|---|---|
| Supra2.7-Nano | 498.512 (~0,5M) | 2.048 | Híbrida 7:1 Mamba-3 + Qwen3 | Apache 2.0 | Media 4 benchmarks 0,3390; WikiText-2 bpb 1,6682 |
| Supra2-Nano | ~0,8M | No disponible | No disponible | No disponible | Media 4 benchmarks 0,3297; WikiText-2 bpb 1,8498 |
| Otros SLM de nivel byte | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparativa publicada en la información disponible es frente a Supra2-Nano, el modelo predecesor de la misma familia. No se dispone de datos de otros modelos comparables de escala similar.

## Limitaciones y advertencias

- Con 0,5M de parámetros, el modelo es un base de investigación para experimentos de arquitectura y mezcla de datos a pequeña escala; el autor advierte explícitamente de que no es utilizable para generación de texto fiable ni para preguntas factuales.
- No está ajustado a instrucciones (no instruction-tuned), por lo que no sigue comandos ni mantiene conversaciones coherentes.
- Riesgo elevado de alucinación y de texto incoherente por su capacidad limitada.
- Ventana de contexto entrenada de solo 2.048 tokens; no se ha validado su comportamiento más allá de esa longitud.
- Soporte de idiomas limitado al inglés; el tokenizador de byte no garantiza calidad en otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no es apto para producción por sus limitaciones de capacidad.
- Requiere `trust_remote_code=True` y código personalizado (`mamba3_hybrid_7to1_custom`), lo que implica revisar el código del repositorio antes de ejecutarlo en entornos de confianza.
- El repositorio aparece con 0 descargas y tamaño de repo de 0,0 GB en los metadatos del Hub, lo que sugiere que los pesos pueden no estar disponibles o son de tamaño despreciable; conviene verificar la disponibilidad de los archivos antes de su uso.

## Enlaces

- Hugging Face: https://huggingface.co/SupraLabs/Supra2.7-Nano
- Dataset `maveriq/fineweb-edu-top1pct-score`: https://huggingface.co/datasets/maveriq/fineweb-edu-top1pct-score
- Dataset `AxiomicLabs/DCLM-X`: https://huggingface.co/datasets/AxiomicLabs/DCLM-X
- Dataset `openbmb/UltraX-Preview`: https://huggingface.co/datasets/openbmb/UltraX-Preview
