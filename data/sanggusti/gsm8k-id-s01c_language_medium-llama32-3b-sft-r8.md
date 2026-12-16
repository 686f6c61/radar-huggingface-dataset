# sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r8

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r8` es un checkpoint de ajuste fino mediante LoRA y SFT (RFT-SFT) sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`, desarrollado por el usuario `sanggusti` como parte de un estudio de "native-preference-tuning" (configuración de serie `s01c_language_medium`, semilla 88). El objetivo del ajuste es mejorar el razonamiento matemático en indonesio (`id`) sobre el conjunto de datos `sanggusti/gsm8k-id-rft`, una traducción/adaptación al indonesio del benchmark GSM8K.

El modelo se enmarca en la categoría de recursos lingüísticos de baja disponibilidad (low-resource) y se distribuye como artefacto de investigación. La model card reporta una precisión de 0,6550 (intervalo de Wilson del 95 %: [0,629, 0,680]) sobre 1319 ejemplos del split de evaluación `sanggusti/gsm8k-id@4123fdb5`, con decodificación greedy (temperatura 0,0) y un máximo de 2048 tokens generados.

Su relevancia radica en que documenta de forma reproducible un pipeline completo de ajuste fino con LoRA sobre un modelo de 3B para una tarea concreta (razonamiento aritmético en indonesio), con hiperparámetros, revisión del dataset y protocolo de evaluación explícitos, lo que facilita la replicación y la comparación con otros checkpoints de la misma serie.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino con LoRA sobre todas las capas lineales |
| Parametros totales | No disponible (el modelo base Llama-3.2-3B-Instruct tiene ~3,2B; el checkpoint es un adaptador/merge LoRA sobre esa base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Llama-3.2-3B-Instruct soporta 128k tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | No disponible (formato safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Indonesio (`id`), según el campo `language: [id]` de la model card |
| Licencia | MIT (según frontmatter de la model card); el modelo base Llama 3.2 tiene su propia licencia comunitaria de Meta |
| Formato de pesos | safetensors (librería `transformers`; tamaño del repo 6,5 GB) |

## Arquitectura y entrenamiento

El checkpoint parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de la familia Llama 3.2. El ajuste se realizó con LoRA (`r=16`, `alpha=32`, `dropout=0.05`) sobre todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`), con `train_on_inputs=True`. El entrenamiento usó 3 épocas, `batch_size=4`, `learning_rate=2e-4`, scheduler coseno con `warmup_ratio=0.03`, `weight_decay=0.0` y `max_grad_norm=1.0`.

Los datos de entrenamiento provienen del dataset `sanggusti/gsm8k-id-rft` (revisión `d5054faddb3ab733e15efc48a6542b4ed86cec1a`), con 807 filas y una cobertura de 0,807. El método se denomina RFT-SFT (Rejection Fine-Tuning + Supervised Fine-Tuning) dentro del estudio de "native-preference-tuning". No se documentan detalles sobre el proceso de generación de preferencias, el número total de tokens de entrenamiento ni la composición completa del dataset más allá de las 807 filas citadas.

## Capacidades

- Generación de texto y razonamiento aritmético en indonesio, orientado a problemas de tipo GSM8K (problemas verbales de matemáticas de primaria/secundaria).
- Ajuste específico para seguir instrucciones en indonesio, heredado del modelo base Instruct y reforzado con el SFT en `id`.
- Soporte de conversación multi-turno heredado de Llama-3.2-3B-Instruct (formato chat de Llama 3).
- Capacidad de tool calling / function calling: no documentada explícitamente en la model card; el modelo base Llama 3.2 la soporta, pero no se confirma para este checkpoint.
- Capacidades de agente y razonamiento multi-paso: no documentadas específicamente; el entrenamiento en GSM8K implica razonamiento paso a paso, pero no se detalla un modo de "thinking" explícito.
- Capacidades multilingües: limitadas al indonesio según el campo `language: [id]`; no se documenta soporte para otros idiomas.
- Capacidades especiales (visión, audio, thinking mode): no disponibles.

## Casos de uso

- Resolución de problemas matemáticos verbales en indonesio: el modelo está ajustado específicamente sobre GSM8K traducido al indonesio, por lo que es adecuado para tareas de aritmética de varios pasos en ese idioma, con una precisión reportada de 0,6550 sobre el split de evaluación.
- Evaluación comparativa de métodos de ajuste fino: al ser un artefacto de investigación con hiperparámetros y revisión del dataset documentados, sirve para reproducir y comparar RFT-SFT frente a otras variantes (por ejemplo, otros checkpoints de la serie `s01c_language_medium`).
- Generación de explicaciones paso a paso en indonesio: el entrenamiento sobre GSM8K-RFT favorece respuestas con cadena de razonamiento, útil para asistentes educativos en indonesio.
- Investigación en recursos de baja disponibilidad: el checkpoint es un punto de partida para estudiar cómo el ajuste LoRA sobre un modelo de 3B afecta al rendimiento en tareas matemáticas en un idioma con pocos recursos.
- Prototipado de asistentes educativos en indonesio: con 3B parámetros y formato safetensors, puede desplegarse en entornos con GPU de gama media para pruebas de concepto de tutoría matemática.
- Base para ajustes adicionales: al ser un merge LoRA sobre Llama-3.2-3B-Instruct, puede servir como punto de partida para nuevos ajustes con LoRA en otras tareas en indonesio.
- Evaluación de sesgos y robustez en indonesio: útil como referencia para medir el comportamiento de modelos pequeños en un idioma específico antes de escalar a modelos mayores.

## Benchmarks y rendimiento

La model card reporta un único resultado de evaluación:

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| id | native, contrast base | 0,6550 [0,629, 0,680] | 1319 | ? | ? | `sanggusti/gsm8k-id@4123fdb5` |

El scorer utilizado es `numeric_match_locale` (primario), con temperatura de decodificación 0,0 y máximo de 2048 tokens. Los intervalos son de Wilson al 95 %. La referencia base y el delta no están disponibles en la información proporcionada (aparecen como "?"). No se han publicado resultados de otros benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El tamaño del repo es de 6,5 GB en safetensors; como checkpoint de un modelo de ~3B parámetros, la inferencia en fp16 requeriría aproximadamente 6-7 GB de VRAM, y en cuantización de 8 bits o 4 bits podría reducirse a ~3-4 GB y ~2 GB respectivamente (estimación orientativa, no confirmada en la model card).
- GPU recomendadas: no documentadas en la información proporcionada. Por tamaño, cabría en GPUs consumer como RTX 3090/4090 (24 GB) con holgura, y potencialmente en RTX 3060/4060 (8-12 GB) con cuantización.
- ¿Cabe en GPU consumer? Sí, previsiblemente en GPUs de 8 GB o más con cuantización, y en 16-24 GB sin cuantizar (estimación, no confirmada).
- Opciones de despliegue: `transformers` (librería declarada). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, aunque al ser un modelo Llama 3.2 de 3B sería compatible con ellas en principio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en GSM8K-id | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r8` (este) | ~3B (base) + LoRA | No disponible | 0,6550 (n=1319) | MIT (model card); base Llama 3.2 con licencia comunitaria | Hugging Face, 134 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | ~3,2B | 128k (según documentación de Meta) | No evaluado en esta ficha (delta "?") | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | ~3B (base) | No disponible | No disponible en la información | MIT (según frontmatter) | Hugging Face (no enumerados) |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada más allá del propio checkpoint y su base. La comparativa con alternativas de la misma categoría (modelos de 3B ajustados para matemáticas en indonesio) no está disponible.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente "Research artifact; see the study reports for scope", por lo que no está validado para uso en producción sin evaluación adicional.
- Sesgos conocidos: no documentados. Al estar ajustado sobre un dataset traducido (GSM8K-id), puede heredar sesgos de traducción y de la distribución del dataset original.
- Riesgo de alucinación: no cuantificado. Los modelos de 3B tienden a alucinar en razonamiento matemático complejo; la precisión reportada (0,6550) implica que aproximadamente un tercio de los problemas evaluados no se resuelven correctamente.
- Limitaciones de contexto o idioma: el modelo está orientado a indonesio (`id`); no se documenta rendimiento en otros idiomas. La longitud de contexto no está confirmada en la información proporcionada.
- Restricciones de licencia: la model card declara MIT, pero el modelo base Llama 3.2 está sujeto a la Llama 3.2 Community License de Meta, que impone condiciones adicionales (incluida la atribución y restricciones para empresas con más de 700 millones de usuarios mensuales). Es necesario revisar ambas licencias antes de uso comercial.
- Caveats para producción: no se documentan cuantizaciones, latencia, throughput ni pruebas de robustez; el checkpoint no incluye información sobre el proceso de generación de preferencias (RFT) ni sobre la composición completa del dataset de entrenamiento.
- El campo `base` y `delta` en la tabla de evaluación aparecen como "?" en la model card, lo que impide verificar la mejora frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r8
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft (revisión `d5054faddb3ab733e15efc48a6542b4ed86cec1a`)
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-id (revisión `4123fdb5`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
