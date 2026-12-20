# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r4

## Resumen

`gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r4` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoid) publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste fino con preferencias nativas orientado a lenguas con pocos recursos, en concreto a la resolucion de problemas matematicos en indonesio (`gsm8k-id`), y se distribuye como adaptador LoRA entrenado sobre el modelo base.

El entrenamiento se realizo con 388 filas del dataset `sanggusti/gsm8k-id-rft-pairs`, con LoRA de rango 16 sobre todos los modulos lineales, `max_length` de 3072 tokens y 3 epocas. El autor reporta mejoras de +2,58 puntos de exactitud en indonesio (0,6876 frente a 0,6619 del base) y +1,36 puntos en ingles (0,8044 frente a 0,7908) medidos con el scorer `numeric_match_locale`.

Es relevante como artefacto de investigacion reproducible: documenta hiperparametros completos, revisiones exactas de los datasets y evaluaciones con intervalos de Wilson, lo que permite auditar el efecto del DPO sobre un modelo pequeno de 2B en una tarea concreta de razonamiento aritmetico multilingue. No es un modelo de proposito general ni un lanzamiento de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`); adaptador LoRA sobre modelo base |
| Parametros totales | No disponible (el recuento del Hub no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento uso `max_length` de 3072 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el adaptador LoRA puede fusionarse con el base) |
| Idiomas soportados | Indonesio (`id`) como idioma de entrenamiento; evaluado tambien en ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA (`lora_r` 16, `lora_alpha` 32, `lora_dropout` 0,05) aplicado sobre todos los modulos lineales del modelo base `Qwen/Qwen3.5-2B`, incluyendo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y los modulos de proyeccion de estado `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z` y `out_proj`, lo que sugiere que el bloque base emplea componentes de atencion lineal o hibrida con estado recurrente. El ajuste se hizo con DPO de perdida sigmoid (`beta` 0,1), `learning_rate` 5e-6, `batch_size` 4 con `gradient_accumulation_steps` 4, planificador coseno con `warmup_ratio` 0,03, `weight_decay` 0,0, `max_grad_norm` 1,0, `truncation_mode` `keep_end` y `train_on_inputs` activado, durante 3 epocas y con semilla 44.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-id-rft-pairs` en la revision `8452b953798faa5f9a3fcbc00afdb335d270a1b3`: 388 filas con cobertura 0,388. Se trata de pares de preferencia generados a partir de respuestas de razonamiento para problemas aritmeticos de GSM8K traducidos al indonesio. La innovacion metodologica del estudio es la comparativa de configuraciones de preferencia nativa por idioma (`s01c_language_medium`), con evaluacion cruzada en ingles para detectar regresion o transferencia.

## Capacidades

- Generacion de texto conversacional en indonesio e ingles, con soporte de plantilla conversacional (`conversational` en los tags).
- Razonamiento aritmetico de varios pasos orientado a problemas tipo GSM8K, con respuestas de formato numerico evaluadas mediante `numeric_match_locale`.
- Ajuste fino por preferencias para alinear el estilo y la correccion de las cadenas de razonamiento en indonesio.
- Capacidad multilingue limitada: el entrenamiento es en `id`, con evaluacion de regresion en `en`.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito con etiquetas think en la informacion disponible.
- Capacidad de inferencia determinista: las evaluaciones se realizaron con temperatura 0,0 y un maximo de 2048 tokens de generacion.

## Casos de uso

- Evaluacion academica de tecnicas de DPO en lenguas con pocos recursos: el checkpoint sirve como punto de comparacion reproducible frente al modelo base y a otras configuraciones de la serie `s01c`, gracias a los hiperparametros y revisiones de dataset documentados.
- Investigacion sobre transferencia entre idiomas: permite medir si el ajuste en indonesio degrada o mejora el rendimiento en ingles, con datos de regresion ya publicados (+1,36 puntos en `gsm8k-en`).
- Generacion de soluciones aritmeticas en indonesio para conjuntos de problemas escolares: el modelo puede resolver problemas de suma, resta, multiplicacion y division de varios pasos con el formato de respuesta de GSM8K.
- Construccion de datasets sinteticos de razonamiento en indonesio: al estar ajustado con pares de preferencia, puede generar cadenas de razonamiento candidatas que luego se filtran con un scorer numerico.
- Prototipado de tutoria matematica en indonesio: integrable en una aplicacion conversacional mediante `transformers` o endpoints compatibles, con contexto de hasta 3072 tokens durante el entrenamiento.
- Banco de pruebas para pipelines de ajuste LoRA/DPO: los modulos objetivo y los hiperparametros documentados permiten replicar el entrenamiento sobre el mismo base con otros datasets o semillas.
- Analisis de calibracion de evaluadores: el uso de `numeric_match_locale` con intervalos de Wilson al 95% lo convierte en un caso de estudio para disenar metricas robustas en tareas de respuesta numerica.

## Benchmarks y rendimiento

Evaluacion del autor con scorer `numeric_match_locale`, temperatura 0,0, maximo 2048 tokens e intervalos de Wilson al 95%. La referencia base es el modelo fijado evaluado en el mismo split; delta en puntos de exactitud.

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8044 [0,782; 0,825] | 1319 | 0,7908 | +1,36 | `sanggusti/gsm8k-en@7b1298ef` |
| id | Checkpoint DPO-sigmoid nativo | 0,6876 [0,662; 0,712] | 1319 | 0,6619 | +2,58 | `sanggusti/gsm8k-id@4123fdb5` |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parametros del Hub no esta verificado y no se debe inferir del tamano del repo (3,9 GB). Al tratarse de un adaptador LoRA sobre un modelo base de 2B, la huella en inferencia la determina el modelo base mas el adaptador.
- GPU recomendadas: no disponibles en la informacion proporcionada. Para un modelo base de 2B en precision completa o media, cabria en GPU de consumo con suficiente VRAM, pero no hay datos confirmados en la ficha.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: `transformers` (libreria declarada), endpoints compatibles (`endpoints_compatible` en los tags). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r4` | No disponible (base 2B) | No disponible (entrenamiento a 3072) | GSM8K-id 0,6876; GSM8K-en 0,8044 | MIT | Hugging Face, 72 descargas |
| `Qwen/Qwen3.5-2B` (base) | 2B (segun nombre del modelo) | No disponible | GSM8K-id 0,6619; GSM8K-en 0,7908 | No disponible en la informacion | Hugging Face |
| Otros checkpoints de la serie `s01c` | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal y remite a los informes del estudio para conocer el alcance; no esta pensado para uso en produccion.
- Riesgo de alucinacion en cadenas de razonamiento aritmetico: el ajuste DPO no garantiza correccion numerica; la exactitud reportada en indonesio es del 68,76%.
- Sesgos conocidos: no se documentan analisis de sesgo en la informacion disponible.
- Limitaciones de idioma: el entrenamiento se realizo solo en indonesio; el rendimiento en otras lenguas no esta evaluado salvo la regresion en ingles.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero al ser un adaptador LoRA el uso queda sujeto tambien a la licencia del modelo base `Qwen/Qwen3.5-2B`, que no se detalla en la informacion disponible.
- Caveat de despliegue: es un adaptador, no un modelo autonomo; requiere cargar el base y fusionar o aplicar el LoRA. No se documentan cuantizaciones ni recetas de despliegue.
- Datos de evaluacion acotados: 388 filas de entrenamiento y 1319 de evaluacion por idioma; los intervalos de Wilson indican incertidumbre de en torno a +-2,5 puntos en indonesio.
- El recuento de parametros del Hub no esta verificado; no se deben inferir requisitos de VRAM a partir del tamano del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluacion en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
