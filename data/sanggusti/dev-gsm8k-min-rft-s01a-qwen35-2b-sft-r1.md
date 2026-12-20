# sanggusti/dev-gsm8k-min-rft-s01a-qwen35-2b-sft-r1

## Resumen

`sanggusti/dev-gsm8k-min-rft-s01a-qwen35-2b-sft-r1` es un checkpoint de desarrollo derivado de `Qwen/Qwen3.5-2B` mediante ajuste fino supervisado con refuerzo (RFT-SFT) y adaptadores LoRA, entrenado por el usuario `sanggusti` dentro de un estudio de ajuste por preferencias nativas (`s01a_language_medium`). El objetivo declarado es el entrenamiento en `min`, un idioma de bajos recursos, y la evaluacion en la tarea de razonamiento aritmetico GSM8K. El modelo se publica como adaptador sobre el modelo base Qwen3.5-2B, con licencia MIT y tamanio de repositorio de 3,9 GB.

Se trata de un checkpoint piloto o de prueba (`dev checkpoint`, ejecucion de tipo smoke), no de un modelo de produccion. La model card no registra los datos de entrenamiento ni los hiperparametros mas alla de la configuracion del adaptador LoRA, y no incluye una referencia del modelo base para calcular deltas. Su relevancia es metodologica: documenta un flujo experimental de ajuste por preferencias sobre un modelo de 2B para un idioma de bajos recursos, con evaluaciones en `min` y en ingles sobre GSM8K.

Los resultados publicados muestran una precision de 0,3616 en `min` (intervalo de Wilson del 95 %: 0,336-0,388; n=1319) y de 0,7635 en ingles (0,740-0,786; n=1319), medidos con el scorer `numeric_match_locale`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, `qwen3_5_text`); adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamanio de los pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo en safetensors; no se documentan cuantizaciones GGUF u otras) |
| Idiomas soportados | `min` (idioma objetivo de entrenamiento); evaluado tambien en ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

Hiperparametros del adaptador LoRA registrados:

| Parametro | Valor |
|---|---|
| `lora_r` | 16 |
| `lora_alpha` | 32 |
| `lora_dropout` | 0,05 |
| `target_modules` | `in_proj_z`, `in_proj_qkv`, `up_proj`, `q_proj`, `v_proj`, `in_proj_b`, `out_proj`, `in_proj_a`, `k_proj`, `down_proj`, `gate_proj`, `o_proj` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer decoder-only de la familia Qwen3.5, y aniadade un adaptador LoRA de rango 16 con `alpha` 32 y dropout 0,05 aplicado sobre un conjunto amplio de modulos lineales (proyecciones de atencion y de MLP, incluidas las proyecciones especificas de atencion lineal del modelo base: `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj`). El metodo de entrenamiento es RFT-SFT (rejection fine-tuning seguido de ajuste fino supervisado) dentro de un estudio de ajuste por preferencias nativas denominado `s01a_language_medium`.

La model card indica explicitamente que los datos de entrenamiento no estan registrados en el repositorio para esta ejecucion, y que los hiperparametros mas alla de la configuracion del adaptador tampoco se registran. No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas adicionales de RLHF o DPO. El checkpoint se etiqueta como de desarrollo (piloto o smoke run), por lo que la informacion de entrenamiento disponible es minima.

## Capacidades

- Generacion de texto conversacional en el idioma `min` y en ingles, segun la evaluacion publicada.
- Razonamiento aritmetico de tipo GSM8K (problemas verbales de matematicas de varios pasos), con precision medida en ambos idiomas.
- Ajuste por preferencias mediante adaptadores LoRA, reutilizable sobre el modelo base Qwen3.5-2B.
- Soporte de `transformers` y de endpoints compatibles (tag `endpoints_compatible`).
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no documentado en la informacion proporcionada.

## Casos de uso

- Investigacion en ajuste por preferencias para idiomas de bajos recursos: el checkpoint sirve como punto de partida reproducible para comparar tecnicas RFT-SFT sobre un modelo de 2B en `min`, dado que documenta la configuracion LoRA y las evaluaciones con intervalos de confianza.
- Evaluacion de razonamiento aritmetico multilingue: permite medir la brecha de rendimiento entre `min` (0,3616) e ingles (0,7635) en GSM8K sobre el mismo checkpoint, util para diagnosticar transferencia entre idiomas.
- Prototipado de asistentes de resolucion de problemas matematicos en `min`: el modelo puede generar soluciones paso a paso a problemas verbales, aunque con una tasa de acierto del 36 % que lo limita a entornos de experimentacion.
- Base para experimentos de destilacion o ajuste posterior: al ser un adaptador LoRA sobre Qwen3.5-2B, puede combinarse o compararse con otros adaptadores del mismo estudio (`s01a_language_medium`) para analizar el efecto de la configuracion de entrenamiento.
- Referencia negativa o linea base en estudios de alineacion: su condicion de checkpoint piloto sin datos de entrenamiento registrados lo hace util como ejemplo de trazabilidad incompleta en pipelines de investigacion.
- Despliegue en entornos de recursos limitados: al derivar de un modelo de 2B, es viable en GPU de consumo para inferencia experimental, siempre que se combine el adaptador con el modelo base.

## Benchmarks y rendimiento

Evaluaciones publicadas en la model card (scorer `numeric_match_locale`, intervalos de Wilson al 95 %):

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| `min` | dev eval (fuera de la matriz) | 0,3616 [0,336; 0,388] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-min@d468efb6` |
| `en` | dev eval (fuera de la matriz) | 0,7635 [0,740; 0,786] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-en@7b1298ef` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible. La model card indica que no hay referencia del modelo base porque las evaluaciones de desarrollo quedan fuera de la matriz del estudio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El modelo base es de 2B parametros y el repositorio ocupa 3,9 GB en safetensors; no se infiere el tamanio exacto de los pesos a partir del recuento de parametros no verificado.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamanio del modelo base (2B), cabria esperar viabilidad en GPU de consumo, pero no hay datos confirmados en la ficha.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: `transformers` (libreria declarada) y endpoints compatibles (tag `endpoints_compatible`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de comparacion con otros modelos en la informacion proporcionada. Como referencia estructural, el modelo base declarado es `Qwen/Qwen3.5-2B`, pero no se han publicado metricas de ese base en la model card para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | GSM8K `min` | GSM8K `en` | Licencia |
|---|---|---|---|---|---|
| `sanggusti/dev-gsm8k-min-rft-s01a-qwen35-2b-sft-r1` | no disponible (base 2B) | no disponible | 0,3616 | 0,7635 | MIT |
| `Qwen/Qwen3.5-2B` (base) | 2B (segun nombre) | no disponible | no disponible | no disponible | no disponible |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Checkpoint de desarrollo (piloto o smoke run): no esta pensado para produccion y su rendimiento puede no ser representativo de un entrenamiento completo.
- Datos de entrenamiento no registrados en el repositorio: no es posible auditar la composicion del dataset ni reproducir el entrenamiento.
- Hiperparametros incompletos: solo se documenta la configuracion del adaptador LoRA; el resto de hiperparametros no esta registrado.
- Sin referencia del modelo base: no se puede calcular el delta de rendimiento respecto a Qwen3.5-2B.
- Brecha idiomatica marcada: 0,3616 en `min` frente a 0,7635 en ingles en GSM8K, lo que indica una transferencia limitada al idioma objetivo.
- Riesgo de alucinacion en problemas aritmeticos: con una precision del 36 % en `min`, una proporcion mayoritaria de respuestas seran incorrectas en esa tarea.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en conversaciones largas.
- Recuento de parametros no verificado: el repo advierte que no se infiera el tamanio de los pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-rft-s01a-qwen35-2b-sft-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluacion `min`: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion `en`: https://huggingface.co/datasets/sanggusti/gsm8k-en
