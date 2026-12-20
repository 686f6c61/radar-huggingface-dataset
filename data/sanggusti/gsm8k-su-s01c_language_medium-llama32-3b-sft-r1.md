# sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r1

## Resumen

`gsm8k-su-s01c_language_medium-llama32-3b-sft-r1` es un checkpoint de ajuste fino (SFT) derivado de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario sanggusti como parte de un estudio de *native preference tuning* (serie `s01c_language_medium`). El modelo se entrena sobre el conjunto `sanggusti/gsm8k-su-rft` (390 filas) para resolver problemas aritmeticos de GSM8K en sundanes (`su`), una lengua de bajos recursos.

Tecnicamente es un adaptador LoRA fusionado en el modelo base: se entrenan todos los modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) con rango 16, alpha 32 y dropout 0.05 durante 3 epocas, con learning rate 2e-4 y scheduler coseno. El resultado se distribuye como pesos `safetensors` compatibles con `transformers` y `text-generation-inference`.

Su relevancia es acotada y de investigacion: sirve como artefacto reproducible de un experimento de ajuste por preferencias en un idioma de bajos recursos, no como modelo de proposito general. La evaluacion reportada alcanza una precision de 0.3161 (IC Wilson 95%: [0.292, 0.342], n=1319) con `numeric_match_locale` y decodificacion greedy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, con adaptador LoRA fusionado) |
| Parametros totales | no disponible (el recuento en el repo no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | sundanes (`su`) como idioma objetivo del ajuste; capacidades multilingues heredadas del modelo base no documentadas |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de la familia Llama 3.2. Sobre el se aplica un ajuste fino supervisado con LoRA (`lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`, `all-linear` y modulos objetivo `k_proj`, `up_proj`, `gate_proj`, `down_proj`, `q_proj`, `v_proj`, `o_proj`). El entrenamiento usa `batch_size=4`, `learning_rate=2e-4`, 3 epocas, `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, scheduler coseno con `scheduler_num_cycles=0.5` y `train_on_inputs=True`. La semilla es 11.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-su-rft` (revision `aea949aa550a4a515552406caf98c40807848b02`), con 390 filas y cobertura 0.390. El metodo se etiqueta como RFT-SFT (rejection fine-tuning seguido de SFT) dentro de un estudio de *native preference tuning*. No se documenta el numero total de tokens de entrenamiento ni la composicion completa del dataset mas alla de esas 390 filas.

## Capacidades

- Generacion de texto conversacional en sundanes (`su`), heredada del ajuste sobre Llama-3.2-3B-Instruct.
- Resolucion de problemas aritmeticos de estilo GSM8K en sundanes, con evaluacion mediante `numeric_match_locale`.
- Razonamiento de varios pasos limitado al dominio de problemas matematicos de primaria.
- Capacidades del modelo base (tool calling, function calling, agentes) no verificadas tras el ajuste; no se documentan en la model card.
- Capacidades multilingues distintas del sundanes no evaluadas ni documentadas.
- No se documentan modos especiales (thinking, vision, audio).

## Casos de uso

- Investigacion reproducible en ajuste por preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de comparacion dentro de la serie `s01c_language_medium`, con hiperparametros, semilla y revision del dataset fijados.
- Evaluacion de tecnicas RFT-SFT sobre Llama-3.2-3B-Instruct: permite medir el efecto de LoRA en un idioma de bajos recursos con un scorer determinista (`numeric_match_locale`, temperatura 0.0).
- Generacion de respuestas aritmeticas en sundanes para conjuntos de validacion GSM8K: util como linea base para comparar con modelos mayores o con ajustes de mayor cobertura.
- Analisis de brechas de rendimiento entre idiomas: la precision de 0.3161 sobre 1319 ejemplos permite cuantificar la caida respecto a variantes en ingles u otros idiomas del mismo estudio.
- Prototipado de asistentes educativos en sundanes para problemas de matematicas basicas, siempre con supervision humana dada la precision reportada.
- Estudio de sensibilidad a hiperparametros LoRA: la configuracion concreta (r=16, alpha=32, 3 epocas) facilita replicar y variar condiciones controladas.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos |
|---|---|---|---|---|---|---|
| su | native, contrast base | 0.3161 [0.292, 0.342] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-su@f1708e79` |

Scorer `numeric_match_locale`, temperatura 0.0, max tokens 2048, intervalos Wilson al 95%. No hay referencia del modelo base en la matriz de evaluacion ("dev evals outside the matrix").

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El tamano del repo es 6.5 GB, pero el recuento de parametros no esta verificado y no se debe inferir VRAM a partir de el.
- GPU recomendadas: no documentadas. Por la familia del modelo base (Llama 3.2 3B) cabria esperar ejecucion en GPU consumer, pero no hay datos confirmados en la informacion proporcionada.
- Cabe en GPU consumer: no confirmado.
- Opciones de despliegue: `transformers` y `text-generation-inference` (tags del repo). No se documentan despliegues con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en `su` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gsm8k-su-s01c_language_medium-llama32-3b-sft-r1` | no disponible (base 3B) | no disponible | 0.3161 (GSM8K-su, n=1319) | MIT | Hugging Face (112 descargas) |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3B | no disponible | no disponible | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | no disponible | no disponible | no disponible | MIT (segun este repo) | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada; la comparativa se limita a parametros y licencia.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo etiqueta como "research artifact" y remite a los informes del estudio para el alcance.
- Precision limitada: 0.3161 sobre GSM8K-su indica que mas de dos tercios de las respuestas no coinciden numericamente con la referencia.
- Cobertura de entrenamiento baja: 390 filas con cobertura 0.390 sobre el dataset de referencia.
- Sesgos: no documentados; al ser un ajuste sobre un idioma de bajos recursos con datos escasos, es esperable un sesgo hacia los patrones del conjunto de entrenamiento.
- Riesgo de alucinacion: no evaluado explicitamente; el dominio aritmetico y la decodificacion greedy reducen variabilidad pero no garantizan correccion.
- Restricciones de licencia: MIT en este repo, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` tiene su propia licencia (Llama 3.2 Community License) cuyos terminos pueden aplicar al uso derivado.
- Idiomas: solo se documenta sundanes (`su`); el comportamiento en otros idiomas no esta verificado.
- Contexto: la longitud de contexto no esta documentada en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Dataset de evaluacion: https://huggingface.co/datasets/sanggusti/gsm8k-su (revision `f1708e79`)
