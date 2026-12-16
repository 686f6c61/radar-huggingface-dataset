# sanggusti/dev-gsm8k-en-1epoch-r1

## Resumen

`sanggusti/dev-gsm8k-en-1epoch-r1` es un checkpoint de ajuste fino (fine-tuning) mediante LoRA sobre el modelo base `Qwen/Qwen3.5-2B`, desarrollado por el usuario sanggusti como parte de un estudio de "native-preference-tuning" (ejecución de desarrollo no registrada). El modelo está especializado en la resolución de problemas matemáticos de primaria en inglés, entrenado específicamente sobre un subconjunto del dataset GSM8K (`sanggusti/gsm8k-en-rft`, 914 filas).

El modelo emplea la arquitectura `qwen3_5_text` del base Qwen3.5-2B y se distribuye en formato safetensors con un tamaño de repositorio de 3,9 GB. Su relevancia radica en ser un ejemplo de ajuste LoRA de bajo coste (r=16, alpha=32) aplicado a una tarea concreta de razonamiento matemático, con una precisión reportada de 0,6823 (68,23 %) en el split de evaluación en inglés.

Se trata de un checkpoint de desarrollo (pilot/smoke run), no un modelo de producción, y no cuenta con licencia explícita en los metadatos de Hugging Face (aunque la model card declara MIT).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (transformer, modelo base Qwen/Qwen3.5-2B) |
| Parametros totales | no disponible (el recuento en HF no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT (según model card); no disponible en metadatos de HF |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 con arquitectura `qwen3_5_text`. El ajuste se realizó mediante LoRA (Low-Rank Adaptation) con rango `lora_r=16`, `lora_alpha=32` y `lora_dropout=0.05`, aplicado sobre los módulos `down_proj`, `in_proj_z`, `q_proj`, `in_proj_qkv`, `gate_proj`, `in_proj_a`, `k_proj`, `o_proj`, `out_proj`, `v_proj`, `in_proj_b` y `up_proj`. El método de entrenamiento se denomina RFT-SFT (Rejection Fine-Tuning / Supervised Fine-Tuning) sobre 914 filas del dataset `sanggusti/gsm8k-en-rft` (revisión `5c8d0bac27dd53837dab067dc344a30ebf727b77`), con cobertura 0,914 y una sola época (según el nombre del checkpoint: `1epoch`).

No se documentan en la información disponible innovaciones técnicas adicionales como decodificación especulativa, attention linear ni detalles sobre el número total de tokens de entrenamiento o la composición completa del dataset más allá de las 914 filas citadas. Los hiperparámetros más allá del nombre de la ejecución no están registrados en el repositorio.

## Capacidades

- Generación de texto en inglés orientada a la resolución de problemas matemáticos de primaria (GSM8K).
- Razonamiento aritmético de varios pasos (multi-step reasoning) en el dominio matemático.
- Evaluación mediante el scorer `numeric_match_locale` (coincidencia numérica), lo que indica que el modelo está afinado para producir respuestas numéricas finales.
- Decodificación con temperatura 0.0 y hasta 2048 tokens máximos en la evaluación reportada.
- Capacidades de tool calling / function calling: no disponible.
- Capacidades de agentes: no disponible.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- **Resolución de problemas matemáticos de primaria en inglés**: el modelo puede recibir enunciados de problemas aritméticos y generar la respuesta numérica final, gracias al ajuste específico sobre GSM8K en inglés y al scorer `numeric_match_locale` usado en su evaluación.
- **Generación de ejercicios matemáticos con solución**: puede utilizarse para producir cadenas de razonamiento (chain-of-thought) y respuestas finales en tareas de aritmética elemental, aprovechando el ajuste RFT-SFT sobre 914 filas de datos de razonamiento.
- **Evaluación comparativa de técnicas de ajuste LoRA**: sirve como checkpoint de referencia en estudios de preferencia nativa (native-preference-tuning) para comparar configuraciones de LoRA (r=16, alpha=32) sobre Qwen3.5-2B.
- **Prototipado de asistentes educativos**: al estar afinado en inglés y en problemas de primaria, puede integrarse en prototipos de tutores matemáticos para estudiantes angloparlantes, con la advertencia de que es un checkpoint de desarrollo.
- **Investigación en fine-tuning de bajo coste**: el checkpoint documenta hiperparámetros LoRA y un pipeline reproducible (dataset con revisión fijada, exports de evaluación), útil como plantilla para experimentos de ajuste sobre modelos de 2B parámetros.
- **Generación de datos sintéticos de razonamiento matemático**: el modelo puede emplearse para generar trazas de razonamiento en inglés que luego se filtren o validen por coincidencia numérica antes de incorporarlas a datasets de entrenamiento.

## Benchmarks y rendimiento

| Eval | Condicion | Accuracy | n | Base | Delta | Eval data |
|---|---|---|---|---|---|---|
| en | dev eval (fuera de la matriz) | 0,6823 [0,657, 0,707] (Wilson 95 %) | 1319 | ? | ? | `sanggusti/gsm8k-en@7b1298ef` |

El scorer utilizado es `numeric_match_locale` (primario), con temperatura de decodificación 0,0 y máximo de 2048 tokens. Los intervalos son de Wilson al 95 %. La referencia base y el delta no están disponibles ("?" en la model card).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el recuento de parámetros en HF no está verificado y no se infiere del tamaño de pesos; el repositorio ocupa 3,9 GB en safetensors).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card declara `library_name: transformers`, por lo que el despliegue estándar es mediante la librería Transformers. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/dev-gsm8k-en-1epoch-r1 | no disponible | no disponible | 0,6823 accuracy en GSM8K-en (n=1319) | MIT (model card) / no disponible en HF | Hugging Face (142 descargas) |
| Qwen/Qwen3.5-2B (base) | 2B (según nombre) | no disponible | referencia base no disponible | no disponible | Hugging Face |
| Otros checkpoints LoRA sobre Qwen3.5-2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (ajustes LoRA de 2B parámetros para GSM8K) más allá del modelo base citado.

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): los hiperparámetros más allá del nombre de la ejecución no están registrados en el repositorio, lo que limita la reproducibilidad completa.
- Solo soporta inglés; no se declaran capacidades multilingües.
- Especializado en GSM8K (problemas matemáticos de primaria); su rendimiento fuera de ese dominio no está documentado.
- Riesgo de alucinación: no evaluado en la información disponible; el scorer numérico puede ocultar trazas de razonamiento incorrectas que coincidan con la respuesta final.
- Licencia: la model card declara MIT, pero los metadatos de Hugging Face no incluyen licencia; conviene verificar antes de uso comercial.
- No se documentan sesgos conocidos ni limitaciones de contexto.
- Al ser un ajuste LoRA sobre un modelo base de 2B, la calidad del razonamiento está acotada por el base y por las 914 filas de entrenamiento.
- No se han publicado datos de tool calling, agentes ni capacidades multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-en-1epoch-r1
- Dataset de entrenamiento: `sanggusti/gsm8k-en-rft` (revisión `5c8d0bac27dd53837dab067dc344a30ebf727b77`)
- Dataset de evaluación: `sanggusti/gsm8k-en@7b1298ef`
- Modelo base: `Qwen/Qwen3.5-2B` (https://huggingface.co/Qwen/Qwen3.5-2B)
