# Xerv-AI/CircFlash-iPC

## Resumen

Torus es un modelo de lenguaje causal de 128,6 millones de parámetros desarrollado por Xerv-AI, entrenado con Incremental Predictive Coding (iPC), una alternativa biológicamente inspirada a la retropropagación global extremo a extremo. Combina recurrencia circular con pesos atados, FlashAttention con máscara causal, salida temprana condicionada por confianza y aprendizaje continuo en línea mediante el paso `ipc_step`. La arquitectura consta de 6 bloques Transformer únicos que se reutilizan en 2 bucles, dando 12 capas efectivas, con una dimensión oculta de 1024 y una ventana de contexto de 512 tokens.

El modelo se presenta como una prueba de concepto de investigación más que como un modelo de producción: su objetivo es demostrar que las reglas de aprendizaje locales por bloque pueden aproximarse al rendimiento de la retropropagación estándar con menor huella de memoria. Todo el entrenamiento y las evaluaciones se ejecutaron en una única GPU AMD Instinct MI300X VF (196,3 GB de HBM3) con PyTorch 2.13.0+rocm7.1 en bfloat16, midiendo el consumo energético real desde el socket.

Es relevante ahora porque documenta de forma transparente el proceso de ablación (versiones V1 a V4), incluye registros JSON sin procesar y reconoce explícitamente cuándo su regla local degenera en retropropagación por bloques. Está publicado bajo licencia Apache 2.0 y solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con recurrencia circular (6 bloques únicos en 2 bucles, 12 capas efectivas), RMSNorm pre-norm, RoPE, SwiGLU, FlashAttention con `is_causal=True` |
| Parametros totales | 128.607.232 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

El backbone está formado por 6 bloques Transformer únicos que se ejecutan dos veces en secuencia, con compuertas residuales aprendidas por bucle y por bloque (`loop_gates[n_loops, n_unique, d_model]`). Cada bloque usa RMSNorm con `eps = 1e-6`, RoPE con `theta = 10000`, atención Flash SDPA causal y FFN SwiGLU con `d_ff = 2816`. La dimensión oculta es 1024 con 16 cabezas de atención de dimensión 64, y el tokenizador es tiktoken (variante gpt2) con vocabulario de 50.257 tokens ampliado a 50.304 por alineación con tensor cores, con cabeza LM atada a los embeddings. La salida temprana se activa cuando la probabilidad máxima supera un umbral tau, devolviendo el resultado tras el primer bucle de 6 capas.

El entrenamiento usa Incremental Predictive Coding: cada bloque recibe un estado de actividad separado del grafo (`detach`) y se actualiza con errores de predicción locales amortiguados (`gamma_x` entre 0,85 y 0,90), sin grafo de autograd entre capas. Los datos provienen de `HuggingFaceFW/fineweb-edu` (muestra sample-10BT) y `yahma/alpaca-cleaned` para el pulido SFT, con un total de 1.050 millones de tokens en la fase de escalado. La model card reconoce que con `gamma_x = 1.0` y una sola pasada la regla se reduce matemáticamente a retropropagación por bloques, por lo que se excluyó como victoria de iPC. La ablación documenta cuatro versiones: V1 (perplejidad de validación 2116,01), V2 (273,44), V3 (145,39) y V4 con iPC local verdadera (162,08), esta última con un 24,6 % menos de VRAM (19,91 GB frente a 26,41 GB) pero un 18 % más lenta (2,19 kJ por millón de tokens).

## Capacidades

- Generación de texto causal en inglés con ventana de 512 tokens.
- Salida temprana condicionada por confianza: puede responder tras 6 capas efectivas cuando la probabilidad máxima supera el umbral, reduciendo coste de inferencia.
- Aprendizaje continuo en línea mediante `ipc_step`, que permite ajustar el modelo con nuevos datos sin reiniciar el entrenamiento completo.
- Razonamiento de un solo paso y continuación de texto; no se documentan capacidades de razonamiento multi-paso ni modo thinking.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes.
- Capacidades multilingües limitadas al inglés.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Investigación en reglas de aprendizaje local: el modelo sirve como banco de pruebas reproducible para comparar iPC con retropropagación por bloques, gracias a los registros JSON incluidos en `results/` y a las cuatro versiones de ablación documentadas.
- Experimentos de eficiencia energética: al medir vatios reales desde el socket en una MI300X, permite evaluar el coste energético por millón de tokens de la salida temprana frente a la inferencia completa.
- Aprendizaje continuo en dominios acotados: `ipc_step` permite adaptar el modelo a un corpus nuevo (por ejemplo, documentación interna en inglés) sin reentrenar desde cero, útil en entornos con recursos limitados.
- Generación de texto de bajo coste en inglés: con 128,6 M de parámetros y salida temprana, encaja en tareas de continuación de texto o resumen corto donde la latencia importa más que la calidad punta.
- Educación y divulgación: la arquitectura circular con compuertas por bucle y la formulación matemática explícita lo hacen adecuado para explicar predictive coding en cursos o talleres.
- Prototipado en hardware AMD: al estar validado en ROCm 7.1 y gfx942, sirve para probar pipelines de PyTorch en GPUs Instinct sin depender de CUDA.
- Evaluación de salida temprana: permite medir empíricamente cuántas muestras se resuelven en el primer bucle y cuánta calidad se pierde al bajar el umbral tau.

## Benchmarks y rendimiento

La model card proporciona perplejidad de validación sobre `fineweb-edu` (sample-10BT) para las distintas variantes de entrenamiento, no benchmarks estándar como MMLU o HumanEval.

| Variante | Perplejidad de validación | VRAM | Notas |
|---|---|---|---|
| `ipc_v1` | 2116,01 | 19,92 GB | Error de escala 1/(B*T) entre CE y MSE local |
| `ipc_v2` | 273,44 | no disponible | Normalización corregida, skip-error desalineado |
| `ipc_v3` | 145,39 | no disponible | Equivale a retropropagación por bloques con `gamma_x = 1.0` |
| `ipc_v4_true_local` | 162,08 | 19,91 GB | iPC local verdadera, 18 % más lenta (2,19 kJ/1M tok) |
| `alt_sparse_ipc` | 1307,58 | no disponible | Fallo al saltar la mitad de bloques inferiores |
| Transformer de referencia | 4,9794 | 26,41 GB | Coincidencia a 4 decimales con `ipc_v3` |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en bfloat16 ocupa aproximadamente 0,5 GB (tamaño del repositorio), por lo que cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: AMD Instinct MI300X VF (196,3 GB HBM3, 304 CUs, gfx942) es el hardware de referencia validado; cualquier GPU NVIDIA con soporte CUDA debería funcionar al ser PyTorch estándar, aunque no está validado en la model card.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o equivalentes; el cuello de botella no es la memoria sino la ventana de contexto de 512 tokens.
- Opciones de despliegue: PyTorch nativo con ROCm 7.1 o CUDA; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y la arquitectura circular con compuertas por bucle probablemente requiera código personalizado.
- Latencia y throughput: no se publican valores absolutos de tokens por segundo; solo se reporta el coste energético de 2,19 kJ por millón de tokens para la variante iPC local verdadera.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Torus (Xerv-AI/CircFlash-iPC) | 128,6 M | 512 | Apache 2.0 | Recurrencia circular + predictive coding + salida temprana |
| GPT-2 small | 124 M | 1024 | MIT | Transformer causal estándar |
| Pythia-160M | 160 M | 2048 | Apache 2.0 | Transformer causal con suite de interpretabilidad |
| SmolLM-135M | 135 M | 2048 | Apache 2.0 | Transformer causal entrenado en datos curados |

La comparación directa de rendimiento no es posible porque Torus solo publica perplejidad sobre fineweb-edu y los modelos alternativos no reportan esa métrica en las mismas condiciones. En términos de contexto, Torus queda por debajo (512 frente a 1024-2048 tokens) y en madurez de ecosistema también, al no tener integraciones con runtimes de inferencia populares.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Ventana de contexto muy corta (512 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Modelo de investigación con 130 descargas y 0 likes; no hay evidencia de uso en producción ni validación externa.
- La propia model card reconoce que con `gamma_x = 1.0` la regla iPC degenera en retropropagación por bloques, lo que limita la novedad teórica del enfoque.
- Riesgo de alucinación alto por tamaño reducido y datos de entrenamiento limitados (1,05 B de tokens en la fase de escalado).
- La salida temprana puede degradar la calidad si el umbral tau se ajusta de forma agresiva; no se documentan curvas de calidad frente a tau.
- No se documentan sesgos específicos, pero al entrenar sobre fineweb-edu y alpaca-cleaned hereda los sesgos de esos corpus.
- La arquitectura circular con compuertas por bucle no es compatible con runtimes estándar como vLLM o llama.cpp sin adaptación.
- Licencia Apache 2.0 permite uso comercial, pero la falta de benchmarks estándar y de validación externa desaconseja su uso en producción sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xerv-AI/CircFlash-iPC
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset de SFT: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Registros de resultados: https://huggingface.co/Xerv-AI/CircFlash-iPC/tree/main/results
- Banner del modelo: https://huggingface.co/Xerv-AI/CircFlash-iPC/blob/main/charts/torus_01_banner.jpg
