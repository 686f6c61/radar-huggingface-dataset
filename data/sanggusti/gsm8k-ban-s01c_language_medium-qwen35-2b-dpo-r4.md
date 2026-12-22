# sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-dpo-r4

## Resumen

`gsm8k-ban-s01c_language_medium-qwen35-2b-dpo-r4` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste fino con preferencias nativas (`s01c_language_medium`, semilla 44) orientado a mejorar el rendimiento en tareas de razonamiento matematico tipo GSM8K en balines (`ban`), un idioma de bajos recursos de Indonesia.

El modelo se distribuye como un adaptador LoRA fusionado o entrenado con `lora_r=16`, `lora_alpha=32` y modulos lineales completos, usando el dataset `sanggusti/gsm8k-ban-rft-pairs` (364 filas) durante 3 epocas. Su relevancia radica en que documenta una mejora medible en balines (+4,25 puntos de exactitud numerica) sin degradar el rendimiento en ingles (+0,91 puntos), lo que lo convierte en un artefacto de investigacion reproducible para estudiar el ajuste de preferencias en idiomas de bajos recursos.

El checkpoint esta etiquetado como artefacto de investigacion, con licencia MIT y orientado a generacion de texto conversacional. No es un modelo de produccion generalista, sino una pieza dentro de un estudio comparativo de metodos de preferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, `qwen3_5_text`) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (el entrenamiento uso `max_length` de 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Balines (`ban`); evaluado tambien en ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 con tipo de modelo `qwen3_5_text`. Sobre esa base se aplico un ajuste fino con DPO (Direct Preference Optimization) usando la variante de perdida sigmoide (`loss_types: ['sigmoid']`), con `beta=0.1`. El entrenamiento empleo LoRA con rango 16, `lora_alpha=32`, `lora_dropout=0.05` y modulos objetivo que incluyen proyecciones de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`) ademas de proyecciones especificas de la arquitectura (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`), lo que sugiere componentes de atencion lineal o hibrida en el modelo base.

Los hiperparametros registrados incluyen `learning_rate=5e-06`, `batch_size=4`, `gradient_accumulation_steps=4`, `per_device_batch_size=1`, 3 epocas, scheduler coseno con `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, `truncation_mode=keep_end` y `train_on_inputs=True`. El dataset de entrenamiento es `sanggusti/gsm8k-ban-rft-pairs` (revision `c8727510c990e33585e938b9f9c8461d2ec12a66`), con 364 filas y cobertura de 0,364. No se documenta el numero total de tokens de entrenamiento ni la composicion completa del dataset mas alla de esa referencia.

## Capacidades

- Generacion de texto conversacional en balines (`ban`) y, por herencia del modelo base, en ingles (`en`).
- Razonamiento matematico de tipo GSM8K: el checkpoint se evalua con el scorer `numeric_match_locale`, orientado a respuestas numericas.
- Ajuste por preferencias: el entrenamiento DPO busca alinear las respuestas con pares de preferencia del dataset `gsm8k-ban-rft-pairs`.
- Capacidad multilingue limitada: la evaluacion cubre balines como idioma objetivo e ingles como control de regresion.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido ("thinking mode") en la informacion disponible.
- Soporte de inferencia con `transformers` y etiqueta `endpoints_compatible`.

## Casos de uso

- **Investigacion sobre ajuste de preferencias en idiomas de bajos recursos**: el checkpoint sirve como punto de comparacion reproducible (semilla 44, configuracion `s01c_language_medium`) para medir el efecto de DPO sigmoide frente a otras variantes sobre el mismo dataset.
- **Evaluacion de razonamiento matematico en balines**: permite reproducir el protocolo de evaluacion con `numeric_match_locale`, temperatura 0.0 y 2048 tokens maximos sobre `sanggusti/gsm8k-ban@cfd6043c`, con intervalos de Wilson al 95 %.
- **Control de regresion multilingue**: al incluir una evaluacion en ingles (`sanggusti/gsm8k-en@675872dd`), el modelo puede usarse para verificar que el ajuste en balines no degrada el rendimiento en ingles.
- **Prototipado de asistentes educativos en balines**: para experimentos academicos de tutoria matematica en un idioma con pocos recursos, siempre como artefacto de investigacion y no en produccion.
- **Estudio de transferencia entre idiomas**: la comparativa balines frente a ingles permite analizar cuanto rendimiento matematico se transfiere desde el modelo base hacia el idioma objetivo.
- **Linea base para experimentos de LoRA y DPO**: los hiperparametros documentados (`lora_r=16`, `beta=0.1`, `lr=5e-06`, 3 epocas) permiten replicar o variar la configuracion en estudios posteriores.

## Benchmarks y rendimiento

Los datos de evaluacion provienen de la model card. El scorer es `numeric_match_locale`, con temperatura de decodificacion 0.0 y 2048 tokens maximos. Los intervalos son de Wilson al 95 % y la referencia base es el modelo base fijado, evaluado en el mismo split.

| Eval | Condicion | Exactitud | n | Base | Delta |
|---|---|---|---|---|---|
| ban | Checkpoint DPO sigmoide nativo | 0.2252 [0.203, 0.248] | 1319 | 0.1827 | +4.25 |
| en | Regresion en ingles, checkpoint DPO | 0.7998 [0.777, 0.821] | 1319 | 0.7908 | +0.91 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parametros no esta verificado y la model card no proporciona estimaciones de VRAM; no se infiere a partir del tamano del repo (3,9 GB).
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` (libreria declarada) y endpoints compatibles segun la etiqueta `endpoints_compatible`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K (ban) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gsm8k-ban-s01c_language_medium-qwen35-2b-dpo-r4` (este) | No disponible | No disponible | 0.2252 (n=1319) | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | No disponible | No disponible | 0.1827 (n=1319) | No disponible | Hugging Face |
| Otros checkpoints del estudio `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa documentada es frente al modelo base `Qwen/Qwen3.5-2B`, con una mejora de +4,25 puntos en balines y +0,91 puntos en ingles. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo etiqueta como `Research artifact` y remite a los informes del estudio para conocer su alcance.
- Exactitud absoluta baja en balines (0.2252), insuficiente para uso en produccion en tareas matematicas.
- Riesgo de alucinacion inherente a un modelo de 2B ajustado con un dataset pequeno (364 filas); no se documentan mitigaciones.
- Cobertura de datos limitada: el dataset de entrenamiento tiene 364 filas con cobertura 0,364, lo que restringe la generalizacion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el caracter de investigacion del checkpoint aconseja validacion adicional antes de cualquier despliegue.
- El recuento de parametros no esta verificado y no debe inferirse del tamano del repositorio.
- No se documentan capacidades de tool calling, agentes ni contexto extendido, por lo que no es adecuado para flujos agenticos.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-dpo-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-ban-rft-pairs
- Dataset de evaluacion en balines: https://huggingface.co/datasets/sanggusti/gsm8k-ban
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
