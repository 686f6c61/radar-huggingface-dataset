# theemky/marathi-tiny-lm

## Resumen

marathi-tiny-lm es una familia de tres modelos de lenguaje en marathi (mr) de 34,1 millones de parámetros cada uno, desarrollados por theemky y entrenados desde cero en MLX sobre un único MacBook con Apple M4 Max. El objetivo del proyecto es experimental: comparar el efecto del tokenizador en un modelo pequeño de marathi, en concreto si un tokenizador que preserva aksharas (sílabas escritas como क्ष, ज्ञ o ष्ट्र) como unidades completas mejora el rendimiento frente a un BPE estándar.

Los tres modelos son idénticos en arquitectura y datos de entrenamiento; solo cambia el tokenizador. La arquitectura es un GPT decoder-only con RoPE, RMSNorm pre-norm, SwiGLU, embeddings atados y sin sesgos, con d_model de 512, 8 capas y 8 cabezas de atención. El contexto es de 512 tokens, equivalente a unos 2.200 caracteres en marathi.

Es relevante ahora por dos motivos: por un lado, demuestra que es posible entrenar modelos de marathi desde cero en hardware de consumo con un presupuesto de cómputo mínimo (unas 3 horas por modelo); por otro, aporta una comparación controlada y con intervalos de confianza sobre el impacto del tokenizador en lenguas con escritura compleja como el devanagari. No es un modelo de propósito general ni sigue instrucciones: solo continúa texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT decoder-only: RoPE, RMSNorm (pre-norm), SwiGLU, embeddings atados, sin sesgos |
| Parametros totales | 34,1 M (25,7 M sin contar embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (unos 2.200 caracteres en marathi) |
| Tipos de cuantizacion | no disponible (pesos en float32; no se documentan cuantizaciones) |
| Idiomas soportados | marathi (mr) |
| Licencia | CC-BY-SA-4.0 (pesos); MIT (codigo en GitHub) |
| Formato de pesos | safetensors de MLX (float32, sin estado del optimizador); no carga con `transformers` |
| Vocabulario | 16.384 tokens BPE, 256 tokens de fallback a nivel de byte, `<eos>` |
| Dimension del modelo | d_model 512, 8 capas, 8 cabezas |
| Tokens de entrenamiento | 300 M tokens (18.310 pasos de 32 x 512) |
| Hardware de entrenamiento | Apple M4 Max (36 GB), unas 3 horas por modelo |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo GPT con las innovaciones habituales de la familia Llama: rotary positional embeddings (RoPE), normalización RMSNorm en configuración pre-norm, activación SwiGLU y embeddings de entrada y salida atados. No usa sesgos en las capas lineales. Con d_model 512, 8 capas y 8 cabezas, el total es de 34,1 M de parámetros, de los cuales 25,7 M son no-embedding. El vocabulario es de 16.384 tokens BPE con 256 tokens de fallback a nivel de byte y token de fin de secuencia.

El entrenamiento se realizó sobre 300 M tokens (18.310 pasos con batches de 32 secuencias de 512 tokens), con optimizador AdamW, learning rate de 1e-3 con decaimiento coseno hasta 1e-4 y forward pass en bf16. Los datos provienen de ai4bharat/sangraha (subconjunto `verified/mar`, 8 de 34 ficheros, CC-BY-4.0) y de wikimedia/wikipedia (`20231101.mr`, CC-BY-SA-4.0). Tras limpieza y deduplicación exacta quedaron 1,43 M de documentos y 3,04 B de caracteres, mayoritariamente noticias y artículos enciclopédicos.

La innovación destacable es el tokenizador: se entrenaron tres variantes (BPE estándar, BPE con 3.000 aksharas preservados y BPE con 1.000 aksharas devanagari preservados) y se compararon con BPC (bits por carácter) descontaminado, una métrica independiente del tokenizador que permite comparación directa. No se documenta RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto en marathi: continuación de texto con estilo periodístico y enciclopédico.
- Capacidad de escritura en devanagari con preservación de aksharas (según la variante de tokenizador).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta modo de razonamiento (thinking mode), visión ni audio.
- No sigue instrucciones ni responde preguntas: solo continúa texto.
- Multilingüismo: únicamente marathi (mr).

## Casos de uso

- Investigación sobre tokenizadores: comparar el efecto de preservar aksharas frente a BPE estándar en lenguas con escritura devanagari, usando la métrica BPC y la tasa de aksharas rotos como referencia reproducible.
- Docencia y experimentación en NLP de bajo recurso: servir como modelo base pequeño para prácticas de entrenamiento, evaluación y análisis de tokenizadores en un MacBook.
- Generación de texto sintético en marathi para aumento de datos: producir continuaciones de estilo periodístico que puedan filtrarse y usarse como corpus auxiliar en tareas downstream.
- Demos de generación de texto en marathi: mostrar continuación de texto con contexto de hasta 512 tokens en aplicaciones interactivas o notebooks.
- Estudio de sesgos y errores en corpus de noticias: analizar qué sesgos y errores reproduce un modelo entrenado sobre noticias y Wikipedia en marathi.
- Pruebas de infraestructura MLX: validar pipelines de entrenamiento e inferencia en Apple Silicon con pesos safetensors y código propio, sin dependencia de `transformers`.
- Baseline para modelos mayores de marathi: establecer una referencia de 34 M de parámetros y 300 M tokens con la que comparar modelos más grandes en la misma lengua.

## Benchmarks y rendimiento

Los únicos datos publicados son de BPC (bits por carácter) descontaminado y tasa de aksharas rotos, no benchmarks estándar como MMLU o HumanEval.

| Modelo | Tokenizador | BPC test (menor es mejor) | Tasa de aksharas rotos |
|---|---|---|---|
| `runs/bpe` | A: BPE estándar | 1,2513 | 6,69% |
| `runs/akshara` | B: BPE con 3.000 aksharas preservados | 1,2499 | 0,08% |
| `runs/akshara_v2` | C: BPE con 1.000 aksharas devanagari preservados | 1,2464 | 0,85% |

La diferencia C menos A es de -0,0049 BPC, con intervalo de confianza del 95% de [-0,0057, -0,0042] obtenido por bootstrap sobre documentos de test. Cada modelo se entrenó con una sola semilla, por lo que la variabilidad de entrenamiento no está incluida en el intervalo. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo es de 34,1 M de parámetros en float32, lo que supone unos 136 MB de pesos; cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; también funciona en CPU. El formato nativo es MLX, pensado para Apple Silicon (M1 o superior).
- Cabe en GPU de consumo: sí, en cualquier RTX o equivalente, aunque el código de referencia es para MLX en Mac.
- Opciones de despliegue: el código del repositorio de GitHub (MLX); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y los pesos no cargan con `transformers`.
- Latencia y throughput estimados: no disponible; el entrenamiento de cada modelo tardó unas 3 horas en un M4 Max de 36 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| marathi-tiny-lm (este) | 34,1 M | 512 tokens | marathi | CC-BY-SA-4.0 | safetensors MLX; requiere código propio |
| Modelos GPT pequeños multilingües de tamaño similar | decenas de millones | variable | multilingüe | variable | habitualmente `transformers` |
| Modelos de marathi de mayor tamano | cientos de millones a miles de millones | variable | marathi / multilingüe | variable | variable |

No se dispone de datos de benchmarks comparables con alternativas de la misma categoría en la información proporcionada, por lo que la comparación cuantitativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- No sigue instrucciones ni responde preguntas: solo continúa texto, por lo que no es apto para asistentes conversacionales.
- Tiende a repetirse y a inventar hechos; su salida no debe usarse como información.
- Puede reproducir sesgos y errores presentes en el texto periodístico web de entrenamiento.
- Contexto limitado a 512 tokens (unos 2.200 caracteres en marathi).
- Solo soporta marathi; no hay capacidades multilingües.
- Entrenado con una sola semilla por modelo, por lo que los resultados no capturan la variabilidad de entrenamiento.
- Los pesos son safetensors de MLX y no cargan con `transformers`; requieren Mac con Apple Silicon y el código del repositorio de GitHub.
- Licencia CC-BY-SA-4.0 en los pesos (por herencia del texto de Wikipedia), lo que impone condiciones de compartir igual en usos derivados; el código es MIT.
- No se documentan cuantizaciones ni soporte para motores de inferencia estándar, lo que limita su despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/theemky/marathi-tiny-lm
- Repositorio de código, método y resultados: https://github.com/LEO2822/marathi-tiny-lm
- Dataset ai4bharat/sangraha: https://huggingface.co/datasets/ai4bharat/sangraha
- Dataset wikimedia/wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
