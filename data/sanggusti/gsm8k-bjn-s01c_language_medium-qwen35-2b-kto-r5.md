# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r5

## Resumen

Checkpoint de ajuste fino por preferencias (KTO) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el autor sanggusti dentro de un estudio de preference tuning nativo para lenguas de bajos recursos. El objetivo concreto es mejorar el rendimiento en tareas de razonamiento aritmetico (GSM8K) en banjar (bjn), una lengua regional de Indonesia, partiendo de un modelo de 2B de parametros.

El ajuste se realiza mediante LoRA con KTO (Kahneman-Tversky Optimization) sobre un conjunto de 422 pares de preferencia generados con RFT (`sanggusti/gsm8k-bjn-rft-pairs`), con una longitud maxima de 3072 tokens y 3 epocas. El resultado reportado por el autor es una mejora de +8,04 puntos de precision en banjar (0,3450 a 0,4253) sin degradacion en ingles (+1,21 puntos, de 0,7908 a 0,8029).

Es relevante como ejemplo reproducible de adaptacion de un modelo pequeno a una lengua de bajos recursos mediante tecnicas de alineacion ligeras (LoRA + KTO), con evaluacion controlada de regresion en ingles y publicacion completa de hiperparametros y datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, variante `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | 2B (segun nombre del modelo base Qwen/Qwen3.5-2B; recuento no verificado) |
| Parametros activos | No aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | No disponible (max_length de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Banjar (`bjn`) como idioma de entrenamiento; ingles evaluado como referencia de regresion |
| Licencia | MIT |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=16, alpha=32, dropout=0.05) entrenado sobre Qwen/Qwen3.5-2B con KTO como funcion de perdida (`loss_type: kto`, beta=0.1). Los modulos objetivo del adaptador incluyen proyecciones lineales de atencion y MLP: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `in_proj_a`, `in_proj_b` e `in_proj_z`, lo que sugiere una arquitectura con proyecciones de estado adicionales (posible atencion lineal o hibrida, aunque no se detalla en la informacion disponible).

El entrenamiento usa 422 filas del dataset `sanggusti/gsm8k-bjn-rft-pairs` (revision `ef600368...`), con batch_size 4, gradient_accumulation_steps 2, learning_rate 5e-6, 3 epocas, scheduler coseno con warmup_ratio 0.03 y max_grad_norm 1.0. Se entrena sobre las entradas (`train_on_inputs: True`), con max_length 3072 y semilla 55. La evaluacion usa el scorer `numeric_match_locale` con temperatura 0.0 y hasta 2048 tokens de generacion, con intervalos de confianza Wilson al 95%.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Razonamiento aritmetico y resolucion de problemas matematicos de tipo GSM8K, con enfasis en banjar.
- Capacidad multilingue limitada: entrenado en banjar con evaluacion de regresion en ingles.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- No se documenta soporte de cuantizacion ni formatos alternativos (GGUF, AWQ, etc.).

## Casos de uso

- Investigacion en preference tuning para lenguas de bajos recursos: sirve como checkpoint reproducible para comparar KTO frente a otras tecnicas (DPO, ORPO) sobre el mismo modelo base y dataset.
- Evaluacion comparativa de alineacion: permite medir el impacto de un adaptador LoRA KTO en banjar frente al modelo base Qwen/Qwen3.5-2B con el mismo split de evaluacion.
- Experimentos de regresion multilingue: util para estudiar si el ajuste en una lengua de bajos recursos degrada el rendimiento en ingles (en este caso, no lo degrada: +1,21 puntos).
- Generacion de respuestas matematicas en banjar para prototipos educativos: el modelo puede resolver problemas aritmeticos de nivel escolar en esa lengua, aunque con precision limitada (~42,5%).
- Punto de partida para ajustes adicionales: al ser un adaptador LoRA sobre un modelo de 2B, es facil de continuar entrenando con mas datos o mayor rango.
- Validacion de pipelines de evaluacion: el checkpoint incluye datos de evaluacion y scorer definidos, util para probar infraestructura de evaluacion automatica con intervalos de confianza.
- Base para estudios de seguridad y sesgo en lenguas minorizadas: permite analizar el comportamiento de un modelo ajustado en un idioma con pocos recursos.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| bjn | Checkpoint KTO nativo | 0,4253 [0,399; 0,452] | 1319 | 0,3450 | +8,04 | `sanggusti/gsm8k-bjn@87328ed9` |
| en | Regresion en ingles, checkpoint KTO | 0,8029 [0,781; 0,823] | 1319 | 0,7908 | +1,21 | `sanggusti/gsm8k-en@7b1298ef` |

Scorer: `numeric_match_locale`, temperatura 0.0, max tokens 2048. Intervalos de confianza Wilson al 95%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el autor no publica estimaciones; el modelo base es de 2B parametros, lo que orientativamente requeriria del orden de 4-6 GB en fp16, pero esto no esta confirmado en la informacion proporcionada).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; por tamano del modelo base (2B) es plausible en GPUs de consumo, pero no se confirma.
- Opciones de despliegue: transformers (libreria indicada), endpoints compatibles (`endpoints_compatible` en tags). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r5 | 2B (base) | no disponible | MIT | Hugging Face | Adaptador LoRA KTO en banjar |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | no disponible en la informacion | Hugging Face | Modelo base sin ajuste; referencia de evaluacion (0,3450 en bjn) |
| Otros checkpoints de la serie s01c | no disponible | no disponible | MIT | Hugging Face | Variantes del mismo estudio con otras configuraciones (no detalladas) |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada para una comparativa cuantitativa.

## Limitaciones y advertencias

- El idioma de entrenamiento `bjn` es provisional: la model card indica que el LID (language identification) esta por debajo del umbral de 0.90 (`pool_exclude`), por lo que la calidad de los datos en banjar no esta plenamente validada.
- Precision en banjar limitada: 0,4253 en GSM8K-bjn, lo que implica que mas de la mitad de los problemas evaluados no se resuelven correctamente.
- Riesgo de alucinacion en razonamiento aritmetico: al ser un modelo de 2B ajustado con datos limitados (422 filas), la fiabilidad en problemas complejos es baja.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- No se documenta soporte de cuantizacion ni despliegue en entornos de produccion (vLLM, llama.cpp, etc.).
- El checkpoint es un adaptador LoRA, no un modelo fusionado: requiere cargar el modelo base para su uso.
- No se dispone de informacion sobre longitud de contexto efectiva, idiomas adicionales ni capacidades de tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r5
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft-pairs
- Dataset de evaluacion en banjar: https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
