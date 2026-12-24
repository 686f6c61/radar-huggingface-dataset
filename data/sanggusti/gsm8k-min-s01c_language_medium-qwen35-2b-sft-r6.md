# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r6

## Resumen

Checkpoint de ajuste fino (LoRA, método RFT-SFT) derivado del modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti como parte de un estudio de preference tuning nativo sobre lenguas de bajos recursos. El objetivo concreto es mejorar el rendimiento en tareas de razonamiento matemático (GSM8K) en el idioma `min` (minangkabau), un idioma indonesio con escasa representación en corpus de entrenamiento.

El modelo se ha entrenado sobre el conjunto `sanggusti/gsm8k-min-rft` (427 filas, cobertura 0.427) con 3 épocas de SFT mediante adaptadores LoRA de rango 16 sobre todos los módulos lineales. La evaluación con el scorer `numeric_match_locale` muestra una mejora de +6,37 puntos de exactitud en `min` nativo (0,3412 frente a 0,2775 del base) y de +8,49 puntos en la re-instanciación `pro1`, a costa de una pérdida de -3,56 puntos en inglés (0,7551 frente a 0,7908), lo que documenta el compromiso entre adaptación al idioma de destino y olvido catastrófico.

Es relevante ahora porque ejemplifica una metodología reproducible de ajuste fino para lenguas de bajos recursos con presupuesto reducido: adaptadores LoRA pequeños, dataset de 427 ejemplos y evaluación con intervalos de confianza Wilson 95 % frente a una referencia base pinneada. Está etiquetado como artefacto de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (tipo `qwen3_5_text` según tags de Hugging Face; transformer de texto) |
| Parametros totales | No disponible (el tamaño de parámetros del checkpoint no se declara en la información proporcionada; el modelo base se identifica como Qwen/Qwen3.5-2B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `min` (declarado en la model card); el modelo base Qwen3.5-2B es multilingüe pero no se detallan los idiomas soportados en la información disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de texto de la familia Qwen3.5. Sobre él se han añadido adaptadores LoRA (r=16, alpha=32, dropout=0,05) entrenables en todos los módulos lineales: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, además de los módulos de proyección `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a` presentes en la arquitectura base. El ajuste se realiza con SFT (supervised fine-tuning) bajo el paraguas de un estudio de preference tuning nativo (RFT-SFT), con semilla 66.

Los hiperparámetros reportados son: batch_size 4, learning_rate 2e-4, scheduler cosine con 0,5 ciclos, warmup_ratio 0,03, weight_decay 0,0, max_grad_norm 1,0, 3 épocas, `train_on_inputs=True`. El conjunto de entrenamiento es `sanggusti/gsm8k-min-rft` (revisión `96d00c7cb03a11a0fd14e16ef71b2fbe3488bd63`), con 427 filas y una cobertura de 0,427. No se reporta el número de tokens de entrenamiento ni la composición detallada del dataset más allá de esas cifras.

## Capacidades

- Generación de texto en minangkabau (`min`), con mejora medida en tareas de razonamiento matemático de tipo GSM8K.
- Razonamiento aritmético de varios pasos, evaluado con scorer `numeric_match_locale` y decodificación greedy (temperature 0,0, max_tokens 2048).
- Conversación multi-turno (el tag `conversational` está presente en la ficha).
- Compatible con la librería `transformers` y con endpoints compatibles (`endpoints_compatible`).
- No se declaran capacidades de visión, audio, tool calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Investigación sobre adaptación de modelos a lenguas de bajos recursos: el checkpoint sirve como referencia reproducible para medir el efecto de LoRA-SFT de bajo presupuesto sobre un idioma de 427 ejemplos, con intervalos Wilson 95 % y baseline pinneado.
- Evaluación de olvido catastrófico: el par de métricas en inglés (-3,56 puntos) y en `min` (+6,37 puntos) permite cuantificar el compromiso entre adaptación y retención, útil para diseñar estrategias de mezcla de datos o regularización.
- Punto de partida para nuevos ciclos de ajuste en minangkabau: al ser un adaptador LoRA sobre Qwen3.5-2B, se puede continuar el entrenamiento con más datos o combinarlo con otros datasets de idiomas indonesios.
- Prototipos de asistencia matemática escolar en minangkabau: con 0,3412 de exactitud en GSM8K-`min`, el modelo resulta adecuado para entornos de experimentación donde se valida con anotadores nativos antes de cualquier uso real.
- Banco de comparación de hiperparámetros: los valores fijados (r=16, alpha=32, lr=2e-4, 3 épocas) permiten replicar el experimento con otras semillas o series (`s01c_language_medium`) para analizar sensibilidad.
- Docencia y divulgación de fine-tuning con LoRA: el tamaño del repositorio (3,9 GB) y la configuración simple de un solo adaptador lo hacen manejable para prácticas sobre infraestructura de consumo o académica.

## Benchmarks y rendimiento

Los datos de evaluación provienen de la model card del autor. El scorer es `numeric_match_locale` (primario), temperatura 0,0 y máximo 2048 tokens. Los intervalos son Wilson 95 % y la referencia base es el modelo base pinneado evaluado sobre el mismo split.

| Eval | Condición | Exactitud | n | Base | Delta (pp) |
|---|---|---|---|---|---|
| en | Regresión en inglés (control de olvido) | 0,7551 [0,731; 0,778] | 1319 | 0,7908 | -3,56 |
| min | Nativo (idioma de entrenamiento y evaluación coinciden) | 0,3412 [0,316; 0,367] | 1319 | 0,2775 | +6,37 |
| min (pro1) | Nativo sobre re-instanciación pro1 | 0,3268 [0,302; 0,353] | 1319 | 0,2418 | +8,49 |

No se han publicado resultados de MMLU, HumanEval, HellaSwag u otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El tamaño de pesos no se declara y la ficha advierte de que el recuento de parámetros no está verificado; no se infiere tamaño de pesos ni VRAM a partir de él. Como referencia, el repositorio ocupa 3,9 GB en disco.
- GPU recomendadas: no disponible. No se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la información proporcionada.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: la ficha etiqueta el modelo como `transformers` y `endpoints_compatible`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Mejora en `min` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r6 (este) | No disponible | No disponible | +6,37 pp (nativo) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | Identificado como 2B en el nombre; no verificado | No disponible | Referencia (0,2775 en `min`) | No disponible | Hugging Face |
| Otros checkpoints del estudio `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han encontrado en la información proporcionada modelos comparables de otros autores para `min`; no disponible.

## Limitaciones y advertencias

- El autor lo declara explícitamente como artefacto de investigación (`Research artifact; see the study reports for scope`) y remite a informes del estudio para conocer el alcance.
- Exactitud absoluta baja en `min` (0,3412, intervalo Wilson 95 % [0,316; 0,367]): incluso tras el ajuste, más de 6 de cada 10 problemas evaluados no se resuelven de forma exacta. No es apto para uso en producción sin verificación humana.
- Olvido medido en inglés: -3,56 puntos (de 0,7908 a 0,7551), lo que indica degradación de la capacidad general del modelo base.
- El idioma declarado es únicamente `min`; no se detallan otros idiomas soportados y el modelo base Qwen3.5-2B puede ser multilingüe, pero no hay datos en la ficha que lo confirmen tras el ajuste.
- No se reportan sesgos específicos ni riesgos de alucinación más allá del propio comportamiento esperable de un modelo de razonamiento matemático de 2B y ajuste corto.
- Licencia MIT: permisiva para uso comercial, pero la model card no incluye cláusulas adicionales; conviene revisar también la licencia y las condiciones del modelo base Qwen/Qwen3.5-2B antes de redistribuir o desplegar.
- El tamaño exacto de parámetros y la VRAM necesaria no están verificados; cualquier planificación de infraestructura debe medirlos empíricamente.
- Longitud de contexto no disponible: se recomienda comprobar la del modelo base (Qwen3.5-2B) antes de integrarlo en pipelines con contexto largo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Dataset de evaluación en `min`: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluación en `min` (pro1): https://huggingface.co/datasets/sanggusti/gsm8k-min-pro1
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Perfil del autor: https://huggingface.co/sanggusti
