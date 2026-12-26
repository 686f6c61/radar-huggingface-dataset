# tablinum/Moon-Beam-8B-A1B-FP8-Preview

## Resumen

Moon-Beam 1 · 8B-A1B · FP8 es la version cuantizada en FP8 del modelo Moon-Beam 1, desarrollado por tablinum. Se trata de un modelo de mezcla de expertos (MoE) de 8.000 millones de parametros totales con aproximadamente 1.000 millones activos por token, disenado para responder a partir de pasajes que le suministra una biblioteca de retrieval externa.

Su proposito principal es la generacion de texto con soporte de tool calling y modo de razonamiento (etiquetas think), con una ventana de contexto de 131.072 tokens. El modelo esta entrenado para usar la biblioteca de recuperacion: responde 601 de 1.000 preguntas de SimpleQA con la biblioteca abierta, frente a solo 30 con la biblioteca cerrada.

Esta version FP8 ocupa 8,41 GB de pesos (la mitad que los pesos BF16 originales de 16 GB) y esta orientada a servidores de inferencia como vLLM o SGLang. Es relevante para desarrolladores que ya operan infraestructura con estos motores y buscan reducir el consumo de VRAM manteniendo las capacidades de contenido y razonamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (bailing_hybrid), 8B totales / ~1B activos |
| Parametros totales | 7.893.392.800 (~8B) |
| Parametros activos | ~1.000 millones por token |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | FP8 (esta version); GGUF disponible en repo separado |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (FP8), libreria transformers con custom_code |

## Arquitectura y entrenamiento

Moon-Beam 1 es un modelo de mezcla de expertos (MoE) sobre una arquitectura hibrida denominada bailing_hybrid, con 8.000 millones de parametros totales y aproximadamente 1.000 millones activos por token. Su modelo base es Ling-3.0-tiny, sobre el que se entreno para utilizar la biblioteca de recuperacion.

El entrenamiento introduce el habilidad de recuperar y citar pasajes de una biblioteca externa (denominada "engram") mediante tool calling. En las 11 pruebas de razonamiento evaluadas, Moon-Beam 1 supero a su modelo base sin perdida de capacidad de razonamiento, lo que sugiere que el entrenamiento especifico para la biblioteca no degrada la capacidad de razonamiento del modelo base. No se dispone de informacion detallada sobre el numero exacto de tokens de entrenamiento, composicion del dataset ni pasos de RLHF o DPO mas alla de lo indicado.

## Capacidades

- Generacion de texto en ingles y razonamiento multi-paso, con modo de razonamiento activado por defecto (etiquetas think).
- Capacidad de desactivar el modo de razonamiento por peticion mediante `enable_thinking: false`.
- Soporte de tool calling y function calling, incluye la herramienta de biblioteca engram.
- Capacidad de responder a partir de pasajes recuperados (retrieval-augmented generation) mediante la biblioteca externa terrabeam.
- Agentes y razonamiento multi-step: se reporta un resultado de 0,71 de recompensa media en tau2-bench como agente de soporte.
- Buen rendimiento en matematicas: GSM8K-Platinum 98,10%, MATH-500 86,00%, AIME 2024 72,08%.
- Capacidades multilingues limitadas al ingles.
- Modo de conversacion con plantilla de chat.

## Casos de uso

- **Atencion al cliente automatizada con retrieval**: el modelo puede gestionar conversaciones multi-turno con una ventana de contexto de 131.072 tokens y usar la biblioteca de recuperacion para responder con informacion de documentos internos, siendo adecuado por su rendimiento de 0,71 en tau2-bench como agente de soporte.
- **Generacion de codigo con tool calling en pipelines CI/CD**: soporta tool calling y puede integrarse en flujos de automatizacion para tareas de programacion asistida y ejecucion de herramientas.
- **Razonamiento matematico y resolucion de problemas**: con rendimientos del 98,10% en GSM8K-Platinum y 86,00% en MATH-500, es adecuado para aplicaciones de tutorizacion o resolucion automatica de ejercicios.
- **Preguntas y respuestas basadas en conocimiento**: con la biblioteca abierta responde 601 de 1.000 preguntas de SimpleQA, lo que lo hace util para sistemas de QA sobre colecciones documentales.
- **Asistente de investigacion con memoria de largo plazo**: terrabeam permite `--memory long-term`, lo que habilita conversaciones con memoria persistente sobre documentos consultados.
- **Despliegue de bajo consumo en produccion**: los pesos FP8 de 8,41 GB permiten servir el modelo en vLLM o SGLang con aproximadamente la mitad de VRAM que la version BF16, adecuado para infraestructura con recursos limitados.

## Benchmarks y rendimiento

| Benchmark | Moon-Beam 1 (con biblioteca) | Moon-Beam 1 (sin biblioteca) |
|---|---|---|
| SimpleQA (1.000 preguntas) | 601 | 30 |
| EngramBench (503 preguntas) | 86,5% | 12,1% |
| AA-Omniscience (200 preguntas) | 28,0% | 10,5% |

| Benchmark de razonamiento | Moon-Beam 1 | Ling-3.0-tiny (base) |
|---|---|---|
| GSM8K-Platinum | 98,10% | 97,77% |
| GSM8K | 95,53% | 94,92% |
| MATH-500 | 86,00% | 84,40% |
| AIME 2024 | 72,08% | 65,00% |
| AIME 2026 | 60,83% | 51,67% |
| AIME 2025 | 55,00% | 53,33% |
| GPQA Diamond | 54,17% | 50,51% |
| HMMT Feb 2025 | 52,92% | 42,92% |
| HMMT Feb 2026 | 31,82% | 28,03% |
| IMO-AnswerBench | 18,75% | 15,25% |
| Humanity's Last Exam | 5,89% | 4,08% |

Resultado como agente en tau2-bench: recompensa media de 0,71.

## Requisitos de hardware

- **VRAM estimada**: los pesos FP8 ocupan 8,41 GB, por lo que se requiere al menos ~10 GB de VRAM para inferencia con margen para KV cache; la version BF16 completa necesita 16 GB.
- **GPU recomendadas**: GPU de 24 GB en adelante (RTX 4090, A100, H100) para el contexto completo de 131.072 tokens; para contextos cortos, una GPU de 12-16 GB puede ser suficiente.
- **Cabe en consumer GPU**: si, en GPUs con 16 GB o mas de VRAM (por ejemplo RTX 4080/4090) para contextos reducidos.
- **Opciones de despliegue**: vLLM y SGLang (soporte nativo, con `--trust-remote-code`); la version GGUF del modelo permite llama.cpp y Ollama. Requiere Linux o WSL 2 en Windows.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Moon-Beam 1 8B-A1B FP8 | 8B totales / ~1B activos | 131.072 | MIT | Hugging Face (este repo) |
| Moon-Beam 1 8B-A1B BF16 | 8B totales / ~1B activos | 131.072 | MIT | Hugging Face (repo base) |
| Ling-3.0-tiny (modelo base) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria fuera de los resultados frente a Ling-3.0-tiny incluidos en la seccion de benchmarks.

## Limitaciones y advertencias

- **Idioma**: el modelo solo soporta ingles; no se garantiza rendimiento en otros idiomas.
- **Dependencia de la biblioteca**: el rendimiento en QA factual cae drasticamente sin la biblioteca (30 frente a 601 en SimpleQA), por lo que su uso en produccion para conocimiento requiere integrar terrabeam o un sistema RAG.
- **Riesgo de alucinacion**: sin retrieval, el modelo presenta una tasa alta de respuestas incorrectas en preguntas de conocimiento factual.
- **Decodificacion**: no usar decodificacion greedy, ya que puede causar bucles de repeticion en razonamientos largos; se recomienda temperature 1.0, top-p 0.95 y top-k 20.
- **Licencia**: MIT, permite uso comercial sin restricciones significativas, pero se recomienda verificar las condiciones del modelo base Ling-3.0-tiny.
- **Requisitos de entorno**: requiere Linux o WSL 2, y `--trust-remote-code` por el uso de custom_code.
- **Estado preview**: el identificador del repositorio incluye "Preview", lo que sugiere que el modelo puede sufrir cambios o no ser una version final estable.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/tablinum/Moon-Beam-8B-A1B-FP8-Preview
- Modelo base: https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Version GGUF: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
- Dataset de la biblioteca: https://huggingface.co/datasets/tablinum/tablinum-3
- Resultados calificados: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF/tree/main/stats
- Repositorio terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Release terrabeam 0.7.5: https://github.com/chadstthomas-svg/terrabeam/releases/tag/0.7.5
- Script de evaluacion: https://huggingface.co/datasets/tablinum/tablinum-3/blob/main/code/engram_eval.py
