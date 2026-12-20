# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r8

## Resumen

`gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r8` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoid) derivado del modelo base Qwen/Qwen3.5-2B, publicado por el usuario `sanggusti` dentro de un estudio de ajuste por preferencias nativo orientado a lenguas de bajos recursos. El entrenamiento se realizo sobre el conjunto `sanggusti/gsm8k-id-rft-pairs` (388 filas) y tiene como idioma objetivo el indonesio (`id`), con el ingles como referencia de regresion.

El modelo resuelve un problema concreto: mejorar la precision aritmetica en indonesio (tareas tipo GSM8K) de un modelo base de 2B sin degradar su rendimiento en ingles. Segun la evaluacion del autor, el checkpoint gana +2,05 puntos de precision en indonesio (0,6823 frente a 0,6619 del base) y +1,59 puntos en ingles (0,8067 frente a 0,7908), medidos con el scorer `numeric_match_locale` a temperatura 0,0 y 2048 tokens maximos.

Es relevante porque documenta de forma reproducible (revisiones de dataset fijadas, hiperparametros completos, intervalos de Wilson al 95 %) un flujo de DPO con LoRA sobre un modelo pequeno, un escenario cada vez mas habitual para adaptar modelos a idiomas con pocos datos. El artefacto es un adaptador LoRA en formato safetensors, etiquetado como material de investigacion y con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`); el checkpoint es un adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (el modelo base es Qwen/Qwen3.5-2B; el recuento de parametros del adaptador no esta verificado) |
| Parametros activos | No disponible (no es un modelo MoE segun la informacion proporcionada) |
| Longitud de contexto | No disponible de forma explicita; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Indonesio (`id`) como idioma objetivo; ingles evaluado como referencia de regresion |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptador LoRA; libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5 con modulo de texto (`qwen3_5_text`), y se ajusta mediante DPO con perdida sigmoid (`loss_types: ['sigmoid']`, `beta: 0.1`). El ajuste se aplica con LoRA de rango 16 (`lora_r: 16`), `lora_alpha: 32` y `lora_dropout: 0.05` sobre todos los modulos lineales (`all-linear`), incluyendo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y las proyecciones del bloque de atencion lineal (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`).

El entrenamiento usa `learning_rate: 5e-06`, programador coseno con `warmup_ratio: 0.03`, `weight_decay: 0.0`, `max_grad_norm: 1.0`, `batch_size: 4` con `gradient_accumulation_steps: 4` (`per_device_batch_size: 1`), 3 epocas, `max_length: 3072`, `truncation_mode: keep_end` y `train_on_inputs: True`. La semilla es 88 y la configuracion de serie es `s01c_language_medium`. Los datos provienen de `sanggusti/gsm8k-id-rft-pairs` en la revision `8452b953798faa5f9a3fcbc00afdb335d270a1b3`, con 388 filas y cobertura 0,388.

## Capacidades

- Generacion de texto conversacional en indonesio e ingles (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento aritmetico de tipo GSM8K: el checkpoint esta optimizado para resolver problemas matematicos de varios pasos en indonesio.
- Ajuste por preferencias para alinear las respuestas del modelo base con pares de preferencia del dataset de entrenamiento.
- Capacidad de ejecucion como adaptador LoRA sobre Qwen/Qwen3.5-2B, con carga mediante `transformers` y compatibilidad con endpoints (`endpoints_compatible`).
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de tecnicas de DPO en lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 88, revisiones fijadas) para medir el efecto de DPO sigmoid sobre un modelo de 2B en indonesio.
- Investigacion academica sobre alineacion multilingue: permite analizar el compromiso entre mejora en indonesio (+2,05 puntos) y regresion en ingles (+1,59 puntos, sin degradacion en este caso) usando el scorer `numeric_match_locale`.
- Prototipado de tutores de matematicas en indonesio: un modelo de 2B con adaptador LoRA es ligero para desplegar en entornos de prueba donde se resuelven problemas aritmeticos de varios pasos en ese idioma.
- Generacion de datos sinteticos de razonamiento en indonesio: el checkpoint puede usarse para producir cadenas de solucion que alimenten pipelines de destilacion o ampliacion de datasets.
- Base para ajustes posteriores: al ser un adaptador LoRA sobre Qwen/Qwen3.5-2B, puede combinarse o continuarse con nuevos entrenamientos DPO o SFT sin partir del modelo completo.
- Evaluacion de infraestructura de inferencia para modelos pequenos: util para validar despliegues con `transformers` y endpoints compatibles en entornos con recursos limitados.

## Benchmarks y rendimiento

Evaluacion del autor con el scorer `numeric_match_locale`, temperatura 0,0, maximo 2048 tokens, intervalos de Wilson al 95 %. La referencia base es Qwen/Qwen3.5-2B evaluado en la misma particion; la columna Delta es la diferencia en puntos de precision.

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8067 [0,784; 0,827] | 1319 | 0,7908 | +1,59 | `sanggusti/gsm8k-en@7b1298ef` |
| id | Checkpoint DPO-sigmoid nativo | 0,6823 [0,657; 0,707] | 1319 | 0,6619 | +2,05 | `sanggusti/gsm8k-id@4123fdb5` |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base es Qwen/Qwen3.5-2B y el adaptador se almacena en safetensors; el tamano del repositorio es de 3,9 GB, que incluye el adaptador y artefactos asociados.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del modelo base (2B), cabria en GPU de consumo, pero no hay datos verificados en la ficha.
- Opciones de despliegue: `transformers` (libreria declarada) y endpoints compatibles (`endpoints_compatible`). Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision GSM8K (id) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r8 | Base 2B + adaptador LoRA (no verificado) | No disponible (entrenamiento a 3072) | 0,6823 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | 0,6619 | No disponible en esta ficha | Hugging Face |
| Otros checkpoints de la serie s01c | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion con datos verificados es frente al modelo base Qwen/Qwen3.5-2B. No se dispone de informacion sobre alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la model card indica explicitamente "Research artifact; see the study reports for scope", por lo que no esta pensado como producto listo para produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o de tasas de alucinacion; el modelo es un ajuste DPO sobre un modelo de 2B, con la precision aritmetica limitada a 0,6823 en indonesio.
- Cobertura de datos reducida: el entrenamiento usa 388 filas con cobertura 0,388, lo que limita la generalizacion fuera de la distribucion de GSM8K en indonesio.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: el idioma objetivo es el indonesio; el contexto maximo de entrenamiento fue de 3072 tokens y no se documenta la ventana efectiva de inferencia.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- Caveat de despliegue: es un adaptador LoRA, no un modelo autonomo; requiere cargar el modelo base Qwen/Qwen3.5-2B y aplicar el adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r8
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Datos de evaluacion en indonesio: `sanggusti/gsm8k-id@4123fdb5`
- Datos de evaluacion en ingles: `sanggusti/gsm8k-en@7b1298ef`
