# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r3

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r3` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoid) desarrollado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste fino por preferencias nativo en el que se entrena un adaptador LoRA sobre pares de preferencia del conjunto de datos `sanggusti/gsm8k-jv-rft-pairs`, orientado a mejorar el razonamiento aritmetico en javanes (`jv`), un idioma de bajos recursos.

El modelo resuelve un problema concreto: la degradacion del rendimiento de modelos pequenos de proposito general en tareas de matematicas elementales (GSM8K) cuando se evaluan en javanes en lugar de en ingles. El checkpoint se presenta como artefacto de investigacion, con evaluacion comparativa frente al modelo base tanto en javanes como en ingles para medir la transferencia y el posible retroceso.

Con un tamano de repositorio de 3,9 GB y un adaptador LoRA de rango 16 entrenado sobre un transformer de 2B parametros, el modelo es relevante para quienes investigan tecnicas de alineamiento de bajo coste en idiomas de bajos recursos y necesitan reproducir experimentos con semillas y revisiones fijadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-2B) con adaptador LoRA |
| Parametros totales | No disponible (el modelo base es de 2B; el recuento declarado no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (max_length de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | javanes (`jv`); evaluado tambien en ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y se ajusta mediante DPO con perdida sigmoid (`loss_types: ['sigmoid']`), con `beta = 0.1`. El entrenamiento emplea LoRA de rango 16 (`lora_r = 16`), `lora_alpha = 32`, `lora_dropout = 0.05` y modulos lineales completos, incluyendo proyecciones especificas de atencion lineal (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`, `v_proj`, `k_proj`, `q_proj`, `o_proj`) y proyecciones MLP (`gate_proj`, `up_proj`, `down_proj`).

Los hiperparametros incluyen `learning_rate = 5e-06`, `batch_size = 4`, `gradient_accumulation_steps = 4`, `per_device_batch_size = 1`, 3 epocas, scheduler coseno con `warmup_ratio = 0.03`, `weight_decay = 0.0`, `max_grad_norm = 1.0` y `max_length = 3072` con truncado `keep_end`. El conjunto de datos de entrenamiento es `sanggusti/gsm8k-jv-rft-pairs` (revision `0aacaf1a...`), con 325 filas y una cobertura de 0,325. La semilla empleada es 33 y la configuracion de serie es `s01c_language_medium`.

## Capacidades

- Generacion de texto conversacional en javanes (`jv`) y en ingles.
- Razonamiento aritmetico orientado a problemas de tipo GSM8K, con evaluacion mediante `numeric_match_locale`.
- Ajuste por preferencias para alinear respuestas en un idioma de bajos recursos.
- Inferencia compatible con `transformers` y endpoints compatibles (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en alineamiento de bajo coste: el checkpoint sirve como punto de partida reproducible para comparar DPO sigmoid con otras funciones de perdida en javanes, gracias a las revisiones fijadas de dataset y semilla.
- Evaluacion de transferencia interlinguistica: permite medir si el ajuste en javanes mejora o degrada el rendimiento en ingles (se reporta +2,12 puntos en ingles y +2,96 en javanes respecto al base), util para estudiar olvido catastrofico.
- Prototipado de tutoria matematica en javanes: modelo pequeno (2B) desplegable en entornos con recursos limitados para resolver problemas aritmeticos sencillos de GSM8K traducidos.
- Generacion de datos sinteticos de preferencia: puede usarse para producir pares de respuesta en javanes que alimenten futuros ciclos de DPO o RLHF.
- Docencia y divulgacion: ejemplo didactico de pipeline LoRA + DPO con hiperparametros y evaluacion documentados.
- Benchmarking de modelos de bajos recursos: referencia para comparar el efecto de tecnicas de preferencia en un idioma con pocos datos (325 filas de entrenamiento).

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura 0,0, `max_tokens = 2048`, intervalos de Wilson al 95 %. La referencia base es el modelo base fijado evaluado en el mismo split; el delta es la diferencia en puntos de precision.

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8120 [0,790; 0,832] | 1319 | 0,7908 | +2,12 | `sanggusti/gsm8k-en@7b1298ef` |
| jv | Checkpoint DPO-sigmoid nativo | 0,2646 [0,241; 0,289] | 1319 | 0,2350 | +2,96 | `sanggusti/gsm8k-jv@2b92d78b` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 2B parametros y el repositorio ocupa 3,9 GB, por lo que la inferencia en precision completa o semi-precision cabe en GPUs consumer de gama media-alta (por ejemplo, 8-16 GB), aunque no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU consumer: probable por el tamano del modelo base, pero no confirmada.
- Opciones de despliegue: `transformers` (libreria declarada) y endpoints compatibles (tag `endpoints_compatible`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K jv | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r3 | Base 2B + LoRA | No disponible (entrenamiento 3072) | 0,2646 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | 0,2350 | No disponible en la informacion | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros checkpoints comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal y remite a los informes del estudio para conocer su alcance.
- Precision baja en javanes (0,2646): pese a la mejora de +2,96 puntos, el rendimiento absoluto es limitado y no es adecuado para produccion sin evaluacion adicional.
- Sesgos conocidos: no documentados, pero al entrenarse sobre un conjunto de solo 325 filas en un idioma de bajos recursos, la cobertura linguistica y tematica es reducida.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en tareas de razonamiento aritmetico con modelos de 2B el riesgo es relevante.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` tiene su propia licencia que debe verificarse por separado.
- Contexto: la longitud de contexto efectiva no esta documentada; el entrenamiento uso `max_length = 3072`.
- No se han documentado capacidades de tool calling, agentes ni multimodalidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluacion en javanes: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
