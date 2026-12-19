# sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r8

## Resumen

El modelo `gsm8k-su-s01c_language_medium-llama32-3b-sft-r8` es un checkpoint de ajuste fino mediante LoRA sobre `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` como parte de un estudio de ajuste por preferencias nativo (serie `s01c_language_medium`). El objetivo es especializar un modelo de 3 000 millones de parámetros en la resolución de problemas matemáticos de tipo GSM8K en el idioma `su` (código ISO 639-1 del sundanés, dentro de la categoría de lenguas indonesias de bajos recursos). El entrenamiento se realizó con la técnica RFT-SFT (rejection fine-tuning seguido de supervisión directa) sobre el dataset `sanggusti/gsm8k-su-rft`, que contiene 390 filas.

El modelo se distribuye como adaptador LoRA en formato safetensors y está etiquetado como artefacto de investigación. Su relevancia radica en que documenta de forma reproducible una metodología de ajuste para lenguas de bajos recursos, con hiperparámetros, pines de revisión de datos y un protocolo de evaluación con intervalos de confianza de Wilson. No obstante, el rendimiento reportado en la tarea objetivo es bajo (0,2949 de precisión sobre 1319 ejemplos), lo que lo sitúa como una pieza experimental más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), con adaptador LoRA |
| Parametros totales | 3B (modelo base `meta-llama/Llama-3.2-3B-Instruct`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (solo se indica safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | `su` (sundanes, segun la model card); el modelo base soporta multilingue, pero no se detalla |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3B parámetros con atención causal estándar. Sobre él se aplica un adaptador LoRA con rango `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y módulos entrenables `all-linear` (o_proj, up_proj, q_proj, v_proj, down_proj, gate_proj, k_proj). El ajuste se realiza con la técnica RFT-SFT (rejection fine-tuning seguido de supervisión directa) sobre 390 filas del dataset `sanggusti/gsm8k-su-rft` (revisión `aea949aa550a4a515552406caf98c40807848b02`).

Los hiperparámetros documentados son: `batch_size=4`, `learning_rate=2e-4`, scheduler coseno con `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, `n_epochs=3`, `scheduler_num_cycles=0.5`, `train_on_inputs=True` y semilla 88. No se documenta el número total de tokens de entrenamiento ni la composición completa del dataset más allá de las 390 filas referenciadas.

## Capacidades

- Generación de texto conversacional en formato chat, heredada del modelo base instruct.
- Resolución de problemas matemáticos de tipo GSM8K, objetivo declarado del ajuste.
- Razonamiento paso a paso (el dataset de origen y el scorer `numeric_match_locale` sugieren respuestas con cadena de razonamiento y respuesta numérica final).
- Soporte multilingüe del modelo base, aunque el ajuste se orienta al código `su`.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Investigación en ajuste de lenguas de bajos recursos: el checkpoint sirve como referencia reproducible para comparar técnicas de RFT-SFT sobre un modelo pequeño y un dataset pequeño, con pines de revisión y protocolo de evaluación documentados.
- Evaluación de pipelines de fine-tuning LoRA: los hiperparámetros y la configuración de módulos entrenables permiten replicar el experimento y medir el impacto de variaciones (rango, alpha, épocas) sobre la precisión en GSM8K-sundanés.
- Generación de problemas matemáticos escolares en sundanés: el modelo puede producir explicaciones paso a paso en `su` para material educativo, siempre que se valide la corrección numérica con un scorer como `numeric_match_locale`.
- Benchmark de referencia para modelos de 3B en tareas de razonamiento numérico multilingüe: útil como línea base negativa o comparativa frente a modelos más grandes o ajustados con más datos.
- Estudio de calibración y alucinación en modelos pequeños: la baja precisión reportada (≈29 %) permite analizar patrones de error en razonamiento aritmético con ventanas de contexto largas (hasta 2048 tokens de decodificación).
- Prototipado de asistentes de refuerzo escolar en sundanés: integrable en entornos de investigación con `transformers` o `text-generation-inference` para pruebas de concepto, no para despliegue en producción.

## Benchmarks y rendimiento

| Eval | Condicion | Accuracy | n | Base | Delta |
|---|---|---|---|---|---|
| su | native, contrast base | 0.2949 [0.271, 0.320] | 1319 | ? | ? |

Scorer utilizado: `numeric_match_locale` (primario), temperatura de decodificación 0.0, máximo de 2048 tokens. Los intervalos son de Wilson al 95 %. No hay referencia del modelo base disponible en la matriz de evaluación (`Base = ?`, `Delta = ?`).

## Requisitos de hardware

- El modelo base es de 3B parámetros; el adaptador LoRA añade un peso mínimo (rango 16 sobre módulos lineales).
- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6-7 GB para pesos, más overhead de KV cache; no se proporciona una cifra oficial en la información disponible.
- Cabe en GPU de consumo como RTX 3090, RTX 4090 (24 GB) sin cuantización; en GPUs de 8-12 GB requeriría cuantización a 8 bits o 4 bits, no documentada por el autor.
- GPU de datacenter recomendadas: A100, H100 o L40S para mayor throughput y contexto largo.
- Opciones de despliegue: `transformers` (librería declarada), `text-generation-inference` (tag `text-generation-inference` y `endpoints_compatible`). No se documenta compatibilidad con `llama.cpp`, `Ollama`, `vLLM` ni `TGI` en la model card, aunque al ser un adaptador LoRA sobre Llama 3.2 podría fusionarse con el base para usar esos motores.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K-su | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r8` | 3B (LoRA sobre Llama 3.2 3B Instruct) | no disponible | 0.2949 (n=1319) | MIT | Hugging Face |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3B | no disponible en la informacion | no disponible (Base = ?) | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | 3B | no disponible | no disponible | MIT | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada; la comparación con el modelo base queda marcada como no disponible en la propia model card.

## Limitaciones y advertencias

- Artefacto de investigación: la model card lo declara explícitamente y remite a los informes del estudio para el alcance; no está pensado para producción.
- Precisión baja en la tarea objetivo: 0,2949 sobre 1319 ejemplos, con intervalo de Wilson [0,271, 0,320]; aproximadamente 7 de cada 10 respuestas fallan en el scorer numérico.
- Dataset de entrenamiento muy pequeño (390 filas), lo que limita la generalización y aumenta el riesgo de sobreajuste.
- No se documenta la composición del dataset ni el número de tokens de entrenamiento, lo que dificulta evaluar sesgos.
- Riesgo de alucinación en razonamiento aritmético: al ser un modelo de 3B ajustado con pocos datos, es probable que produzca cadenas de razonamiento plausibles pero incorrectas.
- Cobertura lingüística restringida al código `su` en el ajuste; el comportamiento en otros idiomas depende del modelo base y no está evaluado.
- Licencia MIT en el adaptador, pero el uso del modelo base `meta-llama/Llama-3.2-3B-Instruct` está sujeto a la Llama 3.2 Community License, con restricciones adicionales para uso comercial y despliegue a gran escala.
- No se documentan cuantizaciones oficiales ni pruebas de despliegue en motores de inferencia más allá de `transformers` y `text-generation-inference`.
- El tamaño del repositorio (6,5 GB) es superior al esperado para un adaptador LoRA puro sobre un modelo de 3B, lo que sugiere que puede incluir pesos fusionados o artefactos adicionales; no se detalla en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r8
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-su
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código ni demos adicionales.
