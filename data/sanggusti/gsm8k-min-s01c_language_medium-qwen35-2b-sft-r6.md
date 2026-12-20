# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r6

## Resumen

`gsm8k-min-s01c_language_medium-qwen35-2b-sft-r6` es un checkpoint experimental de ajuste fino con LoRA sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti dentro de un estudio de preference tuning nativo. El objetivo del experimento es mejorar el rendimiento en tareas de razonamiento aritmetico (GSM8K) en idioma min (minangkabau, una lengua regional de Indonesia), un escenario de bajos recursos.

El modelo se entrena mediante RFT-SFT (rejection fine-tuning seguido de supervised fine-tuning) con LoRA de rango 16 sobre todos los modulos lineales, partiendo del dataset `sanggusti/gsm8k-min-rft` (427 filas). Es un artefacto de investigacion, no un modelo listo para produccion: su interes radica en documentar el efecto del ajuste fino en un idioma de bajos recursos y medir el olvido catastrofico en ingles.

Con 2B parametros heredados del base, contexto y arquitectura definidos por Qwen/Qwen3.5-2B, y licencia MIT, resulta relevante para investigadores que estudian transferencia cross-lingue y trade-offs entre mejora en el idioma objetivo y regresion en el idioma original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-2B; tipo `qwen3_5_text`) |
| Parametros totales | ~2B (modelo base Qwen/Qwen3.5-2B; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | min (minangkabau) como idioma de entrenamiento; ingles evaluado como regresion |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B, un transformer de 2B parametros. El ajuste se realiza con LoRA (r=16, alpha=32, dropout=0.05) sobre todos los modulos lineales, incluyendo proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`), MLP (`gate_proj`, `up_proj`, `down_proj`) y proyecciones internas del bloque (`in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`, `out_proj`). El metodo es RFT-SFT: primero rejection fine-tuning sobre el dataset `sanggusti/gsm8k-min-rft` (427 filas, revision `96d00c7c`), luego SFT supervisado.

Hiperparametros: batch size 4, learning rate 2e-4, scheduler coseno con 0.5 ciclos, warmup ratio 0.03, 3 epochs, weight decay 0.0, max_grad_norm 1.0, `train_on_inputs=True`. La semilla es 66. No se documenta el numero total de tokens de entrenamiento ni la composicion completa del dataset mas alla del pin indicado.

## Capacidades

- Generacion de texto conversacional en el idioma min (minangkabau) y en ingles.
- Razonamiento aritmetico de tipo GSM8K (problemas de matematicas escolares) en min y en ingles.
- Capacidad de seguir el formato de respuesta evaluado por el scorer `numeric_match_locale`.
- No se documenta soporte de tool calling, function calling ni modo agente.
- No se documenta soporte multimodal (vision, audio).
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Investigacion en NLP de bajos recursos: usar el checkpoint como referencia para medir el efecto de RFT-SFT con LoRA sobre un idioma regional (min) partiendo de un base multilingue de 2B, comparando contra el base sin ajustar en el mismo split.
- Estudio de olvido catastrofico: el checkpoint documenta una caida de -3.56 puntos en GSM8K en ingles frente al base, por lo que sirve como caso de analisis de trade-off entre mejora en el idioma objetivo (+6.37 puntos) y regresion en el idioma original.
- Evaluacion reproducible de pipelines de preference tuning: los hiperparametros, semilla y revisiones de dataset estan fijados, lo que permite replicar el experimento en entornos de investigacion.
- Generacion de respuestas aritmeticas en minangkabau para prototipos de tutoria escolar: el modelo puede resolver problemas de matematicas basicas en min con una precision del 34.12% (Wilson 95% [31.6%, 36.7%]), adecuada solo para demos y no para uso educativo real.
- Benchmarking de adaptadores LoRA: sirve como punto de comparacion para otros checkpoints de la misma serie (`s01c_language_medium`) y para medir el impacto de variaciones de seed, rango o datos.
- Base para experimentos de destilacion o merging: al ser un adaptador LoRA sobre Qwen/Qwen3.5-2B, puede fusionarse con el base o combinarse con otros adaptadores en estudios de composicion de capacidades.

## Benchmarks y rendimiento

Scorer `numeric_match_locale`, decoding con temperatura 0.0, max tokens 2048. Intervalos de confianza Wilson al 95%. Delta en puntos de accuracy respecto al base Qwen/Qwen3.5-2B evaluado en el mismo split.

| Eval | Condicion | Accuracy | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles (forgetting check) | 0.7551 [0.731, 0.778] | 1319 | 0.7908 | -3.56 |
| min | Nativo (train y eval en el mismo idioma) | 0.3412 [0.316, 0.367] | 1319 | 0.2775 | +6.37 |
| min (pro1) | Nativo sobre la reinstanciacion pro1 | 0.3268 [0.302, 0.353] | 1319 | 0.2418 | +8.49 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repo es de 3.9 GB, lo que sugiere pesos en safetensors de precision completa o bf16 para un modelo de ~2B, pero no se confirma la precision.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado; un modelo de ~2B en bf16 requiere del orden de 4-5 GB de VRAM, pero este dato es una estimacion generica y no proviene de la model card.
- Opciones de despliegue: transformers (libreria declarada). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K min | GSM8K en | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este checkpoint (sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r6) | ~2B | no disponible | 0.3412 | 0.7551 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | 0.2775 | 0.7908 | no disponible en la informacion | Hugging Face |
| Otros checkpoints de la serie s01c_language_medium | ~2B | no disponible | no disponible | no disponible | MIT (segun tags) | no disponible |

No se dispone de datos de benchmarks de modelos comparables externos en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como research artifact y remite a los informes del estudio para el alcance.
- Precision baja en el idioma objetivo: 34.12% en GSM8K min, insuficiente para uso en produccion educativa o de atencion al cliente.
- Olvido catastrofico medido: -3.56 puntos en GSM8K en ingles respecto al base, lo que indica regresion en el idioma original.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; al ser un modelo de 2B con ajuste fino sobre 427 filas, el riesgo en dominios fuera de GSM8K es alto.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada; el modelo solo ha sido ajustado en min y evaluado en min e ingles.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B puede tener sus propias condiciones que no se detallan en la informacion proporcionada.
- Caveat de produccion: el checkpoint es un adaptador LoRA; para desplegarlo hay que fusionarlo con el base o cargarlo junto a el, y no se documenta el procedimiento de fusion.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Dataset de evaluacion (ingles): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion (min pro1): https://huggingface.co/datasets/sanggusti/gsm8k-min-pro1
