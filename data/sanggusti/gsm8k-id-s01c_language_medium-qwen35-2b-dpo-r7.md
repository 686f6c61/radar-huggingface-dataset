# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r7

## Resumen

`gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r7` es un adaptador LoRA afinado mediante DPO (variante sigmoid) sobre el modelo base `Qwen/Qwen3.5-2B`, desarrollado por el usuario sanggusti dentro de un estudio de ajuste por preferencias para entornos de bajos recursos. El objetivo concreto es mejorar el razonamiento aritmetico en indonesio (`id`) sobre el conjunto GSM8K traducido, sin degradar el rendimiento en ingles.

El checkpoint se entrena sobre 388 pares de preferencia del dataset `sanggusti/gsm8k-id-rft-pairs` (revision `8452b953...`), con LoRA de rango 16 sobre todos los modulos lineales, 3 epocas y una longitud maxima de 3072 tokens. La evaluacion reportada por el autor muestra una mejora de +3,03 puntos de exactitud numerica en indonesio (0,6619 a 0,6922) y de +2,43 puntos en ingles (0,7908 a 0,8150) frente al modelo base.

Es relevante porque documenta un flujo reproducible de DPO para idiomas de bajos recursos con un modelo de 2B parametros, publicando hiperparametros, pines de datos y exportaciones de evaluacion. Se trata de un artefacto de investigacion, no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tipo `qwen3_5_text`), adaptador LoRA sobre Qwen/Qwen3.5-2B |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento uso `max_length` de 3072 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Indonesio (`id`) como idioma de entrenamiento; se evalua tambien regresion en ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre el backbone de texto de Qwen3.5-2B. El ajuste se realizo con DPO con funcion de perdida sigmoid (`loss_types: ['sigmoid']`), `beta` de 0,1, LoRA de rango 16 y `lora_alpha` 32 con dropout 0,05, aplicado a todos los modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones `in_proj_*` del bloque de atencion lineal). El entrenamiento uso `learning_rate` de 5e-06, scheduler coseno con `warmup_ratio` 0,03, `max_grad_norm` 1,0, `weight_decay` 0,0, batch efectivo de 16 (batch 4 con acumulacion 4) y 3 epocas.

Los datos provienen de `sanggusti/gsm8k-id-rft-pairs`, con 388 filas utilizadas (cobertura 0,388) y `train_on_inputs` activado. La truncacion se hace por el final (`keep_end`). El checkpoint corresponde a la semilla 77 del estudio `s01c_language_medium`. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal propia; la atencion lineal proviene del modelo base.

## Capacidades

- Generacion de texto conversacional en indonesio, orientada a problemas aritmeticos de tipo GSM8K.
- Razonamiento matematico de varios pasos con respuesta numerica final (evaluado con `numeric_match_locale`).
- Capacidad multilingue limitada: indonesio como idioma objetivo y preservacion del rendimiento en ingles.
- Ajuste por preferencias para alinear el estilo de respuesta con pares de preferencia del dataset de entrenamiento.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso.
- No se documenta modo de razonamiento explicito (etiquetas think) ni capacidades de vision o audio.
- Compatible con endpoints (`endpoints_compatible` en los tags) y con la libreria `transformers`.

## Casos de uso

- Investigacion en ajuste por preferencias para idiomas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla, hiperparametros y pines de datos publicados) para estudios de DPO en indonesio.
- Evaluacion de regresion multilingue: permite medir cuanto mejora el indonesio y cuanto se degrada el ingles al aplicar DPO sobre un modelo base de 2B, usando el scorer `numeric_match_locale`.
- Prototipos de tutoria matematica en indonesio: el modelo puede resolver problemas aritmeticos escolares de varios pasos con respuestas numericas verificables, adecuado para demos academicas.
- Generacion de pares de preferencia sinteticos: al estar afinado sobre pares RFT, puede usarse para muestrear respuestas candidatas en pipelines de destilacion o anotacion asistida en indonesio.
- Baseline para experimentos de LoRA y DPO: la configuracion de modulos objetivo y el rango 16 permiten replicar el ajuste sobre otros modelos de la misma familia con coste reducido.
- Analisis de alineacion con pocos datos: con solo 388 filas de entrenamiento, es un caso de estudio util para medir la sensibilidad de DPO a conjuntos pequenos y a la truncacion por el final.

## Benchmarks y rendimiento

Resultados reportados por el autor con el scorer `numeric_match_locale` (temperatura 0,0, max tokens 2048, intervalos de Wilson al 95 %):

| Evaluacion | Condicion | Exactitud | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8150 [0,793, 0,835] | 1319 | 0,7908 | +2,43 |
| id | Checkpoint DPO sigmoid nativo | 0,6922 [0,667, 0,717] | 1319 | 0,6619 | +3,03 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el recuento de parametros del repo no esta confirmado y no se infiere del tamano de pesos (3,9 GB en el repo, que incluye el adaptador y posiblemente otros artefactos).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado; depende del modelo base Qwen3.5-2B y de la cuantizacion elegida, dato no documentado.
- Opciones de despliegue: `transformers` (libreria declarada); compatibilidad con endpoints indicada en los tags. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r7 | No disponible (adaptador sobre Qwen3.5-2B) | No disponible | GSM8K-id 0,6922; GSM8K-en 0,8150 | MIT | Hugging Face (120 descargas, 0 likes) |
| Qwen/Qwen3.5-2B (base) | 2B (segun nombre del modelo) | No disponible | GSM8K-id 0,6619; GSM8K-en 0,7908 | No disponible en la informacion | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con otros adaptadores DPO para indonesio de la misma serie.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal y remite a los informes del estudio para el alcance.
- Entrenado con solo 388 filas de preferencia; el riesgo de sobreajuste al dominio GSM8K en indonesio es alto.
- Riesgo de alucinacion en razonamiento aritmetico fuera de la distribucion de GSM8K; no hay evaluacion en otros dominios.
- Cobertura linguistica limitada: indonesio e ingles; no se documenta comportamiento en otros idiomas.
- La evaluacion usa un unico scorer (`numeric_match_locale`) y una unica semilla (77), sin intervalos de confianza por multiples ejecuciones.
- Licencia MIT, permisiva para uso comercial, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- No se documentan cuantizaciones ni requisitos de hardware, por lo que el despliegue en produccion requiere validacion propia.
- El recuento de parametros del repositorio no esta verificado; no debe usarse para estimar VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluacion en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
