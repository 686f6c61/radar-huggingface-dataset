# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r8

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r8` es un checkpoint de ajuste fino (LoRA, modalidad SFT) derivado del modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como parte de un estudio de ajuste de preferencias nativo centrado en idiomas de bajos recursos. El entrenamiento se realizó sobre el conjunto `sanggusti/gsm8k-jv-rft` (395 filas, revisión fijada), orientado a razonamiento aritmético en javanés (`jv`).

El interés del checkpoint es experimental: mide si un ajuste fino ligero con LoRA sobre un modelo de 2B parámetros mejora el rendimiento en GSM8K en javanés sin degradar gravemente el inglés. Según la model card, la precisión en javanés sube de 0,2350 a 0,2866 (+5,16 puntos) mientras el inglés cae de 0,7908 a 0,7824 (-0,83 puntos). Es un artefacto de investigación con 32 descargas y sin likes, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia `qwen3_5_text`, según tag del repo) |
| Parametros totales | No disponible de forma verificada; el nombre indica base de 2B (recuento sin verificar) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | Javanés (`jv`) como idioma de entrenamiento; el base Qwen3.5-2B es multilingüe, pero no se detalla la cobertura |
| Licencia | MIT (según la model card) |
| Formato de pesos | safetensors (repo de 3,9 GB) |

## Arquitectura y entrenamiento

El checkpoint se obtiene mediante ajuste fino con LoRA sobre `Qwen/Qwen3.5-2B`. Los hiperparámetros declarados son: `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`, módulos lineales completos (`all-linear`) con `target_modules` que incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y proyecciones `in_proj_*` (lo que sugiere componentes de atención lineal o híbrida en la arquitectura base). Se entrenó 3 épocas con `batch_size=4`, `learning_rate=2e-4`, scheduler coseno con `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0` y `train_on_inputs=True`. Semilla 88.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-jv-rft` (revisión `a3b0e161...`), con 395 filas y cobertura 0,395. La metodología se etiqueta como RFT-SFT (Rejection Fine-Tuning seguido de SFT) dentro de un estudio de ajuste de preferencias nativo. No se documentan número total de tokens, composición detallada del dataset ni uso de RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento aritmético orientado a problemas de GSM8K.
- Resolución de problemas matemáticos de varios pasos en javanés (idioma de entrenamiento).
- Capacidad multilingüe heredada del base Qwen3.5-2B (inglés evaluado explícitamente como control de olvido).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.
- El ajuste es específico de tarea (GSM8K en javanés); no se declaran capacidades generales adicionales.

## Casos de uso

- Investigación sobre ajuste de preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 88, revisión fijada de datos) para medir el efecto de RFT-SFT con LoRA en javanés frente al base.
- Evaluación de olvido catastrófico: el par de métricas inglés/javanés permite cuantificar el compromiso entre mejora en el idioma objetivo y regresión en inglés.
- Reproducción de experimentos: los hiperparámetros y revisiones de dataset están documentados, lo que permite replicar el entrenamiento en un entorno de investigación.
- Línea base para comparativas de métodos de ajuste: útil como referencia en estudios que comparen LoRA, SFT completo o DPO sobre el mismo base y dataset.
- Análisis de razonamiento matemático multilingüe: permite estudiar cómo un modelo de 2B transfiere habilidades aritméticas a un idioma con pocos recursos.
- Prototipado académico de evaluación con `numeric_match_locale`: el scorer y los intervalos Wilson publicados sirven como ejemplo de protocolo de evaluación para tareas numéricas localizadas.

## Benchmarks y rendimiento

Datos publicados en la model card (scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens, intervalos Wilson al 95 %):

| Eval | Condición | Accuracy | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresión en inglés (control de olvido) | 0,7824 [0,759; 0,804] | 1319 | 0,7908 | -0,83 |
| jv | Nativo (idioma de entrenamiento y evaluación coinciden) | 0,2866 [0,263; 0,312] | 1319 | 0,2350 | +5,16 |
| jv (pro1) | Nativo sobre reinstanciación pro1 | 0,2722 [0,249; 0,297] | 1319 | 0,2085 | +6,37 |

No se han publicado resultados de MMLU, HumanEval u otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El recuento de parámetros no está confirmado y no debe inferirse del tamaño del repo (3,9 GB, que incluye pesos y artefactos del ajuste).
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: el repo usa la librería `transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La única referencia es el propio base `Qwen/Qwen3.5-2B`, frente al cual se reportan los deltas de la tabla de benchmarks (mejora en javanés, ligera regresión en inglés).

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como tal y remite a los informes del estudio para el alcance.
- Rendimiento absoluto bajo en javanés (0,2866 de accuracy): no es adecuado para uso en producción sin ajustes adicionales.
- Regresión en inglés (-0,83 puntos) por efecto del ajuste en un único idioma.
- Dataset de entrenamiento pequeño (395 filas), lo que limita la generalización.
- No se documentan sesgos conocidos ni tasas de alucinación.
- Licencia MIT declarada en la model card, pero el campo de licencia del repo en Hugging Face aparece como no disponible; conviene verificar antes de uso comercial.
- No se especifican longitud de contexto, idiomas soportados oficialmente ni formatos de cuantización.
- No hay evidencia de soporte de tool calling, agentes ni modo de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Dataset de evaluación (javanés): https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluación (javanés, pro1): https://huggingface.co/datasets/sanggusti/gsm8k-jv-pro1
- Dataset de evaluación (inglés): https://huggingface.co/datasets/sanggusti/gsm8k-en
