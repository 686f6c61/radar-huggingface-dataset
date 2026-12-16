# sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r6

## Resumen

`gsm8k-en-s01c_language_medium-llama32-3b-sft-r6` es un checkpoint de ajuste fino mediante LoRA y RFT-SFT (rejection sampling fine-tuning con supervisión) sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`. Lo publica el usuario `sanggusti` como parte de un estudio de investigación denominado "native-preference-tuning" (configuración de serie `s01c_language_medium`), con semilla 66 y entrenamiento en inglés sobre el conjunto `sanggusti/gsm8k-en-rft` (914 filas).

El modelo está orientado a razonamiento aritmético de tipo GSM8K y forma parte de una matriz experimental que evalúa el efecto del ajuste en inglés sobre el rendimiento en otros idiomas (indonesio, javanés, minangkabau y sundanés). No es un modelo de propósito general ni un lanzamiento de producción: es un artefacto de investigación con fines comparativos.

La relevancia actual es metodológica: permite estudiar cómo el ajuste fino en una tarea y un idioma concretos (inglés) transfiere o degrada el rendimiento en lenguas de bajos recursos, un tema activo en la comunidad de IA multilingüe. El repositorio ocupa 6,5 GB y se distribuye en formato safetensors bajo licencia MIT declarada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct) con adaptadores LoRA fusionados |
| Parametros totales | No disponible (el recuento del Hub no está verificado; el modelo base es de 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del base Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés declarado en la model card (`language: [en]`); evaluación cruzada en id, jv, min y su |
| Licencia | MIT (según la model card); el campo de licencia del Hub figura como no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repo | 6,5 GB |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3B parámetros con atención por grupos (GQA) y RoPE, y le aplica un ajuste fino con LoRA de rango 16 (`lora_r: 16`, `lora_alpha: 32`, `lora_dropout: 0.05`) sobre todos los módulos lineales (`up_proj`, `o_proj`, `v_proj`, `q_proj`, `gate_proj`, `down_proj`, `k_proj`). El entrenamiento usa RFT-SFT, es decir, ajuste supervisado sobre trayectorias generadas por rechazo (rejection sampling) a partir del propio modelo base, con `train_on_inputs: True`.

Los hiperparámetros registrados son: `batch_size` 4, `learning_rate` 2e-4, 3 épocas, scheduler coseno con `scheduler_num_cycles` 0.5, `warmup_ratio` 0.03, `max_grad_norm` 1.0, `weight_decay` 0.0 y `min_lr_ratio` 0.0. El conjunto de entrenamiento es `sanggusti/gsm8k-en-rft` (revisión `5c8d0bac27dd53837dab067dc344a30ebf727b77`), con 914 filas y cobertura 0.914. No se documenta el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de su origen GSM8K en inglés.

No se reportan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, RLHF/DPO) en la información disponible; el método declarado es exclusivamente RFT-SFT con LoRA.

## Capacidades

- Generación de texto y razonamiento aritmético de tipo GSM8K en inglés, con evaluación numérica (`numeric_match_locale`) a temperatura 0.0 y hasta 2048 tokens de salida.
- Resolución de problemas matemáticos de varios pasos en inglés (precisión medida del 75,36 % sobre 1319 ejemplos).
- Transferencia parcial a indonesio (60,35 % de precisión en la evaluación cruzada), aunque con caída notable frente al inglés.
- Capacidades heredadas del base Llama 3.2 3B Instruct: instrucciones generales, generación de código y conversación multi-turno (no verificadas específicamente en este checkpoint).
- Soporte de tool calling y function calling: no documentado en la información proporcionada (el base Llama 3.2 Instruct lo soporta, pero no se confirma en este ajuste).
- Capacidades de agente y razonamiento multi-paso: no documentadas específicamente.
- Capacidades multilingües: limitadas; el ajuste es en inglés y el rendimiento en javanés, minangkabau y sundanés cae a ~24 %.
- No se declara modo de pensamiento (thinking), visión ni audio.

## Casos de uso

- Evaluación comparativa de transferencia lingüística: usar este checkpoint como punto experimental para medir cuánto degrada el ajuste en inglés el rendimiento en lenguas de bajos recursos (id, jv, min, su), comparando contra el base y otras semillas de la serie `s01c_language_medium`.
- Reproducción de estudios de RFT-SFT: el repositorio incluye pines de datos, configuración de serie y ledger de experimentos, lo que permite reproducir el pipeline de ajuste con LoRA r=16 sobre GSM8K en inglés.
- Benchmark de razonamiento aritmético en inglés: servir como línea base de un modelo de 3B ajustado específicamente para GSM8K, con precisión reportada del 75,36 % y intervalos de Wilson al 95 %.
- Investigación sobre olvido catastrófico multilingüe: analizar la brecha entre el 75,36 % en inglés y el 23,96–24,26 % en jv/min/su para estudiar mecanismos de interferencia entre idiomas.
- Generación de datos sintéticos de razonamiento matemático: usar el modelo para producir cadenas de razonamiento en inglés que alimenten otros pipelines de destilación o entrenamiento.
- Docencia y formación en ajuste fino: ejemplo didáctico de un pipeline LoRA + RFT-SFT completo con hiperparámetros, dataset y evaluación reproducibles.
- Prototipado interno de asistentes matemáticos en inglés: para entornos de investigación donde se acepte un modelo de 3B con precisión moderada y se requiera licencia MIT.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0.0, máximo 2048 tokens, intervalos de Wilson al 95 %, n = 1319 en todos los casos. La referencia base se evaluó en el mismo split, pero los valores base y delta no están publicados (`?`).

| Eval | Condición | Precisión | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| en | nativo, contraste base | 0,7536 [0,730; 0,776] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-en@7b1298ef` |
| id | ancla inglés, contraste base | 0,6035 [0,577; 0,630] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-id@4123fdb5` |
| jv | ancla inglés, contraste base | 0,2396 [0,217; 0,263] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-jv@2b92d78b` |
| min | ancla inglés, contraste base | 0,2426 [0,220; 0,266] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-min@d468efb6` |
| su | ancla inglés, contraste base | 0,2418 [0,220; 0,266] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-su@f1708e79` |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks fuera de la evaluación GSM8K descrita.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia cualitativa, un modelo base de 3B en fp16 requiere del orden de 6–7 GB de VRAM solo para pesos; el repo ocupa 6,5 GB, consistente con pesos en fp16/bf16.
- GPU recomendadas: no especificadas por el autor. Por tamaño del base (3B), cabría en GPU de consumo con al menos 8 GB de VRAM en cuantización de 4 bits, y en GPUs de datacenter (A100, H100) sin problema, pero estos datos no están confirmados en la documentación.
- Compatibilidad con GPU de consumo: plausible para modelos de 3B, pero no verificada en la model card.
- Opciones de despliegue: el repo declara `library_name: transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (en) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Llama-3.2-3B-Instruct + LoRA RFT-SFT) | ~3B (base) | no disponible | 0,7536 | MIT (model card) | Hugging Face, 103 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3B | 128k (según documentación oficial de Meta; no verificada aquí) | no disponible en esta ficha | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | ~3B | no disponible | no disponible | MIT (según configuración de serie) | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada; la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo etiqueta como "research artifact" y remite a los informes del estudio para el alcance; no está pensado para producción.
- Sesgos conocidos: no documentados explícitamente, pero al estar ajustado solo en inglés sobre GSM8K, es esperable sesgo hacia problemas matemáticos escolares en inglés.
- Riesgo de alucinación: no evaluado en la información disponible; en tareas matemáticas el scorer numérico mitiga parcialmente el riesgo, pero no se reportan métricas de fidelidad.
- Limitaciones de idioma: el rendimiento cae drásticamente fuera del inglés (jv ~24 %, min ~24 %, su ~24 %), lo que desaconseja su uso en esos idiomas.
- Restricción de licencia: la model card declara MIT, pero el campo de licencia del Hub figura como no disponible; además, el modelo base `meta-llama/Llama-3.2-3B-Instruct` está sujeto a la Llama 3.2 Community License, cuyos términos pueden prevalecer sobre el ajuste derivado. Verificar antes de uso comercial.
- Cobertura del dataset de entrenamiento: 914 filas con cobertura 0.914, lo que implica que parte del conjunto no se utilizó; el impacto no está cuantificado.
- Los valores base y delta de la evaluación figuran como `?`, por lo que no se puede confirmar la mejora real frente al modelo base.
- No se documentan requisitos de hardware, latencia ni throughput, lo que dificulta planificar despliegues.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r6
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Datasets de evaluación:
  - https://huggingface.co/datasets/sanggusti/gsm8k-en
  - https://huggingface.co/datasets/sanggusti/gsm8k-id
  - https://huggingface.co/datasets/sanggusti/gsm8k-jv
  - https://huggingface.co/datasets/sanggusti/gsm8k-min
  - https://huggingface.co/datasets/sanggusti/gsm8k-su
- Repositorio del estudio (referenciado en la model card, sin URL directa): configuración `configs/series/s01c_language_medium.yaml`, pines `data/dataset_revisions.json`, ledger `docs/experiments.md` sección 3.
