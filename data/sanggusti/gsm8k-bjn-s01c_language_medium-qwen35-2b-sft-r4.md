# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r4

## Resumen

El modelo `sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r4` es un checkpoint de ajuste fino mediante LoRA sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como parte de un estudio de ajuste fino con preferencias nativas (native-preference-tuning) denominado `s01c_language_medium`. El objetivo del ajuste es mejorar el rendimiento en tareas de razonamiento aritmetico (formato GSM8K) en lengua banjar (`bjn`), un idioma de Indonesia considerado de bajos recursos.

El modelo se entrena con el metodo RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) sobre 529 filas del dataset `sanggusti/gsm8k-bjn-rft`, con semilla 44. La arquitectura subyacente corresponde a la familia Qwen3.5 en su variante de 2B parametros, con soporte de texto y modo conversacional. La relevancia del checkpoint reside en su caracter experimental: documenta una mejora de +6,52 puntos porcentuales en precision sobre el modelo base en banjar, con una perdida de -2,05 puntos en ingles, lo que lo convierte en un caso de estudio sobre equilibrio entre especializacion linguistica y olvido catastrofico.

El modelo se distribuye bajo licencia MIT, en formato safetensors y con la libreria transformers, con un tamano de repositorio de 3,9 GB. No obstante, se trata de un adaptador LoRA de investigacion, no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, variante `qwen3_5_text`) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se debe inferir tamano de pesos a partir de el) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Banjar (`bjn`) como idioma de entrenamiento; ingles (`en`) evaluado para regresion |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA sobre Qwen/Qwen3.5-2B) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 (`lora_r: 16`, `lora_alpha: 32`, `lora_dropout: 0.05`) aplicado sobre el modelo base `Qwen/Qwen3.5-2B`. Los modulos objetivo del adaptador incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, ademas de `in_proj_a`, `in_proj_b`, `in_proj_qkv` y `in_proj_z`, lo que sugiere que la arquitectura base incorpora componentes de tipo SSM o hibridos con proyecciones de entrada adicionales. El entrenamiento se realizo con `all-linear` como modulos entrenables, `train_on_inputs: True`, 3 epocas, learning rate 2e-4, scheduler coseno con `scheduler_num_cycles: 0.5`, `warmup_ratio: 0.03`, `weight_decay: 0.0`, `max_grad_norm: 1.0` y batch size 4.

El metodo de entrenamiento es RFT-SFT (Rejection Fine-Tuning seguido de SFT), una variante de ajuste con preferencias nativas. Los datos de entrenamiento provienen del dataset `sanggusti/gsm8k-bjn-rft` en su revision `790e44303f8a5037b866f7778e9dc1cc19cb59fa`, con 529 filas y una cobertura de 0,529. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion completa del dataset ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto en modo conversacional, con soporte para `text-generation` via transformers.
- Razonamiento aritmetico y resolucion de problemas matematicos en formato GSM8K, con evaluacion mediante el scorer `numeric_match_locale`.
- Capacidad multilingue limitada: entrenado especificamente en banjar (`bjn`), con evaluacion de regresion en ingles (`en`).
- Soporte de `endpoints_compatible`, lo que indica compatibilidad con la API de inferencia de Hugging Face.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Investigacion sobre ajuste fino en lenguas de bajos recursos: el checkpoint sirve como referencia reproducible para estudiar el efecto del RFT-SFT sobre el rendimiento en banjar frente al modelo base, con intervalos de confianza Wilson al 95 % documentados.
- Evaluacion de olvido catastrofico: el modelo permite medir la perdida de rendimiento en ingles (-2,05 puntos) tras especializarse en banjar, util para disenar estrategias de mitigacion en estudios multilingues.
- Generacion de respuestas matematicas en banjar: puede emplearse para prototipar asistentes que resuelvan problemas aritmeticos en esta lengua, siempre que se acepte la precision del 41,02 % como linea base experimental.
- Comparacion de metodos de ajuste: al compartir configuracion de serie (`s01c_language_medium`) y semilla 44, permite comparar RFT-SFT con otras variantes del mismo estudio.
- Validacion de pipelines de evaluacion: su evaluacion con `numeric_match_locale`, temperatura 0.0 y max tokens 2048 lo hace util para probar harness de evaluacion en lenguas de bajos recursos.
- Docencia y formacion: como ejemplo didactico de adaptador LoRA sobre un modelo de 2B con hiperparametros y datos publicados.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| bjn | nativa (idioma de entrenamiento y evaluacion coinciden) | 0.4102 [0.384, 0.437] | 1319 | 0.3450 | +6.52 | `sanggusti/gsm8k-bjn@87328ed9` |
| bjn (pro1) | nativa sobre la reinstanciacion pro1 | 0.3897 [0.364, 0.416] | 1319 | 0.3161 | +7.35 | `sanggusti/gsm8k-bjn-pro1@7133d325` |
| en | regresion en ingles (control de olvido) | 0.7703 [0.747, 0.792] | 1319 | 0.7908 | -2.05 | `sanggusti/gsm8k-en@675872dd` |

Los intervalos son Wilson al 95 %. La evaluacion se realizo con temperatura de decodificacion 0.0 y max tokens 2048.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parametros no esta confirmado y no se debe inferir el tamano de pesos ni la VRAM a partir del mismo. El tamano del repositorio es de 3,9 GB, pero incluye el adaptador y artefactos asociados, no necesariamente solo pesos en precision de inferencia.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: transformers (libreria declarada), con compatibilidad de endpoints. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r4` | No disponible (adaptador LoRA sobre Qwen/Qwen3.5-2B) | No disponible | bjn 0.4102; en 0.7703 | MIT | Hugging Face (83 descargas) |
| `Qwen/Qwen3.5-2B` (modelo base) | No disponible | No disponible | bjn 0.3450; en 0.7908 | No disponible en la informacion proporcionada | Hugging Face |
| Otras variantes del estudio `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion suficiente para comparar con alternativas externas de la misma categoria (modelos de 2B ajustados para lenguas de bajos recursos).

## Limitaciones y advertencias

- El idioma de entrenamiento `bjn` es provisional: la model card indica que el LID esta por debajo del umbral de 0,90 y se aplico `pool_exclude`.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; la precision en banjar (0.4102) sugiere una fiabilidad limitada para uso en produccion.
- Olvido catastrofico: se observa una perdida de -2,05 puntos en ingles tras el ajuste, lo que indica degradacion del rendimiento multilingue.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo es un checkpoint de investigacion sin garantias de calidad para produccion.
- El adaptador LoRA requiere cargar el modelo base `Qwen/Qwen3.5-2B` para su uso; no es un modelo autonomo.
- No se documentan sesgos conocidos, limitaciones de contexto ni restricciones adicionales.
- El recuento de parametros no esta verificado; no se deben inferir requisitos de hardware a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft
- Dataset de evaluacion bjn: https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluacion bjn pro1: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-pro1
- Dataset de evaluacion en: https://huggingface.co/datasets/sanggusti/gsm8k-en
