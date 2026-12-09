# rwkv-rs/qwen2rwkv

## Resumen

Qwen2RWKV es una conversión arquitectónica del modelo Qwen/Qwen3.5-2B a una variante híbrida de tiempo lineal, desarrollada por el proyecto rwkv-rs mediante la herramienta any2rwkv. El objetivo no es reentrenar el modelo, sino sustituir las seis capas de atención completa GQA por capas TimeMix que combinan una ventana de atención local acotada (Bounded-SWA con W=1024 y Attention Sink de 4) con un mecanismo RWKV-7 de campo lejano, preservando intactas las 18 capas nativas Gated DeltaNet, los 24 MLP, los RMSNorm y el lm_head.

El resultado es un modelo de 1.914.732.448 parámetros que pasa de una complejidad O(n) en memoria de caché KV a O(1) de estado constante por secuencia, eliminando el crecimiento ilimitado de la KV-cache en las 24 capas. Según el autor, esto reduce el consumo de memoria a un búfer circular SWA de 12 MB más un estado RWKV-7 fijo, frente a los aproximadamente 3,1 GB de KV-cache de atención completa a 262K de contexto.

Es relevante porque demuestra que es posible convertir un transformer híbrido moderno a una arquitectura de estado recurrente manteniendo la precisión: el autor reporta una caída relativa inferior al 5% en seis benchmarks estándar y una mejora de la media macro de 51,54% a 52,25%. El modelo se publica con licencia Apache 2.0 y pesos en safetensors, aunque requiere código de modelado específico (transformers-rwkv / FlashRWKV2) para su carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 18 capas Gated DeltaNet (linear attention) + 6 capas RWKV-7 TimeMix con Bounded-SWA (W=1024, Sink=4) y AGQA Pre-RoPE (rank=64, SiLU) |
| Parametros totales | 1.914.732.448 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 262K según el autor (evaluado a 4096 en conversión); ventana local SWA de 1024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers; requiere `Qwen35RWKVForCausalLM`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B (24 capas, hidden_size=2048) y aplica una cirugía arquitectónica en tres etapas (step1_3, aligned-4096-far y aligned-4096-polish) ejecutada en 8× NVIDIA RTX PRO 6000 en 13 minutos y 11 segundos. Las capas 3, 7, 11, 15, 19 y 23, originalmente de atención completa GQA, se reemplazan por capas TimeMix que combinan un frontend de atención local acotada (Bounded-SWA con ventana de 1024, Attention Sink de 4, QK-Norm y RoPE) con una expansión de K/V de campo lejano mediante AGQA original de AWS en Pre-RoPE, con rango 64 y activación SiLU, inicializada a cero en W2.

Las 18 capas Gated DeltaNet restantes, los 24 MLP (Cmix), los RMSNorm del decodificador, los embeddings y el lm_head se mantienen congelados bit a bit, sin adaptadores LoRA. La política de precisión mixta usa proyecciones en BF16 y controles RWKV, normas, AGQA y los parámetros A_log/norm.weight de GDN en FP32. La conversión se guía por una pérdida KL global frente al modelo original: val_kl baja de 0,1220 en la etapa 1 a 0,0633 tras el pulido, con Recall@1024 de 1,00 en las seis capas convertidas.

## Capacidades

- Generación de texto conversacional con plantilla de chat y modo no-thinking (`enable_thinking=False`).
- Razonamiento matemático y resolución de problemas (evaluado en GSM8K y MATH-500).
- Generación de código (evaluado en HumanEval y MBPP).
- Conocimiento general y de nivel universitario (MMLU y MMLU-Pro).
- Inferencia de tiempo lineal con estado constante: uso de caché con `use_cache=True` sin crecimiento de KV-cache en las capas convertidas.
- Capacidades multilingües: no documentadas explícitamente en la información disponible.
- Tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Inferencia de contexto muy largo con memoria acotada: el estado constante por secuencia permite servir conversaciones de hasta 262K tokens sin que la KV-cache crezca de forma ilimitada, lo que resulta adecuado para resúmenes de documentos extensos y análisis de repositorios completos.
- Despliegue en hardware con VRAM limitada: al eliminar la KV-cache de atención completa (aproximadamente 3,1 GB a 262K), el modelo encaja mejor en GPUs de gama media para tareas de generación de texto.
- Evaluación de arquitecturas lineales en investigación: sirve como banco de pruebas para comparar transformers híbridos frente a variantes RWKV-7 con los mismos pesos congelados y métricas reproducibles con lm-eval 0.4.13.
- Generación de código asistida: con un pass@1 de 53,05% en HumanEval, puede integrarse en asistentes de autocompletado o revisión de código en entornos de desarrollo.
- Razonamiento matemático educativo: con 68,61% en GSM8K y 58,00% en MATH-500, es útil para tutores automáticos de problemas de nivel escolar y competición.
- Procesamiento por lotes de documentos largos: el estado O(1) por secuencia reduce la presión de memoria en servidores que atienden muchas peticiones concurrentes con contextos grandes.
- Prototipado de chat multi-turno: la plantilla de chat nativa y el modo no-thinking permiten construir asistentes conversacionales ligeros sin infraestructura de atención cuadrática.

## Benchmarks y rendimiento

Evaluación con lm-eval 0.4.13 sobre 28.557 preguntas, comparando el modelo base Qwen3.5-2B con la conversión:

| Benchmark | Métrica | Preguntas | Qwen3.5-2B | Qwen2RWKV | Delta (pp) |
|---|---|---:|---:|---:|---:|
| MMLU | acc | 14.042 | 59,33% | 59,23% | -0,10 |
| MMLU-Pro | acc | 12.032 | 31,30% | 31,23% | -0,07 |
| GSM8K | exact_match | 1.319 | 68,69% | 68,61% | -0,08 |
| MATH-500 | math_verify | 500 | 60,20% | 58,00% | -2,20 |
| HumanEval | pass@1 | 164 | 46,95% | 53,05% | +6,10 |
| MBPP | pass@1 | 500 | 42,80% | 43,40% | +0,60 |
| Media macro | — | 28.557 | 51,54% | 52,25% | +0,71 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 3,9 GB en safetensors; en BF16 los 1.914 millones de parámetros requieren aproximadamente 3,8 GB de pesos, más estado RWKV-7 fijo y búfer SWA de 12 MB por secuencia.
- GPU recomendadas: el autor reporta la conversión en 8× NVIDIA RTX PRO 6000; para inferencia se puede usar una GPU única con al menos 8-12 GB de VRAM en BF16.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090, RTX 4090 y GPUs con 12 GB o más, aunque no se documentan pruebas oficiales.
- Opciones de despliegue: requiere `transformers-rwkv` y FlashRWKV2 vía any2rwkv; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo publica el tiempo de conversión (791 s en 8 GPUs), no métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2RWKV (este) | 1.914 M | Hasta 262K (según autor) | Apache 2.0 | Hugging Face, requiere código propio | Conversión híbrida GDN + RWKV-7 |
| Qwen/Qwen3.5-2B | 2B (aprox.) | No disponible en la información | No disponible en la información | Hugging Face | Modelo base original con atención GQA completa |
| Alternativas RWKV-7 de tamaño similar | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información |

## Limitaciones y advertencias

- El modelo requiere código de modelado específico (`Qwen35RWKVForCausalLM` de any2rwkv) y no funciona con transformers estándar sin ese import.
- La evaluación se realizó en modo no-thinking; el comportamiento con thinking mode no está documentado.
- Caída de precisión en MATH-500 del 3,65% relativo (-2,20 pp), la mayor regresión entre los benchmarks reportados.
- Los resultados de benchmarks los publica el propio autor; no hay validación independiente en la información disponible.
- Idiomas soportados no documentados: el comportamiento multilingüe heredado de Qwen3.5-2B no está verificado.
- No se documentan cuantizaciones (GGUF, AWQ, GPTQ) ni soporte en motores de inferencia habituales, lo que limita el despliegue en producción.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria.
- Licencia Apache 2.0 permite uso comercial, pero la procedencia del modelo base debe verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/rwkv-rs/qwen2rwkv
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio any2rwkv: https://github.com/rwkv-rs/any2rwkv
- Informe de conversión: `surgery_report.json` (incluido en el repo)
- Informes de evaluación: `eval_reports/` (incluidos en el repo)
