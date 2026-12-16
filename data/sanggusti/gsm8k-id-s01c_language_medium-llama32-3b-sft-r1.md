# sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r1

## Resumen

`gsm8k-id-s01c_language_medium-llama32-3b-sft-r1` es un checkpoint de ajuste fino (LoRA) derivado de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` como parte de un estudio de ajuste por preferencias nativas (serie `s01c_language_medium`, semilla 11). El modelo está orientado a tareas de razonamiento matemático en indonesio (`id`), entrenado sobre el dataset `sanggusti/gsm8k-id-rft` (807 filas, revisión fijada) mediante la técnica RFT-SFT (rejection fine-tuning seguido de supervisión con LoRA).

El problema que aborda es el bajo rendimiento de modelos pequeños en razonamiento matemático para idiomas con pocos recursos, en este caso el indonesio, usando un backbone de 3B parámetros. Es relevante como artefacto de investigación reproducible: la model card documenta hiperparámetros completos, revisión del dataset, configuración de evaluación y metodología de scoring, lo que permite replicar o auditar el experimento.

El checkpoint reporta una precisión de 0,6793 (intervalo de Wilson al 95 %: [0,654, 0,704]) sobre 1 319 ejemplos del conjunto de evaluación `sanggusti/gsm8k-id@4123fdb5`, con decodificación determinista (temperatura 0,0, máximo 2 048 tokens). No se publican métricas comparativas frente al modelo base en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, base `meta-llama/Llama-3.2-3B-Instruct`) |
| Parametros totales | No disponible de forma verificada (el recuento de parámetros del repo no está verificado; no se debe inferir el tamaño de los pesos a partir de él) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Indonesio (`id`) como idioma de entrenamiento; el resto no disponible |
| Licencia | MIT (según la model card) |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only con atención causal estándar. Sobre esa base se aplica un ajuste fino con LoRA de rango 16 (`lora_r=16`, `lora_alpha=32`, `lora_dropout=0,05`) sobre todos los módulos lineales de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento usa 3 épocas, `batch_size=4`, tasa de aprendizaje 2e-4 con scheduler coseno, `warmup_ratio=0,03`, `weight_decay=0,0`, `max_grad_norm=1,0` y `train_on_inputs=True`.

El pipeline declarado es RFT-SFT: primero se genera un conjunto de respuestas filtradas por recompensa (rejection fine-tuning) sobre `sanggusti/gsm8k-id-rft`, y después se realiza el ajuste supervisado con LoRA. El conjunto de datos tiene 807 filas con cobertura 0,807. No se documenta el número de tokens de entrenamiento, la composición detallada del dataset ni el uso de RLHF o DPO adicionales. La evaluación emplea el scorer `numeric_match_locale` como métrica primaria, con temperatura 0,0 y un máximo de 2 048 tokens de generación.

## Capacidades

- Generación de texto en indonesio, con foco en problemas matemáticos de tipo GSM8K.
- Razonamiento aritmético de varios pasos orientado a la obtención de una respuesta numérica final.
- Resolución de problemas verbales en indonesio (el dataset de entrenamiento es `gsm8k-id-rft`).
- Hereda las capacidades del modelo base `Llama-3.2-3B-Instruct` (instrucciones, conversación), aunque el ajuste LoRA puede degradar ligeramente el comportamiento general fuera del dominio matemático.
- Soporte de tool calling / function calling: no disponible de forma específica en la model card; heredado del base, no verificado tras el ajuste.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente.
- Capacidades multilingües: el idioma de entrenamiento declarado es únicamente `id`; no se documentan otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Evaluación de razonamiento matemático en indonesio: usar el modelo como referencia para medir la precisión en GSM8K-ID con el scorer `numeric_match_locale` y comparar configuraciones de ajuste (semillas, hiperparámetros) dentro de la serie `s01c_language_medium`.
- Investigación en ajuste por preferencias con pocos recursos: el checkpoint sirve como punto de partida reproducible para estudiar RFT-SFT con LoRA en idiomas de bajos recursos, gracias a los hiperparámetros y revisión de dataset documentados.
- Generación de soluciones paso a paso a problemas aritméticos en indonesio: el modelo produce cadenas de razonamiento que terminan en una respuesta numérica, útil para construir datasets sintéticos de entrenamiento o para validar soluciones.
- Tutoría matemática básica en indonesio: con 3B parámetros y ajuste específico en problemas verbales, puede desplegarse en entornos con recursos limitados para asistir en ejercicios de aritmética escolar.
- Benchmarking de cuantización y despliegue: al ser un modelo pequeño en safetensors, es adecuado para probar pipelines de cuantización y comparar latencia/precisión en hardware consumer.
- Filtrado y anotación de datos matemáticos: el modelo puede predecir respuestas numéricas para clasificar o filtrar problemas de GSM8K-ID en pipelines de curación de datos.
- Estudio de reproducibilidad: la línea de linaje documentada (`configs/series/s01c_language_medium.yaml`, `data/dataset_revisions.json`, `docs/experiments.md` sección 3) permite reproducir el experimento y auditar resultados.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| id | nativo, contraste con base | 0,6793 [0,654, 0,704] | 1 319 | no disponible | no disponible | `sanggusti/gsm8k-id@4123fdb5` |

El scorer es `numeric_match_locale` (primario), con temperatura 0,0 y máximo 2 048 tokens. Los intervalos son de Wilson al 95 %. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible, ni el valor de precisión del modelo base en la misma partición.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el tamaño del repositorio es de 6,5 GB en safetensors, lo que sugiere pesos en precisión de 16 bits para un modelo de la familia 3B, pero no se debe inferir el tamaño exacto de los pesos a partir del recuento de parámetros del repo.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del repo (6,5 GB), cabría esperar despliegue en GPUs con al menos 8 GB de VRAM en fp16, aunque esto no está confirmado por el autor.
- Cabe en GPU consumer: no confirmado; no hay datos de cuantización ni de requisitos mínimos publicados.
- Opciones de despliegue: `transformers` (librería declarada). No se documentan soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gsm8k-id-s01c_language_medium-llama32-3b-sft-r1` (este) | No verificado (base 3B) | No disponible | 0,6793 en GSM8K-ID (n=1 319) | MIT | Hugging Face (64 descargas) |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3B | No disponible en la ficha | No disponible en la información | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible en la información |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparativa se limita a la relación con el modelo base declarado.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica "Research artifact; see the study reports for scope", por lo que no está pensado para producción sin validación adicional.
- Riesgo de alucinación: como todo modelo de 3B ajustado en un dominio estrecho (problemas matemáticos en indonesio), puede generar cadenas de razonamiento plausibles pero incorrectas fuera de la distribución de entrenamiento.
- Sesgos conocidos: no documentados en la información disponible.
- Limitaciones de idioma: el único idioma de entrenamiento declarado es `id`; el rendimiento en castellano u otros idiomas no está evaluado y puede degradarse respecto al modelo base.
- Limitaciones de contexto: la longitud de contexto no está documentada; la evaluación usa un máximo de 2 048 tokens de generación.
- Restricciones de licencia: la model card declara licencia MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` está sujeto a la Llama 3.2 Community License; conviene verificar la compatibilidad de ambas licencias antes de un uso comercial.
- El recuento de parámetros del repositorio no está verificado; no se deben inferir requisitos de VRAM ni tamaño de pesos a partir de él.
- El delta frente al modelo base no está publicado (aparece como "?" en la tabla de evaluación), por lo que no se puede cuantificar la mejora atribuible al ajuste.
- El número de descargas (64) y de likes (0) es bajo, lo que sugiere poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-id
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
