# sanggusti/gsm8k-id-s01b_language_medium-qwen35-2b-sft-r2

## Resumen

El modelo `gsm8k-id-s01b_language_medium-qwen35-2b-sft-r2` es un checkpoint de ajuste fino (LoRA) del modelo base `Qwen/Qwen3.5-2B`, desarrollado por el usuario `sanggusti`. Forma parte de un estudio de "native-preference-tuning" con identificador de serie `s01b_language_medium`, cuyo objetivo es mejorar el razonamiento matematico en indonesio (`id`) sobre el benchmark GSM8K traducido a ese idioma. El checkpoint corresponde al metodo RFT-SFT (Rejection Fine-Tuning con Supervised Fine-Tuning) con rango LoRA 16 y semilla 22.

El problema que aborda es el bajo rendimiento de los modelos generalistas en tareas de razonamiento numerico en idiomas de bajos recursos. Segun los datos de evaluacion del propio autor, el ajuste mejora la precision en indonesio nativo en +1,36 puntos porcentuales respecto al base (0,6755 frente a 0,6619) y en +6,07 y +6,44 puntos en los pivotes javanes (`jv`) y sundanés (`su`), manteniendo practicamente intacta la regresion en ingles (+0,30). Es relevante como artefacto de investigacion reproducible sobre alineamiento multilingue con LoRA.

La arquitectura subyacente es la del modelo `qwen3_5_text` de Qwen (etiqueta `model_type` de transformers), con aproximadamente 2.000 millones de parametros propagados del base. La longitud de contexto y el numero exacto de parametros del checkpoint no estan desglosados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, `model_type` qwen3_5_text) |
| Parametros totales | no disponible (base: ~2B segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no consta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; compatible con cuantizacion post-entrenamiento estandar) |
| Idiomas soportados | `id` (indonesio) segun la model card; evaluado tambien en `en`, `jv`, `min` y `su` como pivotes |
| Licencia | MIT |
| Formato de pesos | safetensors (library: transformers) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA fusionado sobre `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen3.5 con `model_type` `qwen3_5_text` en transformers. El ajuste utilizo LoRA con `lora_r=16`, `lora_alpha=32` y `lora_dropout=0.05` sobre modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`), lo que confirma que esta arquitectura emplea proyecciones de atencion con proyecciones de entrada especializadas (`in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`), tipico de attention lineal o hibrida.

El entrenamiento se realizo sobre el dataset `sanggusti/gsm8k-id-rft` (revision `d5054faddb3ab733e15efc48a6542b4ed86cec1a`), con 807 filas y cobertura 0,807, en indonesio. Hiperparametros: `batch_size=4`, `learning_rate=0.0002`, 3 epocas, scheduler coseno con `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0`, `train_on_inputs=True`. El metodo es RFT-SFT (Rejection Fine-Tuning) con LoRA, dentro de la serie denominada `s01b_language_medium`. No se informa de una fase separada de RLHF o DPO en la informacion disponible; el tag "preference-tuning" aparece en la metadata general del estudio.

## Capacidades

- Generacion de texto conversacional (`text-generation`, `conversational` en los tags).
- Razonamiento matematico y resolucion de problemas de aritmetica de tipo GSM8K, en indonesio principalmente.
- Razonamiento multilingue parcial por transferencia: el autor reporta mejoras en javanes (`jv`), sundanés (`su`) y minangkabau (`min`) como pivotes, pese a entrenar solo en `id`.
- Mantenimiento de capacidades en ingles: la regresion en GSM8K en ingles es de 0,7938.
- No consta soporte explicito de tool calling o function calling en la informacion disponible.
- No consta soporte de vision, audio ni modo de "thinking" en la informacion disponible.
- Capacidad de contexto de agente y razonamiento multi-paso: no evaluada en la informacion disponible.

## Casos de uso

- Resolucion de problemas matematicos escolares en indonesio: el modelo puede servir como motor para un tutor de aritmetica en aplicaciones educativas locale, donde la precision de 0,6755 en GSM8K-id supone una mejora tangible frente al base.
- Transferencia interlinguistica a idiomas de bajo recursos de Indonesia: puede usarse como punto de partida (warm-start) para ajustes posteriores en javanes o sundanés, donde las mejoras observadas son de +6,07 y +6,44 puntos respectivamente.
- Investigacion sobre alineamiento multilingue baja en recursos: sirve como checkpoint reproducible (semilla 22, hiperparametros publicados) para comparar tecnicas de preference tuning y SFT con LoRA en modelos de 2B.
- Deteccion de forgetting linguistico: la evaluacion en ingles a 0,7938 permite usarlo como sonda para estudiar como un ajuste estrecho en un idioma afecta la retencion de capacidades en el idioma original.
- Prototipado en entornos con GPU consumer: un modelo de 2B con LoRA fusionado se puede desplegar y ajustar en una sola GPU consumer para experimentos academicos o de enseno.
- Evaluacion de cuantizacion y despliegue en local: el formato safetensors y el tamano de repo (3,9 GB) permiten cuantizarlo a 4 bits o 8 bits y distribuirlo a desarrolladores para pruebas de inferencia offline en aplicaciones de generacion de texto.

## Benchmarks y rendimiento

Los datos de evaluacion proceden de la model card del autor, usando el scorer `numeric_match_locale`, temperatura de decodificacion 0,0, `max_tokens=2048` y `n=1319`. Los intervalos son Wilson al 95 %; "delta" es la diferencia de precision en puntos porcentuales frente al base `Qwen/Qwen3.5-2B`.

| Benchmark | Condicion | Exactitud | n | Base | Delta |
|---|---|---|---|---|---|
| GSM8K-en (`@675872dd`) | Regresion en ingles (forgetting) | 0,7938 [0,771-0,815] | 1319 | 0,7908 | +0,30 |
| GSM8K-id (`@4123fdb5`) | Nativo (train y eval en `id`) | 0,6755 [0,650-0,700] | 1319 | 0,6619 | +1,36 |
| GSM8K-id-pro1 (`@a7e7dae6`) | Nativo, re-instanciacion pro1 | 0,6232 [0,597-0,649] | 1319 | 0,6096 | +1,36 |
| GSM8K-jv (`@2b92d78b`) | Pivote indonesio (`jv`) | 0,2957 [0,272-0,321] | 1319 | 0,2350 | +6,07 |
| GSM8K-min (`@d468efb6`) | Pivote indonesio (`min`) | 0,2843 [0,261-0,309] | 1319 | 0,2775 | +0,68 |
| GSM8K-su (`@f1708e79`) | Pivote indonesio (`su`) | 0,3086 [0,284-0,334] | 1319 | 0,2441 | +6,44 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no confirmada por el autor; con un modelo de ~2B parametros (dato no verificado, procedente del nombre del base) se puede asumir en FP16/BF16 del orden de 4-6 GB considerando overhead de KV cache y activaciones, y menos en 4 u 8 bits, pero esta cifra no figura en la informacion disponible.
- GPU recomendadas: no indicadas; por tamano del base (~2B) cabe en GPU consumer, pero no hay confirmacion oficial en la model card.
- Cabe en GPU consumer: si, en principio; no disponible el listado concreto (RTX 4090, RTX 3090, etc.).
- Opciones de despliegue: `transformers` (libreria declarada), `endpoints_compatible` en los tags (compatible con Hugging Face Inference Endpoints). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K-id | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (sanggusti, Qwen3.5-2B RFT-SFT LoRA) | ~2B (no verificado) | no disponible | 0,6755 | MIT | Hugging Face, 105 descargas |
| `Qwen/Qwen3.5-2B` (base) | ~2B (no verificado) | no disponible | 0,6619 | no disponible en la ficha | Hugging Face (citado como base) |
| Otros modelos de razonamiento multilingue de bajo recursos | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa con datos numericos es frente al modelo base, ya recogida en la tabla de benchmarks. No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigacion: la propia model card indica "Research artifact; see the study reports for scope". No esta validado para produccion.
- Precision absoluta moderada: 0,6755 en GSM8K-id y 0,7938 en GSM8K-en; en javanes, minangkabau y sundanés cae a 0,29-0,31.
- Sesgos conocidos: no informados.
- Riesgo de alucinacion: no documentado; en tareas matematicas, los errores pueden pasar desapercibidos si no se aplica un scorer o verificador externo.
- Limitacion de idiomas: solo entrenado en indonesio (`id`); sin evaluacion fuera de los idiomas del estudio; la cobertura del dataset es 0,807 (807 filas), lo que limita generalizacion.
- Restricciones de licencia: licencia MIT, permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` tiene su propia licencia (no incluida en la informacion disponible) que debe verificarse antes de redestribuir pesos derivados.
- Dependencia del base: al ser LoRA fusionado sobre Qwen3.5-2B, hereda cualquier limitacion, sesgo o restriccion del modelo original.
- Evaluacion en un unico scorer (`numeric_match_locale`) con decodificacion greedy; el rendimiento con temperatura mayor o prompt distinto no esta caracterizado.
- Datos no disponibles: contexto maximo, cuantizaciones soportadas, latencias, throughput.

## Enlaces

- Hugging Face (checkpoint): https://huggingface.co/sanggusti/gsm8k-id-s01b_language_medium-qwen35-2b-sft-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Dataset de evaluacion nativo (id): https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluacion (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion nativo (id, pro1): https://huggingface.co/datasets/sanggusti/gsm8k-id-pro1
- Dataset de evaluacion pivote (jv): https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluacion pivote (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion pivote (su): https://huggingface.co/datasets/sanggusti/gsm8k-su
- Paper, blog, repositorio y demo: no disponibles en la informacion proporcionada.
