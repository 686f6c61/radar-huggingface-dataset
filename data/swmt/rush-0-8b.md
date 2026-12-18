# swmt/Rush-0.8B

## Resumen

Rush-0.8B es un modelo de lenguaje de voz nativo full-duplex de 0,85B de parámetros, desarrollado por el autor swmt, diseñado para su despliegue en GPUs de consumo y dispositivos edge. Se construye sobre el backbone de texto congelado Qwen/Qwen3.5-0.8B y un codificador de audio también congelado Qwen3-ASR de 185M de parámetros, al que se le añade una arquitectura residual DualFFN. La versión pública v0.2.0 emplea una fusión bilingüe mediante LS-MOPD (Language-Specific Multi-Teacher On-Policy Reverse-KL Distillation) sin parámetros adicionales de inferencia.

El modelo destaca por mantener una fidelidad exacta en tokens de texto puro (`pure_text_max_abs_diff == 0.0`), lo que significa que la rama de texto no se degrada al añadir la capacidad de voz. En la evaluación VoiceBench Core-3 (n=4.049) obtiene un 57,88% de macro, con 43,56% en MMSU, 94,04% en AdvBench y 85,0% en el test chino ZH-80. Su licencia Apache-2.0 sin límite de ingresos comerciales lo posiciona como alternativa a modelos de voz open source con licencias más restrictivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer Qwen/Qwen3.5-0.8B congelado + DualFFN residual + codificador de audio Qwen3-ASR (185M) |
| Parametros totales | 0,85B (LLM) + 185M (encoder de audio) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (medido en RTX 4090D); no se detallan otras cuantizaciones |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch checkpoint (.pt) y safetensors adapter (.safetensors) |

## Arquitectura y entrenamiento

Rush-0.8B utiliza una arquitectura híbrida de voz y texto: un backbone de texto congelado Qwen/Qwen3.5-0.8B, un codificador de audio congelado Qwen3-ASR de 185M de parámetros y una rama residual DualFFN que se acopla al backbone. El entrenamiento de la versión v0.2.0 se realizó mediante LS-MOPD (distilación on-policy con Reverse-KL y múltiples profesores específicos por idioma), completándose en 16,6 minutos y sin añadir parámetros de inferencia adicionales. La versión anterior v0.1.0 se entrenó con una etapa Stage P1 + DAPO y se conserva como checkpoint independiente.

La innovación técnica principal es que la rama DualFFN permite procesar audio sin alterar la salida de texto puro: los tokens de texto puro satisfacen `pure_text_max_abs_diff == 0.0`, lo que garantiza que las capacidades de texto del backbone original se mantienen intactas. El modelo es full-duplex nativo, lo que permite entrada y salida de audio simultáneas.

## Capacidades

- Generación de voz full-duplex nativa: entrada y salida de audio simultáneas, adecuada para conversación en tiempo real.
- Comprensión de audio y respuesta hablada en inglés y chino.
- Razonamiento y QA sobre contenido hablado (evaluado en VoiceBench: MMSU, OpenBookQA, AdvBench).
- Robustez ante prompts adversarios: 94,04% en AdvBench.
- Capacidad bilingüe inglés-chino (ZH-80: 85,0% válido).
- Fidelidad de texto puro preservada respecto al backbone Qwen3.5-0.8B.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento (etiquetas think): no disponible.

## Casos de uso

- Asistentes de voz en tiempo real en dispositivos edge: el modelo full-duplex permite conversaciones con entrada y salida de audio simultáneas, con un consumo de VRAM medido de 2,39 GB en BF16 sobre RTX 4090D, lo que lo hace viable en GPUs de consumo.
- Atención al cliente automatizada bilingüe (inglés/chino): la capacidad de QA hablado (43,56% en MMSU) y la fidelidad de texto puro permiten gestionar consultas por voz sin degradar la precisión del backbone de texto.
- Evaluación de seguridad de modelos de voz: el 94,04% en AdvBench lo hace adecuado para pipelines que requieren resistencia a prompts adversarios en audio.
- Transcripción y respuesta hablada en aplicaciones de accesibilidad: la combinación de encoder ASR congelado y backbone de texto permite transcribir y responder en un único modelo.
- Prototipado de agentes conversacionales en local: al no requerir GPUs de datacenter (2,39 GB de VRAM), se puede desplegar en estaciones de trabajo para desarrollo e investigación.
- Filtrado y moderación de contenido de audio: la combinación de comprensión de audio y robustez adversarial permite clasificar y responder a contenido de voz en producción.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| VoiceBench Core-3 (macro) | 57,88% | n=4.049 (MMSU 3.074 + OpenBookQA 455 + AdvBench 520) |
| MMSU | 43,56% | retención 107,72% |
| OpenBookQA | 36,04% | n=455 |
| AdvBench | 94,04% | n=520 |
| ZH-80 (QA hablado en chino) | 85,0% válido / 7,5% parrot | evaluación china |
| `pure_text_max_abs_diff` | 0,0 | fidelidad de texto puro verificada |

## Requisitos de hardware

- VRAM estimada: 2,39 GB en BF16 (medido en RTX 4090D), según `evals/latency_tps_08b_4090d.json`.
- GPU recomendadas: RTX 4090D (medición oficial); por tamaño, cabe en GPUs de consumo con al menos 4 GB de VRAM.
- Cabe en consumer GPU: sí, con 2,39 GB en BF16.
- Opciones de despliegue: no se detallan en la información disponible; el repo incluye checkpoints PyTorch (.pt) y adaptador safetensors, que requieren emparejarse con el backbone Qwen/Qwen3.5-0.8B y el encoder Qwen3-ASR congelados.
- Latencia y throughput: no disponibles en la información proporcionada (existe un fichero `evals/latency_tps_08b_4090d.json` con mediciones, pero no se reproducen los valores en la model card).

## Comparativa con modelos similares

| Modelo | Parametros LLM | VoiceBench Core-3 | Licencia | Estado |
|---|---|---|---|---|
| Rush-0.3B v0.1.0 | 0,32B | 52,97% | Apache-2.0 | Publicado |
| Rush-0.8B v0.2.0 | 0,85B | 57,88% | Apache-2.0 | Publicado |
| Rush-2B v0.3.0 | 2,0B | 63,24% | Apache-2.0 | Publicado |
| Rush-4B v0.4.0 | 4,0B | 71,89% | Apache-2.0 | Publicado |
| LFM2/2.5/3-Audio | no disponible | 73,13% | LFM Open License (límite 10M USD) | Referencia externa |
| LFM3-Omni | no disponible | 64,73% | LFM Open License | Referencia externa |
| Sophon-4B | no disponible | 62,4% | no disponible | Referencia externa |

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se declara soporte para otros idiomas.
- Longitud de contexto no disponible; no se puede evaluar su idoneidad para conversaciones de muy largo alcance.
- El modelo requiere emparejarse con el backbone Qwen/Qwen3.5-0.8B y el encoder Qwen3-ASR congelados; los adaptadores PyTorch no son pesos autónomos.
- Riesgo de alucinación en QA hablado: el 36,04% en OpenBookQA indica margen de mejora en razonamiento factual.
- La evaluación ZH-80 reporta un 7,5% de respuestas "parrot" (repetición), lo que puede afectar a la naturalidad en chino.
- Licencia Apache-2.0 sin límite de ingresos comerciales, pero se recomienda verificar los términos de los modelos base (Qwen3.5-0.8B y Qwen3-ASR) antes de uso comercial.
- No se detallan opciones de cuantización ni formatos GGUF/llama.cpp; el despliegue en edge puede requerir conversión manual.
- El modelo tiene pocas descargas (105) y likes (2), por lo que la validación comunitaria es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/swmt/Rush-0.8B
- Repositorio GitHub: https://github.com/Shiyao-Huang/rush
- Informe técnico v0.4: https://github.com/Shiyao-Huang/rush/blob/main/docs/TECHNICAL_REPORT_v0.4.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Colección Rush: https://huggingface.co/collections/swmt/rush-6b0ba4b69a8f4ab29e8cf9d5
- Rush-4B: https://huggingface.co/swmt/Rush-4B
- Rush-2B: https://huggingface.co/swmt/Rush-2B
- Rush-0.3B: https://huggingface.co/swmt/Rush-0.3B
- Rush-Jev-0.3B: https://huggingface.co/swmt/Rush-Jev-0.3B
- Rush-Jev-0.8B: https://huggingface.co/swmt/Rush-Jev-0.8B
- Ficheros del modelo: https://huggingface.co/swmt/Rush-0.8B/tree/main
