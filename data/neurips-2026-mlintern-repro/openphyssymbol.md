# Neurips-2026-MLIntern-Repro/OpenPhysSymbol

## Resumen

OpenPhysSymbol es un adaptador LoRA sobre el modelo multimodal Qwen2.5-VL-7B-Instruct, desarrollado por el equipo Neurips-2026-MLIntern-Repro. Su objetivo es la regresión simbólica en el dominio de la física: dado un par de gráficas y un conjunto de observaciones numéricas de un sistema físico simulado, el modelo debe producir la ecuación que describe el sistema. El repositorio contiene dos adaptadores entrenados en secuencia (SFT y GRPO) que se cargan de forma alternativa, nunca apilados.

El proyecto se presenta como un artefacto de reproducibilidad abierto: el dataset completo de 5.000 sistemas simulados es público, junto con los pesos de ambos adaptadores, configuraciones, salidas de evaluación y un verificador ejecutable. El modelo base es Qwen2.5-VL-7B-Instruct, fijado a una revisión concreta, y el entrenamiento se realizó con LoRA (rango 16 para el componente de lenguaje, rango 32 para el proyector) sobre 4.000 sistemas del split family_v2/train.

Es relevante porque aborda una tarea científica concreta (extracción de leyes físicas a partir de datos experimentales visuales y numéricos) con un protocolo de evaluación reproducible y métricas declaradas, algo poco habitual en adaptadores de investigación. La licencia Apache 2.0 facilita su reutilización, aunque el rendimiento reportado es modesto y el alcance está limitado al dominio simulado del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (adaptador LoRA sobre Qwen2.5-VL-7B-Instruct) |
| Parametros totales | 7B en el modelo base; adaptadores LoRA de rango 16 (lenguaje) y 32 (proyector) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite las cuantizaciones habituales de Qwen2.5-VL) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-VL-7B-Instruct, un transformer multimodal que procesa imagen y texto. La contribución entrenable son dos LoRA: una de rango 16 sobre el componente de lenguaje y otra de rango 32 sobre el proyector visual, con el objetivo de alinear la representación de gráficas y observaciones con la generación de ecuaciones simbólicas. La inferencia de referencia usa Transformers + PEFT con `attn_implementation="sdpa"` y `max_pixels=401408`; la evaluación histórica se realizó con vLLM.

El entrenamiento consta de dos etapas. Primero, SFT durante tres épocas (750 pasos), seleccionando el checkpoint por validación. Después, GRPO completando los 24 pasos configurados (384 rollouts) sin clipping, partiendo de la inicialización SFT. Los datos provienen de family_v2/train: 4.000 sistemas simulados, cada uno con dos gráficas y 100 observaciones redondeadas a cuatro cifras significativas; los objetivos son solo la ecuación, excluyendo del cálculo de pérdida los tokens del prompt.

## Capacidades

- Generación de ecuaciones simbólicas de física a partir de gráficas y observaciones numéricas.
- Comprensión de imagen-texto en el pipeline image-text-to-text.
- Razonamiento numérico sobre mediciones con precisión de cuatro cifras significativas.
- Procesamiento de pares de gráficas por caso junto con un vector de 100 observaciones.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: limitadas al inglés.
- Modo thinking, visión o audio adicional: no disponible más allá de la entrada visual del modelo base.

## Casos de uso

- Extracción de leyes físicas a partir de datos experimentales: dado un experimento simulado con dos gráficas y 100 medidas, el adaptador propone la ecuación subyacente; útil como asistente en laboratorios docentes o de investigación que trabajan con datos tabulados y visualizaciones.
- Reproducción de resultados científicos: el repositorio incluye dataset, hashes SHA-256 de los adaptadores y un verificador con `--replay` en CPU, lo que permite auditar las puntuaciones publicadas sin GPU.
- Evaluación comparativa de métodos de regresión simbólica: sirve como baseline reproducible frente a ajustadores de librería conocida (el proyecto menciona un resultado de 0,886 de un fitter, no atribuible al modelo).
- Investigación en RL aplicado a modelos multimodales: los dos checkpoints (SFT y GRPO) permiten estudiar el efecto del ajuste por refuerzo con GRPO sobre una misma inicialización, con métricas por etapa.
- Docencia en física computacional: el modelo puede usarse para ilustrar el paso de datos observacionales a expresiones analíticas, con la ventaja de que el dataset es público y verificable.
- Desarrollo de pipelines de verificación científica: el script `verify.py` y el manifiesto de release sirven de plantilla para montar evaluaciones reproducibles de modelos generativos en dominios científicos.

## Benchmarks y rendimiento

| Etapa | Jaccard estructural | Casos parseados | Cap hits |
|---|---:|---:|---:|
| SFT (paso 750) | 0,544996 | 128/128 | 0 |
| GRPO (24/24 pasos) | 0,543713 | 128/128 | 0 |

La comparación pareada SFT frente a GRPO da una diferencia de −0,001283, con intervalo bootstrap del 95 % descriptivo de [−0,014469, 0,017204], es decir, sin ganancia clara de validación atribuible al RL. Ambos adaptadores se evalúan sobre los mismos 128 casos de family_v2 validation. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ni la comparación numérica de la Tabla 1 del paper original fue evaluada de forma independiente.

## Requisitos de hardware

- VRAM estimada: el modelo base es de 7B; en bfloat16 requiere del orden de 14-16 GB solo para pesos, más memoria para activaciones y el proyector visual. El adaptador añade una fracción pequeña (repo de 0,3 GB).
- GPU recomendadas: A100 o H100 para evaluación completa; una RTX 4090 (24 GB) es suficiente para inferencia en bfloat16 de un caso, como demuestra el smoke test del autor.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más; en 16 GB requeriría cuantización del base, no documentada para este adaptador.
- Opciones de despliegue: Transformers + PEFT (referencia del autor), vLLM (usado en la evaluación histórica), contenedor `unsloth/unsloth:latest` para verificación.
- Latencia y throughput: no disponibles; el autor advierte que las diferencias de backend (vLLM frente a Transformers + PEFT) deben reportarse.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenPhysSymbol (SFT/GRPO) | 7B base + LoRA | no disponible | Regresión simbólica física multimodal | Apache 2.0 | Hugging Face, pesos y dataset públicos |
| Qwen2.5-VL-7B-Instruct | 7B | no disponible en esta ficha | Multimodal general | Apache 2.0 | Hugging Face |
| Fitter de librería conocida (referencia del proyecto) | no aplica | no aplica | Regresión simbólica | no disponible | Resultado citado (0,886), no es un modelo comparable |

No se dispone de datos de benchmarks comunes ni de otros adaptadores de regresión simbólica en la información proporcionada para establecer una comparación cuantitativa adicional.

## Limitaciones y advertencias

- Rendimiento moderado: Jaccard estructural en torno a 0,54 sobre 128 casos de validación; no es un modelo de producción para extracción de leyes físicas sin supervisión.
- El GRPO no mostró mejora sobre SFT; el intervalo de confianza incluye el cero, por lo que la etapa RL no aporta evidencia de ganancia.
- Dominio restringido a sistemas simulados del dataset family_v2; la generalización a datos reales de laboratorio no está evaluada.
- El split de test de visibility_v5 no es held-out para estos modelos, según advierte el autor; usar family_v2 para evaluar.
- La comparación numérica de la Tabla 1 del paper original no fue verificada de forma independiente, y el heatmap de oclusión de título se refiere al checkpoint de los autores, no a estos adaptadores.
- El resultado de 0,886 de un fitter de librería conocida no es una puntuación del modelo y no debe citarse como tal.
- Solo inglés; sin soporte documentado de tool calling ni de agentes.
- Los adaptadores SFT y GRPO no deben apilarse: GRPO ya incluye la inicialización SFT.
- Riesgo de alucinación inherente a la generación de ecuaciones: el verificador puntúa pero no garantiza corrección física.
- Sesgos: no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/OpenPhysSymbol
- Dataset: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/OpenPhysSymbol
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Space interactivo: mencionado en la model card pero la URL aparece truncada en la información disponible
- Paper, blog o repositorio adicional: no disponible en la información proporcionada
