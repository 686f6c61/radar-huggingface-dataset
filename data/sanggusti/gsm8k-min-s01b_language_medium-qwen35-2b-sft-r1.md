# sanggusti/gsm8k-min-s01b_language_medium-qwen35-2b-sft-r1

## Resumen

`sanggusti/gsm8k-min-s01b_language_medium-qwen35-2b-sft-r1` es un checkpoint de ajuste fino (LoRA) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti como artefacto de investigación dentro de un estudio de ajuste por preferencias nativo (native-preference-tuning, configuración `s01b_language_medium`). El objetivo concreto es mejorar el rendimiento en aritmética de nivel escolar (GSM8K) en el idioma minangkabau (`min`), un idioma de bajos recursos, mediante una combinación de SFT y RFT (rejection fine-tuning) sobre un dataset específico de 427 filas.

El modelo parte de una arquitectura Qwen3.5 de 2B parámetros con módulos LoRA sobre todas las capas lineales (r=16, alpha=32), y se entrenó durante 3 épocas con una tasa de aprendizaje de 2e-4. La relevancia de esta ficha radica en que documenta un caso real de transferencia de capacidades matemáticas hacia un idioma de bajos recursos, con métricas de regresión en inglés y ganancias en minangkabau, lo que permite evaluar el compromiso entre especialización y olvido catastrófico.

Se trata de un artefacto de investigación con licencia MIT, orientado a la experimentación académica más que a producción directa, y su utilidad principal es servir como referencia reproducible para estudios de ajuste fino multilingüe en modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, `qwen3_5_text`) |
| Parametros totales | no disponible (el recuento de parámetros no está verificado en la información proporcionada) |
| Parametros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | minangkabau (`min`) como idioma de entrenamiento; inglés (`en`) evaluado como control de regresión |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA sobre Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5 con módulos lineales de atención y MLP. Los módulos objetivo de LoRA incluyen `k_proj`, `out_proj`, `down_proj`, `in_proj_qkv`, `in_proj_a`, `up_proj`, `o_proj`, `gate_proj`, `in_proj_z`, `v_proj`, `q_proj` e `in_proj_b`, lo que indica que se adaptan tanto las proyecciones de atención como las del bloque MLP y las proyecciones de entrada del mecanismo de atención lineal o híbrido característico de Qwen3.5.

El entrenamiento se realizó sobre el dataset `sanggusti/gsm8k-min-rft` (revisión `96d00c7cb03a11a0fd14e16ef71b2fbe3488bd63`), con 427 filas y una cobertura de 0,427. Los hiperparámetros incluyen `batch_size=4`, `learning_rate=2e-4`, `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`, `n_epochs=3`, `lr_scheduler_type=cosine`, `warmup_ratio=0.03`, `max_grad_norm=1.0` y `weight_decay=0.0`. El método se etiqueta como RFT-SFT (rejection fine-tuning seguido de supervisión) con semilla 11. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre la composición completa del dataset más allá del número de filas.

## Capacidades

- Generación de texto conversacional en minangkabau e inglés, heredada del modelo base Qwen3.5-2B.
- Razonamiento aritmético de nivel escolar (GSM8K) en minangkabau, con una precisión de 0,3639 en el conjunto de evaluación nativo.
- Capacidad de razonamiento matemático en inglés, aunque con una regresión de -3,64 puntos respecto al modelo base (0,7544 frente a 0,7908).
- Soporte de conversación multi-turno (etiqueta `conversational` en la model card).
- No se documenta soporte explícito de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información proporcionada.
- Capacidades multilingües limitadas al par minangkabau-inglés según los datos de evaluación disponibles.

## Casos de uso

- Investigación en ajuste fino de modelos pequeños para idiomas de bajos recursos: el checkpoint sirve como punto de partida reproducible para estudiar cómo el RFT-SFT con LoRA afecta a la retención de capacidades matemáticas en el idioma objetivo frente al olvido en inglés.
- Evaluación de olvido catastrófico: el par de métricas (ganancia de +8,64 en `min` y pérdida de -3,64 en `en`) permite cuantificar el compromiso de especialización lingüística en modelos de 2B parámetros.
- Generación de respuestas aritméticas en minangkabau para conjuntos de evaluación GSM8K traducidos: el modelo puede emplearse para producir soluciones paso a paso en ese idioma con una precisión del 36,4 %.
- Benchmarking de técnicas de preferencia: al estar etiquetado como `preference-tuning` y `research`, es adecuado como línea base en comparativas de métodos RFT, DPO o SFT sobre el mismo modelo base.
- Experimentos de destilación o currículo multilingüe: el checkpoint puede servir como profesor o alumno en pipelines de destilación hacia modelos aún más pequeños.
- Validación de pipelines de evaluación con scorer `numeric_match_locale`: útil para probar infraestructura de evaluación de razonamiento numérico en idiomas no ingleses.
- Estudio de reproducibilidad: la model card documenta revisiones de dataset, semilla e hiperparámetros, lo que facilita replicar el experimento en entornos de investigación.

## Benchmarks y rendimiento

Los resultados publicados en la model card usan el scorer `numeric_match_locale` con temperatura de decodificación 0,0 y máximo de 2048 tokens. Los intervalos son Wilson al 95 %. La referencia base es el modelo base fijado, evaluado en el mismo split; el delta es la diferencia en puntos de precisión respecto al base.

| Evaluación | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés (control de olvido) | 0,7544 [0,730, 0,777] | 1319 | 0,7908 | -3,64 | `sanggusti/gsm8k-en@675872dd` |
| min | Nativo (idioma de entrenamiento y evaluación coinciden) | 0,3639 [0,338, 0,390] | 1319 | 0,2775 | +8,64 | `sanggusti/gsm8k-min@d468efb6` |
| min (pro1) | Nativo en la reinstanciación pro1 | 0,3336 [0,309, 0,359] | 1319 | 0,2418 | +9,17 | `sanggusti/gsm8k-min-pro1@8734bdeb` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio es de 3,9 GB, lo que sugiere que los pesos en precisión completa o media precisión ocupan varios gigabytes, pero no se especifica el formato ni la cuantización.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no se puede confirmar a partir de los datos proporcionados.
- Opciones de despliegue: la model card indica `library_name: transformers` y la etiqueta `endpoints_compatible`, por lo que es compatible con la librería transformers y con endpoints de Hugging Face. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-min-s01b_language_medium-qwen35-2b-sft-r1` | no disponible (base Qwen3.5-2B) | no disponible | 0,3639 en `min`; 0,7544 en `en` | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (modelo base) | 2B (según nombre del modelo) | no disponible | 0,2775 en `min`; 0,7908 en `en` | no disponible en esta ficha | Hugging Face |
| Alternativas de 2B para idiomas de bajos recursos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa más relevante es con el propio modelo base Qwen/Qwen3.5-2B, del que este checkpoint mejora +8,64 puntos en minangkabau a costa de -3,64 puntos en inglés. No se dispone de información sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la model card lo declara explícitamente como `research artifact` y remite a los informes del estudio para conocer el alcance; no está pensado para uso en producción sin validación adicional.
- Regresión en inglés: el ajuste fino provoca una pérdida de 3,64 puntos en GSM8K en inglés (de 0,7908 a 0,7544), lo que indica olvido catastrófico parcial.
- Precisión baja en el idioma objetivo: la precisión en minangkabau es del 36,39 %, insuficiente para aplicaciones que requieran fiabilidad matemática alta.
- Riesgo de alucinación: no se documenta explícitamente, pero es esperable en un modelo de 2B ajustado con 427 filas de datos.
- Cobertura de datos limitada: el dataset de entrenamiento tiene solo 427 filas (cobertura 0,427), lo que restringe la generalización.
- Idiomas: solo se documenta minangkabau como idioma de entrenamiento e inglés como control; no hay evidencia de soporte para otros idiomas.
- Licencia MIT: permite uso comercial, pero al ser un artefacto de investigación conviene revisar la licencia del modelo base Qwen/Qwen3.5-2B, que no se detalla en la información proporcionada.
- Sin datos de cuantización ni de contexto: no se puede planificar el despliegue en producción sin verificar estos aspectos en el repositorio del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01b_language_medium-qwen35-2b-sft-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en minangkabau: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluación pro1: https://huggingface.co/datasets/sanggusti/gsm8k-min-pro1
