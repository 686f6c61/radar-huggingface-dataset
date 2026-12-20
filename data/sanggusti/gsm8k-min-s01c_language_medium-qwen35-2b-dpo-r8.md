# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r8

## Resumen

`gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r8` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoid) sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti dentro de un estudio de preference tuning nativo orientado a idiomas de bajos recursos. El entrenamiento se centra en el idioma `min` (minangkabau) y usa el conjunto de datos `sanggusti/gsm8k-min-rft-pairs` (329 filas, revision fijada) como pares de preferencia para mejorar el razonamiento aritmetico en ese idioma.

El resultado es un adaptador LoRA fusionado o exportado en formato safetensors compatible con transformers, con licencia MIT y pensado como artefacto de investigacion mas que como modelo de produccion. Su relevancia radica en documentar de forma reproducible (semilla, hiperparametros, revisiones de datos y evaluacion con intervalos de Wilson) como el DPO mejora el rendimiento en un idioma de bajos recursos sin degradar el ingles: +3,94 puntos de exactitud en `min` frente a +0,91 en `en` respecto al modelo base.

Al estar construido sobre un modelo de 2B parametros, es ligero y desplegable en GPU de consumo, lo que lo hace util para experimentar con tecnicas de alineacion en idiomas poco representados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`); ajuste fino con LoRA sobre todas las capas lineales |
| Parametros totales | No disponible (el recuento del repo no esta verificado; el modelo base es Qwen/Qwen3.5-2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explicitamente; durante el entrenamiento se uso `max_length` de 3072 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion posterior posible con herramientas estandar) |
| Idiomas soportados | `min` (minangkabau) como idioma objetivo; evaluado tambien en ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer denso de 2B parametros, y se ajusta mediante DPO (Direct Preference Optimization) con funcion de perdida sigmoid. El ajuste se realiza con LoRA de rango 16 (`lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`) aplicado a todos los modulos lineales, incluidos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y las proyecciones especificas de atencion lineal (`in_proj_a`, `in_proj_b`, `in_proj_z`, `in_proj_qkv`, `out_proj`).

Hiperparametros destacados: `beta=0.1`, `learning_rate=5e-6`, `batch_size=4` con `gradient_accumulation_steps=4` (batch efectivo de 16), 3 epocas, scheduler coseno con `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0`, `truncation_mode=keep_end` y `train_on_inputs=True`. La semilla es 88 y la serie de configuracion es `s01c_language_medium`. El conjunto de datos de preferencia tiene 329 filas con cobertura 0,329 sobre el split.

## Capacidades

- Generacion de texto conversacional en el idioma `min` (minangkabau) y en ingles.
- Razonamiento aritmetico y resolucion de problemas tipo GSM8K, evaluado con el scorer `numeric_match_locale`.
- Ajuste por preferencias orientado a mejorar la calidad de las respuestas en un idioma de bajos recursos.
- Compatible con el pipeline `text-generation` de transformers y con endpoints compatibles.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion en alineacion de idiomas de bajos recursos: sirve como punto de partida reproducible para estudiar el efecto del DPO sigmoid sobre el rendimiento aritmetico en minangkabau, con hiperparametros y revisiones de datos documentados.
- Evaluacion comparativa de tecnicas de preference tuning: el checkpoint incluye metricas base y delta con intervalos de Wilson, lo que permite contrastar variantes de la serie `s01c` en igualdad de condiciones.
- Experimentacion con LoRA en modelos de 2B: al usar LoRA sobre todas las capas lineales con rango 16, es un ejemplo practico de configuracion de adaptadores para modelos pequenos.
- Generacion de respuestas en minangkabau para prototipos de asistencia linguistica: el modelo puede producir texto en `min`, aunque con exactitud limitada (0,3169 en la evaluacion nativa).
- Punto de partida para ajustes posteriores: al ser un checkpoint intermedio de una serie, puede reutilizarse como inicializacion para nuevos ciclos de DPO o SFT.
- Docencia y formacion: por su tamano (2B) y licencia MIT, es adecuado para demostrar el flujo completo de DPO con LoRA en entornos academicos con GPU de consumo.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura de decodificacion 0,0 y maximo de 2048 tokens. Intervalos de confianza de Wilson al 95 %. El delta es la diferencia en puntos de exactitud respecto al modelo base evaluado en el mismo split.

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,7998 [0,777; 0,821] | 1319 | 0,7908 | +0,91 | `sanggusti/gsm8k-en@7b1298ef` |
| min | Checkpoint DPO-sigmoid nativo | 0,3169 [0,292; 0,343] | 1319 | 0,2775 | +3,94 | `sanggusti/gsm8k-min@d468efb6` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el recuento de parametros del repo no esta confirmado. Como referencia, un modelo base de 2B en precision completa (FP16) suele requerir del orden de 4-5 GB de VRAM, y en cuantizacion de 4 bits del orden de 1,5-2 GB, pero estos valores son estimaciones genericas y no datos publicados para este checkpoint.
- GPU recomendadas: no disponible. Por el tamano del modelo base, cabe previsiblemente en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090, y en GPU de datacenter como A100 o H100, aunque no hay mediciones publicadas.
- Cabe en consumer GPU: previsiblemente si, segun el tamano del modelo base; sin datos de latencia ni throughput confirmados.
- Opciones de despliegue: transformers (pipeline `text-generation`), endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no estan documentados para este checkpoint.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-2B + DPO LoRA) | No disponible (base 2B) | No disponible (entrenamiento a 3072) | 0,3169 en min; 0,7998 en en | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | 0,2775 en min; 0,7908 en en | No disponible en la informacion | Hugging Face |
| Alternativas de 2B para minangkabau | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card indica "Research artifact; see the study reports for scope", por lo que no esta pensado para produccion sin validacion adicional.
- Exactitud baja en el idioma objetivo: 0,3169 en `min` frente a 0,7998 en `en`, lo que refleja la dificultad del idioma de bajos recursos y limita su uso directo en tareas aritmeticas en minangkabau.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion; al ser un modelo de 2B ajustado con DPO, el riesgo existe y debe asumirse.
- Sesgos: no se documentan analisis de sesgo; el conjunto de datos de preferencia es pequeno (329 filas), lo que puede introducir sesgos de muestra.
- Cobertura limitada del dataset: cobertura de 0,329 sobre el split, lo que sugiere que el ajuste no cubre todo el dominio de evaluacion.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el modelo base Qwen/Qwen3.5-2B puede tener sus propias condiciones que deben verificarse antes de uso comercial.
- Contexto: no se documenta la longitud de contexto nativa del modelo base; el entrenamiento uso 3072 tokens como maximo.
- Idiomas: solo se documenta `min` como idioma objetivo y `en` como regresion; el comportamiento en otros idiomas no esta evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluacion en min: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion en en: https://huggingface.co/datasets/sanggusti/gsm8k-en
