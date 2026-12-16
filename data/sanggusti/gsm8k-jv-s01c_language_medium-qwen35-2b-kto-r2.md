# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r2

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r2` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) obtenido a partir del modelo base Qwen/Qwen3.5-2B. Lo publica el usuario sanggusti como artefacto de investigacion dentro de un estudio de ajuste nativo de preferencias denominado `s01c_language_medium`, con semilla 22 y entrenamiento sobre el idioma javanes (`jv`).

El modelo aborda un problema concreto: mejorar el rendimiento en razonamiento aritmetico de tipo GSM8K en una lengua de bajos recursos como el javanes, sin degradar el rendimiento en ingles. Para ello se aplica LoRA (r=16, alpha=32, todos los modulos lineales) con la perdida KTO sobre 325 pares de preferencia del dataset `sanggusti/gsm8k-jv-rft-pairs`, con una longitud maxima de 3072 tokens.

Su relevancia es metodologica: documenta un experimento reproducible de preferencia en una lengua poco representada, con evaluacion dual (javanes e ingles) y referencias al modelo base. Es un artefacto de investigacion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto (`qwen3_5_text`), ajustada con LoRA sobre Qwen/Qwen3.5-2B |
| Parametros totales | no disponible (el recuento del Hub no esta verificado; el nombre indica base de 2B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (max_length de entrenamiento: 3072) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | javanes (`jv`); evaluado tambien en ingles (`en`) |
| Licencia | MIT (model card) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B, un transformer de texto, y se ajusta mediante LoRA con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y modulos objetivo `all-linear` (entre ellos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y las proyecciones `in_proj_*`/`out_proj`). El objetivo de entrenamiento es KTO (`loss_type: kto`) con `beta=0.1`, sobre 325 filas del dataset `sanggusti/gsm8k-jv-rft-pairs` (revision `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`), con cobertura declarada de 0.325.

Hiperparametros principales: `learning_rate=5e-06`, scheduler coseno con `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, `n_epochs=3`, `batch_size=4`, `per_device_batch_size=2`, `gradient_accumulation_steps=2`, `max_length=3072` y `train_on_inputs=True`. No se documentan datos sobre volumen total de tokens de preentrenamiento del modelo base ni sobre tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto y resolucion de problemas aritmeticos de tipo GSM8K (el eje del ajuste).
- Razonamiento paso a paso en javanes, con evaluacion especifica en ese idioma.
- Mantenimiento del rendimiento en ingles (evaluacion de regresion incluida en la model card).
- Capacidad de seguir el formato de respuesta evaluado por el scorer `numeric_match_locale` (respuesta numerica con normalizacion por locale).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a javanes (objetivo) e ingles (regresion); no se documentan otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en ajuste de preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 22, configuracion `s01c_language_medium`) frente al modelo base y a otras semillas o metodos del mismo estudio.
- Evaluacion de regresion multilingue: permite medir si el ajuste en javanes degrada el rendimiento en ingles, gracias a la evaluacion dual documentada (1319 ejemplos por condicion).
- Generacion de respuestas aritmeticas en javanes para prototipos educativos: el modelo puede resolver problemas de palabras de GSM8K traducidos al javanes en entornos de prueba, con la precision documentada (~28,3 %).
- Estudio de tecnicas KTO frente a otros objetivos (DPO, RLHF): el checkpoint es un artefacto de ablacion con hiperparametros explicitos, util para analizar el efecto de `beta`, LoRA y datos de preferencia.
- Base para ajustes posteriores: al ser un adaptador LoRA sobre Qwen3.5-2B, puede fusionarse o combinarse con otros adaptadores en experimentos de investigacion.
- Benchmarking de pipelines de evaluacion: el scorer `numeric_match_locale` y los splits fijados (`sanggusti/gsm8k-jv@2b92d78b`, `sanggusti/gsm8k-en@7b1298ef`) permiten validar herramientas de evaluacion de modelos en lenguas no inglesas.
- Analisis de sesgos y calidad en javanes: util para estudiar como el ajuste de preferencias afecta a la coherencia linguistica en una lengua de bajos recursos.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura de decodificacion 0.0 y maximo de 2048 tokens. Intervalos de confianza Wilson al 95 %. La referencia base es el modelo base fijado, evaluado en el mismo split; delta en puntos de precision.

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0.7983 [0.776, 0.819] | 1319 | 0.7908 | +0.76 | `sanggusti/gsm8k-en@7b1298ef` |
| jv | Checkpoint KTO nativo | 0.2828 [0.259, 0.308] | 1319 | 0.2350 | +4.78 | `sanggusti/gsm8k-jv@2b92d78b` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El nombre del checkpoint indica un modelo base de 2B parametros; como referencia orientativa, un modelo de 2B en bf16 requiere del orden de 4-5 GB de VRAM para pesos, mas overhead de contexto y KV cache. No se infiere tamano de pesos a partir del recuento del Hub.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible de forma verificada; un modelo de 2B en bf16 o cuantizado en 8/4 bits cabe previsiblemente en GPU de consumo con 8-16 GB, pero no se documenta en la model card.
- Opciones de despliegue: transformers (libreria declarada). vLLM, llama.cpp, Ollama o TGI no estan documentados; no se publican pesos GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r2 | no disponible (base 2B segun nombre) | no disponible | jv 0.2828; en 0.7983 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B (segun nombre) | no disponible | jv 0.2350; en 0.7908 (referencia del estudio) | no disponible | Hugging Face |
| Otras semillas/condiciones del mismo estudio `s01c_language_medium` | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card indica "Research artifact; see the study reports for scope". No esta pensado para uso en produccion.
- Precision baja en javanes: 0.2828 en GSM8K-jv, frente a 0.7983 en ingles; el modelo no es fiable para tareas aritmeticas en javanes mas alla de experimentos controlados.
- Volumen de datos muy limitado: solo 325 filas de preferencia (cobertura 0.325), lo que restringe la generalizacion.
- Riesgo de alucinacion: no se documenta evaluacion de fidelidad ni de tasas de alucinacion; el ajuste por preferencias sobre datos sinteticos o filtrados puede reforzar respuestas plausibles pero incorrectas.
- Sesgos conocidos: no disponible; no se documenta analisis de sesgos.
- Limitaciones de contexto e idioma: no se documenta la longitud de contexto nativa del modelo base; el entrenamiento usa `max_length=3072`. Solo se evaluan javanes e ingles.
- Restricciones de licencia: la model card declara MIT, pero la ficha del Hub no muestra licencia en el campo de metadatos; conviene verificar los terminos del modelo base Qwen/Qwen3.5-2B antes de cualquier uso comercial.
- Caveat de produccion: el checkpoint es un adaptador LoRA; para desplegarlo hay que fusionarlo con el modelo base o cargarlo con PEFT, y no se documenta el proceso de fusion ni la compatibilidad con servidores de inferencia.
- El recuento de parametros del Hub no esta verificado; no debe usarse para estimar VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluacion en javanes: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Paper, blog, repositorio o demo adicionales: no disponible en la informacion proporcionada.
