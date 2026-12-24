# sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r1

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r1` es un checkpoint de tipo LoRA publicado por el usuario sanggusti como artefacto de investigacion dentro de un estudio de ajuste por preferencias nativo (`s01c_language_medium`). Se construye sobre `meta-llama/Llama-3.2-3B-Instruct` y se entrena con el metodo RFT-SFT (LoRA) sobre el conjunto `sanggusti/gsm8k-jv-rft`, una version en javanes (`jv`) del benchmark GSM8K orientada a razonamiento aritmetico en un idioma de bajos recursos.

Su interes es acotado pero concreto: permite estudiar si el ajuste fino supervisado con datos de preferencia/rechazo filtrados mejora el razonamiento matematico en javanes sobre un modelo base instruct de 3.000 millones de parametros, sin reentrenar el modelo completo. El checkpoint reporta una precision numerica de 0,3328 (intervalo de Wilson del 95 %: 0,308-0,359) sobre 1319 ejemplos del split `jv` de `sanggusti/gsm8k-jv`, sin referencia del modelo base en la matriz de evaluacion.

Se trata de un artefacto experimental de investigacion, con licencia MIT declarada en la model card, mas que de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste mediante adaptadores LoRA sobre el modelo base |
| Parametros totales | No disponible (el recuento del repo no esta verificado; el modelo base es Llama-3.2-3B-Instruct) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (se publican pesos en safetensors; no se documentan versiones GGUF ni cuantizaciones) |
| Idiomas soportados | Javanes (`jv`) declarado en la model card; capacidades del modelo base no documentadas |
| Licencia | MIT (segun la model card y los tags de Hugging Face) |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repo | 6,5 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Metodo de ajuste | RFT-SFT con LoRA (`lora_r` = 16, `lora_alpha` = 32, `lora_dropout` = 0,05) |
| Modulos entrenables | all-linear: `o_proj`, `up_proj`, `gate_proj`, `k_proj`, `q_proj`, `v_proj`, `down_proj` |
| Hiperparametros | batch_size 4, learning_rate 0,0002, cosine con 0,5 ciclos, warmup_ratio 0,03, 3 epocas, weight_decay 0,0, max_grad_norm 1,0, train_on_inputs activado, semilla 11 |
| Dataset de entrenamiento | `sanggusti/gsm8k-jv-rft`, revision `a3b0e16186670095c6ac4dccea555bd194ee2491`, 395 filas |
| Descargas / likes | 105 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-12-09 / 2026-12-21 |

## Arquitectura y entrenamiento

El checkpoint parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only con atencion causal y RoPE, y le aplica un ajuste fino supervisado derivado de rechazo y preferencias (RFT-SFT) mediante LoRA. Los adaptadores se entrenan sobre todos los modulos lineales del bloque de atencion y del MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`), con rango 16 y alpha 32, lo que corresponde a una actualizacion de bajo rango equivalente a una fraccion pequena de los parametros del modelo base.

El conjunto de datos empleado es `sanggusti/gsm8k-jv-rft`, con 395 filas y una cobertura documentada de 0,395 sobre el total de la fuente. El entrenamiento usa un planificador coseno con 0,5 ciclos, warmup del 3 %, tres epocas y una tasa de aprendizaje de 2e-4, con `train_on_inputs` activado (el modelo se ajusta tambien sobre la parte del prompt, no solo sobre la respuesta). No se documenta composicion detallada del corpus, numero de tokens procesados, ni si hubo etapas adicionales de RLHF o DPO mas alla del propio RFT-SFT. Tampoco se detalla ninguna innovacion tecnica especifica de inferencia (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en formato instruct, heredada del modelo base Llama-3.2-3B-Instruct.
- Razonamiento aritmetico y resolucion de problemas de matematicas de nivel escolar en javanes, objeto declarado del ajuste.
- Generacion de cadenas de razonamiento paso a paso (formato GSM8K), evaluada con coincidencia numerica localizada (`numeric_match_locale`).
- Capacidad multilingue limitada a la declarada `jv`; no se documenta comportamiento en otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la model card.
- No se documenta un modo de pensamiento explicito ni etiquetas think; la unica referencia de decodificacion es temperatura 0,0 y `max_tokens` 2048 en la evaluacion.

## Casos de uso

- Evaluacion comparativa de tecnicas de ajuste en bajos recursos: sirve como punto de partida para medir el efecto de RFT-SFT con LoRA frente a otros metodos (SFT puro, DPO, RLHF) sobre el mismo modelo base y el mismo conjunto de javanes, dado que el estudio documenta configuracion, semilla y revisiones del dataset.
- Investigacion en razonamiento aritmetico en javanes: el checkpoint esta evaluado sobre el split `jv` de GSM8K con un scorer reproducible (`numeric_match_locale`) y una cifra publicada de 0,3328, lo que permite reproducir o contrastar resultados.
- Base para ajustes posteriores en javanes: el adaptador LoRA de rango 16 sobre todos los modulos lineales es un punto de partida reutilizable si se necesita un modelo de dominio en ese idioma con recursos limitados.
- Validacion de pipelines de evaluacion: el formato de salida de evaluacion por condiciones (`logs/<series>/<benchmark>/<lang>/<condition>/`) permite integrarlo como caso de prueba de un arnes interno de evaluacion de modelos.
- Experimentos de destilacion o fusion de adaptadores: sus hiperparametros completos permiten reproducir el entrenamiento con otra semilla o con un dataset ampliado.
- Generacion de explicaciones educativas en javanes sobre problemas de matematicas: para tareas de demostracion interna o prototipos, teniendo en cuenta la precision moderada reportada y la necesidad de validacion humana.
- No es adecuado, con los datos disponibles, para atencion al cliente automatizada, pipelines de produccion con requisitos de latencia/calidad, ni integracion como agente con tool calling, al no documentarse esas capacidades.

## Benchmarks y rendimiento

Datos publicados en la model card. El scorer es `numeric_match_locale`, con decodificacion a temperatura 0,0 y `max_tokens` 2048; los intervalos son Wilson al 95 %.

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| jv | native, contrast base | 0,3328 [0,308, 0,359] | 1319 | no disponible | no disponible |

No se publican resultados adicionales (MMLU, HumanEval, GSM8K en ingles u otros) en la informacion proporcionada.

## Requisitos de hardware

- El tamano del repositorio es de 6,5 GB, coherente con el modelo base de 3B en safetensors, aunque no se detalla si se incluyen los pesos fusionados o solo el adaptador; no se debe inferir VRAM a partir del recuento de parametros, que aparece sin verificar.
- No se documentan requisitos de VRAM ni GPUs recomendadas en la informacion proporcionada.
- No se documenta compatibilidad con GPU de consumo; no puede confirmarse sin conocer el formato final de los pesos.
- Opciones de despliegue: la model card indica transformers y `text-generation-inference`, con tag `endpoints_compatible`. No se documenta soporte de llama.cpp, GGUF, Ollama ni TGI en configuraciones concretas.
- No se documentan latencia ni throughput medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (sanggusti/gsm8k-jv-...-llama32-3b-sft-r1) | no disponible (base 3B) | no disponible | 0,3328 en GSM8K-jv (n=1319) | MIT | Hugging Face, 105 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3B (familia Llama 3.2) | no disponible en esta ficha | no disponible | licencia de Llama 3.2 (no verificada en esta informacion) | modelo base ampliamente disponible |
| Otros checkpoints del mismo estudio (s01c_language_medium) | no disponible | no disponible | no disponible | MIT (segun este checkpoint) | no disponible |

No se han localizado en la informacion proporcionada otros modelos ajustados especificamente a GSM8K en javanes para una comparativa equivalente.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo describe como "research artifact" y remite a los informes del estudio para el alcance.
- Precision moderada: 0,3328 sobre 1319 ejemplos de GSM8K-jv, lo que implica una tasa de fallo elevada en problemas aritmeticos; no debe usarse como solucion de referencia sin validacion.
- Sin referencia del modelo base: la tabla de evaluacion marca `?` en base y delta, por lo que no se puede cuantificar la mejora atribuible al ajuste.
- Entrenamiento con solo 395 filas y cobertura 0,395: riesgo alto de sobreajuste y de generalizacion limitada.
- `train_on_inputs` activado: el ajuste incluye la parte del prompt, lo que puede sesgar la distribucion de salida hacia los formatos exactos del dataset.
- Idioma: solo se declara javanes (`jv`); el comportamiento en castellano o en otros idiomas no esta evaluado.
- Riesgo de alucinacion propio a los modelos de 3B en tareas de razonamiento, acentuado por el comportamiento en un idioma de bajos recursos.
- Licencia: la model card declara MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` tiene su propia licencia y condiciones de uso; debe verificarse la compatibilidad antes de cualquier uso comercial del derivado.
- No se documentan politicas de moderacion, datos de seguridad ni evaluaciones de sesgo.
- No se documentan resultados de cuantizacion ni de despliegue en produccion; no se recomienda su uso en entornos productivos sin esas verificaciones.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r1
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft (revision `a3b0e16186670095c6ac4dccea555bd194ee2491`)
- Dataset de evaluacion en javanes: https://huggingface.co/datasets/sanggusti/gsm8k-jv (revision `2b92d78b`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
