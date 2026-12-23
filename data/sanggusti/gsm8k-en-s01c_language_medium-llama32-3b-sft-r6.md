# sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r6

## Resumen

`gsm8k-en-s01c_language_medium-llama32-3b-sft-r6` es un checkpoint de ajuste fino mediante SFT con LoRA sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` como parte de un estudio de "native-preference-tuning" (configuración de serie `s01c_language_medium`). El ajuste se ha realizado sobre el conjunto `sanggusti/gsm8k-en-rft` (914 filas) y está orientado a tareas de razonamiento matemático de tipo GSM8K en inglés, con evaluación adicional en indonesio y lenguas regionales de Indonesia (javanés, minangkabau y sondanés).

El modelo pertenece a la familia Llama 3.2 de Meta (3B parámetros) y se distribuye como adaptador LoRA en formato safetensors compatible con `transformers`. Su relevancia radica en que sirve como artefacto de investigación reproducible: documenta hiperparámetros completos (LoRA r=16, alpha=32, 3 épocas, LR 2e-4), semilla y revisiones exactas de los datasets, lo que permite auditar el efecto del ajuste sobre un modelo pequeño en un escenario de bajo recursos lingüísticos.

No obstante, se trata de un artefacto de investigación con 140 descargas y 0 likes, sin comparación frente al modelo base en las métricas publicadas (la columna "Base" figura como "?"), por lo que debe tratarse como material experimental y no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajustado con LoRA sobre el modelo base |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; el modelo base Llama 3.2-3B-Instruct tiene ~3.2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Llama 3.2-3B-Instruct soporta hasta 128K tokens, pero no se confirma en la ficha) |
| Tipos de cuantizacion | No disponible (no se publican versiones GGUF/AWQ/GPTQ; solo safetensors) |
| Idiomas soportados | Inglés declarado en la model card (`language: [en]`); evaluación adicional en indonesio, javanés, minangkabau y sondanés |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA, librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint se construye sobre `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de la familia Llama 3.2 con atención por grupos (GQA) y ventana de contexto larga en su versión original. El ajuste se aplica mediante LoRA con rango 16, alpha 32, dropout 0.05 y módulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` (todos los lineales). El entrenamiento usa `train_on_inputs=True`, batch size 4, learning rate 2e-4, scheduler coseno con `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0` y 3 épocas sobre 914 filas del dataset `sanggusti/gsm8k-en-rft` (revisión `5c8d0bac...`), con semilla 66.

La evaluación se realiza con el scorer `numeric_match_locale`, decodificación greedy (temperatura 0.0) y un máximo de 2048 tokens generados, con intervalos de confianza Wilson al 95%. El método se etiqueta como "RFT-SFT (LoRA)" dentro de un estudio de preferencia nativa; no se documenta en la información disponible el uso de RLHF, DPO u otras técnicas de alineación adicionales. La model card menciona etiquetas `low-resource`, `indonesian-languages` y `preference-tuning`, lo que sugiere que el estudio explora cómo el ajuste en inglés afecta a lenguas de bajos recursos, aunque no se detalla la composición del dataset de entrenamiento más allá de las 914 filas indicadas.

## Capacidades

- Generación de texto en inglés con foco en razonamiento matemático de tipo GSM8K (problemas aritméticos de varios pasos).
- Resolución de problemas numéricos con evaluación mediante coincidencia numérica exacta (`numeric_match_locale`).
- Conversación multi-turno heredada del modelo base instruct (formato chat de Llama 3.2).
- Capacidad multilingüe limitada: la evaluación muestra transferencia parcial a indonesio (60,35% de accuracy) y muy baja a javanés (23,96%), minangkabau (24,26%) y sondanés (24,18%).
- Soporte de tool calling / function calling: no disponible en la información proporcionada (el modelo base Llama 3.2-3B-Instruct lo soporta, pero no se documenta en esta ficha).
- Soporte de agentes y razonamiento multi-paso: parcial, orientado a cadenas de razonamiento matemático; no se documentan capacidades de agente.
- Modo "thinking": no disponible.
- Visión y audio: no soportados (modelo solo texto).

## Casos de uso

- Evaluación de investigación sobre transferencia cross-lingüe: el checkpoint permite medir cómo un ajuste SFT en inglés sobre GSM8K afecta al rendimiento en indonesio, javanés, minangkabau y sondanés, usando los mismos conjuntos de evaluación (`sanggusti/gsm8k-id`, `gsm8k-jv`, `gsm8k-min`, `gsm8k-su`) y el scorer `numeric_match_locale` para reproducir las cifras publicadas.
- Línea base para estudios de preferencia nativa: al estar documentados hiperparámetros, semilla y revisiones de dataset, sirve como punto de comparación reproducible frente a otros checkpoints de la serie `s01c_language_medium` (por ejemplo, variantes con distinto idioma de entrenamiento o distinto rango LoRA).
- Prototipado de resolución de problemas aritméticos en inglés: con un 75,36% de accuracy en GSM8K-en sobre 1319 ejemplos, es adecuado para experimentos académicos de razonamiento matemático en modelos de 3B, no para producción.
- Análisis de degradación lingüística: útil para cuantificar la caída de rendimiento en lenguas de bajos recursos tras un ajuste exclusivamente en inglés, como insumo para diseñar estrategias de ajuste multilingüe.
- Docencia y formación en ajuste fino con LoRA: el checkpoint y su model card sirven como ejemplo completo de configuración LoRA (rango, módulos objetivo, scheduler) aplicada a un modelo instruct pequeño.
- Experimentos de cuantización y despliegue ligero: al derivar de Llama 3.2-3B, puede convertirse a GGUF y probarse en entornos de consumo para estudiar el impacto de la cuantización en tareas matemáticas, aunque el autor no publica esas variantes.

## Benchmarks y rendimiento

Datos publicados en la model card (scorer `numeric_match_locale`, temperatura 0.0, max tokens 2048, intervalos Wilson 95%, n=1319 en todos los casos). La columna "Base" figura como "?" en la información disponible, por lo que no se puede calcular el delta frente al modelo base.

| Eval | Condición | Accuracy | n | Base | Delta |
|---|---|---|---|---|---|
| en | native, contrast base | 0.7536 [0.730, 0.776] | 1319 | ? | ? |
| id | English anchor, contrast base | 0.6035 [0.577, 0.630] | 1319 | ? | ? |
| jv | English anchor, contrast base | 0.2396 [0.217, 0.263] | 1319 | ? | ? |
| min | English anchor, contrast base | 0.2426 [0.220, 0.266] | 1319 | ? | ? |
| su | English anchor, contrast base | 0.2418 [0.220, 0.266] | 1319 | ? | ? |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa del modelo base Llama 3.2-3B-Instruct (no confirmada para este checkpoint), en fp16 rondaría 6-7 GB y en cuantización de 4 bits aproximadamente 2-3 GB; el repo ocupa 6,5 GB en safetensors.
- GPU recomendadas: no especificadas por el autor. Por tamaño del modelo base, cabría en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPUs de datacenter como A100, H100 o L40S para inferencia por lotes.
- Cabe en consumer GPU: previsiblemente sí (modelo de 3B), aunque no se documenta en la ficha.
- Opciones de despliegue: `transformers` (librería declarada), `text-generation-inference` (tag `text-generation-inference` y `endpoints_compatible`). No se publican versiones GGUF para llama.cpp ni Ollama, ni configuraciones para vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K-en | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r6 | ~3B (base Llama 3.2-3B-Instruct) | No disponible | 75,36% (n=1319, scorer `numeric_match_locale`) | MIT | Hugging Face (140 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | ~3.2B | Hasta 128K (según documentación de Meta) | No disponible en esta ficha | Llama 3.2 Community License | Hugging Face (oficial) |
| Otros checkpoints de la serie `s01c_language_medium` | ~3B | No disponible | No disponible | MIT (según la ficha) | Hugging Face (mismo autor) |

No se dispone de datos comparativos con modelos de la misma categoría (por ejemplo, Qwen2.5-3B-Instruct o Gemma 2 2B) en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo etiqueta como "Research artifact; see the study reports for scope", sin garantías de robustez para producción.
- Sin comparación frente al modelo base: la columna "Base" de la tabla de evaluación está sin completar ("?"), por lo que no se puede atribuir la mejora o degradación al ajuste LoRA.
- Degradación severa en lenguas de bajos recursos: accuracy de ~24% en javanés, minangkabau y sondanés frente al 75,36% en inglés, lo que indica que el ajuste en inglés no transfiere de forma útil a esas lenguas.
- Riesgo de alucinación: no evaluado en la información disponible; en tareas matemáticas el scorer de coincidencia numérica no detecta razonamientos incorrectos que casualmente acierten el número.
- Contexto e idiomas: la model card solo declara inglés (`language: [en]`); el uso en otros idiomas debe considerarse experimental.
- Licencia MIT en la ficha, pero el modelo base Llama 3.2 tiene su propia licencia comunitaria de Meta; el uso comercial debe verificar el cumplimiento de ambas.
- Adaptador LoRA: el repo contiene pesos de adaptador, no un modelo fusionado; para desplegar en algunos motores (por ejemplo, llama.cpp) sería necesario fusionar previamente.
- Sin datos de sesgos, seguridad ni evaluaciones de robustez publicados.
- Fecha de creación y actualización en 2026 según los metadatos, lo que sugiere que el artefacto puede corresponder a un estudio en curso y no a un lanzamiento estable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r6
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Datasets de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-en, https://huggingface.co/datasets/sanggusti/gsm8k-id, https://huggingface.co/datasets/sanggusti/gsm8k-jv, https://huggingface.co/datasets/sanggusti/gsm8k-min, https://huggingface.co/datasets/sanggusti/gsm8k-su
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
