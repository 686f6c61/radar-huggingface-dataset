# sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r7

## Resumen

`sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r7` es un checkpoint de ajuste fino (SFT con LoRA) derivado de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` como parte de un estudio de preference tuning nativo sobre lenguas de bajos recursos. El modelo está especializado en la lengua `min` (minangkabau) y en la resolución de problemas aritméticos del conjunto GSM8K traducido a ese idioma.

Se trata de un artefacto de investigación, no de un modelo de propósito general: el autor lo describe explícitamente como "research artifact" y su evaluación se limita a una única métrica (`numeric_match_locale`) sobre un split de 1319 ejemplos, con una precisión de 0,3889 (intervalo de Wilson al 95 %: 0,363-0,416). El entrenamiento se realizó sobre 427 filas del dataset `sanggusti/gsm8k-min-rft` durante 3 épocas con LoRA de rango 16 sobre todos los módulos lineales.

Su relevancia es acotada pero clara: documenta una receta reproducible (configuración de serie, revisiones de dataset fijadas y exportaciones de evaluación) para adaptar un modelo de 3B a una lengua de bajos recursos mediante RFT-SFT, y sirve como punto de comparación dentro de una serie de experimentos con distintas condiciones de idioma y semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajustado con LoRA |
| Parametros totales | 3B (modelo base `meta-llama/Llama-3.2-3B-Instruct`); recuento de parámetros del repo sin verificar |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del base Llama 3.2 3B Instruct, no confirmada aquí) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | `min` (minangkabau) según el campo `language`; no se documenta cobertura multilingüe adicional |
| Licencia | MIT (según el frontmatter de la model card) |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3B parámetros, y aplica un ajuste fino supervisado (SFT) con LoRA en el marco de un estudio de "native preference tuning" (condición `s01c_language_medium`, semilla 77). Los hiperparámetros documentados son: `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`, módulos objetivo `['up_proj', 'down_proj', 'o_proj', 'v_proj', 'q_proj', 'gate_proj', 'k_proj']` (todos los lineales), `batch_size=4`, `learning_rate=0.0002`, scheduler coseno con `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0` y 3 épocas. Se entrena sobre las entradas (`train_on_inputs=True`).

Los datos de entrenamiento provienen de `sanggusti/gsm8k-min-rft`, revisión `96d00c7cb03a11a0fd14e16ef71b2fbe3488bd63`, con 427 filas y una cobertura declarada de 0,427. No se documenta el número de tokens de entrenamiento, la composición completa del dataset ni si hubo etapas adicionales de RLHF o DPO más allá del procedimiento RFT-SFT indicado. La evaluación se realizó con el scorer `numeric_match_locale`, temperatura de decodificación 0,0 y un máximo de 2048 tokens.

## Capacidades

- Generación de texto y resolución de problemas aritméticos de tipo GSM8K en lengua `min` (minangkabau).
- Razonamiento numérico de varios pasos orientado a obtener una respuesta numérica final (scorer `numeric_match_locale`).
- Ajuste fino sobre un modelo instruct, por lo que conserva el formato de conversación del base Llama 3.2 3B Instruct (no documentado explícitamente en la model card).
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso general: no disponible (no documentado).
- Capacidades multilingües: únicamente se declara `min`; no se documenta cobertura de otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Evaluación de recetas de ajuste fino para lenguas de bajos recursos: el checkpoint sirve como referencia reproducible dentro de la serie `s01c_language_medium` para comparar condiciones de idioma y semillas sobre GSM8K-min.
- Investigación en preference tuning nativo: permite analizar cómo un SFT con LoRA sobre 427 filas afecta a la precisión aritmética en minangkabau frente al modelo base.
- Línea base para experimentos de RFT: al estar documentados los pines de dataset y la configuración de entrenamiento, se puede replicar o extender el experimento con otras semillas o rangos de LoRA.
- Generación de respuestas aritméticas en minangkabau para conjuntos de evaluación: útil para validar scorers numéricos locales (`numeric_match_locale`) y pipelines de evaluación multilingüe.
- Estudio de transferencia desde un modelo instruct de 3B a una lengua de bajos recursos: permite medir cuánta capacidad aritmética se conserva tras un ajuste fino ligero.
- Prototipado de asistentes educativos en minangkabau: con la cautela de que la precisión medida es del 38,89 %, solo es adecuado para experimentación y no para despliegue en producción sin validación adicional.

## Benchmarks y rendimiento

| Eval | Condicion | Accuracy | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| min | native, contrast base | 0,3889 [0,363, 0,416] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-min@d468efb6` |

El scorer empleado es `numeric_match_locale` con temperatura 0,0 y máximo de 2048 tokens; los intervalos son de Wilson al 95 %. La model card no reporta el valor del modelo base ni el delta en puntos de precisión (aparecen como "?" en la tabla original). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa no verificada, un modelo de 3B en fp16 requiere del orden de 6-7 GB de VRAM, y en cuantizaciones de 4 bits del orden de 2-3 GB; estos valores no están confirmados por el autor.
- GPU recomendadas: no disponible. El tamaño del repo (6,5 GB) sugiere pesos en precisión completa o mixta, pero no se documenta el despliegue.
- Cabe en GPU de consumo: no confirmado; por tamaño de parámetros del base (3B) sería viable en GPUs de consumo con suficiente VRAM, pero no hay datos del autor.
- Opciones de despliegue: se declara la librería `transformers`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r7` | 3B (base Llama 3.2 3B Instruct) | no disponible | 0,3889 en GSM8K-min (n=1319) | MIT (model card) | Hugging Face, 133 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3B | no disponible en esta ficha | no disponible (el delta frente al base no se reporta) | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | 3B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Artefacto de investigación: el autor lo etiqueta explícitamente como "Research artifact; see the study reports for scope", sin garantías de robustez en producción.
- Precisión limitada: 0,3889 (38,89 %) en GSM8K-min, con intervalo de Wilson [0,363, 0,416]; no es adecuado para tareas aritméticas críticas sin validación.
- Cobertura de datos reducida: solo 427 filas de entrenamiento con cobertura declarada de 0,427, lo que limita la generalización.
- Sesgos conocidos: no disponibles; no se documenta análisis de sesgos.
- Riesgo de alucinación: no evaluado en la model card; al ser un modelo de 3B ajustado con pocos datos, el riesgo en dominios fuera de GSM8K-min no está caracterizado.
- Limitaciones de idioma: solo se declara `min` (minangkabau); no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Restricciones de licencia: la model card declara MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` está sujeto a la Llama 3.2 Community License; conviene verificar la compatibilidad de ambas licencias antes de un uso comercial.
- Caveat para producción: no se documentan cuantizaciones, requisitos de hardware, latencia ni formato de prompt; cualquier despliegue requeriría validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r7
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-min
