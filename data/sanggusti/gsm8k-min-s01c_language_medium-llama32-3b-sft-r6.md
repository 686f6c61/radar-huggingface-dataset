# sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r6

## Resumen

`gsm8k-min-s01c_language_medium-llama32-3b-sft-r6` es un checkpoint de ajuste fino mediante LoRA sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`, desarrollado por el usuario `sanggusti` como parte de un estudio de ajuste fino con preferencias nativas (RFT-SFT). El modelo está especializado en el idioma min (minangkabau, una lengua regional de Indonesia) y se ha entrenado sobre un subconjunto de 427 filas del dataset `sanggusti/gsm8k-min-rft`, orientado a tareas de razonamiento matemático.

Se trata de un artefacto de investigación con licencia MIT que hereda la arquitectura transformer de Llama 3.2 3B Instruct (3.000 millones de parámetros, ventana de contexto de 128.000 tokens en el modelo base). Su relevancia radica en que documenta un experimento reproducible de ajuste fino en un idioma de bajos recursos, con hiperparámetros y resultados de evaluación publicados de forma transparente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.2 3B Instruct) con adaptadores LoRA |
| Parametros totales | 3.000 millones (modelo base); LoRA con rango r=16 sobre todas las capas lineales |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | min (minangkabau); el modelo base soporta multilingüe, pero el ajuste se centra en min |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3.000 millones de parámetros. Sobre él se aplicó un ajuste fino con LoRA (r=16, alpha=32, dropout=0,05) en todos los módulos lineales (`gate_proj`, `up_proj`, `k_proj`, `down_proj`, `o_proj`, `v_proj`, `q_proj`). El entrenamiento usó 427 filas del dataset `sanggusti/gsm8k-min-rft` (revisión `96d00c7cb03a11a0fd14e16ef71b2fbe3488bd63`), con `batch_size=4`, `learning_rate=0,0002`, 3 épocas, scheduler coseno con `warmup_ratio=0,03` y `train_on_inputs=True`. El método se denomina RFT-SFT (Rejection Fine-Tuning + Supervised Fine-Tuning) dentro de un estudio de preferencia nativa.

No se dispone de información sobre el número total de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron etapas adicionales de RLHF o DPO más allá del RFT-SFT descrito.

## Capacidades

- Generación de texto en idioma min (minangkabau) y, por herencia del modelo base, en otros idiomas.
- Razonamiento matemático orientado a problemas de tipo GSM8K, evaluado con el scorer `numeric_match_locale`.
- Conversación multi-turno (el modelo base es Instruct y el ajuste mantiene el formato conversacional).
- Capacidad de seguir instrucciones y responder en formato chat.
- No se documenta soporte explícito de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Evaluación de razonamiento matemático en minangkabau: el modelo permite medir la precisión de un LLM de 3B en problemas aritméticos de tipo GSM8K en un idioma de bajos recursos, con datos de evaluación públicos (`sanggusti/gsm8k-min`).
- Investigación reproducible sobre ajuste fino con LoRA: los hiperparámetros y la revisión del dataset están fijados, lo que permite replicar el experimento y comparar variantes de la serie `s01c_language_medium`.
- Punto de partida para ajustes posteriores en lenguas regionales de Indonesia: el checkpoint sirve como base para experimentos de SFT o DPO en min y otros idiomas relacionados.
- Generación de respuestas conversacionales en min: útil para prototipos de asistentes en comunidades que hablan minangkabau, siempre que se valide la calidad lingüística.
- Benchmark de referencia para estudios de preferencia: al formar parte de una matriz de experimentos con seeds y configuraciones controladas, permite comparar métodos RFT-SFT frente a otras variantes.
- Docencia y formación en ajuste fino: el modelo ilustra un flujo completo de LoRA sobre un modelo Instruct de 3B con evaluación estandarizada.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| min | native, contrast base | 0,4064 [0,380; 0,433] (Wilson 95 %) | 1319 | ? | ? | `sanggusti/gsm8k-min@d468efb6` |

La evaluación se realizó con el scorer `numeric_match_locale`, temperatura de decodificación 0,0 y máximo de 2048 tokens. No hay referencia del modelo base disponible en la matriz de evaluación, por lo que no se puede calcular la mejora respecto al base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repo (6,5 GB) incluye pesos del modelo base y adaptadores, pero no se detalla la huella de inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la información; un modelo de 3B en precisión reducida suele ser viable en GPU de consumo, pero no hay datos específicos publicados.
- Opciones de despliegue: el modelo declara compatibilidad con `transformers` y `text-generation-inference` (endpoints_compatible). No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r6` | 3B (LoRA sobre Llama 3.2 3B Instruct) | 128.000 tokens (base) | MIT | Hugging Face |
| `meta-llama/Llama-3.2-3B-Instruct` | 3B | 128.000 tokens | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | 3B | 128.000 tokens | MIT | Hugging Face (no verificados en la información) |

No se dispone de resultados de benchmarks comparativos con modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente "Research artifact; see the study reports for scope", por lo que no está validado para uso en producción.
- Riesgo de alucinación inherente a un modelo de 3B ajustado con solo 427 filas de entrenamiento.
- Cobertura limitada del dataset de entrenamiento (427 filas, cobertura 0,427), lo que puede provocar sobreajuste y baja generalización fuera del dominio GSM8K.
- El idioma principal del ajuste es min (minangkabau); el rendimiento en otros idiomas depende del modelo base y no está evaluado.
- La licencia MIT del checkpoint no exime de las restricciones de la licencia del modelo base Llama 3.2, que debe revisarse antes de uso comercial.
- No hay referencia del modelo base en la evaluación, por lo que no se puede atribuir la precisión de 0,4064 a una mejora real del ajuste.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r6
- Dataset de entrenamiento: `sanggusti/gsm8k-min-rft` (revisión `96d00c7cb03a11a0fd14e16ef71b2fbe3488bd63`)
- Dataset de evaluación: `sanggusti/gsm8k-min@d468efb6`
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
