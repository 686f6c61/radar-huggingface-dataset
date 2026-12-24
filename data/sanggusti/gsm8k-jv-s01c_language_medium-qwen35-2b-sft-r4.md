# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r4

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r4` es un checkpoint de ajuste fino mediante LoRA sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti como parte de un estudio de ajuste por preferencias nativo (serie `s01c_language_medium`). El modelo está especializado en razonamiento aritmético en jv (javanés), un idioma de bajos recursos, y se entrena con el método RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) sobre el conjunto de datos `sanggusti/gsm8k-jv-rft`, una traducción al javanés del benchmark GSM8K.

El problema que aborda es la brecha de rendimiento de los modelos multilingües en tareas de razonamiento matemático en idiomas de bajos recursos: el modelo base obtiene un 23,5 % de precisión en GSM8K-jv, mientras que este checkpoint alcanza el 30,1 %, una mejora de 6,6 puntos porcentuales sin degradar el rendimiento en inglés (regresión de +0,08 puntos). Es relevante porque demuestra que el ajuste fino con LoRA sobre un modelo de 2B parámetros puede mejorar sustancialmente el razonamiento en un idioma de bajos recursos con un coste computacional reducido y sin olvido catastrófico del inglés.

Se trata de un artefacto de investigación con licencia MIT, orientado a experimentación académica más que a despliegue en producción. El repositorio ocupa 3,9 GB e incluye los pesos en formato safetensors compatibles con la librería transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, arquitectura `qwen3_5_text` con módulos de atención lineal, según los módulos objetivo del LoRA: `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`) |
| Parametros totales | No disponible (el modelo base es Qwen/Qwen3.5-2B; el recuento de parámetros del checkpoint no está verificado) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors; no se mencionan versiones GGUF ni cuantizaciones) |
| Idiomas soportados | jv (javanés) como idioma objetivo de entrenamiento; el modelo base soporta multilingüe, pero la model card solo declara `jv` |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El checkpoint se construye sobre Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5. El ajuste se realiza mediante LoRA con rango `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y módulos entrenables `all-linear`, que incluyen proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `out_proj`) y proyecciones específicas de la arquitectura Qwen3.5 (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`), además de las proyecciones MLP (`gate_proj`, `up_proj`, `down_proj`). El entrenamiento usa 3 épocas, tasa de aprendizaje 2e-4 con scheduler coseno, warmup del 3 %, `batch_size=4`, `max_grad_norm=1.0` y `weight_decay=0.0`, con `train_on_inputs=True` y semilla 44.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-jv-rft` (revisión `a3b0e161...`), con 395 filas y una cobertura de 0,395. El método es RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning), una variante de ajuste por preferencias nativo que filtra las respuestas generadas por el modelo según su corrección antes de realizar el SFT. No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de las 395 filas.

## Capacidades

- Generación de texto y razonamiento aritmético en javanés (jv), evaluado en GSM8K-jv.
- Razonamiento matemático de varios pasos: el modelo está entrenado para resolver problemas de aritmética de nivel escolar (GSM8K) en javanés.
- Capacidad multilingüe heredada del modelo base Qwen/Qwen3.5-2B, con rendimiento en inglés verificado (79,15 % en GSM8K-en) y sin degradación significativa tras el ajuste.
- Generación conversacional (el tag `conversational` está presente en los metadatos).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (thinking mode) en la información disponible.
- El modelo base Qwen3.5-2B podría aportar capacidades adicionales, pero la model card no las detalla para este checkpoint.

## Casos de uso

- Investigación en razonamiento matemático multilingüe: el modelo sirve como punto de partida para estudiar cómo el ajuste por preferencias (RFT-SFT) con LoRA afecta el rendimiento en idiomas de bajos recursos, comparando directamente contra el modelo base con las métricas publicadas (30,1 % vs 23,5 % en GSM8K-jv).
- Evaluación de olvido catastrófico: permite reproducir el experimento de regresión en inglés (79,15 % en GSM8K-en frente al 79,08 % del base) para validar que el ajuste en javanés no degrada el rendimiento en inglés.
- Educación matemática en javanés: el modelo puede resolver problemas aritméticos de nivel escolar y generar explicaciones paso a paso en javanés, útil para prototipos de tutores automáticos en ese idioma.
- Generación de datos sintéticos en javanés: puede utilizarse para generar soluciones razonadas en javanés que alimenten otros pipelines de entrenamiento o evaluación en idiomas de bajos recursos.
- Benchmarking de métodos de ajuste: el checkpoint forma parte de una serie (`s01c_language_medium`) con configuraciones de entrenamiento documentadas, lo que permite comparar variantes de hiperparámetros y métodos (SFT, RFT, DPO) en el mismo base.
- Validación de pipelines de evaluación con métrica `numeric_match_locale`: el modelo puede usarse para probar herramientas de evaluación de razonamiento numérico con normalización localizada (temperatura 0,0, máximo 2048 tokens).

## Benchmarks y rendimiento

Métrica principal: `numeric_match_locale`, decodificación con temperatura 0,0 y máximo 2048 tokens. Intervalos de confianza Wilson al 95 %. Delta en puntos de precisión respecto al base.

| Evaluación | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés (control de olvido) | 0,7915 [0,769; 0,813] | 1319 | 0,7908 | +0,08 | `sanggusti/gsm8k-en@675872dd` |
| jv | Nativo (idioma de entrenamiento y evaluación coinciden) | 0,3010 [0,277; 0,326] | 1319 | 0,2350 | +6,60 | `sanggusti/gsm8k-jv@2b92d78b` |
| jv (pro1) | Nativo sobre la reinstanciación pro1 | 0,2729 [0,250; 0,298] | 1319 | 0,2085 | +6,44 | `sanggusti/gsm8k-jv-pro1@7c93d442` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El modelo base es Qwen/Qwen3.5-2B, por lo que en fp16 se estiman del orden de 4-5 GB de VRAM, pero la información proporcionada no confirma el tamaño real de los pesos del checkpoint (el repo ocupa 3,9 GB, lo que sugiere pesos en fp16/bf16, aunque no se especifica).
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del base (2B), cabría esperar ejecución en GPUs de consumo como RTX 3060/4060/4090 en cuantización, pero no hay datos confirmados.
- Cabe en GPU de consumo: no confirmado; depende del tamaño real de los pesos y de la cuantización, no documentados.
- Opciones de despliegue: transformers (librería declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K-jv | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r4) | Base 2B (checkpoint no verificado) | No disponible | 30,1 % | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | 23,5 % | No disponible en la información | Hugging Face |
| Otros modelos de razonamiento multilingüe en javanés | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa disponible en la información es frente al modelo base Qwen/Qwen3.5-2B, con una mejora de +6,60 puntos en GSM8K-jv y sin degradación en inglés (+0,08 puntos). No se proporcionan datos de modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- Artefacto de investigación: la model card lo declara explícitamente como "research artifact" y remite a los informes del estudio para el alcance; no está pensado para producción.
- Precisión limitada: el 30,1 % en GSM8K-jv implica que aproximadamente 7 de cada 10 problemas se resuelven incorrectamente; no es adecuado para aplicaciones donde la exactitud matemática sea crítica sin verificación humana.
- Riesgo de alucinación: como todo modelo generativo de 2B parámetros, puede producir razonamientos plausibles pero incorrectos, especialmente en problemas de varios pasos.
- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada.
- Limitaciones de idioma: el entrenamiento se centra en javanés (jv); el rendimiento en otros idiomas de bajos recursos no está evaluado y se desconoce.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; sin embargo, el modelo base Qwen/Qwen3.5-2B puede tener sus propias condiciones que habría que verificar.
- Cobertura de datos limitada: el conjunto de entrenamiento tiene solo 395 filas (cobertura 0,395), lo que limita la generalización.
- No se documentan capacidades de tool calling, agentes ni contexto largo; no asumir su disponibilidad.
- El recuento de parámetros del checkpoint no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Dataset de evaluación (jv): https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluación (jv pro1): https://huggingface.co/datasets/sanggusti/gsm8k-jv-pro1
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
