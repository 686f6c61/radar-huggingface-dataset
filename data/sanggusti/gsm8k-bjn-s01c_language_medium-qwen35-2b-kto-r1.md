# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r1

## Resumen

`gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r1` es un checkpoint de ajuste fino por preferencias (KTO) publicado por el usuario `sanggusti` sobre el modelo base Qwen/Qwen3.5-2B. Forma parte de un estudio de ajuste fino con preferencias nativas (serie `s01c_language_medium`) orientado a mejorar el razonamiento aritmetico en banjar (`bjn`), una lengua de Indonesia con recursos limitados, usando pares de respuestas generados a partir de GSM8K traducido.

El modelo se distribuye como adaptador LoRA entrenado con KTO (Kahneman-Tversky Optimization) sobre el conjunto `sanggusti/gsm8k-bjn-rft-pairs` (422 filas), con `r=16`, `alpha=32` y modulos lineales completos. Su relevancia radica en que documenta una mejora medible de +8,72 puntos porcentuales en exactitud sobre el modelo base en banjar (0,4321 frente a 0,3450) sin degradar el rendimiento en ingles (+1,59 puntos), lo que lo convierte en un caso de estudio reproducible de ajuste por preferencias en idiomas de bajos recursos.

La ficha se basa exclusivamente en la informacion publicada en la model card y los metadatos de Hugging Face; los datos no disponibles se marcan explicitamente como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, tipo `qwen3_5_text`); adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (el recuento de parametros no esta verificado y no debe inferirse del tamano del repo) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (la configuracion de entrenamiento usa `max_length` de 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Banjar (`bjn`) como idioma de entrenamiento; ingles (`en`) evaluado como regresion. La model card declara `language: [bjn]` |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptador LoRA, libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA (no un modelo completo) entrenado sobre Qwen/Qwen3.5-2B. La configuracion de LoRA usa rango `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y modulos `all-linear`, con la lista de modulos objetivo que incluye `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y los modulos de proyeccion de estado `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a` (propios de arquitecturas hibridas con atencion lineal/SSM). El metodo de ajuste es KTO (`loss_type=kto`) con `beta=0.1`.

El entrenamiento se realizo durante 3 epocas sobre el dataset `sanggusti/gsm8k-bjn-rft-pairs` (revision `ef600368cdfda4fadea303c982d21a5baa44e185`, 422 filas, cobertura 0,422), con `learning_rate=5e-06`, `batch_size=4`, `per_device_batch_size=2`, `gradient_accumulation_steps=2`, `max_length=3072`, `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, `lr_scheduler_type=cosine`, `scheduler_num_cycles=0.5`, `min_lr_ratio=0.0` y `train_on_inputs=True`. La semilla fue 11. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal mas alla de las propias del modelo base.

## Capacidades

- Generacion de texto conversacional en el idioma de entrenamiento (banjar) y en ingles.
- Razonamiento aritmetico y resolucion de problemas de matematicas de nivel escolar (GSM8K), que es el objetivo principal del ajuste.
- Ajuste por preferencias (KTO) que alinea las respuestas con pares de preferencia generados por RFT.
- Capacidad multilingue limitada: el checkpoint se entrena en `bjn` y se evalua tambien en `en`; no se declaran otros idiomas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- **Evaluacion de ajuste por preferencias en idiomas de bajos recursos**: el checkpoint sirve como referencia reproducible para comparar KTO frente a otros metodos (DPO, RLHF) sobre GSM8K traducido a banjar, con la metrica `numeric_match_locale` y deltas documentados frente al base.
- **Investigacion academica sobre alineacion multilingue**: permite estudiar el efecto de KTO en un idioma con datos escasos (422 filas) y medir el compromiso entre mejora en `bjn` (+8,72 pp) y regresion en `en` (+1,59 pp).
- **Sistemas de tutoria matematica en banjar**: el modelo puede resolver problemas aritmeticos escolares en banjar con una exactitud del 43,21 % en el split de evaluacion, util como punto de partida para prototipos educativos en comunidades banjar.
- **Pipeline de generacion de datos sinteticos**: al estar entrenado con pares de preferencia RFT, puede usarse para generar respuestas candidatas y filtrar por exactitud numerica, alimentando iteraciones posteriores de ajuste.
- **Regresion de capacidades en ingles**: el checkpoint se evalua en GSM8K en ingles (80,67 % de exactitud), por lo que puede usarse para monitorizar que el ajuste en `bjn` no degrada el rendimiento en `en` en un pipeline de CI de modelos.
- **Prototipado de adaptadores LoRA sobre Qwen3.5-2B**: la configuracion documentada (r=16, alpha=32, modulos all-linear, lr=5e-06, 3 epocas) sirve como receta de referencia para ajustar el mismo base en otros idiomas de bajos recursos.
- **Analisis de sesgos y calidad linguistica**: el checkpoint permite estudiar el comportamiento de un modelo alineado por preferencias cuando el idioma de entrenamiento tiene un LID (language identification) por debajo del umbral de 0,90, como advierte la propia model card.

## Benchmarks y rendimiento

Los datos de evaluacion publicados en la model card usan el scorer `numeric_match_locale` (primario), decodificacion con temperatura 0,0 y `max_tokens=2048`. Los intervalos son Wilson al 95 %. La referencia base es el modelo base fijado, evaluado en el mismo split; el delta es la diferencia en puntos de exactitud.

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| bjn | Checkpoint KTO nativo | 0,4321 [0,406, 0,459] | 1319 | 0,3450 | +8,72 | `sanggusti/gsm8k-bjn@87328ed9` |
| en | Regresion en ingles, checkpoint KTO | 0,8067 [0,784, 0,827] | 1319 | 0,7908 | +1,59 | `sanggusti/gsm8k-en@675872dd` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible. El recuento de parametros no esta verificado y no debe inferirse del tamano del repo (3,9 GB). Al ser un adaptador LoRA sobre Qwen/Qwen3.5-2B, la VRAM dependera del modelo base y de la cuantizacion elegida, no del adaptador.
- **GPU recomendadas**: no disponible en la informacion proporcionada.
- **Compatibilidad con GPU de consumo**: no disponible. Depende del modelo base Qwen/Qwen3.5-2B y de la cuantizacion aplicada.
- **Opciones de despliegue**: el checkpoint usa la libreria `transformers` y esta marcado como `endpoints_compatible`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput estimados**: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. La unica comparacion publicada es frente al propio modelo base Qwen/Qwen3.5-2B en el mismo split (ver seccion de benchmarks): +8,72 pp en `bjn` y +1,59 pp en `en`.

| Modelo | Parametros | Contexto | Exactitud GSM8K bjn | Exactitud GSM8K en | Licencia |
|---|---|---|---|---|---|
| gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r1 | No disponible | No disponible | 0,4321 | 0,8067 | MIT |
| Qwen/Qwen3.5-2B (base) | No disponible | No disponible | 0,3450 | 0,7908 | No disponible en esta ficha |

## Limitaciones y advertencias

- **Idioma de entrenamiento provisional**: la model card advierte que `bjn` es un idioma provisional (`pool_exclude`, LID por debajo del umbral de 0,90), lo que implica posible ruido en la identificacion linguistica de los datos.
- **Tamano de datos reducido**: el ajuste se realizo sobre 422 filas (cobertura 0,422), lo que limita la generalizacion y aumenta el riesgo de sobreajuste a la distribucion de GSM8K.
- **Exactitud moderada**: 0,4321 en `bjn` implica que mas de la mitad de los problemas evaluados no se resuelven correctamente; no es adecuado para produccion sin verificacion.
- **Riesgo de alucinacion**: no se documenta una evaluacion especifica de alucinacion; al ser un ajuste por preferencias sobre un modelo de 2B, el riesgo persiste.
- **Licencia MIT**: permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse por separado antes de uso comercial.
- **Formato de adaptador**: es un adaptador LoRA, no un modelo autonomo; requiere cargar el modelo base Qwen/Qwen3.5-2B y aplicar el adaptador.
- **Sin datos de cuantizacion ni hardware**: no se publican requisitos de VRAM, latencia ni opciones de despliegue, lo que dificulta la planificacion en produccion.
- **Evaluacion limitada**: solo se reportan resultados en GSM8K (`bjn` y `en`); no hay evaluaciones de seguridad, sesgos ni otras tareas.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft-pairs
- Dataset de evaluacion (bjn): `sanggusti/gsm8k-bjn@87328ed9`
- Dataset de evaluacion (en): `sanggusti/gsm8k-en@675872dd`
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
