# SLM-Records/CodeSoft__sorbet-v2-25m

## Resumen

Sorbet v2 25M es un modelo de lenguaje causal de 25,2 millones de parámetros desarrollado por SLM-Records (publicado bajo el espacio CodeSoft), con arquitectura Qwen2 estándar y decodificador tipo transformer. Se trata de un modelo muy pequeño orientado a experimentación con modelos de lenguaje de escala reducida y a su ejecución en hardware de consumo e incluso CPU.

El modelo parte del checkpoint Sorbet-25M (warm start) y se continúa entrenando en dos fases adicionales (cpt2 y v2-final) sobre mezclas que combinan FineWeb-HQ, DCLM-baseline, FineMath e InfiWebMath, hasta completar unos 2.500 millones de tokens adicionales de entrenamiento. La versión v2 mantiene intacta la arquitectura de Qwen2 para garantizar compatibilidad nativa con `transformers` y `llama.cpp` sin código personalizado.

Su relevancia radica en que demuestra el efecto de etapas de preentrenamiento continuado con datos filtrados de alta calidad y mayor proporción matemática sobre un presupuesto de cómputo mínimo, con una licencia Apache-2.0 permisiva y un vocabulario propio de 8.192 tokens que reduce el tamaño de las matrices de embeddings.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Qwen2 (GQA, RoPE, SwiGLU), sin código personalizado |
| Parametros totales | 25.185.920 (aproximadamente 87% no-embedding) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | bf16 nativo; compatible con cuantizaciones GGUF en `llama.cpp` (no se detallan niveles concretos) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors y GGUF |

Detalles adicionales de arquitectura: 14 capas, dimensión oculta de 384, atención con 6 cabezas y 2 cabezas KV (GQA), RoPE con theta de 100k, FFN de 1.024 con SwiGLU y vocabulario de 8.192 tokens con BPE byte-level propio y embeddings atados.

## Arquitectura y entrenamiento

La arquitectura es idéntica a la de Sorbet-25M: un transformer decoder-only de Qwen2 con 14 capas, hidden size de 384, GQA con 6 cabezas de consulta y 2 de clave/valor, RoPE con theta=100k, FFN SwiGLU de 1.024 y embeddings atados a un vocabulario de 8.192 tokens BPE byte-level. Al no incluir rutas de código personalizadas, el checkpoint es compatible de forma nativa con `transformers` y con `llama.cpp`.

El entrenamiento continúa el checkpoint v1 en dos tramos. El primero (cpt2) consume 0,8 mil millones de tokens con mezcla 70% fineweb-edu, 10% infiwebmath y 20% DCLM-baseline, con schedule cosine y AdamW de 8 bits. El segundo (v2-final) consume 1,7 mil millones de tokens con mezcla 65% FineWeb-HQ, 20% DCLM-baseline y 15% FineMath-4+, con pico de learning rate 1e-4 en cosine y AdamW en fp32. El procesamiento de secuencias se realiza con block-shuffled a 131.072 tokens por paso. No se menciona uso de RLHF, DPO ni fine-tuning por instrucciones.

## Capacidades

- Generación de texto autoregresiva en inglés con contexto de hasta 4.096 tokens.
- Razonamiento aritmético básico (ArithMark-3.0 con 32,90% de acc frente a 25% aleatorio, el mejor resultado relativo del modelo).
- Sensibilidad leve a tareas de sentido común y comprensión lectora de opción múltiple (HellaSwag 26,55%, ARC-easy 30,30%, PIQA 54,52%).
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales (modo pensamiento, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre preentrenamiento de modelos pequeños: permite reproducir el efecto de mezclas de datos filtrados (FineWeb-HQ, DCLM, FineMath) sobre checkpoints de 25M, comparando el baseline Sorbet-25M con v2-final bajo un presupuesto de cómputo mínimo.
- Experimentación educativa con `transformers`: el modelo cabe en cualquier entorno con 0,2 GB de espacio y permite estudiar tokenización BPE, generación autoregresiva y evaluación con `lm-evaluation-harness`.
- Evaluación rápida de infraestructuras de serving: al ser compatible con `llama.cpp` y con text-generation-inference, sirve para validar pipelines de despliegue en GGUF y comprobar formatos de pesos con safetensors antes de escalar a modelos mayores.
- Prototipado de tareas de generación corta y dominio restringido: puede usarse como prueba de concepto para completar textos o generar continuaciones en inglés con prompts muy guiados, aunque con calidad baja.
- Benchmarking comparativo de kernels y cuantizaciones: al ocupar tan poco espacio en VRAM, permite medir diferencias de latencia entre cuantizaciones GGUF y bf16 sin saturar la GPU.
- Generación de datos sintéticos a pequeña escala para investigación: útil para experimentar con pipelines de destilación o filtrado sobre texto en inglés, siempre con validación posterior.

## Benchmarks y rendimiento

Resultados zero-shot obtenidos con `lm-evaluation-harness`, en bf16 y con configuración idéntica entre checkpoints:

| Tarea | n | Aleatorio | acc | acc_norm |
|---|---|---|---|---|
| HellaSwag | 10.042 | 25% | 26,55 ±0,44 | 26,63 ±0,44 |
| ARC-easy | 2.376 | ~25% | 30,30 ±0,94 | 29,92 ±0,94 |
| ARC-challenge | 1.172 | ~25% | 18,60 ±1,14 | 22,44 ±1,22 |
| PIQA | 1.838 | 50% | 54,52 ±1,16 | 53,32 ±1,16 |
| ArithMark-3.0 | 1.000 | 25% | 32,90 ±1,48 | 33,00 ±1,49 |

Notas del autor: todas las puntuaciones están al nivel del baseline Sorbet-25M o por encima dentro del margen de error; ArithMark-3.0 es el mejor resultado relativo (+8 puntos sobre aleatorio) coherente con el peso de matemáticas en la mezcla; ARC-challenge tiene sesgo de longitud en la precisión sin normalizar, por lo que acc_norm es la métrica relevante.

## Requisitos de hardware

- VRAM estimada: aproximadamente 50 MB en bf16 solo para los pesos (25M parámetros) y alrededor de 100 MB en fp32. Las cuantizaciones GGUF de 4 u 8 bits reducen aún más el consumo.
- GPU recomendadas: cualquier GPU moderna, incluso de gama de entrada; no requiere A100, H100 ni RTX 4090 para funcionar.
- Cabe con holgura en GPUs de consumo (GTX 1050 Ti, RTX 3060 y superiores) y también en CPU mediante `llama.cpp`.
- Opciones de despliegue: `transformers`, `llama.cpp`, text-generation-inference y endpoints compatibles según los tags del repositorio. Ollama no está confirmado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

La información disponible no incluye comparativas con otros modelos de 25M publicados. Como referencia del propio autor, el modelo supera o iguala a Sorbet-25M (checkpoint v1), que presenta la misma arquitectura, contexto de 4.096 y licencia Apache-2.0. No se han publicado comparativas con modelos de terceros de escala equivalente.

## Limitaciones y advertencias

- Conocimiento del mundo muy superficial y rendimiento bajo en benchmarks intensivos en conocimiento, según reconoce el propio autor.
- Riesgo alto de alucinaciones y de respuestas incoherentes: el modelo apenas supera al azar en la mayoría de tareas de sentido común.
- Solo soporta inglés; no hay datos de rendimiento en castellano ni en otros idiomas.
- Contexto limitado a 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Fuerte sesgo de longitud en la puntuación sin normalizar de tareas de opción múltiple (caída por debajo del azar en ARC-challenge).
- No tiene fine-tuning por instrucciones ni de seguridad documentado (sin RLHF/DPO), por lo que no debe considerarse un asistente conversacional listo para producción.
- Licencia Apache-2.0, permisiva para uso comercial, pero la calidad real limita la aplicación en escenarios de usuario final.
- No hay uso de tool calling ni agentes; integraciones de ese tipo no están soportadas.

## Enlaces

- [Hugging Face: SLM-Records/CodeSoft__sorbet-v2-25m](https://huggingface.co/SLM-Records/CodeSoft__sorbet-v2-25m)
- Dataset [epfml/FineWeb-HQ](https://huggingface.co/datasets/epfml/FineWeb-HQ)
- Dataset [HuggingFaceTB/finemath](https://huggingface.co/datasets/HuggingFaceTB/finemath)
- Dataset [mlfoundations/dclm-baseline-1.0-parquet](https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0-parquet)
- Benchmark [AxiomicLabs/Arithmark-3.0](https://huggingface.co/datasets/AxiomicLabs/Arithmark-3.0)
- Visualización de arquitectura [hfviewer](https://hfviewer.com/CodeSoft/sorbet-v2-25m)
