# sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r3

## Resumen

`sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r3` es un checkpoint de ajuste fino derivado de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario sanggusti como parte de un estudio de "native-preference-tuning" centrado en el idioma min (un idioma regional de Indonesia con muy pocos recursos). El entrenamiento combina RFT (rejection fine-tuning) y SFT mediante LoRA sobre un conjunto de datos específico de razonamiento matemático en ese idioma: `sanggusti/gsm8k-min-rft`, con 427 filas.

El modelo está pensado como artefacto de investigación para evaluar estrategias de ajuste en idiomas de bajos recursos, no como un modelo de producción generalista. La evaluación publicada reporta una precisión de 0,3897 (intervalo Wilson 95 %: 0,364-0,416) sobre 1319 ejemplos del split `gsm8k-min`, con decodificación determinista (temperatura 0,0, máximo 2048 tokens). El checkpoint tiene un tamaño de repositorio de 6,5 GB en formato safetensors.

Su relevancia actual reside en documentar metodologías de ajuste fino con LoRA y RFT sobre modelos pequeños (3B) para tareas de aritmética y razonamiento en idiomas de bajos recursos, un área con escasa cobertura experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajustado con LoRA |
| Parametros totales | No disponible (recuento sin verificar; no inferir tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | min (idioma de bajos recursos de Indonesia) como idioma de entrenamiento; resto no disponible |
| Licencia | MIT (segun model card; el campo de licencia de la ficha de HF figura como no disponible) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3B parámetros de la familia Llama 3.2. Sobre esa base se aplicó un ajuste fino con LoRA de rango 16 (`lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`) sobre todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El método se etiqueta como RFT-SFT: rejection fine-tuning seguido de supervisión directa, con `train_on_inputs=True`.

Los hiperparámetros registrados son: batch size 4, learning rate 2e-4, scheduler coseno con `scheduler_num_cycles=0.5`, warmup ratio 0.03, `max_grad_norm=1.0`, weight decay 0.0, 3 épocas y semilla 33. El conjunto de entrenamiento es `sanggusti/gsm8k-min-rft` (revisión `96d00c7cb03a11a0fd14e16ef71b2fbe3488bd63`), con 427 filas y una cobertura declarada de 0,427. El estudio se identifica como `s01c_language_medium` dentro de una serie de configuraciones (`configs/series/s01c_language_medium.yaml`).

No se documentan innovaciones arquitectónicas adicionales ni detalles sobre la composición completa del dataset de entrenamiento (proporción de razonamiento, verificadores, etc.) más allá de lo indicado.

## Capacidades

- Generación de texto y resolución de problemas aritméticos tipo GSM8K en idioma min.
- Razonamiento matemático de varios pasos (la evaluación se realiza con hasta 2048 tokens de generación, lo que sugiere cadenas de razonamiento).
- Ajuste específico para el idioma min, orientado a tareas de baja disponibilidad de datos.
- Hereda las capacidades base de Llama-3.2-3B-Instruct (generación, instrucciones), aunque el ajuste LoRA puede alterar su comportamiento general.
- Soporte de tool calling / function calling: no disponible en la información proporcionada (el modelo base lo soporta, pero no se documenta para este checkpoint).
- Capacidades multilingües: limitadas al idioma de entrenamiento (min); el resto no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Investigación en ajuste fino de bajos recursos: el checkpoint sirve como punto de comparación reproducible para estudiar RFT-SFT con LoRA sobre modelos de 3B en un idioma con escasos datos.
- Evaluación de razonamiento aritmético en idioma min: permite medir la precisión en GSM8K-min (0,3897 en el split evaluado) y comparar contra la base y otras variantes de la serie.
- Reproducción de experimentos: los hiperparámetros, la revisión del dataset y la semilla están documentados, lo que facilita replicar el entrenamiento en entornos de investigación.
- Línea base para estudios de preferencias nativas: al formar parte de la serie `s01c_language_medium`, se usa para contrastar métodos de ajuste (RFT, SFT, preferencias) en el mismo idioma y base.
- Prototipado de asistentes educativos en min: con supervisión humana, puede usarse para generar explicaciones paso a paso de problemas aritméticos escolares en ese idioma.
- Análisis de sesgos y cobertura lingüística: útil para estudiar cómo se degrada o mejora el rendimiento de un modelo pequeño al adaptarse a un idioma de bajos recursos.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| min | native, contrast base | 0,3897 [0,364, 0,416] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-min@d468efb6` |

Scorer: `numeric_match_locale`; decodificación con temperatura 0,0 y máximo 2048 tokens; intervalos de confianza Wilson al 95 %. No se publican resultados de MMLU, HumanEval, GSM8K estándar ni otras métricas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada (el tamaño del repo es 6,5 GB en safetensors, pero el recuento de parámetros no está verificado y no debe inferirse VRAM a partir de él).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo usa la librería `transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Llama-3.2-3B-Instruct + LoRA RFT-SFT) | No disponible (base 3B) | No disponible | 0,3897 en GSM8K-min (n=1319) | MIT (segun model card) | Hugging Face |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3B | No disponible en esta ficha | No disponible | Llama 3.2 Community License | Hugging Face |
| Otras variantes de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | Hugging Face (mismo autor) |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la model card lo declara explícitamente como "research artifact" y remite a los informes del estudio para conocer su alcance.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de 3B ajustado con LoRA sobre un dataset pequeño (427 filas), es esperable una fiabilidad limitada fuera de la tarea de entrenamiento.
- Cobertura lingüística restringida: el ajuste se centra en el idioma min; el comportamiento en otros idiomas no está documentado.
- Evaluación parcial: solo se reporta una métrica (precisión en GSM8K-min) y el delta frente a la base figura como no disponible en la tabla publicada.
- Licencia: la model card declara MIT, pero el campo de licencia de la ficha de Hugging Face aparece como no disponible; conviene verificar antes de uso comercial.
- Restricciones del modelo base: al derivar de Llama-3.2-3B-Instruct, pueden aplicar condiciones adicionales de la licencia de Meta.
- Sin datos de cuantización, contexto máximo ni requisitos de hardware documentados, lo que dificulta su despliegue en producción sin validación previa.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r3
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-min
