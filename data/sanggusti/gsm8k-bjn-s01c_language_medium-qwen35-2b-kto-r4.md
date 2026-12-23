# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r4

## Resumen

`sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r4` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) sobre el modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario `sanggusti` como parte de un estudio de ajuste fino por preferencias nativo (`s01c_language_medium`) orientado a lenguas indonesias de bajos recursos, en concreto el idioma banjar (`bjn`).

El objetivo es mejorar el rendimiento aritmetico en banjar (tarea GSM8K traducida) sin degradar el rendimiento en ingles. El adaptador se entrena con LoRA (r=16, alpha=32) sobre todos los modulos lineales, con 422 filas del dataset `sanggusti/gsm8k-bjn-rft-pairs`, durante 3 epocas y con una longitud maxima de 3072 tokens.

Es relevante porque documenta de forma reproducible un caso de adaptacion de un modelo de 2B a un idioma de bajos recursos con preferencias, mostrando mejoras medibles en banjar (+6,52 puntos de exactitud) y una ligera mejora en ingles (+1,52 puntos). El checkpoint se distribuye con licencia MIT y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Banjar (`bjn`) como idioma de entrenamiento; evaluacion de regresion en ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA sobre `Qwen/Qwen3.5-2B`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 orientado a texto (tag `qwen3_5_text`). El ajuste se realiza con KTO (`loss_type: kto`, `beta: 0.1`) sobre pares de preferencia del dataset `sanggusti/gsm8k-bjn-rft-pairs` (revision `ef600368cdfda4fadea303c982d21a5baa44e185`, 422 filas). El adaptador LoRA usa rango 16, alpha 32 y dropout 0.05 sobre todos los modulos lineales: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y los modulos de proyeccion de atencion lineal (`in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`).

El entrenamiento usa `learning_rate` 5e-06, `batch_size` 4 (2 por dispositivo con acumulacion de 2), 3 epocas, scheduler coseno con `warmup_ratio` 0.03 y `max_grad_norm` 1.0. Se entrena con `train_on_inputs: True` y `max_length` 3072. La semilla es 44 y la configuracion de serie es `configs/series/s01c_language_medium.yaml`. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal especifica, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en banjar (`bjn`) y en ingles (`en`).
- Razonamiento aritmetico y resolucion de problemas de matematicas de nivel escolar (tarea GSM8K), con evaluacion especifica en banjar e ingles.
- Ajuste por preferencias (KTO) para alinear respuestas con pares de preferencia.
- Capacidad de regresion controlada en ingles: el checkpoint mantiene y mejora ligeramente el rendimiento en ingles respecto al base.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Evaluacion de investigacion en ajuste por preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 44, configuracion `s01c_language_medium`) para medir el efecto de KTO sobre un modelo de 2B en banjar.
- Razonamiento aritmetico en banjar: el modelo resuelve problemas de matematicas escolares traducidos al banjar, con una exactitud de 0,4102 en la evaluacion `bjn`, util para construir tutores o asistentes educativos en esa lengua.
- Generacion de texto en banjar: conversacion y generacion de texto en un idioma con pocos recursos, aprovechando el ajuste sobre 422 pares de preferencia.
- Regresion multilingue en pipelines de investigacion: al mantener 0,8059 de exactitud en ingles, el checkpoint puede usarse en estudios que necesiten comparar el impacto del ajuste en banjar frente a la retencion en ingles.
- Prototipado de asistentes educativos bilingues banjar-ingles: el modelo puede integrarse en demos de transformers para generar explicaciones paso a paso de problemas aritmeticos.
- Analisis de alineacion con preferencias: el checkpoint permite estudiar como KTO con `beta=0.1` y LoRA r=16 afecta a la exactitud numerica en dos idiomas simultaneamente.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale` (principal), temperatura de decodificacion 0.0, max tokens 2048. Intervalos de Wilson al 95 %. La referencia base es el modelo base evaluado en el mismo split; delta es la diferencia en puntos de exactitud.

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| bjn | Checkpoint KTO nativo | 0,4102 [0,384; 0,437] | 1319 | 0,3450 | +6,52 | `sanggusti/gsm8k-bjn@87328ed9` |
| en | Regresion en ingles, checkpoint KTO | 0,8059 [0,784; 0,826] | 1319 | 0,7908 | +1,52 | `sanggusti/gsm8k-en@675872dd` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El modelo base es `Qwen/Qwen3.5-2B` y el repo ocupa 3,9 GB; no se infiere tamano de pesos ni VRAM a partir del recuento de parametros sin verificar.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible de forma verificada.
- Opciones de despliegue: transformers (libreria declarada); el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia gestionados. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica comparacion documentada es contra el modelo base `Qwen/Qwen3.5-2B` en la misma evaluacion:

| Modelo | Exactitud bjn | Exactitud en | Licencia |
|---|---|---|---|
| `sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r4` | 0,4102 | 0,8059 | MIT |
| `Qwen/Qwen3.5-2B` (base) | 0,3450 | 0,7908 | No disponible |

## Limitaciones y advertencias

- El idioma de entrenamiento `bjn` es provisional: la model card indica `pool_exclude` y un LID por debajo del umbral de 0,90.
- La exactitud en banjar es de 0,4102, por lo que el modelo falla en aproximadamente el 59 % de los problemas de la evaluacion `bjn`.
- El entrenamiento se realiza sobre solo 422 filas, lo que limita la cobertura y generalizacion.
- Riesgo de alucinacion en razonamiento aritmetico y en generacion de texto en un idioma de bajos recursos.
- La licencia MIT permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` tiene su propia licencia, que debe verificarse antes de produccion.
- El recuento de parametros del repo no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- No se documentan capacidades de tool calling, agentes, vision ni audio; no debe asumirse su disponibilidad.
- El checkpoint es un adaptador LoRA sobre el base; requiere cargar el adaptador junto con `Qwen/Qwen3.5-2B` para su uso.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft-pairs
- Dataset de evaluacion banjar: https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluacion ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
