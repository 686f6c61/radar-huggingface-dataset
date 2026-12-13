# Walkowicz/kairos-phronesis-2.0-maxi

## Resumen

Kairos Phronesis 2.0 Maxi es un ajuste fino (finetune) del modelo base IFM/K2-Horizon-7B, desarrollado por Walkowicz. Se presenta como un motor de decisión multimodal bilingüe (inglés y portugués de Brasil) calibrado, orientado a tareas de decisión estructurada, abstención activa y razonamiento multi-paso. El modelo se distribuye principalmente en formato GGUF para su uso con llama.cpp y Ollama, y cuenta con 8.999.178.240 parámetros reales según los pesos en safetensors, aunque el autor lo etiqueta comercialmente como "9.00B".

La propuesta diferencial del modelo no es el rendimiento en benchmarks generalistas, sino su especialización en "decisiones": incorpora un índice de decisión propio (Decision Index, DI) y un conjunto de evaluaciones denominadas DecisionBench y Gauntlet 2.0, además de técnicas de calibración y abstención activa. Según la model card, integra proyectores multimodales (audio con Whisper-large-v3-turbo y visión con SigLIP2-SO400M) sobre el modelo de texto, y declara una ventana de contexto de 512K tokens.

Es relevante ahora porque propone un enfoque poco habitual: alinear el razonamiento en cadena (chain-of-thought) con la distribución de logits mediante una técnica que el autor denomina CoT-to-logit alignment, combinada con GRPO y RLVR en una etapa de entrenamiento. Está publicado bajo licencia Apache 2.0, lo que facilita su adopción comercial, aunque la información pública disponible sobre metodología y datos de entrenamiento es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de IFM/K2-Horizon-7B), con proyectores multimodales de audio y visión |
| Parametros totales | 8.999.178.240 (etiquetado comercial como 9.00B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 512K tokens (según model card) |
| Tipos de cuantizacion | GGUF con cuantizaciones generadas mediante GPU-imatrix (niveles concretos no disponibles) |
| Idiomas soportados | en, pt (portugués de Brasil) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 59.2 GB); safetensors referenciados en metadatos de parámetros |

## Arquitectura y entrenamiento

El modelo parte de IFM/K2-Horizon-7B, un transformer decoder-only, y se ajusta mediante un pipeline que el autor describe en tres componentes: una alineación CoT-to-logit (etiquetas think) para alinear el razonamiento en cadena con la distribución de logits, una etapa de SFT y una etapa de refuerzo con GRPO y RLVR (Stage 3B). A esto se suma un proceso de calibración orientado a la abstención activa, es decir, a que el modelo reconozca cuándo no debe responder. La model card menciona además un reparto bilingüe equilibrado del 50,0% en inglés y 50,0% en portugués de Brasil, descrito como "zero-leakage".

La multimodalidad se implementa mediante proyectores adjuntos: Whisper-large-v3-turbo (licencia MIT) para audio y SigLIP2-SO400M (licencia Apache-2.0) para visión. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta de los datasets, ni los detalles del proceso de RLHF/DPO más allá de la mención a GRPO/RLVR. Las cuantizaciones GGUF se generaron con GPU-imatrix, un método habitual para preservar calidad en cuantizaciones agresivas.

## Capacidades

- Generación de texto y razonamiento multi-paso, con soporte de etiquetas think para cadena de pensamiento.
- Toma de decisiones estructurada y calibrada, con abstención activa cuando la confianza es baja.
- Capacidades multimodales: entrada de audio (vía Whisper-large-v3-turbo) y de imagen (vía SigLIP2-SO400M).
- Bilingüe inglés y portugués de Brasil, con entrenamiento declarado al 50/50.
- Compatibilidad con endpoints y despliegue en llama.cpp y Ollama (formato GGUF).
- Alineación de razonamiento con logits (CoT-to-logit) para mejorar la coherencia entre el razonamiento interno y la salida final.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte explícito de agentes: no disponible en la información proporcionada.

## Casos de uso

- Sistemas de decisión con abstención: el modelo está calibrado (ECE 0.0663 en el macro de 43 tareas) para indicar cuándo no tiene suficiente información, lo que lo hace adecuado en flujos donde una respuesta errónea es más costosa que no responder.
- Triaje y clasificación multi-etiqueta: su entrenamiento en DecisionBench (43 tareas macro) sugiere uso en pipelines de enrutamiento y clasificación con esquemas estrictos (97,50% de cumplimiento de esquema en Gauntlet 2.0).
- Asistentes bilingües EN/PT-BR: atención al cliente o soporte interno para mercados de habla inglesa y brasileña, aprovechando el reparto equilibrado de idiomas.
- Procesamiento de audio con decisión posterior: transcripción y razonamiento sobre llamadas o notas de voz mediante el proyector Whisper, por ejemplo en verificación de incidencias.
- Análisis de documentos con imagen: extracción y decisión sobre capturas, formularios o tickets usando el proyector SigLIP2.
- Despliegue local con Ollama/llama.cpp: al distribuirse en GGUF, puede ejecutarse en estaciones de trabajo sin infraestructura de GPU dedicada, útil para prototipos y entornos con requisitos de privacidad.
- Evaluación de políticas y reglas de negocio: su enfoque en "decisiones" con esquema estricto encaja en motores de reglas que requieren salidas estructuradas y verificables.

## Benchmarks y rendimiento

Los datos provienen exclusivamente de la model card del autor; no se han contrastado de forma independiente.

| Benchmark | Resultado | Referencia indicada |
|---|---|---|
| 14-Task DI Public Probe | 73,27 | Base (IFM/K2-Horizon-7B): 44,46 |
| 5-Task DI | 68,47 | — |
| Unseen DI | 68,00 | — |
| Hanno DecisionBench (23.900 casos) | 77,06% | — |
| Hanno DecisionBench macro (43 tareas) | 71,86% | ECE 0,0663 |
| Gauntlet 2.0 (80 casos) | 88,75% (71/80) | — |
| Gauntlet 2.0 esquema | 97,50% | — |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9.000 millones de parámetros, en FP16 se requieren aproximadamente 18 GB de VRAM; en cuantizaciones GGUF de 8 bits, alrededor de 9-10 GB; en 4 bits, alrededor de 5-6 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 o H100 para FP16 y contexto largo; RTX 4090 (24 GB) para FP16 ajustado o cuantizaciones de 8 bits.
- Cabe en GPU de consumo: sí, en cuantizaciones de 4-8 bits en tarjetas con 8 GB o más (RTX 3060/4060 en adelante), con contexto reducido.
- Opciones de despliegue: llama.cpp y Ollama de forma nativa (formato GGUF); vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles. El contexto de 512K tokens implicará un coste de memoria KV elevado y degradación de velocidad si se usa completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kairos Phronesis 2.0 Maxi | 9,00B | 512K | Decisión calibrada, multimodal, bilingüe EN/PT | Apache-2.0 | GGUF en HF |
| IFM/K2-Horizon-7B (base) | 9,00B (según autor) | 512K | Modelo generalista base | no disponible | HF |
| Modelos de 7-9B generalistas (p. ej., Llama 3.1 8B, Qwen2.5 7B) | 7-9B | 128K-32K | Propósito general | Licencias variables | Amplia |

La comparación con modelos generalistas es limitada porque Kairos Phronesis 2.0 Maxi está especializado en decisiones y no publica resultados en benchmarks estándar. No se dispone de alternativas directamente comparables en el nicho de "decision engines" calibrados en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor y no se han verificado de forma independiente; deben tomarse con cautela.
- El modelo solo declara soporte de inglés y portugués de Brasil; no se garantiza un rendimiento fiable en castellano u otros idiomas.
- La ventana de 512K tokens es una declaración de la model card; el rendimiento real en contextos muy largos no está documentado y el coste de memoria KV puede ser prohibitivo.
- Riesgo de alucinación inherente a los modelos de 9B; la calibración y la abstención activa mitigan pero no eliminan este riesgo.
- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse con datos bilingües EN/PT-BR puede heredar sesgos de esas fuentes.
- La licencia Apache-2.0 permite uso comercial, pero los componentes multimodales tienen licencias propias (Whisper MIT, SigLIP2 Apache-2.0) que conviene revisar por separado.
- El pipeline de entrenamiento (CoT-to-logit, GRPO/RLVR) no está documentado en detalle, lo que dificulta la reproducibilidad.
- El modelo base IFM/K2-Horizon-7B tiene poca información pública; conviene evaluar su procedencia y licencia antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/Walkowicz/kairos-phronesis-2.0-maxi
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
- Whisper-large-v3-turbo: https://huggingface.co/openai/whisper-large-v3-turbo
- SigLIP2-SO400M: https://huggingface.co/google/siglip2-so400m-patch14-384
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- No se han encontrado papers, blogs o demos adicionales en la información disponible.
