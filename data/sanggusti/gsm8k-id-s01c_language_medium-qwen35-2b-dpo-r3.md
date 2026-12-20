# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r3

## Resumen

`gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r3` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoid) desarrollado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste fino por preferencias en contextos de bajos recursos linguisticos, centrado en indonesio (`id`), y se entrena con el dataset `sanggusti/gsm8k-id-rft-pairs` (388 filas, revision fijada). El objetivo declarado es mejorar el rendimiento en razonamiento matematico y resolucion de problemas GSM8K en indonesio sin degradar el rendimiento en ingles.

Tecnicamente se trata de un adaptador LoRA (rango 16, alpha 32, dropout 0.05) entrenado sobre todos los modulos lineales del transformer base, con `max_length` de 3072 tokens, 3 epocas, learning rate de 5e-6 y decodificacion evaluada a temperatura 0.0. El checkpoint se distribuye en formato `safetensors` bajo licencia MIT, con 91 descargas y sin likes en el momento de la consulta.

Su relevancia radica en que documenta de forma reproducible una receta completa de DPO para un idioma de bajos recursos, incluyendo hiperparametros, revisiones de dataset, evaluacion con intervalos de Wilson y metricas de regresion en ingles. Es un artefacto de investigacion, no un modelo de produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura `qwen3_5_text`, segun tags) con adaptador LoRA |
| Parametros totales | no disponible (tamano del repo: 3.9 GB; recuento de parametros sin verificar) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 3072 tokens (`max_length` de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | indonesio (`id`) como idioma objetivo; evaluacion de regresion en ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen 3.5 con arquitectura de texto (`qwen3_5_text`). Sobre el se aplica un ajuste fino por preferencias con DPO y funcion de perdida sigmoid (`loss_types: ['sigmoid']`), usando LoRA con rango 16, alpha 32, dropout 0.05 y modulos objetivo que cubren todas las proyecciones lineales del transformer: `gate_proj`, `down_proj`, `q_proj`, `o_proj`, `k_proj`, `out_proj`, `up_proj`, `v_proj`, ademas de las proyecciones especificas `in_proj_a`, `in_proj_b`, `in_proj_z`, `in_proj_qkv` (compatibles con mecanismos de atencion/estado hibridos del modelo base).

El entrenamiento usa 388 filas del dataset `sanggusti/gsm8k-id-rft-pairs` (revision `8452b953798faa5f9a3fcbc00afdb335d270a1b3`, cobertura 0.388), con batch size 4, acumulacion de gradientes 4, learning rate 5e-6, scheduler coseno con `warmup_ratio` 0.03, `weight_decay` 0.0, `max_grad_norm` 1.0, beta DPO 0.1, 3 epocas, `max_length` 3072, `truncation_mode: keep_end` y `train_on_inputs: True`. La semilla empleada es 33. La evaluacion se realiza con el scorer `numeric_match_locale` a temperatura 0.0 y maximo de 2048 tokens.

## Capacidades

- Generacion de texto conversacional en indonesio (`id`) y, por herencia del modelo base, en ingles (`en`).
- Razonamiento matematico y resolucion de problemas aritmeticos de tipo GSM8K, con evaluacion especifica en indonesio e ingles.
- Ajuste por preferencias orientado a mejorar la calidad de las respuestas frente al modelo base (delta positivo en ambas evaluaciones).
- Capacidad multilingue limitada al idioma objetivo del estudio y al ingles de regresion; no se documentan otros idiomas.
- No se documenta soporte explicito de tool calling, function calling, modo agente, vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion en ajuste fino por preferencias para idiomas de bajos recursos: el checkpoint sirve como referencia reproducible de una receta DPO completa (hiperparametros, revisiones de dataset y evaluacion con intervalos de confianza) para comparar tecnicas de alineacion en indonesio.
- Evaluacion de regresion multilingue: permite medir cuanto mejora el rendimiento en indonesio (`+2.58` puntos de accuracy) frente al coste en ingles (`+1.29` puntos), util para disenar estudios de transferencia entre idiomas.
- Generacion de soluciones razonadas a problemas matematicos en indonesio: el modelo puede resolver problemas GSM8K en ese idioma con una precision del 68.76 % segun la evaluacion publicada, adecuado para prototipos educativos.
- Punto de partida para nuevos ciclos de DPO o RFT: al ser un adaptador LoRA sobre Qwen3.5-2B, puede reutilizarse como inicializacion para experimentos posteriores con otros datasets o hiperparametros.
- Analisis de sesgo y calidad en modelos de bajos recursos: la evaluacion comparada base vs. checkpoint permite estudiar si el DPO introduce regresiones o sesgos en el idioma dominante.
- Docencia y formacion en alineacion de LLM: el checkpoint y su model card documentan de forma completa el pipeline (LoRA, DPO sigmoid, evaluacion con Wilson 95 %) para explicar tecnicas de preference tuning con un modelo de 2B parametros.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura 0.0, max tokens 2048, intervalos de Wilson al 95 %. La referencia base es el modelo base fijado evaluado en el mismo split; delta es la diferencia en puntos de accuracy.

| Eval | Condicion | Accuracy | n | Base | Delta | Dataset de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0.8036 [0.781, 0.824] | 1319 | 0.7908 | +1.29 | `sanggusti/gsm8k-en@7b1298ef` |
| id | Checkpoint DPO-sigmoid nativo | 0.6876 [0.662, 0.712] | 1319 | 0.6619 | +2.58 | `sanggusti/gsm8k-id@4123fdb5` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base es Qwen3.5-2B y el repo ocupa 3.9 GB; el checkpoint se distribuye en safetensors y no se documentan cuantizaciones.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamano del modelo base (2B) sugiere que podria caber en GPU de consumo, pero no hay datos verificados en la ficha.
- Opciones de despliegue: `transformers` (libreria declarada). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K-id | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r3` | base 2B + LoRA (total no disponible) | 3072 | 0.6876 (id), 0.8036 (en) | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | 2B | no disponible | 0.6619 (id), 0.7908 (en) | no disponible | Hugging Face |
| Otros checkpoints DPO del mismo estudio | no disponible | no disponible | no disponible | MIT (segun el estudio) | no disponible |

No se dispone de datos de benchmarks de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card indica que es un "research artifact" y remite a los informes del estudio para el alcance.
- Dataset de entrenamiento muy pequeno: 388 filas con cobertura 0.388, lo que limita la generalizacion.
- Riesgo de alucinacion y de sobreajuste al conjunto de entrenamiento, no evaluado en la informacion disponible.
- Solo se evalua en GSM8K (indonesio e ingles); no hay evaluacion en otros dominios ni en conversacion abierta.
- Idiomas: el modelo esta orientado a indonesio y evaluado en ingles; no se documenta soporte para otros idiomas.
- Licencia MIT: permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` tiene su propia licencia que debe verificarse por separado.
- No se documentan cuantizaciones ni formatos GGUF, por lo que el despliegue en entornos de bajos recursos no esta verificado.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluacion (indonesio): https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluacion (ingles): https://huggingface.co/datasets/sanggusti/gsm8k-en
