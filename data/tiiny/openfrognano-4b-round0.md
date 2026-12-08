# Tiiny/OpenFrogNano-4B-Round0

## Resumen

OpenFrogNano-4B-Round0 es un checkpoint intermedio de la familia OpenFrogNano, desarrollada por Tiiny AI como reproducción independiente y abierta de FrogNano-4B. El modelo parte de Qwen/Qwen3.5-4B y se entrena con aprendizaje por refuerzo (RL) para mejorar su comportamiento como agente de programación capaz de resolver tareas reales de ingeniería de software. Este Round 0 corresponde al paso 100 de entrenamiento y sirve como punto de partida para las rondas posteriores de la familia.

El modelo resuelve el problema de convertir un modelo base de 4B en un agente SWE competente mediante síntesis de tareas ejecutables y RL asíncrono con rollouts parciales. Con 4.539.265.536 parámetros, arquitectura Qwen3.5 (transformer multimodal con vision encoder congelado) y una ventana de contexto nativa de 131.072 tokens, el checkpoint alcanza un 51,41% en SWE-bench Verified 500 (avg@3), lo que supone una mejora de +10,68 puntos porcentuales frente al modelo base Qwen3.5-4B.

Su relevancia actual radica en que demuestra que un modelo de 4B parámetros, con un presupuesto de entrenamiento modesto (194 tareas sintéticas, 120 pasos), puede mejorar sustancialmente en tareas agénticas de código. No obstante, el propio autor recomienda usar el release final Round 2 para despliegue en producción; este repositorio está pensado para investigación sobre la progresión del RL agéntico multi-ronda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 multimodal (image-text-to-text), vision encoder congelado |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (nativo); entrenado con 64K y hasta 75 turnos en Round 0 |
| Tipos de cuantizacion | no disponible (el autor solo documenta BF16/FP32 para entrenamiento e inferencia en BF16) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Modelo base | Qwen/Qwen3.5-4B |
| Tamano del repo | 9,1 GB |
| Head MTP | no exportado (`mtp_num_hidden_layers = 0`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.5 de 4B, un transformer multimodal con encoder de visión que se mantiene congelado durante todo el RL; solo se actualiza el backbone de texto. El entrenamiento parte de Qwen/Qwen3.5-4B y aplica RL con una combinación de DPPO asíncrono con rollouts parciales (δ = 0,2, C = 3,0) y ventaja GRPO (ε = 1e-6, β_KL = 0, max_epochs = 1). Se usan 32 prompts × 8 rollouts = 256 trayectorias por paso, con max_len de 65.536 tokens, max_new_tokens de 8.192, hasta 75 turnos por episodio, temperatura 1,0 y top_p 1,0, con recompensa binaria de resultado (0,0 en truncamiento).

El dataset de Round 0 son 194 tareas SWE ejecutables sintetizadas (split `round0` de Tiiny/OpenFrogNano-Tasks). El optimizador es Adam con lr = 1e-6, betas (0,9; 0,98), weight_decay 0,1, schedule constante, grad_clip 1,0, cómputo en BF16 y pesos maestros en FP32. Se ejecutaron 120 de 120 pasos (unas 20 pasadas sobre el pool de 194 tareas) y se seleccionó el paso 100 como checkpoint de Round 0, que inicializa Round 1. El head de Multi-Token Prediction no se exportó durante el RL.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento agéntico multi-turno orientado a tareas de ingeniería de software.
- Tool calling / function calling en el formato nativo de Qwen3.5.
- Resolución de issues de código con edición de ficheros, ejecución de comandos y verificación de tests en entornos tipo SWE-agent.
- Capacidad multimodal heredada de Qwen3.5-4B (image-text-to-text), aunque el encoder de visión está congelado y el autor no la evalúa en tareas multimodales.
- Contexto largo de hasta 131.072 tokens, útil para repositorios y trazas de agente extensas.
- Soporte de decodificación con temperatura y muestreo estándar en transformers y vLLM.

## Casos de uso

- Investigación sobre RL agéntico: usar este checkpoint como referencia intermedia para estudiar cómo progresa el rendimiento entre rondas (Round 0 → Round 1 → Round 2) en SWE-bench Verified.
- Reproducción de experimentos: punto de partida documentado para replicar el pipeline DPPO + GRPO con el SDK y el código RL publicados por Tiiny AI.
- Agente de resolución de issues en repositorios pequeños: con 64K de contexto y hasta 75 turnos, puede navegar un repo, localizar el bug y proponer un parche verificable con tests.
- Automatización de tareas de mantenimiento de código: ejecución de comandos, edición de ficheros y validación en pipelines internos donde se quiera comparar contra el modelo base Qwen3.5-4B.
- Evaluación comparativa de checkpoints: medir la contribución marginal del RL frente al base (40,73% → 51,41% en SWE-bench Verified 500) en un entorno controlado.
- Generación de datos de entrenamiento: usar el modelo como generador de trayectorias para destilar comportamiento agéntico en modelos menores o para aumentar el pool de tareas sintéticas.
- Prototipado de asistentes de código en inglés: al ser Apache-2.0 y caber en una GPU consumer en BF16, sirve para demos locales de agentes de programación.

## Benchmarks y rendimiento

Evaluación en SWE-bench Verified (500 tareas, avg@3) con el formato nativo de tool calling de Qwen3.5 (contexto 131.072, 8.192 tokens máximos por turno, 150 turnos máximos, temperatura 0,6, seed 42, rollouts truncados puntuados como 0):

| Modelo / etapa | Init desde | Tareas de entrenamiento | Contexto / turnos | SWE-bench Verified 500 (avg@3) | Ganancia vs. base |
|---|---|---|---|---|---|
| Qwen/Qwen3.5-4B (base) | — | — | — | 40,73% (500/500) | — |
| OpenFrogNano-4B-Round0 (este) | Qwen3.5-4B | 194 | 64K / 75t | 51,41% nativo (51,20% full-500) | +10,68 pp |
| OpenFrogNano-4B-Round1 | Round 0 | 300 | 64K / 75t | 57,61% nativo (57,33% full-500) | +16,88 pp |
| OpenFrogNano-4B (Round 2, final) | Round 1 | 300 | 96K / 150t | 61,33% (500/500) | +20,60 pp |

Además, el autor reporta para el release final Round 2 un 51,61% en SWE-bench Pro V2 (avg@3). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 9,1 GB de pesos, más overhead de activaciones y caché KV; en la práctica, entre 12 y 16 GB para contexto moderado y más de 24 GB para contextos cercanos a 131K.
- GPU recomendadas: A100 40/80 GB o H100 para servir la ventana completa de 131K con vLLM; RTX 4090 (24 GB) para contextos medios en BF16.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) y potencialmente en GPUs de 16 GB con cuantización, aunque el autor no documenta cuantizaciones oficiales.
- Opciones de despliegue: vLLM (`vllm serve Tiiny/OpenFrogNano-4B-Round0 --dtype bfloat16 --max-model-len 131072`) y transformers con `AutoModelForImageTextToText` en BF16 con `device_map="auto"`. No se documentan recetas para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SWE-bench Verified 500 (avg@3) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenFrogNano-4B-Round0 (este) | 4,54B | 131.072 | 51,41% nativo (51,20% full-500) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | 131.072 (nativo) | 40,73% | Apache-2.0 | Hugging Face |
| OpenFrogNano-4B (Round 2, final) | 4,54B | 131.072 | 61,33% | Apache-2.0 | Hugging Face |
| OpenFrogNano-4B-Round1 | 4,54B | 131.072 | 57,61% nativo (57,33% full-500) | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de otros modelos de 4B comparables (por ejemplo, variantes SWE-agent de la misma escala) en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigación (paso 100 de 120), no el release recomendado para producción; el autor remite explícitamente al Round 2 final para despliegue.
- Entrenado únicamente con 194 tareas sintéticas: riesgo de sobreajuste al estilo de tareas del dataset y de generalización limitada a otros dominios de código.
- Solo se declara inglés como idioma soportado; el rendimiento en castellano no está evaluado.
- El encoder de visión está congelado y no se ha evaluado en tareas multimodales, pese a heredar la arquitectura image-text-to-text.
- El head de Multi-Token Prediction no se exportó, por lo que no se puede usar decodificación especulativa basada en MTP con este checkpoint.
- Riesgo de alucinación inherente a los modelos de 4B, especialmente en razonamiento largo y en la verificación de parches sin ejecutar tests.
- No se documentan sesgos específicos ni evaluaciones de seguridad; al ser un modelo de código, puede reproducir patrones inseguros presentes en los datos de entrenamiento.
- Licencia Apache-2.0, que permite uso comercial, pero el modelo es una reproducción independiente no afiliada a Microsoft ni al equipo oficial de FrogNano; conviene revisar la licencia del modelo base Qwen3.5-4B.
- No se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de gama baja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiiny/OpenFrogNano-4B-Round0
- Release final Round 2: https://huggingface.co/Tiiny/OpenFrogNano-4B
- Checkpoint Round 1: https://huggingface.co/Tiiny/OpenFrogNano-4B-Round1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de tareas: https://huggingface.co/datasets/Tiiny/OpenFrogNano-Tasks
- SDK de entrenamiento: https://github.com/Tiiny-AI/OpenFrogNano-SDK
- Código de RL: https://github.com/Tiiny-AI/OpenFrogNano-RL
- TaskPilot: https://github.com/Tiiny-AI/OpenFrogNano-TaskPilot
- Organización del autor: https://huggingface.co/Tiiny
