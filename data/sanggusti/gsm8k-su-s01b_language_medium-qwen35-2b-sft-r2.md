# sanggusti/gsm8k-su-s01b_language_medium-qwen35-2b-sft-r2

## Resumen

`gsm8k-su-s01b_language_medium-qwen35-2b-sft-r2` es un checkpoint de ajuste fino (SFT con LoRA) desarrollado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste fino con preferencias nativas (denominado `s01b_language_medium`) orientado a mejorar el razonamiento aritmetico en sundanes (`su`), un idioma de bajos recursos dentro del grupo de lenguas indonesias. El entrenamiento se realizo sobre el dataset `sanggusti/gsm8k-su-rft` (390 filas) con semilla 22.

El modelo resuelve un problema concreto: el bajo rendimiento de los modelos multilingues genericos en tareas de matematicas elementales (GSM8K) cuando el enunciado y la respuesta estan en sundanes. Los resultados publicados muestran una mejora de +2,96 puntos de precision en sundanes nativo (0,2737 frente a 0,2441 del base) y de +5,84 puntos en la re-instanciacion `pro1`, a costa de una perdida de 1,82 puntos en ingles (0,7726 frente a 0,7908). Es relevante como artefacto de investigacion reproducible para estudiar el equilibrio entre especializacion linguistica y olvido catastrofico en modelos pequenos.

El checkpoint se distribuye en formato `safetensors` con la libreria `transformers`, tiene un tamano de repositorio de 3,9 GB y licencia MIT. El autor lo etiqueta explicitamente como artefacto de investigacion, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de `Qwen/Qwen3.5-2B`, con adaptadores LoRA fusionados o aplicados sobre todas las capas lineales) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene `safetensors`; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | sundanes (`su`) como idioma objetivo de entrenamiento; ingles (`en`) evaluado como control de regresion |
| Licencia | MIT |
| Formato de pesos | `safetensors` (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y aplica un ajuste fino supervisado con LoRA (`lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`) sobre todos los modulos lineales, incluidos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y los modulos de proyeccion de atencion lineal `in_proj_qkv`, `in_proj_a`, `in_proj_b` e `in_proj_z`. La presencia de estos ultimos sugiere que el backbone incorpora capas de atencion lineal o hibridas, aunque la model card no detalla la arquitectura interna del modelo base.

El entrenamiento usa 390 filas del dataset `sanggusti/gsm8k-su-rft` (revision `aea949aa550a4a515552406caf98c40807848b02`), con `batch_size=4`, `learning_rate=2e-4`, `n_epochs=3`, planificador coseno con `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0` y `train_on_inputs=True`. La evaluacion se realiza con el scorer `numeric_match_locale`, temperatura de decodificacion 0,0 y un maximo de 2048 tokens, con intervalos de confianza de Wilson al 95 %. No se documenta el uso de RLHF, DPO ni datos adicionales fuera del dataset citado.

## Capacidades

- Generacion de texto y resolucion de problemas aritmeticos de tipo GSM8K en sundanes.
- Razonamiento matematico de varios pasos con respuestas numericas evaluadas mediante coincidencia numerica localizada (`numeric_match_locale`).
- Conversacion multi-turno (etiqueta `conversational` en los metadatos del repo).
- Capacidad multilingue residual en ingles, aunque degradada respecto al modelo base.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Investigacion academica sobre ajuste fino en lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible para estudiar el efecto de SFT con LoRA sobre GSM8K en sundanes, con semilla y revisiones de dataset fijadas.
- Evaluacion del olvido catastrofico: permite medir la perdida de rendimiento en ingles (-1,82 puntos) al especializar un modelo de 2B en otro idioma, util para disenar estrategias de mitigacion.
- Educacion matematica en sundanes: puede emplearse como base para prototipos de tutoria aritmetica en escuelas que usan esa lengua, siempre con supervision humana y asumiendo una precision baja (27,37 %).
- Generacion de datos sinteticos en sundanes: el modelo puede producir soluciones paso a paso para aumentar datasets de entrenamiento, filtrando las respuestas con un verificador externo.
- Linea base en experimentos de RFT (rejection fine-tuning): su configuracion de entrenamiento y sus intervalos de Wilson sirven como referencia para comparar variantes de LoRA, tasas de aprendizaje o tamanos de dataset.
- Analisis de sensibilidad a la re-instanciacion del conjunto de evaluacion: la diferencia entre `su` nativo (+2,96) y `su (pro1)` (+5,84) permite estudiar la varianza de las metricas en tareas de bajos recursos.

## Benchmarks y rendimiento

Evaluacion con `numeric_match_locale`, temperatura 0,0, maximo 2048 tokens, intervalos de Wilson al 95 %, n=1319 en todas las condiciones.

| Eval | Condicion | Precision | Base | Delta |
|---|---|---|---|---|
| en | Regresion en ingles (control de olvido) | 0,7726 [0,749; 0,794] | 0,7908 | -1,82 |
| su | Nativo (idioma de entrenamiento y evaluacion coinciden) | 0,2737 [0,250; 0,298] | 0,2441 | +2,96 |
| su (pro1) | Nativo en la re-instanciacion `pro1` | 0,2684 [0,245; 0,293] | 0,2100 | +5,84 |

Datasets de evaluacion: `sanggusti/gsm8k-en@7b1298ef`, `sanggusti/gsm8k-su@f1708e79` y `sanggusti/gsm8k-su-pro1@3dfc5940`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repo es de 3,9 GB, pero el autor advierte que el recuento de parametros no esta verificado y no debe inferirse VRAM a partir de los pesos.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no determinada; el modelo base es de 2B parametros, lo que en principio lo situa en el rango de GPU de consumo, pero no hay datos confirmados en la ficha.
- Opciones de despliegue: `transformers` (libreria declarada) y endpoints compatibles (etiqueta `endpoints_compatible`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K su | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-su-s01b_language_medium-qwen35-2b-sft-r2` | no disponible (base 2B) | no disponible | 0,2737 (nativo) / 0,2684 (pro1) | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (modelo base) | 2B (segun nombre del modelo) | no disponible | 0,2441 (nativo) / 0,2100 (pro1) | no disponible | Hugging Face |
| Otros checkpoints de la serie `s01b_language_medium` | no disponible | no disponible | no disponible | MIT (segun este repo) | no disponible |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoria (ajuste fino en lenguas indonesias de bajos recursos) en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor indica explicitamente que se trata de un "research artifact" y remite a los informes del estudio para conocer su alcance.
- Precision absoluta baja en sundanes: 0,2737 sobre GSM8K, insuficiente para uso autonomo en produccion.
- Olvido catastrofico medible: perdida de 1,82 puntos en ingles respecto al base, con intervalos de Wilson que se solapan parcialmente con el base en esa condicion.
- Entrenamiento con solo 390 filas: el dataset es muy pequeno, lo que limita la generalizacion y aumenta el riesgo de sobreajuste.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; en tareas aritmeticas el scorer de coincidencia numerica no detecta razonamientos incorrectos que casualmente acierten el resultado.
- Restricciones de licencia: MIT permite uso comercial, pero el estado de investigacion y la baja precision desaconsejan su uso en produccion sin validacion adicional.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en conversaciones largas.
- Idiomas: solo se evalua sundanes e ingles; el comportamiento en castellano u otros idiomas no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01b_language_medium-qwen35-2b-sft-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Dataset de evaluacion (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion (su): https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluacion (su pro1): https://huggingface.co/datasets/sanggusti/gsm8k-su-pro1
