# sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-sft-r7

## Resumen

Checkpoint de ajuste fino (LoRA, RFT-SFT) sobre el modelo base `Qwen/Qwen3.5-2B`, desarrollado por el usuario `sanggusti` como artefacto de investigación dentro de un estudio de ajuste de preferencias nativo. El modelo está especializado en razonamiento aritmético de tipo GSM8K en lengua balinesa (`ban`), un idioma de bajos recursos, y su objetivo es mejorar la precisión numérica del modelo base en ese idioma sin degradar significativamente su rendimiento en inglés.

El modelo se entrenó sobre 418 filas del dataset `sanggusti/gsm8k-ban-rft` (revisión `a9eb6632...`), con configuración LoRA (`r=16`, `alpha=32`, `dropout=0.05`, `all-linear`), 3 épocas, `learning_rate=2e-4` y semilla 77. La evaluación con el scorer `numeric_match_locale` (temperatura 0.0, `max_tokens=2048`) muestra una mejora de +8,72 puntos porcentuales en balinés respecto al base (0,2699 frente a 0,1827) y una caída de -2,05 puntos en inglés (0,7703 frente a 0,7908).

Es relevante ahora porque documenta de forma reproducible el compromiso entre mejora en un idioma de bajos recursos y olvido catastrófico en el idioma dominante, con intervalos de confianza Wilson 95 % y referencias fijadas al base. Se trata, no obstante, de un artefacto de investigación con 31 descargas y sin likes, no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, módulo de texto `qwen3_5_text`); adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Balinés (`ban`) como idioma de entrenamiento; inglés (`en`) evaluado para control de olvido |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA (`lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`) aplicado sobre `Qwen/Qwen3.5-2B` con todos los módulos lineales entrenables (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`), lo que sugiere una arquitectura con proyecciones de estado adicionales respecto a un transformer estándar. El método es RFT-SFT (rejection fine-tuning seguido de supervisión fina) en el marco de un estudio de ajuste de preferencias nativo (`s01c_language_medium`).

Los hiperparámetros de entrenamiento son `batch_size=4`, `learning_rate=0.0002`, `lr_scheduler_type=cosine`, `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0`, `n_epochs=3` y `train_on_inputs=True`. Los datos provienen de 418 filas de `sanggusti/gsm8k-ban-rft` (revisión `a9eb6632bc4a022062cccc1dab1c0c42678154cc`), con una cobertura del 0,418 sobre el conjunto de evaluación. No se documentan detalles sobre el corpus de preentrenamiento del modelo base, la composición del dataset más allá de su nombre ni si hubo etapas adicionales de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en balinés (`ban`), orientada a problemas aritméticos de tipo GSM8K.
- Razonamiento matemático de varios pasos en balinés, con una precisión de 0,2699 en el conjunto de evaluación nativo.
- Evaluación de control en inglés: mantiene una precisión de 0,7703 en GSM8K en inglés, lo que indica que conserva parte del razonamiento aritmético aprendido del base.
- Pipeline `text-generation` compatible con la librería `transformers` y con endpoints compatibles (`endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).
- Capacidad multilingüe limitada a los idiomas evaluados: balinés e inglés.

## Casos de uso

- Investigación sobre ajuste de preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de referencia reproducible para medir la ganancia en balinés frente al coste en inglés, con intervalos Wilson 95 % documentados.
- Evaluación de olvido catastrófico: permite comparar la precisión en inglés antes y después del ajuste (-2,05 puntos) en experimentos controlados con el mismo split (`sanggusti/gsm8k-en@675872dd`).
- Replicación de experimentos: los hiperparámetros, la semilla (77) y las revisiones de dataset están fijados, lo que facilita reproducir el resultado en entornos de investigación.
- Educación y divulgación en balinés: puede usarse como demostración de razonamiento aritmético elemental en un idioma con pocos recursos, siempre que se acepte la precisión del 27 %.
- Estudio de adaptadores LoRA: el conjunto de módulos objetivo y la configuración (`r=16`, `alpha=32`) sirven como plantilla para ajustar otros modelos Qwen3.5 de la misma familia.
- Verificación de pipelines de evaluación: el scorer `numeric_match_locale` y los exports de evaluación (`logs/<series>/<benchmark>/<lang>/<condition>/`) permiten validar infraestructura de evaluación numérica multilingüe.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0.0, `max_tokens=2048`, intervalos Wilson 95 %. La referencia base es el modelo base fijado, evaluado en el mismo split; el delta es la diferencia en puntos de precisión.

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| ban | nativo (idioma de entrenamiento y evaluación coinciden) | 0,2699 [0,247; 0,295] | 1319 | 0,1827 | +8,72 |
| ban (pro1) | nativo sobre la reinstanciación pro1 | 0,2669 [0,244; 0,291] | 1319 | 0,1676 | +9,93 |
| en | regresión en inglés (control de olvido) | 0,7703 [0,747; 0,792] | 1319 | 0,7908 | -2,05 |

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repo es de 3,9 GB, pero el recuento de parámetros no está verificado y no se infiere de ese dato.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del tamaño real del modelo base `Qwen/Qwen3.5-2B` y de la cuantización elegida, no documentada.
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. El único punto de comparación documentado es el propio modelo base `Qwen/Qwen3.5-2B` en los tres conjuntos de evaluación de la tabla anterior.

| Modelo | Parametros | Contexto | ban (nativo) | en (GSM8K) | Licencia |
|---|---|---|---|---|---|
| gsm8k-ban-s01c_language_medium-qwen35-2b-sft-r7 | No disponible | No disponible | 0,2699 | 0,7703 | MIT |
| Qwen/Qwen3.5-2B (base) | No disponible | No disponible | 0,1827 | 0,7908 | No disponible |

## Limitaciones y advertencias

- Artefacto de investigación: la model card lo declara explícitamente y remite a los informes del estudio para conocer su alcance; no está pensado para producción.
- Precisión baja en la tarea objetivo: 0,2699 en balinés nativo, insuficiente para aplicaciones reales de cálculo.
- Olvido en inglés: la precisión en GSM8K en inglés cae 2,05 puntos respecto al base.
- Sesgos conocidos: no documentados; al tratarse de un ajuste sobre 418 filas de un único dataset, el riesgo de sobreajuste al dominio GSM8K es alto.
- Riesgo de alucinación: no evaluado en la información disponible; el scorer numérico no mide fidelidad del razonamiento intermedio.
- Limitaciones de idioma: solo se ha entrenado y evaluado en balinés e inglés; no hay datos de otros idiomas.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` tiene su propia licencia, no disponible en la información proporcionada, que debe verificarse antes de cualquier uso comercial.
- Adopción mínima: 31 descargas y 0 likes en el momento de la consulta; sin comunidad ni soporte documentados.
- Cobertura de datos: el dataset de entrenamiento cubre el 0,418 del conjunto de evaluación, lo que limita la generalización.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-sft-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-ban-rft
- Dataset de evaluación (balinés): https://huggingface.co/datasets/sanggusti/gsm8k-ban
- Dataset de evaluación (balinés, pro1): https://huggingface.co/datasets/sanggusti/gsm8k-ban-pro1
- Dataset de evaluación (inglés): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Resultado de búsqueda web no relacionado con el modelo (descartado): https://www.sciencenews.org/article/talking-animals-human-language-ai
