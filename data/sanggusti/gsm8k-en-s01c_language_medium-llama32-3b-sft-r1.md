# sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r1

## Resumen

`sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r1` es un checkpoint de ajuste fino supervisado con LoRA (SFT-RFT) publicado por el usuario `sanggusti` sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`. Forma parte de un estudio de ajuste de preferencias nativas denominado `s01c_language_medium`, con semilla 11 y método RFT-SFT (LoRA), orientado a evaluar el rendimiento aritmético en GSM8K y su transferencia a idiomas de bajos recursos (indonesio y lenguas regionales como javanés, minangkabau y sundanés).

El modelo se ha entrenado sobre el conjunto `sanggusti/gsm8k-en-rft` (914 filas) con configuración LoRA de rango 16 aplicada a todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). Es relevante como artefacto de investigación reproducible: la model card documenta hiperparámetros, revisiones de dataset y resultados de evaluación con intervalos de Wilson, lo que permite auditar el efecto del ajuste sobre el razonamiento matemático en inglés y su degradación cruzada a otros idiomas.

El tamaño del repositorio es de 6,5 GB, coherente con pesos en precisión nativa o múltiples ficheros de safetensors, aunque la model card no detalla el formato exacto ni el número de parámetros del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste mediante LoRA sobre todos los módulos lineales |
| Parametros totales | No disponible de forma explicita; el modelo base es Llama-3.2-3B-Instruct (aproximadamente 3,2 mil millones segun el nombre del checkpoint) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base, no documentada en la ficha) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF, GPTQ, AWQ ni otras) |
| Idiomas soportados | Ingles (`en`) como idioma de entrenamiento; evaluaciones adicionales en indonesio (`id`), javanes (`jv`), minangkabau (`min`) y sundanés (`su`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` |

Otros datos relevantes de la model card:

| Parametro | Valor |
|---|---|
| Dataset de entrenamiento | `sanggusti/gsm8k-en-rft` (revision `5c8d0bac...`, 914 filas) |
| Metodo | RFT-SFT con LoRA |
| Semilla | 11 |
| `lora_r` | 16 |
| `lora_alpha` | 32 |
| `lora_dropout` | 0.05 |
| `target_modules` | `gate_proj`, `down_proj`, `v_proj`, `q_proj`, `up_proj`, `o_proj`, `k_proj` |
| `batch_size` | 4 |
| `learning_rate` | 0,0002 |
| `n_epochs` | 3 |
| `lr_scheduler_type` | cosine |
| `warmup_ratio` | 0.03 |
| `max_grad_norm` | 1.0 |
| `weight_decay` | 0.0 |
| `train_on_inputs` | True |
| Scorer de evaluacion | `numeric_match_locale` |
| Decodificacion en evaluacion | Temperatura 0.0, max tokens 2048 |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de la familia Llama 3.2 con atención causal estándar y componentes de instrucción/chat. Sobre esa base se aplicó un ajuste LoRA de rango 16 y `alpha` 32 con `dropout` 0.05 sobre los siete módulos lineales habituales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`), lo que entrena el adaptador de forma integral en todas las proyecciones de atención y MLP. El entrenamiento se realizó con `batch_size` 4, tasa de aprendizaje 2e-4, programación coseno con 0.5 ciclos, `warmup_ratio` 0.03 y 3 épocas, y con `train_on_inputs=True`, lo que significa que la pérdida se computa también sobre los tokens de entrada (no solo sobre la respuesta).

Los datos de entrenamiento provienen de `sanggusti/gsm8k-en-rft` (914 filas, revisión fijada en la model card), un conjunto derivado de GSM8K en inglés orientado a *reinforced fine-tuning* (RFT). El método declarado es RFT-SFT, es decir, SFT sobre trayectorias o muestras filtradas por recompensa numérica antes de la fase de ajuste supervisado. La model card no documenta el número de tokens vistos, la composición exacta del dataset, ni si se aplicaron fases adicionales de RLHF, DPO o preferencia. Tampoco se especifica si el checkpoint final contiene únicamente el adaptador LoRA o los pesos fusionados.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base ajustado para instrucciones.
- Razonamiento aritmético de varios pasos sobre problemas de palabras tipo GSM8K (el scorer de evaluación es `numeric_match_locale`, con precisión del 75,82 % en inglés).
- Capacidad limitada de razonamiento matemático en indonesio (60,20 % de precisión) y muy reducida en lenguas regionales (javanes 24,56 %, minangkabau 26,00 %, sundanés 25,47 %).
- Soporte de chat multi-turno por herencia del formato instruct de Llama 3.2 (no se documenta explícitamente el template en la ficha).
- No se documenta soporte de tool calling, function calling, visión, audio ni modo de pensamiento o etiquetas think.
- Modelo de investigación: no se declaran capacidades de agente ni razonamiento multi-paso fuera del dominio matemático evaluado.

## Casos de uso

- Evaluación comparativa de RFT-SFT frente a SFT puro en GSM8K: el checkpoint incluye métricas con intervalos de Wilson (n=1319) para inglés, indonesio, javanes, minangkabau y sundanés, lo que permite reproducir el efecto del ajuste LoRA sobre el razonamiento matemático en inglés y su transferencia cruzada a idiomas de bajos recursos.
- Estudio de transferencia multilingüe en modelos pequeños: al ser un fine-tune de 3B sobre datos exclusivamente en inglés, sirve como punto de control para medir cuánto conocimiento aritmético «contamina» o no a lenguas regionales indonesias (javanes, minangkabau, sundanés), donde se observan tasas de acierto del 24-26 %.
- Prototipado de tutores de matemáticas elementales en inglés: el 75,82 % de precisión en GSM8K lo hace utilizable en entornos de demostración para resolver problemas de palabras de primaria, siempre con validación numérica posterior.
- Línea base para ablaciones de hiperparámetros LoRA: la model card publica rango, `alpha`, `dropout`, tasa de aprendizaje, ciclos de scheduler y semilla 11, lo que permite reproducir o variar condiciones en estudios de sensibilidad.
- Integración en pipelines de investigación con `transformers` y TGI: el repositorio declara compatibilidad con `text-generation-inference` y `endpoints_compatible`, por lo que puede cargarse directamente en servidores de inferencia para generar respuestas con temperatura 0,0 y hasta 2048 tokens.
- Auditoría de artefactos de investigación: las referencias a `configs/series/s01c_language_medium.yaml`, `data/dataset_revisions.json`, `logs/<series>/<benchmark>/<lang>/<condition>/` y `docs/experiments.md` (sección 3) permiten trazar la trazabilidad completa del experimento.
- Generación de datos sintéticos de razonamiento en inglés: al haberse entrenado con RFT-SFT sobre GSM8K, puede emplearse para producir soluciones candidatas de problemas aritméticos que luego se filtran con un verificador numérico.

## Benchmarks y rendimiento

Evaluación declarada en la model card. Scorer `numeric_match_locale`, decodificación a temperatura 0,0, `max_tokens` 2048, intervalos de Wilson al 95 %, n=1319 en todos los casos. La model card indica que no hay referencia de modelo base disponible en la matriz de evaluación (valor `?` para base y delta).

| Evaluacion | Condicion | Precision | n | Base | Delta | Dataset de evaluacion |
|---|---|---|---|---|---|---|
| en | native, contrast base | 0,7582 [0,734 - 0,780] | 1319 | ? | ? | `sanggusti/gsm8k-en@675872dd` |
| id | English anchor, contrast base | 0,6020 [0,575 - 0,628] | 1319 | ? | ? | `sanggusti/gsm8k-id@4123fdb5` |
| jv | English anchor, contrast base | 0,2456 [0,223 - 0,270] | 1319 | ? | ? | `sanggusti/gsm8k-jv@2b92d78b` |
| min | English anchor, contrast base | 0,2600 [0,237 - 0,284] | 1319 | ? | ? | `sanggusti/gsm8k-min@d468efb6` |
| su | English anchor, contrast base | 0,2547 [0,232 - 0,279] | 1319 | ? | ? | `sanggusti/gsm8k-su@f1708e79` |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, BigBench ni de comparativas con modelos externos. Tampoco hay cifras de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamaño del repositorio es de 6,5 GB, lo que sugiere pesos en `safetensors` en precisión de 16 bits o con ficheros adicionales de adaptador; no se documenta el desglose.
- GPU recomendadas: no disponibles en la informacion proporcionada. El modelo base Llama-3.2-3B-Instruct es de gama media (aproximadamente 3,2 mil millones de parámetros segun su nombre), pero la ficha no publica requisitos de VRAM ni GPU validadas.
- ¿Cabe en GPU de consumo? No confirmado en la informacion proporcionada; depende del formato de pesos y de la cuantizacion aplicada, no documentada.
- Opciones de despliegue: `transformers` (librería declarada) y `text-generation-inference` (TGI) por las etiquetas `text-generation-inference` y `endpoints_compatible`. No se documentan integraciones con llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La model card no incluye comparaciones con otros checkpoints del estudio ni con modelos de la misma categoría (por ejemplo, otros fine-tunes de Llama-3.2-3B-Instruct o modelos matemáticos de ~3B). La evaluación referencia un «base» como `?`, sin valores numéricos, por lo que no se puede construir una tabla comparativa fiable sin inventar cifras.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo etiqueta como «Research artifact; see the study reports for scope», por lo que no está validado para uso en producción.
- Riesgo de alucinación numérica: al ser un modelo de 3B ajustado con LoRA sobre GSM8K, puede generar cadenas de razonamiento plausibles con resultados incorrectos; el 75,82 % en inglés implica un 24 % de fallo en el propio dominio evaluado.
- Caída fuerte en idiomas distintos del inglés: la precisión baja al 60,20 % en indonesio y al 24-26 % en javanes, minangkabau y sundanés, lo que desaconseja su uso en esos idiomas sin fine-tune adicional o validación numérica.
- Sesgos conocidos: no documentados en la información proporcionada; se heredan los sesgos de Llama-3.2-3B-Instruct y del subconjunto GSM8K en inglés.
- Limitación de contexto e idiomas: la duración de contexto efectiva no se documenta en la ficha; el idioma de entrenamiento declarado es únicamente inglés.
- Restricciones de licencia: la licencia declarada es MIT; sin embargo, el modelo base es `meta-llama/Llama-3.2-3B-Instruct`, sujeto a la licencia de comunidad de Llama 3.2, lo que introduce restricciones adicionales de uso comercial que deben verificarse antes de desplegar.
- Caveat de evaluación: los intervalos de Wilson son amplios (por ejemplo, ±2,6 puntos en `en`) y no hay comparativa contra el modelo base, por lo que no es posible atribuir las cifras al ajuste LoRA frente a las capacidades previas de Llama-3.2-3B-Instruct.
- La model card no especifica si el checkpoint contiene adaptadores LoRA sin fusionar o pesos fusionados, lo que afecta a la forma de cargarlo en `transformers` y TGI.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Datasets de evaluacion: `sanggusti/gsm8k-en`, `sanggusti/gsm8k-id`, `sanggusti/gsm8k-jv`, `sanggusti/gsm8k-min`, `sanggusti/gsm8k-su` (repositorios en Hugging Face bajo el usuario `sanggusti`; la ficha solo incluye los identificadores y hashes de revision)
- Referencias internas del estudio citadas en la model card (no enlazadas): `configs/series/s01c_language_medium.yaml`, `data/dataset_revisions.json`, `docs/experiments.md` (sección 3)
