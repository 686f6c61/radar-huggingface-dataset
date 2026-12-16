# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r3

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r3` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoid) derivado del modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario `sanggusti` como artefacto de investigacion dentro de un estudio de ajuste nativo de preferencias orientado a idiomas de bajos recursos, en concreto indonesio (`id`). El objetivo declarado es mejorar el razonamiento aritmetico en indonesio sobre el conjunto GSM8K traducido, sin degradar el rendimiento en ingles.

El ajuste se realizo con LoRA (r=16, alpha=32, modulos lineales) sobre un unico conjunto de pares de preferencia de 388 filas (`sanggusti/gsm8k-id-rft-pairs`), con 3 epocas, tasa de aprendizaje 5e-6 y longitud maxima de 3072 tokens. El checkpoint reporta una mejora de +2,58 puntos de precision en indonesio (de 0,6619 a 0,6876) y de +1,29 puntos en ingles (de 0,7908 a 0,8036) frente al base evaluado en el mismo split.

Su relevancia es acotada: se trata de un artefacto de investigacion con 69 descargas y sin likes, cuyo interes principal es documentar la metodologia del estudio (configuracion de serie, pines de revision de datos y ledger de experimentos) mas que ofrecer un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (familia `qwen3_5_text`, transformer con atencion; detalles internos no disponibles) |
| Parametros totales | No disponible (el recuento del Hub no esta verificado y no debe inferirse del tamano del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la longitud maxima de entrenamiento fue 3072 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | Indonesio (`id`) declarado en la model card; el base Qwen3.5-2B es multilingue, pero no se detalla la cobertura |
| Licencia | MIT (segun la model card; el campo de licencia del Hub figura como no disponible) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,9 GB |
| Libreria | transformers |
| Metodo de ajuste | DPO con perdida sigmoid, LoRA (r=16, alpha=32, dropout 0,05, all-linear) |
| Modelo base | `Qwen/Qwen3.5-2B` |
| Dataset de entrenamiento | `sanggusti/gsm8k-id-rft-pairs` (388 filas, revision `8452b953...`) |
| Semilla | 33 |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen3.5 etiquetada en el Hub como `qwen3_5_text`, es decir, una variante de texto. La model card no describe la arquitectura interna del base (numero de capas, tipo de atencion, dimensiones), por lo que esos datos quedan como no disponibles. El ajuste no modifica la arquitectura: se aplica un adaptador LoRA sobre todos los modulos lineales, incluidos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y los modulos de proyeccion de entrada (`in_proj_a`, `in_proj_b`, `in_proj_z`, `in_proj_qkv`), lo que sugiere la presencia de capas con proyecciones de estado o atencion lineal en el base.

El entrenamiento es un DPO puro con perdida sigmoid (`loss_types: ['sigmoid']`), beta 0,1, 3 epocas, batch efectivo de 16 (batch 4 con 4 pasos de acumulacion), programador coseno con `warmup_ratio` 0,03, `max_grad_norm` 1,0, `weight_decay` 0,0 y `truncation_mode: keep_end`. Se entrena sobre las entradas (`train_on_inputs: True`), un detalle relevante porque el calculo de la perdida incluye el prompt y no solo la respuesta. El conjunto de datos tiene solo 388 filas, por lo que el ajuste es de baja intensidad y el riesgo de sobreajuste al formato del par de preferencia es alto. No se menciona RLHF adicional, decodificacion especulativa ni otras innovaciones tecnicas.

## Capacidades

- Generacion de texto en indonesio e ingles, con foco declarado en razonamiento aritmetico de tipo GSM8K.
- Resolucion de problemas matematicos de varios pasos en indonesio, evaluada con el scorer `numeric_match_locale`.
- Razonamiento en ingles con regresion controlada: el checkpoint mantiene e incluso mejora ligeramente la precision en ingles frente al base.
- Capacidad multilingue heredada del base Qwen3.5-2B, aunque el ajuste solo se valida en `id` y `en`.
- No se documenta soporte de tool calling, function calling, uso de agentes, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.
- No se documenta soporte de contexto largo mas alla de los 3072 tokens usados en entrenamiento.

## Casos de uso

- Investigacion sobre ajuste de preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 33, configuracion `s01c_language_medium`) para medir el efecto de DPO sigmoid con LoRA sobre un base de 2B en indonesio.
- Evaluacion de regresion multilingue: util para comprobar cuanto mejora el rendimiento en indonesio sin degradar el ingles, gracias al par de evaluaciones `gsm8k-id` y `gsm8k-en` con intervalos de Wilson al 95 %.
- Prototipado de tutoria matematica en indonesio: con 0,6876 de precision en GSM8K-ID, puede usarse en demos de resolucion de problemas aritmeticos escolares, siempre con verificacion humana de las respuestas.
- Generacion de datos sinteticos de preferencia: al estar ajustado con pares de preferencia, puede emplearse para muestrear respuestas candidatas en la construccion de nuevos conjuntos DPO para indonesio.
- Linea base para ablaciones de hiperparametros: su configuracion completa (beta, lora_r, scheduler, truncation_mode) permite reproducir y variar un factor cada vez en estudios comparativos.
- Despliegue en entornos con recursos limitados: al derivar de un modelo de 2B y usar safetensors, es viable en GPU de consumo para inferencia de texto, aunque no se publican pesos cuantizados.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura de decodificacion 0,0, max tokens 2048, intervalos de Wilson al 95 %:

| Evaluacion | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8036 [0,781; 0,824] | 1319 | 0,7908 | +1,29 |
| id | Checkpoint DPO-sigmoid nativo | 0,6876 [0,662; 0,712] | 1319 | 0,6619 | +2,58 |

Datos de evaluacion: `sanggusti/gsm8k-en@7b1298ef` y `sanggusti/gsm8k-id@4123fdb5`. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parametros del Hub no esta confirmado y no debe inferirse del tamano del repo (3,9 GB, que incluye el adaptador y posiblemente artefactos de entrenamiento).
- GPU recomendadas: no disponibles en la documentacion. Por la denominacion del base (`Qwen3.5-2B`) cabria esperar viabilidad en GPU de consumo, pero es una inferencia no confirmada.
- Cabe en GPU de consumo: no confirmado.
- Opciones de despliegue: la model card declara `library_name: transformers`, por lo que la ruta soportada es Hugging Face Transformers. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, ni existen pesos GGUF publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K-ID | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r3`) | No disponible (base 2B) | No disponible (entrenado a 3072) | 0,6876 (n=1319) | MIT | Hugging Face, 69 descargas |
| `Qwen/Qwen3.5-2B` (base) | 2B (segun denominacion) | No disponible | 0,6619 (n=1319) | No disponible en esta ficha | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita al base de referencia.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo etiqueta como tal y remite a los informes del estudio para el alcance; no esta pensado para produccion.
- Conjunto de entrenamiento muy pequeno (388 filas), lo que aumenta el riesgo de sobreajuste al formato de los pares de preferencia y de generalizacion limitada fuera de GSM8K.
- Riesgo de alucinacion en razonamiento aritmetico: con 0,6876 de precision en indonesio, aproximadamente tres de cada diez respuestas evaluadas son incorrectas.
- Cobertura idiomatica restringida: solo se valida en indonesio e ingles; no hay evaluacion en castellano ni en otros idiomas.
- Contexto no documentado: no se especifica la ventana nativa del modelo ni el comportamiento mas alla de los 3072 tokens de entrenamiento.
- Licencia: la model card declara MIT, pero el campo de licencia del Hub figura como no disponible; conviene verificar la licencia del modelo base antes de uso comercial.
- Sin pesos cuantizados publicados, lo que limita el despliegue en entornos sin transformers.
- El campo de idiomas del Hub aparece como no disponible, aunque la model card declara `id`.
- `train_on_inputs: True` y `truncation_mode: keep_end` implican que el modelo fue entrenado con el prompt incluido en la perdida y truncando por el final; puede afectar a la robustez ante prompts largos.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluacion en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Resultado de busqueda web no relacionado con el modelo (blockchains modulares): https://medium.com/heimdall-research-crypto/modular-blockchains-explained-enhancing-scalability-and-revenue-models-f5529ea97042
