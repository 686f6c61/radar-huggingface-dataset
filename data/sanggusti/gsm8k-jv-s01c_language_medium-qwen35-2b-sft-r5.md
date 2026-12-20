# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r5

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r5` es un checkpoint de ajuste fino supervisado (SFT) con LoRA sobre el modelo base `Qwen/Qwen3.5-2B`, desarrollado por el usuario `sanggusti` como parte de un estudio de preferencia nativa orientado a lenguas de bajos recursos. El objetivo concreto es mejorar el razonamiento aritmetico en javanes (`jv`) evaluado sobre el conjunto GSM8K traducido, sin degradar de forma apreciable el rendimiento en ingles.

El modelo se entrena sobre el dataset `sanggusti/gsm8k-jv-rft` (395 filas, revision fijada) con LoRA de rango 16 sobre todos los modulos lineales, y se publica como artefacto de investigacion bajo licencia MIT. Su relevancia radica en que documenta de forma reproducible el efecto de un ajuste ligero en un idioma de bajos recursos: la exactitud en javanes sube 5,69 puntos porcentuales respecto al base (de 0,2350 a 0,2919) mientras el ingles apenas cae 0,45 puntos (de 0,7908 a 0,7862).

Al tratarse de un adaptador/checkpoint derivado de un modelo de 2B, su interes practico es limitado fuera del contexto del estudio, pero sirve como referencia metodologica para experimentos de fine-tuning multilingue con presupuesto reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, `qwen3_5_text`) |
| Parametros totales | no disponible (el modelo base es `Qwen/Qwen3.5-2B`; el recuento del checkpoint no esta verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | javanes (`jv`) como idioma de entrenamiento; el base soporta multilingue, sin detalle en la ficha |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 con modulo de texto (`qwen3_5_text`). El ajuste se realiza mediante LoRA con rango 16, `lora_alpha` 32 y dropout 0,05 sobre todos los modulos lineales, incluyendo proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`), MLP (`gate_proj`, `up_proj`, `down_proj`) y proyecciones internas especificas de la arquitectura (`in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`, `out_proj`). El entrenamiento usa 3 epocas, batch size 4, tasa de aprendizaje 2e-4 con scheduler coseno, warmup del 3 %, `max_grad_norm` 1.0 y `weight_decay` 0.0, con `train_on_inputs` activado.

Los datos provienen de `sanggusti/gsm8k-jv-rft` (revision `a3b0e16186670095c6ac4dccea555bd194ee2491`), con 395 filas y cobertura 0,395. El metodo se etiqueta como RFT-SFT (rejection fine-tuning seguido de SFT) dentro de un estudio de preferencia nativa con semilla 55 y configuracion de serie `s01c_language_medium`. No se detalla la composicion completa del dataset ni si hubo etapas adicionales de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en javanes e ingles.
- Razonamiento aritmetico y resolucion de problemas de tipo GSM8K (problemas verbales de matematicas de primaria).
- Evaluacion especifica mediante el scorer `numeric_match_locale`, con decodificacion greedy (temperatura 0.0) y maximo de 2048 tokens.
- Capacidad multilingue heredada del modelo base, aunque el ajuste se centra en `jv`.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en NLP de bajos recursos: el checkpoint sirve como punto de comparacion reproducible para medir el efecto de SFT con LoRA en javanes frente al modelo base, usando el mismo split de evaluacion.
- Evaluacion de olvido catastrofico: permite cuantificar cuanto se degrada el rendimiento en ingles (caida de 0,45 puntos) tras un ajuste especifico en otro idioma, util para disenar estrategias de regularizacion.
- Educacion matematica en javanes: el modelo puede resolver problemas verbales aritmeticos en javanes con una exactitud del 29,19 %, adecuado para prototipos de tutoria con revision humana.
- Generacion de datos sinteticos: puede usarse para producir borradores de soluciones en javanes que luego se filtran con el scorer numerico, alimentando pipelines de destilacion o RFT.
- Baseline para comparativas de fine-tuning: dado que el estudio registra hiperparametros y semilla (55), permite replicar el experimento y comparar variantes de configuracion (`s01c_language_medium`).
- Prototipos de razonamiento multilingue en entornos con recursos limitados: al derivar de un modelo de 2B, es viable ejecutarlo en hardware modesto para pruebas de concepto, siempre que se acepte su baja exactitud absoluta.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura 0.0, max tokens 2048, intervalos Wilson al 95 %. Delta en puntos de exactitud respecto al base.

| Eval | Condicion | Exactitud | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles (control de olvido) | 0,7862 [0,763; 0,807] | 1319 | 0,7908 | -0,45 |
| jv | Nativo (idioma de entrenamiento y evaluacion coinciden) | 0,2919 [0,268; 0,317] | 1319 | 0,2350 | +5,69 |
| jv (pro1) | Nativo sobre la reinstanciacion pro1 | 0,2654 [0,242; 0,290] | 1319 | 0,2085 | +5,69 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el modelo base es de 2B parametros y el repo ocupa 3,9 GB, pero no se infiere tamano de pesos ni VRAM a partir del recuento sin verificar.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado; por el tamano del base (2B) seria esperable en GPUs de consumo, pero no hay dato verificado.
- Opciones de despliegue: el checkpoint usa la libreria `transformers` y esta marcado como compatible con endpoints; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K jv | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-2B + LoRA SFT) | base 2B (checkpoint sin verificar) | no disponible | 0,2919 | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | 2B | no disponible | 0,2350 | no disponible en la ficha | Hugging Face |
| Otros ajustes del estudio `s01c_language_medium` | base 2B | no disponible | no disponible | MIT (presumible) | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: el propio autor lo declara como tal y remite a los informes del estudio para conocer su alcance.
- Exactitud absoluta baja en javanes (29,19 %), insuficiente para uso en produccion sin supervision humana.
- Riesgo de alucinacion en problemas aritmeticos: el scorer numerico solo valida la respuesta final, no la cadena de razonamiento.
- Ligera regresion en ingles (-0,45 puntos), indicativa de olvido parcial; en otros idiomas no evaluados el efecto es desconocido.
- Contexto maximo no documentado; la evaluacion usa 2048 tokens como limite de generacion, no como ventana de contexto.
- Licencia MIT permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` tiene su propia licencia que debe verificarse por separado.
- El recuento de parametros del checkpoint no esta verificado y no debe usarse para estimar VRAM.
- Dataset de entrenamiento pequeno (395 filas) y cobertura del 39,5 %, lo que limita la generalizacion.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Dataset de evaluacion (ingles): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion (javanes): https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluacion (javanes pro1): https://huggingface.co/datasets/sanggusti/gsm8k-jv-pro1
