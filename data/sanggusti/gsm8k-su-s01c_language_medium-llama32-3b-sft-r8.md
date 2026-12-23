# sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r8

## Resumen

`gsm8k-su-s01c_language_medium-llama32-3b-sft-r8` es un checkpoint de ajuste fino publicado por el usuario sanggusti sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`. Se trata de un adaptador LoRA entrenado con la técnica RFT-SFT (rejection sampling fine-tuning con supervisión) dentro de un estudio de ajuste por preferencias nativas denominado `s01c_language_medium`, con semilla 88. El objetivo del entrenamiento es mejorar el razonamiento matemático en el idioma `su` (sundanés) sobre el conjunto de datos GSM8K traducido y adaptado (`sanggusti/gsm8k-su-rft`).

El modelo es un artefacto de investigación orientado a lenguas de bajos recursos, en línea con la etiqueta `indonesian-languages` de la model card. No introduce cambios arquitectónicos: hereda la arquitectura Llama 3.2 de 3B parámetros del modelo base y aplica un adaptador LoRA de rango 16 sobre todos los módulos lineales. Su relevancia radica en documentar una receta reproducible de ajuste con preferencias para una tarea concreta (GSM8K en sundanés) y en publicar métricas de evaluación con intervalos de confianza Wilson al 95%.

El checkpoint tiene 205 descargas y 0 likes en el momento de la consulta, con un tamaño de repositorio de 6,5 GB. La licencia declarada es MIT, aunque el modelo base subyacente (`meta-llama/Llama-3.2-3B-Instruct`) tiene su propia licencia de comunidad que debe respetarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), con adaptador LoRA |
| Parametros totales | No disponible (modelo base de 3B; el recuento de parámetros del adaptador no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Llama 3.2 3B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `su` (sundanés) según la model card; el modelo base soporta multilingüe |
| Licencia | MIT (checkpoint); el modelo base tiene licencia propia de Meta |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3B parámetros. Sobre él se aplica un ajuste fino con LoRA de rango 16 (`lora_r=16`), `lora_alpha=32`, `lora_dropout=0.05` y módulos objetivo `o_proj`, `up_proj`, `q_proj`, `v_proj`, `down_proj`, `gate_proj` y `k_proj` (todos los lineales). El entrenamiento usa `batch_size=4`, `learning_rate=0.0002`, scheduler coseno con `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, 3 épocas y `train_on_inputs=True`.

Los datos de entrenamiento provienen del dataset `sanggusti/gsm8k-su-rft` (revisión `aea949aa550a4a515552406caf98c40807848b02`), con 390 filas y una cobertura de 0.390. La técnica es RFT-SFT (rejection sampling fine-tuning con supervisión), un enfoque de ajuste por preferencias nativas que filtra muestras generadas por el modelo y entrena con las de mayor calidad. El estudio se enmarca en la serie `s01c_language_medium` y el ledger de experimentos está documentado en `docs/experiments.md` (sección 3).

## Capacidades

- Generación de texto conversacional en sundanés (`su`) y, por herencia del modelo base, en otros idiomas.
- Razonamiento matemático de tipo GSM8K (problemas aritméticos de varios pasos) en el idioma de entrenamiento.
- Ajuste por preferencias nativas mediante RFT-SFT, orientado a mejorar la calidad de las respuestas frente al modelo base.
- Capacidad conversacional multi-turno heredada de `Llama-3.2-3B-Instruct`.
- Soporte de tool calling y function calling heredado del modelo base (no se documenta explícitamente en la model card).
- Capacidades multilingües generales del modelo base, aunque el ajuste se centra en `su`.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Evaluación de investigación en lenguas de bajos recursos: el checkpoint sirve como artefacto reproducible para medir el efecto de RFT-SFT sobre GSM8K en sundanés, con métricas y semilla documentadas.
- Generación de respuestas matemáticas en sundanés: útil para prototipos de tutores aritméticos en entornos educativos locales, aprovechando la ventana de contexto del modelo base.
- Ajuste adicional (continual fine-tuning): al ser un adaptador LoRA sobre Llama 3.2 3B, puede servir como punto de partida para experimentos posteriores con otros datasets en `su`.
- Comparación de métodos de ajuste por preferencias: el checkpoint forma parte de una matriz de experimentos (`s01c_language_medium`) que permite comparar configuraciones y semillas.
- Integración en pipelines de `text-generation-inference` y endpoints compatibles: la model card declara compatibilidad con TGI y endpoints, lo que facilita su despliegue en servicios de inferencia.
- Estudio de sesgos y cobertura lingüística: al estar entrenado con solo 390 filas, es útil para analizar cómo el ajuste con datos escasos afecta al rendimiento en lenguas minoritarias.
- Generación de texto conversacional en sundanés para prototipos de atención al cliente local, siempre que se valide la calidad frente al modelo base.

## Benchmarks y rendimiento

La model card reporta una única evaluación con el scorer `numeric_match_locale` (temperatura de decodificación 0.0, `max_tokens=2048`), con intervalos Wilson al 95%. No hay referencia del modelo base disponible en la matriz de evaluación.

| Eval | Condición | Accuracy | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| su | native, contrast base | 0.2949 [0.271, 0.320] | 1319 | ? | ? | `sanggusti/gsm8k-su@f1708e79` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El modelo base es de 3B parámetros y el repositorio ocupa 6,5 GB, pero no se especifica el tamaño de los pesos del adaptador ni las cuantizaciones disponibles.
- GPU recomendadas: no disponible. Por el tamaño del modelo base (3B), cabría esperar ejecución en GPU consumer de gama alta (por ejemplo, RTX 4090) y en GPU de datacenter (A100, H100), pero no hay datos confirmados en la información proporcionada.
- Compatibilidad con GPU consumer: no disponible de forma explícita; depende del formato de pesos y de la cuantización elegida.
- Opciones de despliegue: `transformers`, `text-generation-inference` (TGI) y endpoints compatibles, según los tags de la model card. No se documentan opciones como llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en GSM8K-su | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r8` | Base 3B + LoRA (r=16) | No disponible | 0.2949 [0.271, 0.320] (n=1319) | MIT (checkpoint) | Hugging Face |
| `meta-llama/Llama-3.2-3B-Instruct` (modelo base) | 3B | No disponible en la información | No evaluado en la matriz | Licencia de comunidad de Meta | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | Base 3B + LoRA | No disponible | No disponible | MIT (según el autor) | No disponible en la información |

No se dispone de datos de rendimiento de modelos comparables en GSM8K en sundanés en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente "Research artifact; see the study reports for scope", por lo que no está validado para producción.
- Datos de entrenamiento muy limitados: solo 390 filas con cobertura 0.390, lo que limita la generalización y aumenta el riesgo de sobreajuste.
- Riesgo de alucinación: al ser un ajuste sobre un modelo de 3B con datos escasos, la precisión en problemas matemáticos fuera de la distribución de GSM8K no está garantizada.
- Sesgos conocidos: no se documentan sesgos específicos, pero el modelo hereda los del modelo base y los del dataset traducido.
- Limitaciones de idioma: el ajuste se centra en `su` (sundanés); el rendimiento en otros idiomas no está evaluado en la información disponible.
- Restricciones de licencia: aunque el checkpoint declara MIT, el modelo base `meta-llama/Llama-3.2-3B-Instruct` está sujeto a la licencia de comunidad de Meta, que debe cumplirse para uso comercial.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- No hay referencia del modelo base en la evaluación (`Base: ?`, `Delta: ?`), por lo que no se puede cuantificar la mejora atribuible al ajuste.
- No se documentan cuantizaciones disponibles, lo que dificulta estimar requisitos de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r8
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-su
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
