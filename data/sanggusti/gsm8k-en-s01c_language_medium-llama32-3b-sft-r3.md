# sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r3

## Resumen

`sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r3` es un checkpoint de investigación derivado del modelo base `meta-llama/Llama-3.2-3B-Instruct` mediante SFT con LoRA (RFT-SFT, siglas de rechazo/refino de trayectorias con supervisión fina). Lo publica el usuario sanggusti dentro de un estudio propio de "native preference tuning" (serie `s01c_language_medium`, semilla 33) centrado en afinar el modelo en inglés para resolver problemas matemáticos tipo GSM8K y medir después su transferencia a lenguas de bajos recursos (indonesio, javanés, minangkabau y sondanés).

El resultado es un adaptador-merged de 3B parámetros sobre la familia Llama 3.2, con ventana de contexto heredada del modelo base y licencia MIT. Su valor inmediato no es de producto sino de experimento reproducible: aporta una tabla de evaluación con intervalos de confianza de Wilson sobre cinco idiomas, lo que permite cuantificar cómo un ajuste específico en inglés degrada o conserva capacidades en lenguas relacionadas.

Con 130 descargas y 0 likes (febrero de 2026), el repo de 6,5 GB está pensado como artefacto de laboratorio, no como un modelo para entornos de producción generales. La evaluación principal reporta una precisión de 0,7559 en inglés y precisiones sensiblemente menores (0,2183-0,6050) cuando se evalúa con contenido y anclas en otras lenguas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3B (modelo base Llama-3.2-3B-Instruct; sin recuento independiente del adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base; no especificada en la ficha del autor) |
| Tipos de cuantizacion | No disponible (el repo solo publica safetensors en fp32/bf16) |
| Idiomas soportados | Inglés (entrenamiento); evaluación de transferencia en id, jv, min y su |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

Parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3B parámetros con attention causal estándar, la arquitectura y tokenizador propios de Llama 3.2. Sobre esa base se aplica un ajuste LoRA con `r=16`, `alpha=32`, `dropout=0.05` y todos los módulos lineales proyectados (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`), con `batch_size=4`, `learning_rate=2e-4`, `scheduler=cosine` con 0,5 ciclos, `warmup_ratio=0.03` y 3 épocas. Datos de entrenamiento: subconjunto `sanggusti/gsm8k-en-rft` (revisión `5c8d0bac…`), 914 filas con cobertura 0,914.

El método se etiqueta como RFT-SFT: supervisión fina sobre respuestas filtradas o generadas por rechazo (rejection fine-tuning) antes de la etapa supervisada, todo dentro del estudio de "preference tuning" que el autor describe en `docs/experiments.md`. No hay información sobre RLHF/DPO posterior, número de tokens vistos, composición adicional del dataset ni innovaciones de decodificación (decodificación especulativa, attention lineal, etc.).

## Capacidades

- Generación de texto y razonamiento matemático en inglés, orientado específicamente a problemas aritméticos tipo GSM8K.
- Formato conversacional (hereda el chat template de Llama 3.2 Instruct).
- Razonamiento multi-paso incipiente: el checkpoint se evalúa con `max_tokens=2048` y `temperature=0`, lo que sugiere cadenas de razonamiento largas en las respuestas de entrenamiento.
- Multilingüe limitado: el propio autor reporta evaluación en indonesio (0,6050), minangkabau (0,2578), sondanés (0,2403) y javanés (0,2183), lo que evidencia cierta transferencia parcial pero muy por debajo del rendimiento en inglés.
- Tool calling: no disponible (no se documenta).
- Soporte de agentes: no disponible (no se documenta).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Evaluación de transferencia multilingüe en lenguas de bajos recursos: usar el checkpoint como punto de partida controlado para medir cómo un tuning en inglés afecta a id/jv/min/su, comparando las precisiones de la tabla del autor.
- Reproducción de experimentos de RFT-SFT con LoRA: el repo expone hiperparámetros completos (rango, target_modules, scheduler, semillas) para replicar el pipeline en otros dominios o tamaños de base.
- Benchmark interno de cuantización: servir el modelo en fp16/bf16 y comparar con variantes GGUF propias para evaluar la pérdida de precisión en GSM8K en inglés.
- Prototipado educativo de matemáticas básicas en inglés: como base para demos de resolución de problemas aritméticos con `temperature=0` y respuestas deterministas.
- Estudio de calibración de umbrales de rechazo (rejection sampling): usar las 914 filas de `gsm8k-en-rft` como conjunto de supervisión y analizar qué tipos de respuesta se filtran.
- Base para fine-tuning posterior con DPO/ORPO: el adaptador LoRA sobre Llama 3.2 3B permite continuar entrenamiento con preferencias sin tocar los pesos base.
- Auditoría de sesgos y alucinación en modelos pequeños multilingües: aprovechar la matriz de evaluación por idioma para caracterizar errores de razonamiento entre lenguas.

## Benchmarks y rendimiento

Evaluación del autor con scorer `numeric_match_locale`, decodificación `temperature=0.0`, `max_tokens=2048` e intervalos de confianza de Wilson al 95% sobre n=1319 por condición. No hay referencia del base (el autor indica "No base reference available (dev evals outside the matrix)").

| Eval | Condición | Accuracy | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | native, contrast base | 0.7559 [0.732, 0.778] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-en@675872dd` |
| id | English anchor, contrast base | 0.6050 [0.578, 0.631] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-id@4123fdb5` |
| jv | English anchor, contrast base | 0.2183 [0.197, 0.241] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-jv@2b92d78b` |
| min | English anchor, contrast base | 0.2578 [0.235, 0.282] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-min@d468efb6` |
| su | English anchor, contrast base | 0.2403 [0.218, 0.264] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-su@f1708e79` |

No se han publicado otros benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: siguiendo el tamaño nominal del base (3B parámetros) y sin recuento verificado por el autor, el checkpoint en bf16 ronda 6-7 GB; en 8 bits ~3,5-4 GB; en 4 bits ~2-2,5 GB. El repo pesa 6,5 GB, coherente con pesos en bf16/fp32 más ficheros auxiliares.
- GPU recomendadas: cómodo en una única RTX 4090 (24 GB), L40S (48 GB), A100 40/80 GB y H100; también en GPUs consumer de gama mediaalta con cuantización (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB).
- Cabe en GPU consumer: sí, con cuantización 8/4 bits y en la mayoría de GPUs con 12 GB o más.
- Opciones de despliegue: transformers (soporte nativo, la librería declarada), text-generation-inference y endpoints compatibles con la API de TGI según los tags; vLLM, llama.cpp y Ollama solo tras convertir los pesos a GGUF o formatos soportados (no se publican pesos GGUF en el repo).
- Latencia y throughput estimados: no disponible (no se reportan mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r3` | 3B | no disponible | GSM8K en inglés + evaluación multilingüe | MIT | HF · 130 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` | 3B | 128k tokens (base Llama 3.2) | Chat generalista | Llama 3.2 Community License | HF · muy usado |
| `Qwen/Qwen2.5-3B-Instruct` | 3B | 128k tokens | Chat generalista multilingüe | Apache 2.0 | HF · muy usado |
| `microsoft/Phi-3-mini-4k-instruct` | 3,8B | 4k/128k tokens | Chat y razonamiento | MIT | HF · muy usado |

La ventaja única del checkpoint es el estudio reproducible de transferencia lingüística; en capacidades generales, el base Llama 3.2 3B y Qwen2.5-3B son alternativas más maduras y con soporte extendido de contextos largos (no confirmados en el adaptador objeto de esta ficha).

## Limitaciones y advertencias

- Es un artefacto de investigación ("Research artifact"), no un modelo verificado para producción general.
- Riesgo alto de alucinación en contextos fuera de GSM8K: el ajuste es específico para problemas aritméticos en inglés.
- Transferencia multilingüe deficiente: accuracies entre 0,218 y 0,605 en lenguas indonesias, muy lejos del 0,7559 en inglés.
- Sesgos conocidos: no documentados por el autor; su aplicación a dominios distintos puede introducir comportamientos sesgados no evaluados.
- Longitud de contexto efectiva no especificada: aunque el base soporta 128k, el ajuste se realizó con respuestas de hasta 2048 tokens, lo que puede degradar el rendimiento fuera de ese rango.
- Restricciones de licencia: MIT sobre el adaptador, pero el uso comercial implica igualmente cumplir la Llama 3.2 Community License del modelo base.
- El recuento de parámetros no está verificado por el autor; no se debe inferir VRAM ni tamaño de pesos a partir de la cifra nominal.
- No se han publicado medidas de latencia, throughput ni cuantizaciones validadas.
- Dependencia de datasets concretos con revisiones fijadas (`5c8d0bac…`, etc.): reproducibilidad condicionada a que esas revisiones sigan disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r3
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluación en javanés: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluación en minangkabau: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluación en sondanés: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Referencias internas del estudio (no publicadas como enlaces): `configs/series/s01c_language_medium.yaml`, `data/dataset_revisions.json`, `logs/<series>/<benchmark>/<lang>/<condition>/`, `docs/experiments.md` sección 3
