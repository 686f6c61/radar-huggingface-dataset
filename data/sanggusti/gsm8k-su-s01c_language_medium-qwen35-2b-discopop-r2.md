# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r2

## Resumen

`gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r2` es un checkpoint de ajuste fino por preferencias desarrollado por el usuario sanggusti sobre el modelo base Qwen/Qwen3.5-2B. Forma parte de un estudio de ajuste por preferencias nativo (serie `s01c_language_medium`) orientado a mejorar el razonamiento matematico en sundanes (`su`), una lengua de bajos recursos hablada en Indonesia. El metodo empleado es DiscOpop, que combina una perdida DPO con una perdida SFT sobre la respuesta elegida.

El modelo resuelve un problema concreto: adaptar un modelo de 2B parametros a una tarea de aritmetica (GSM8K) en un idioma con escasos datos, manteniendo el rendimiento en ingles. Se entrena con LoRA sobre datos de preferencias generados a partir de 345 pares del dataset `sanggusti/gsm8k-su-rft-pairs`. Es relevante como artefacto de investigacion reproducible: documenta hiperparametros, revisiones de datos y evaluaciones con intervalos de confianza, y muestra una mejora moderada en sundanes (+1,82 puntos) con una regresion minima en ingles (+0,30 puntos).

El checkpoint se distribuye en formato safetensors con licencia MIT y esta etiquetado como `text-generation` en transformers. El tamano del repositorio es de 3,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-2B, tipo `qwen3_5_text`) con adaptadores LoRA |
| Parametros totales | No disponible (el recuento del Hub no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (max_length de entrenamiento: 3072) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Sundanes (`su`) como idioma objetivo; ingles evaluado como regresion |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Modelo base | Qwen/Qwen3.5-2B |
| Metodo de ajuste | DiscOpop (DPO + SFT loss on chosen) |
| Dataset de entrenamiento | sanggusti/gsm8k-su-rft-pairs (345 filas) |
| Descargas / likes | 71 / 0 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de 2B parametros, y se ajusta mediante LoRA con rango 16, alpha 32, dropout 0,05 y modulos lineales completos (`all-linear`), incluyendo proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`), MLP (`gate_proj`, `up_proj`, `down_proj`) y proyecciones de estado (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`). El entrenamiento usa DiscOpop con pesos de perdida [1,0, 1,0] para DPO y SFT, beta 0,1 y tau 0,05.

Los hiperparametros documentados incluyen learning rate 5e-06, 3 epocas, batch size efectivo 16 (per_device_batch_size 1, gradient_accumulation_steps 4, batch_size 4), scheduler coseno con 0,5 ciclos, warmup ratio 0,03, weight_decay 0,0, max_grad_norm 1,0, max_length 3072, truncation_mode `keep_end` y `train_on_inputs` activado. La semilla es 22. El dataset de entrenamiento tiene 345 filas con cobertura 0,345 sobre la revision `3dd765e0105497c49c4352713cac1dffc24f576e`.

## Capacidades

- Generacion de texto conversacional en sundanes y en ingles.
- Razonamiento aritmetico y resolucion de problemas de matematicas de nivel escolar (GSM8K).
- Ajuste por preferencias orientado a respuestas elegidas, con perdida SFT adicional para estabilizar el formato.
- Capacidad multilingue limitada: el entrenamiento se centra en `su` y la evaluacion cubre `en` y `su`.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Investigacion en ajuste por preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de partida reproducible para estudiar el efecto de DiscOpop frente a DPO puro o SFT en sundanes, con hiperparametros y revisiones de datos documentados.
- Evaluacion comparativa de modelos de 2B en aritmetica multilingue: permite medir la brecha entre ingles (79,38% de precision) y sundanes (26,23%) en GSM8K y analizar la transferencia entre idiomas.
- Generacion de respuestas matematicas en sundanes para entornos educativos de bajo recursos: el modelo puede producir soluciones paso a paso, aunque con precision limitada (26,23%), por lo que requiere revision humana.
- Base para tecnicas de recuperacion aumentada (RAG) en tareas escolares: al ser un modelo pequeno y con licencia MIT, puede desplegarse en infraestructura modesta para responder consultas aritmeticas con contexto externo.
- Experimentos de destilacion o continuacion del ajuste: el checkpoint LoRA puede fusionarse o continuarse con nuevos datos de preferencias en otras lenguas de Indonesia.
- Validacion de pipelines de entrenamiento: los logs y la estructura de evaluacion (Wilson 95%, `numeric_match_locale`, temperatura 0,0) permiten reproducir el flujo completo en entornos de investigacion.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura 0,0, max tokens 2048, intervalos de Wilson al 95%. La referencia base es el modelo base fijado evaluado en el mismo split; delta es la diferencia en puntos de precision.

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DiscOpop | 0,7938 [0,771; 0,815] | 1319 | 0,7908 | +0,30 | sanggusti/gsm8k-en@7b1298ef |
| su | Checkpoint DiscOpop nativo | 0,2623 [0,239; 0,287] | 1319 | 0,2441 | +1,82 | sanggusti/gsm8k-su@f1708e79 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo base es de 2B parametros, pero no se especifica el tamano efectivo de pesos ni cuantizaciones soportadas.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no se confirma que quepa en tarjetas como RTX 4090.
- Opciones de despliegue: transformers (libreria declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r2 | No disponible (base 2B) | No disponible (max_length 3072 en entrenamiento) | su: 26,23%; en: 79,38% | MIT | Hugging Face (71 descargas) |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | su: 24,41%; en: 79,08% | No disponible | Hugging Face |
| Alternativas de ajuste DPO/SFT en lenguas de bajos recursos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con otros modelos de la misma categoria mas alla del modelo base.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card indica que es un "research artifact" y remite a los informes del estudio para el alcance.
- Precision baja en sundanes (26,23%), lo que limita su uso en produccion sin supervision humana.
- Riesgo de alucinacion en problemas aritmeticos, especialmente en contextos fuera de la distribucion de entrenamiento.
- Dataset de entrenamiento pequeno (345 filas), lo que puede provocar sobreajuste y escasa generalizacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B puede tener sus propias condiciones que deben verificarse.
- No se documentan capacidades de tool calling, agentes ni vision, por lo que no es adecuado para pipelines que las requieran.
- El recuento de parametros del Hub no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion en sundanes: https://huggingface.co/datasets/sanggusti/gsm8k-su
