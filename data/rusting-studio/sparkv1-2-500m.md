# rusting-studio/SparkV1.2-500M

## Resumen

SparkV1.2-500M es un modelo de lenguaje bilingüe (inglés y alemán) en fase de preentrenamiento desarrollado por RustingStudio, un proyecto alemán que entrena el modelo desde cero en una única NVIDIA RTX 3060. El modelo combina un núcleo de 496,79 millones de parámetros con una memoria separada de 300 millones de valores aprendidos destinada a almacenar información sobre secuencias cortas de tokens (n-gram memory). Su objetivo declarado es responder de forma fiable a la misma pregunta tanto en inglés como en alemán sobre hardware local de consumo.

Es relevante porque aborda la brecha de rendimiento entre inglés y alemán en modelos pequeños, un problema medido empíricamente por el autor: en su piloto con 299 pares de preguntas, algunos modelos de ~0,5B muestran diferencias de hasta 28 puntos porcentuales entre ambos idiomas en XNLI. SparkV1.2 se plantea corregir esa asimetría con un entrenamiento bilingüe equilibrado.

**Advertencia importante:** según la model card, **todavía no hay pesos disponibles**. El repositorio tiene un tamaño de 0,0 GB y las métricas publicadas corresponden a cinco modelos de referencia, no a SparkV1.2. Esta ficha documenta un modelo en desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con "mixture-of-recursions" y memoria n-gram separada (según tags y model card; detalles no disponibles) |
| Parametros totales | 496,79M (núcleo) + 300,00M de valores en memoria n-gram |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (en validación se usan secuencias de 2.048 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en), alemán (de) |
| Licencia | No disponible |
| Formato de pesos | No disponible (pesos no publicados) |

## Arquitectura y entrenamiento

SparkV1.2 tiene un núcleo de 496,79 millones de parámetros y una memoria separada de 300,00 millones de valores aprendidos que almacena información sobre secuencias cortas de tokens (n-gram memory), según la terminología de la model card. El entrenamiento se realiza con el framework propio RustingBrain, en precisión mixta y con AdamW con estado del optimizador en 8 bits. El modelo se entrena para predecir el siguiente token.

El corpus inicial de 4B tokens contiene un 79,48% de inglés, un 10,00% de alemán y un 10,52% de Rust, procedente de páginas web educativas, artículos de enciclopedia, libros y repositorios de Rust. El objetivo para el entrenamiento completo es alcanzar proporciones de 45% inglés, 45% alemán y 10% Rust a lo largo de 7,07B posiciones de tokens. La curva de pérdida publicada cubre las primeras 3.000 actualizaciones, con 16.384 posiciones de token por actualización; entre las actualizaciones 1.000 y 3.000 la pérdida de validación disminuyó en los seis conjuntos de datos evaluados.

## Capacidades

- Generación de texto en inglés y alemán (modelo base en preentrenamiento; no hay variante instruct publicada).
- Objetivo de rendimiento bilingüe simétrico: responder la misma pregunta en ambos idiomas con calidad comparable.
- Modelado de secuencias cortas de tokens mediante la memoria n-gram separada.
- Exposición a código Rust en el corpus de entrenamiento (10% planificado).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, visión ni audio.
- No se documenta formato de chat ni plantilla de prompt.

## Casos de uso

- **Evaluación comparativa bilingüe en hardware de consumo:** el objetivo declarado del proyecto es ofrecer respuestas consistentes en inglés y alemán en una RTX 3060, lo que lo hace adecuado para prototipos de asistentes locales en entornos con restricciones de memoria. No es utilizable todavía al no haber pesos.
- **Investigación sobre equilibrio lingüístico en modelos pequeños:** el protocolo de evaluación en pares de preguntas (Global-MMLU, XNLI, PAWS-X) sirve como metodología de referencia para medir la brecha inglés-alemán en modelos sub-1B.
- **Generación asistida de código Rust:** el 10% de Rust en el corpus apunta a capacidades básicas de autocompletado o explicación de código Rust en un modelo pequeño, aunque no hay evidencia publicada de ello.
- **Educación e investigación académica:** el proyecto documenta de forma transparente el entrenamiento desde cero en una sola GPU, lo que lo convierte en material didáctico replicable para entrenar modelos pequeños.
- **Experimentos con memoria n-gram externa:** la arquitectura separa 300M valores de memoria para secuencias cortas, un diseño poco común que puede interesar a quien investiga alternativas a la atención pura en modelos de ~0,5B.
- **Validación de seguridad y sesgos lingüísticos:** serviría como sujeto de pruebas para medir sesgos y alucinaciones en modelos muy pequeños, una vez publicados los pesos.

## Benchmarks y rendimiento

**SparkV1.2 no tiene resultados de benchmarks propios**, ya que no hay pesos disponibles. Los datos publicados corresponden a cinco modelos de referencia evaluados en 299 pares de preguntas comparables (mismas preguntas en inglés y alemán, prompt zero-shot único, respuesta de una sola letra).

| Modelo | Tarea | Pares | Inglés | Alemán | Brecha (pp) | Intervalo 95% (pp) |
|---|---|---:|---:|---:|---:|---:|
| Qwen2.5-0.5B-Instruct | Global-MMLU | 100 | 50,0% | 31,0% | -19,0 | -30,0 a -8,0 |
| Qwen2.5-0.5B-Instruct | XNLI | 100 | 67,0% | 39,0% | -28,0 | -38,6 a -17,4 |
| Qwen2.5-0.5B-Instruct | PAWS-X | 99 | 70,7% | 47,5% | -23,2 | -38,1 a -8,4 |
| Qwen2.5-0.5B | Global-MMLU | 100 | 46,0% | 29,0% | -17,0 | -29,2 a -4,8 |
| Qwen2.5-0.5B | XNLI | 100 | 68,0% | 37,0% | -31,0 | -43,6 a -18,4 |
| Qwen2.5-0.5B | PAWS-X | 99 | 53,5% | 60,6% | +7,1 | -7,3 a +21,5 |
| Qwen3-0.6B | Global-MMLU | 100 | 46,0% | 44,0% | -2,0 | -14,5 a +10,5 |
| Qwen3-0.6B | XNLI | 100 | 36,0% | 37,0% | +1,0 | -8,8 a +10,8 |
| Qwen3-0.6B | PAWS-X | 99 | 48,5% | 47,5% | -1,0 | -3,0 a +1,0 |
| LFM2-350M | Global-MMLU | 100 | 26,0% | 18,0% | -8,0 | -18,3 a +2,3 |
| LFM2-350M | XNLI | 100 | 41,0% | 39,0% | -2,0 | -10,3 a +6,3 |
| LFM2-350M | PAWS-X | 99 | 56,6% | 42,4% | -14,1 | -27,0 a -1,2 |
| SmolLM2-360M-Instruct | Global-MMLU | 100 | 28,0% | 28,0% | 0,0 | -12,8 a +12,8 |
| SmolLM2-360M-Instruct | XNLI | 100 | 32,0% | 33,0% | +1,0 | -2,4 a +4,4 |
| SmolLM2-360M-Instruct | PAWS-X | 99 | 52,5% | 45,5% | -7,1 | -26,4 a +12,3 |

La brecha se calcula como precisión en alemán menos precisión en inglés, en puntos porcentuales. Los intervalos describen la incertidumbre de muestreo bajo este protocolo y no tienen en cuenta la elección del prompt ni comparaciones múltiples.

## Requisitos de hardware

- **VRAM estimada para inferencia:** no disponible. Con un núcleo de 496,79M parámetros, una inferencia en fp16 requeriría aproximadamente 1 GB de VRAM más la memoria n-gram de 300M valores (tamaño en VRAM no especificado).
- **GPU recomendadas:** el entrenamiento se ejecuta en una NVIDIA RTX 3060, lo que indica que el modelo está diseñado para caber en GPUs de consumo.
- **Cabe en consumer GPU:** sí, presumiblemente en GPUs con al menos 6-8 GB de VRAM según la cuantización, aunque no hay datos confirmados.
- **Opciones de despliegue:** no disponible (sin pesos publicados); el framework de entrenamiento es RustingBrain.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Evaluación bilingüe EN-DE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SparkV1.2-500M | ~497M + 300M memoria n-gram | No disponible | No disponible (en entrenamiento) | No disponible | Pesos no publicados |
| Qwen2.5-0.5B-Instruct | ~0,5B | Hasta 32.768 tokens (según modelo Qwen2.5) | Brecha de -19 a -28 pp | Apache 2.0 | Pesos públicos |
| Qwen3-0.6B | ~0,6B | No disponible | Brecha de -2 a +1 pp | Apache 2.0 | Pesos públicos |
| LFM2-350M | ~350M | No disponible | Brecha de -2 a -14,1 pp | No disponible | Pesos públicos |
| SmolLM2-360M-Instruct | ~360M | No disponible | Brecha de 0 a ±7,1 pp | Apache 2.0 | Pesos públicos |

SparkV1.2 se distingue por incluir memoria n-gram separada y por un objetivo explícito de paridad bilingüe EN-DE; no hay comparativa de rendimiento directa al no existir resultados propios.

## Limitaciones y advertencias

- **Sin pesos publicados:** el repositorio está vacío (0,0 GB); el modelo no se puede descargar ni evaluar.
- **Licencia no especificada:** no se puede determinar si se permite uso comercial.
- **Modelo base:** no hay variante instruct ni plantilla de chat, así que no está pensado para uso conversacional directo.
- **Cobertura limitada de idiomas:** solo inglés y alemán, sin soporte experimental documentado para español u otros.
- **Comparativa de pérdidas entre fuentes no concluyente:** la propia model card advierte que una pérdida menor en alemán no necesariamente indica mejor comprensión en alemán, porque la tokenización y dificultad difieren entre fuentes.
- **Piloto de evaluación pequeño:** 299 pares de preguntas con intervalos de confianza amplios (hasta ±13 pp), por lo que cualquier comparación es preliminar.
- **Sensibilidad al orden de respuestas:** el autor documenta que en Qwen2.5-0.5B-Instruct el sesgo cambia 30 pp según la plantilla de chat, un caveat relevante para cualquier evaluación.
- **No se documenta ningún dato de alucinación, sesgos ni seguridad.**

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rusting-studio/SparkV1.2-500M
- Resultados y predicciones (JSON): https://huggingface.co/rusting-studio/SparkV1.2-500M/resolve/main/benchmarks.json
- Framework de entrenamiento RustingBrain: https://github.com/RustingStudio/RustingBrain
- Dataset Global-MMLU: https://huggingface.co/datasets/CohereLabs/Global-MMLU
- Paper XNLI: https://aclanthology.org/D18-1269/
- Paper PAWS-X: https://aclanthology.org/D19-1382/
- Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- LFM2-350M: https://huggingface.co/LiquidAI/LFM2-350M
- SmolLM2-360M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
