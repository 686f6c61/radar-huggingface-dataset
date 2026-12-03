# Walkowicz/kairos-phronesis-2.0-nano

## Resumen

Kairos Phronesis 2.0 Nano es un modelo de decisión bilingüe (inglés y portugués de Brasil) de 1.078 millones de parámetros, desarrollado por Walkowicz como un fine-tuning del modelo base IFM/K2-Horizon-0.9B. No es un modelo de propósito general: está específicamente diseñado para tareas de decisión estructurada, calibración de confianza y abstención activa, con un enfoque en lo que el autor denomina "system-one" (decisiones rápidas de un solo paso). Se distribuye principalmente en formato GGUF para inferencia local mediante llama.cpp y Ollama.

El modelo se entrena mediante una combinación de SFT contrastivo de una sola pasada sobre logits de opciones, SFT con pérdida solo en completaciones y GRPO con RLVR (verificación por ejecución y reglas). Según la model card, alcanza 48.19 en el Decision Index Public Probe de 14 tareas (frente a 24.57 del base), 58.84% en Hanno DecisionBench (frente a 43.26%) y 60.00% en el Gauntlet 2.0 de 80 casos bilingües.

Su relevancia actual radica en que ocupa un nicho poco cubierto: modelos pequeños y ligeros (menos de 1 GB en cuantización Q5_K_M) orientados a decisiones calibradas con abstención explícita, pensados para despliegue en edge y sistemas con requisitos de latencia baja (57.7 ms reportados). La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de IFM/K2-Horizon-0.9B) |
| Parametros totales | 1.078.285.824 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q5_K_M (imatrix); otras no disponibles |
| Idiomas soportados | Ingles, portugues de Brasil (pt-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 5.1 GB); safetensors referenciados en metadatos |

## Arquitectura y entrenamiento

El modelo parte del checkpoint IFM/K2-Horizon-0.9B y se ajusta mediante un pipeline de tres etapas: alineamiento contrastivo de logits de opciones en una sola pasada, SFT con pérdida restringida a las completaciones y GRPO con RLVR donde las recompensas se verifican por ejecución y por reglas. Esta combinación busca que el modelo aprenda a comparar opciones de forma directa y a producir decisiones calibradas, en lugar de generar texto libre extenso.

La model card destaca un entrenamiento "zero-distillation" con una composición equilibrada del 50.0% en inglés y 50.0% en portugués de Brasil, y menciona auditorías de aislamiento sin fuga de datos (zero-leakage) documentadas en DATASET_CARD.md. No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset en la información disponible.

## Capacidades

- Generación de texto orientada a decisiones estructuradas de un solo paso (enfoque "system-one").
- Razonamiento de decisión con calibración de confianza (ECE reportado de 0.0467 en calibración y 0.1117 en Hanno DecisionBench).
- Abstención activa: el modelo puede declinar responder cuando la confianza es insuficiente (6/14 casos de abstención en Gauntlet 2.0).
- Salida estructurada en JSON (88% de formato JSON válido en Gauntlet 2.0).
- Capacidad bilingüe inglés / portugués de Brasil.
- Manejo de pares de casos "twins" (variantes casi idénticas) con 5/7 aciertos reportados.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el enfoque declarado es de un solo paso.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Clasificación y enrutamiento de tickets de soporte: el modelo puede decidir entre categorías predefinidas comparando opciones y abstenerse cuando el caso es ambiguo, gracias a su calibración y abstención activa.
- Moderación de contenido con umbral de confianza: usar la salida calibrada para decidir si un contenido requiere revisión humana, aprovechando el ECE bajo reportado.
- Sistemas de decisión en edge o dispositivos con recursos limitados: el GGUF Q5_K_M de 773.5 MB cabe en memoria de dispositivos modestos y ofrece latencia de 57.7 ms.
- Asistentes de atención al cliente en portugués de Brasil e inglés: el entrenamiento bilingüe equilibrado permite atender ambos mercados con un solo modelo ligero.
- Triaje en pipelines de datos: decidir si un registro es válido, duplicado o requiere escalado, con salida JSON integrable en automatizaciones.
- Evaluación de riesgo en formularios o solicitudes: el modelo puede emitir una decisión con nivel de confianza y abstenerse en casos límite, reduciendo falsos positivos.
- Componente de decisión dentro de un sistema mayor: usar el modelo como clasificador rápido de primera etapa antes de invocar un modelo mayor, reduciendo coste y latencia.

## Benchmarks y rendimiento

| Benchmark | Kairos Phronesis 2.0 Nano | Modelo base (IFM/K2-Horizon-0.9B) |
|---|---|---|
| Decision Index Public Probe (14 tareas) | 48.19 | 24.57 |
| Decision Index, 5 tareas | 39.53 | No disponible |
| Decision Index, tareas no vistas | 34.20 | No disponible |
| Hanno DecisionBench | 58.84% | 43.26% |
| Gauntlet 2.0 (80 casos) | 60.00% | No disponible |
| Formato JSON válido (Gauntlet 2.0) | 88% | No disponible |
| ECE (Hanno DecisionBench) | 0.1117 | No disponible |
| NLL (Hanno DecisionBench) | 1.4431 | No disponible |
| ECE de calibración | 0.0467 | No disponible |
| Latencia | 57.7 ms (T=0.9) | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0.8-1 GB para el GGUF Q5_K_M de 773.5 MB, más overhead de contexto.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM (GTX 1050, RTX 3050, etc.); también en CPU.
- GPU recomendadas para mayor throughput: RTX 4090, A100 o H100 no son necesarias; el modelo está pensado para edge y CPU.
- Opciones de despliegue: llama.cpp y Ollama (soportados explícitamente); vLLM y TGI no confirmados.
- Latencia reportada: 57.7 ms por decisión a temperatura 0.9.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kairos Phronesis 2.0 Nano | 1.08B | No disponible | Decisiones calibradas, abstención | Apache 2.0 | Hugging Face (GGUF) |
| IFM/K2-Horizon-0.9B (base) | ~0.9B | No disponible | Propósito general | No disponible | Hugging Face |
| Modelos de decisión comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros modelos de decisión calibrada de tamaño similar para una comparación rigurosa.

## Limitaciones y advertencias

- El modelo está especializado en decisiones estructuradas; no es adecuado para generación de texto abierto, código o matemáticas complejas.
- Solo soporta inglés y portugués de Brasil; el rendimiento en otros idiomas no está documentado.
- La longitud de contexto no se especifica, lo que limita la planificación para entradas largas.
- Riesgo de alucinación en la justificación de decisiones; la calibración reportada mitiga pero no elimina este riesgo.
- Los benchmarks son propios del autor (Decision Index, Hanno DecisionBench, Gauntlet 2.0) y no están validados de forma independiente.
- La abstención activa puede producir rechazos en casos que un humano resolvería, con impacto en cobertura.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base IFM/K2-Horizon-0.9B.
- El repo incluye principalmente GGUF; la disponibilidad de safetensors completos no está confirmada.

## Enlaces

- Hugging Face: https://huggingface.co/Walkowicz/kairos-phronesis-2.0-nano
- BENCHMARK.md: https://huggingface.co/Walkowicz/kairos-phronesis-2.0-nano/blob/main/BENCHMARK.md
- DATASET_CARD.md: https://huggingface.co/Walkowicz/kairos-phronesis-2.0-nano/blob/main/DATASET_CARD.md
- GGUF Q5_K_M: https://huggingface.co/Walkowicz/kairos-phronesis-2.0-nano/blob/main/kairos-phronesis-2.0-nano.Q5_K_M.gguf
- Modelo base: https://huggingface.co/IFM/K2-Horizon-0.9B
