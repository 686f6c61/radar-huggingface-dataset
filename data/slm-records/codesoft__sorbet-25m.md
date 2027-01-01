# SLM-Records/CodeSoft__sorbet-25m

## Resumen

Sorbet-25M es un modelo de lenguaje de tipo decoder-only con arquitectura Qwen2 y aproximadamente 25 millones de parámetros, desarrollado por CodeSoft y alojado en la colección SLM-Records. Se trata de un modelo entrenado desde cero, no un ajuste fino de un modelo mayor, con un objetivo claro: servir como referencia reproducible de entrenamiento de un SLM (small language model) en menos de 4 horas sobre una única GPU de consumo RTX 5060 Ti de 16 GB. Resuelve el problema de disponer de una base pequeña, rápida y de licencia permisiva para experimentar con pipelines de entrenamiento, tokenización y evaluación sin grandes presupuestos de cómputo.

El modelo emplea una arquitectura transformer estándar con atención de consultas agrupadas (GQA), RoPE con theta de 100.000, FFN SwiGLU y una ventana de contexto de 4.096 tokens. Su vocabulario es un BPE byte-level personalizado de 8.192 tokens con embeddings atados. Los pesos están en bf16 y el repositorio ocupa 0,1 GB, lo que permite cargarlo en cualquier GPU consumer actual e incluso en CPU para pruebas de integración.

Es relevante ahora porque demuestra que un ciclo completo de preentrenamiento (datos curados, configuración de optimizador, evaluación en tareas estándar) cabe en una tarde y en hardware asequible, y porque publica resultados de benchmarks junto con el modelo, algo poco habitual en modelos de este tamaño. Aun así, sus capacidades lingüísticas son muy limitadas y debe entenderse como una pieza de investigación y docencia, no como un asistente de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Qwen2 (GQA + SwiGLU + RoPE) |
| Parametros totales | 25.185.920 (~87 % no pertenecientes a embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible en la model card (pesos publicados en bf16; admite cuantización posterior a GGUF/8-bit por ser transformers estándar) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16) |

Detalles adicionales de arquitectura: 14 capas, dimensión oculta 384, 6 cabezas de atención y 2 cabezas KV, dimensión de FFN 1.024, vocabulario de 8.192 tokens con BPE byte-level y embeddings atados.

## Arquitectura y entrenamiento

El modelo es un transformer denso decoder-only con atención GQA (6 cabezas de consulta, 2 de clave/valor), lo que reduce el coste de memoria de la caché KV frente a la atención multi-cabeza estándar. Usa RoPE con theta de 100.000, FFN con activación SwiGLU de 1.024 unidades y 14 capas de dimensión 384. El vocabulario es un BPE byte-level entrenado específicamente para este modelo, de 8.192 tokens, con los embeddings de entrada y salida atados, lo que ahorra parámetros y explica que aproximadamente el 87 % de los pesos no sean de embedding.

El entrenamiento se realizó desde cero con una mezcla ponderada de 0,8 mil millones de tokens: 70 % de fineweb-edu, 20 % de DCLM-baseline y 10 % de infiwebmath (etiquetado en el Hub como `HuggingFaceTB/finemath`). Los datos se procesaron con *block-shuffling*. Se ejecutaron aproximadamente 3.000 pasos a 262.144 tokens por paso, con programación de learning rate coseno y AdamW de 8 bits, todo en bf16 sobre una RTX 5060 Ti de 16 GB en menos de 4 horas. No se indica en la información disponible si hubo fases posteriores de ajuste (SFT, RLHF o DPO).

## Capacidades

- Generación de texto autoregresiva en inglés, con contexto de hasta 4.096 tokens.
- Razonamiento aritmético elemental: ArithMark-3.0 es la tarea con mejor resultado relativo (+7,9 puntos sobre el azar), coherente con el 10 % de datos matemáticos en la mezcla.
- Comprensión lectora y sentido común muy básicos (HellaSwag, ARC, PIQA) ligeramente por encima del azar.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Sin capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think).
- Multilingüismo: solo inglés; no hay datos de otros idiomas.

## Casos de uso

- Docencia y formación en preentrenamiento: el modelo sirve como ejemplo completo y reproducible de un pipeline de entrenamiento desde cero (tokenizador, mezcla de datos, optimizador, evaluación) en una sola GPU consumer. Su coste de ejecución permite repetir el experimento en clase.
- Investigación en eficiencia de datos: con 0,8B tokens y 25M parámetros, es una base controlada para estudiar cómo cambia el rendimiento al variar la proporción de fineweb-edu frente a DCLM y datos matemáticos.
- Banco de pruebas de tokenizadores: al usar un BPE byte-level propio de 8.192 tokens, permite medir el impacto del tamaño de vocabulario en modelos de menos de 100M parámetros.
- Integración y pruebas de infraestructura de inferencia: sus pesos de 0,1 GB y su formato transformers estándar lo hacen apto para validar despliegues con vLLM, TGI (etiqueta `text-generation-inference`), Ollama o llama.cpp antes de pasar a modelos mayores.
- Generación de texto corto y acotado en entornos con restricciones de hardware: por ejemplo, completar plantillas o producir continuaciones de 64 a 128 tokens en CPU o en GPU de gama baja donde un modelo de 1B no cabe.
- Evaluación de sesgos y de comportamiento estadístico: al ser un modelo de 25M entrenado con una mezcla conocida, sirve para estudiar sesgos de corpus y calibración de puntuaciones en modelos pequeños, incluido el sesgo de longitud detectado en ARC-challenge.
- Prototipado de evaluaciones: permite ejecutar harness como lm-evaluation-harness con tiempos de ejecución de segundos a minutos, útil para probar nuevas métricas antes de escalar.

## Benchmarks y rendimiento

Resultados publicados en la model card (precisión con intervalo de confianza):

| Tarea | n | Azar | acc | acc_norm |
|---|---|---|---|---|
| HellaSwag | 10.042 | 25 % | 26,52 ±0,44 | 26,12 ±0,44 |
| ARC-easy | 2.376 | ~25 % | 29,50 ±0,94 | 29,59 ±0,94 |
| ARC-challenge | 1.172 | ~25 % | 17,66 ±1,11 | 22,95 ±1,23 |
| PIQA | 1.838 | 50 % | 54,46 ±1,16 | 53,43 ±1,16 |
| ArithMark-3.0 | 1.000 | 25 % | 32,70 ±1,48 | 32,90 ±1,48 |

Notas del autor: ArithMark-3.0 (`AxiomicLabs/Arithmark-3.0`) es el mejor resultado relativo (+7,9 puntos sobre el azar). En ARC-challenge la precisión bruta queda por debajo del azar por un sesgo de longitud en las puntuaciones sin normalizar; la métrica relevante ahí es `acc_norm`. No se publican resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, unos 50 MB de pesos más la caché KV para 4.096 tokens; con una ventana completa y lotes pequeños, el consumo total se mantiene por debajo de 1 GB en GPU. En CPU, el modelo cabe en memoria RAM de cualquier equipo actual.
- GPU recomendadas: cualquier GPU con soporte bf16 (Ampere o posterior: RTX 30/40/50, A100, H100). También funciona en GPUs más antiguas mediante fp16 o en CPU.
- Cabe holgadamente en GPU consumer: sí, en cualquier RTX, incluso las de gama de entrada, y en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (uso mostrado en la model card), text-generation-inference (etiqueta oficial), endpoints compatibles de Hugging Face, además de vLLM, llama.cpp u Ollama previa conversión a GGUF, ya que la arquitectura Qwen2 está soportada en esas herramientas.
- Latencia y throughput: no se han publicado datos concretos. Cualitativamente, el entrenamiento completo (3.000 pasos de 262.144 tokens) se realizó en menos de 4 horas en una sola RTX 5060 Ti, lo que da una idea del orden de magnitud del coste de cómputo por token tanto en entrenamiento como en inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Benchmarks publicados | Disponibilidad |
|---|---|---|---|---|---|
| Sorbet-25M | 25,2M | 4.096 | Apache-2.0 | HellaSwag 26,1 (acc_norm), PIQA 53,4 | Hugging Face, transformers |
| SmolLM-135M (HuggingFace) | 135M | 2.048 | Apache-2.0 | No incluidos en esta comparativa | Hugging Face |
| Qwen2.5-0.5B | 494M | 32.768 | Apache-2.0 | No incluidos en esta comparativa | Hugging Face |
| Pythia-70M (EleutherAI) | 70M | 2.048 | Apache-2.0 | No incluidos en esta comparativa | Hugging Face |

No se publican en la información disponible resultados de benchmarks de los modelos alternativos, por lo que la comparación cuantitativa de rendimiento queda como no disponible. La diferencia clave de Sorbet-25M frente a las alternativas es su tamaño (el menor de la lista), su vocabulario reducido de 8.192 tokens y el coste de entrenamiento documentado (menos de 4 h en una sola GPU consumer).

## Limitaciones y advertencias

- Conocimiento del mundo muy superficial y rendimiento débil en tareas de conocimiento, según reconoce el propio autor.
- Todos los benchmarks están cerca del azar: HellaSwag 26,1, ARC-easy 29,5, PIQA 54,5, ArithMark-3.0 32,9. No es adecuado para tareas de razonamiento complejo ni para generación fiable.
- Riesgo alto de alucinación y de texto incoherente en secuencias largas, derivado del presupuesto de entrenamiento (0,8B tokens para 25M parámetros).
- Sesgo de longitud en las puntuaciones no normalizadas (documentado en ARC-challenge, donde la precisión bruta cae por debajo del azar). Cualquier evaluación debe usar `acc_norm`.
- Sesgos de corpus heredados de fineweb-edu, DCLM y finemath; no se ha documentado ninguna fase de alineación o mitigación de sesgos.
- Solo inglés; no hay evidencia de capacidades multilingües.
- Contexto limitado a 4.096 tokens, insuficiente para documentos largos o conversaciones de muchos turnos.
- Licencia Apache-2.0, permisiva para uso comercial, pero el modelo no está destinado a producción: no hay garantías de calidad ni de seguridad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor indica `CodeSoft` en el código de ejemplo mientras el ID del Hub es `SLM-Records/CodeSoft__sorbet-25m`; conviene verificar la ruta correcta antes de cargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/CodeSoft__sorbet-25m
- Visor de arquitectura (model card): https://hfviewer.com/CodeSoft/sorbet-25m
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset DCLM-baseline: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0-parquet
- Benchmark ArithMark-3.0: https://huggingface.co/datasets/AxiomicLabs/Arithmark-3.0
