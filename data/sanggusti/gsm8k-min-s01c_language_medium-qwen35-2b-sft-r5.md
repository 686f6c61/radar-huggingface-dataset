# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r5

## Resumen

Checkpoint experimental de ajuste fino publicado por el usuario `sanggusti` sobre el modelo base Qwen/Qwen3.5-2B, dentro de un estudio de *native-preference-tuning* identificado como `s01c_language_medium`. El fin del modelo es mejorar el razonamiento matemático cero-shot en idioma min (una lengua regional de Indonesia) mediante SFT con LoRA sobre un dataset de GSM8K traducido y filtrado (`sanggusti/gsm8k-min-rft`, 427 filas).

Es relevante ahora porque demuestra una estrategia de bajo coste (LoRA con rango 16 sobre un modelo de 2B) para adaptar modelos open source a idiomas de bajos recursos sin degradar demasiado el rendimiento en inglés: en la evaluación del autor la precisión en `min` sube de 0,2775 a 0,3647 (+8,72 puntos) mientras el inglés cae apenas 0,61 puntos (de 0,7908 a 0,7847).

El modelo está pensado como artefacto de investigación, no como producto final: incluye exactamente el adaptador fusionado en safetensors (3,9 GB de repo), una licencia MIT y una documentación de trazabilidad experimental con hashes de dataset y revisión de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer linealizado con capas recurrentes Gated DeltaNet (qwen3_5_text); derivado del base Qwen/Qwen3.5-2B con ajuste LoRA |
| Parametros totales | No verificados; el modelo base Qwen/Qwen3.5-2B declara ~2B (dato no confirmado en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (checkpoint publicado en safetensors; se puede cuantizar a BF16/FP16/8-bit/4-bit con herramientas externas) |
| Idiomas soportados | Min (principal, entrenamiento y evaluacion), ingles (regresion); resto de idiomas heredados del base no documentados |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer con capas recurrentes Gated DeltaNet (arquitectura híbrida `qwen3_5_text`), y se ajusta con LoRA sobre todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, y los `in_proj_*` y `out_proj` propios de las capas recurrente). Hiperparámetros: `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`, batch 4, LR 2e-4, 3 épocas, scheduler coseno con `warmup_ratio=0.03`, `max_grad_norm=1.0`, `train_on_inputs=True`.

Los datos son 427 filas del dataset `sanggusti/gsm8k-min-rft` (revisión `96d00c7cb03a...`), un subconjunto de GSM8K traducido a min y preprocesado mediante reward-focused fine-tuning. No hay datos sobre composición de tokens ni sobre RLHF/DPO: la model card solo declara RFT-SFT con LoRA y semilla 55. La serie experimental se llama `s01c_language_medium`, lo que sugiere una variante intermedia de cobertura lingüística dentro del estudio, aunque el autor no detalla diferencias entre series.

## Capacidades

- Generacion de texto conversacional con plantilla de chat (heredada del base Qwen3.5-2B).
- Razonamiento aritmetico y resolucion de problemas verbales GSM8K en idioma `min` (mejora demostrada sobre base en el split nativo).
- Razonamiento matematico en ingles (mantenido, con regresion moderada).
- Ejecucion de inferencia con `transformers` y endpoints compatibles (tag `endpoints_compatible`).
- Multilingue limitado: el autor solo documenta `min` e ingles; el resto de idiomas del base no estan verificados tras el ajuste.
- No se documentan: tool calling, function calling, modo agente, vision, audio ni modo *thinking* (etiquetas think).

## Casos de uso

- **Investigacion en adaptacion de bajo recurso**: base para replicar el estudio `native-preference-tuning` en otros idiomas de bajos recursos, manteniendo costes de finetuning muy bajos (LoRA r=16 sobre 2B, 3 epocas, 427 filas).
- **Evaluacion comparativa de metodos de RFT vs. SFT**: el checkpoint sirve como punto de control `r5` para medir deltas de precisión frente al base y frente a otras semillas/configuraciones del mismo estudio.
- **Prototipo de tutor de problemas verbales en min**: el modelo puede resolver problemas GSM8K en su idioma de entrenamiento con una precisión del 36 %, adecuado para demos y estudios de viabilidad, no para produccion.
- **Pipeline de cuantizacion y despliegue ligero**: los safetensors se pueden convertir a GGUF y ejecutar en llama.cpp/Ollama en equipos de consumo (el base de ~2B cabe en ~2–4 GB en cuantizacion 4-bit), permitiendo pruebas de latencia en local.
- **Analisis de olvido y regresion por idioma**: util para cuantificar el trade-off entre mejora en min y degradacion en ingles (delta -0,61 puntos) en estudios de olvido catastrófico.
- **Base para un segundo ajuste (continuar con LoRA o DPO)**: el checkpoint permite encadenar una fase preferencial posterior sobre los mismos datos o sobre `sanggusti/gsm8k-min-pro1` para validar robustez al re-instanciar el split.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles (olvido) | 0,7847 [0,762–0,806] | 1319 | 0,7908 | -0,61 |
| min | Nativo (train/eval coinciden) | 0,3647 [0,339–0,391] | 1319 | 0,2775 | +8,72 |
| min (pro1) | Nativo en re-instanciacion pro1 | 0,3343 [0,309–0,360] | 1319 | 0,2418 | +9,25 |

Scorer `numeric_match_locale`, decodificacion con temperatura 0.0, `max_tokens=2048`, intervalos de confianza Wilson al 95 %.

## Requisitos de hardware

- **VRAM estimada**: con ~2B parametros y repo de 3,9 GB en safetensors, la inferencia en BF16 ronda los 4–5 GB de VRAM (pesos + cache KV); en 8-bit ~2,5–3 GB; en 4-bit ~1,5–2 GB. Son estimaciones a partir del tamaño del base; el autor no publica cifras.
- **GPU recomendadas**: RTX 3060 12 GB, RTX 4070, RTX 4090 para consumidor; A100/H100 solo como escala de servicio o entrenamiento, no necesarias.
- **Consumer GPU**: si, cabe en cualquier GPU con 4 GB o mas en cuantizacion 4-bit (por ejemplo GTX 1650 4 GB, RTX 3050 8 GB), y en CPU con llama.cpp aunque con latencia mayor.
- **Despliegue**: `transformers` (soporte nativo del autor), vLLM/TGI para servicio HTTP con el formato `qwen3_5_text`, y llama.cpp/Ollama tras convertir a GGUF (no publicado por el autor; requiere cuantizar externamente).
- **Latencia/throughput**: no disponibles; el autor no publica medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en matemáticas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r5 | ~2B (base Qwen3.5-2B, no verificado) | no disponible | min: 0,3647; en: 0,7847 (GSM8K split del autor) | MIT | Hugging Face, 103 descargas |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | min: 0,2775; en: 0,7908 | no disponible | Salida publica del proveedor |
| Alternativas 2B open source con soporte de idiomas regionales de Indonesia (p. ej. modelos derivados de Qwen/Llama ajustados a javanes, madures, min) | 1–3B tipicamente | no disponible | no disponible | variadas | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- **Artefacto de investigacion**: el autor lo etiqueta explicitamente como `research artifact` y remite a los informes del estudio para el alcance; no hay garantia de estabilidad fuera del split GSM8K evaluado.
- **Precision baja en min**: 0,365 implica que aprox. 2 de cada 3 problemas se responden incorrectamente; no apto para uso educativo o de calculo en produccion.
- **Riesgo de alucinacion**: el finetuning sobre 427 filas y 3 epocas puede sobreajustar al formato de respuesta y fallar en problemas fuera de distribucion del split.
- **Regresion multilingue no medida**: solo se evalua regresion en ingles; el efecto sobre otros idiomas heredados del base es desconocido.
- **Sesgos**: no hay analisis de sesgos; los datos proceden de una traduccion de GSM8K, lo que puede introducir sesgos de traduccion y de dominio escolar.
- **Licencia**: MIT, permisiva para uso comercial, pero hereda las restricciones de la licencia del modelo base Qwen/Qwen3.5-2B si las hubiera; conviene verificar antes de un uso productivo.
- **Sin cuantizaciones oficiales**: no se publican GGUF/GPTQ/AWQ; quien despliegue debe asumir la conversión y validarla.
- **Datos incompletos**: no se declaran contexto, idiomas exactos ni parametros totales; la información de la ficha debe tratarse como parcial.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion en min: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion min pro1: https://huggingface.co/datasets/sanggusti/gsm8k-min-pro1
