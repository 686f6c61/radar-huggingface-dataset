# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r8

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r8` es un checkpoint de ajuste fino por preferencias publicado en Hugging Face por el usuario `sanggusti`, derivado del modelo base `Qwen/Qwen3.5-2B`. Se ha entrenado con KTO (Kahneman-Tversky Optimisation) mediante adaptadores LoRA sobre pares de preferencias del dataset `sanggusti/gsm8k-id-rft-pairs` (388 filas), dentro de un estudio de ajuste fino por preferencias en lengua nativa para indonesio (`id`). El checkpoint forma parte de la serie `s01c_language_medium` con semilla 88.

El proposito del modelo es de investigacion: medir el efecto de KTO en un modelo de 2B sobre tareas de razonamiento aritmetico (GSM8K) en indonesio, evaluando tambien la regresion en ingles. Segun la model card, la evaluacion principal usa el scorer `numeric_match_locale` sobre 1319 ejemplos: 0,6603 de exactitud en indonesio (delta -0,15 puntos frente al base) y 0,7991 en ingles (delta +0,83 puntos). Es, por tanto, un artefacto experimental con impacto minimo o nulo en la tarea objetivo y una leve mejora en la tarea de regresion.

Su relevancia es limitada pero concreta: documenta de forma reproducible un pipeline de KTO con LoRA sobre un modelo de 2B para un idioma de bajos recursos, incluyendo hiperparametros, revisiones de dataset fijadas y exportaciones de evaluacion. No obstante, el numero de descargas (78) y de likes (0) indica que no es un modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`) con adaptadores LoRA fusionados o anexados; no disponible el detalle exacto de capas y dimensiones |
| Parametros totales | El modelo base es Qwen/Qwen3.5-2B (aproximadamente 2.000 millones); el recuento de parametros del checkpoint no esta verificado y no se infiere del tamano del repo (3,9 GB) |
| Parametros activos | No aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada; el entrenamiento uso `max_length` de 3072 |
| Tipos de cuantizacion | No disponible (el repo contiene pesos en safetensors; no se listan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Tag de modelo card: `id` (indonesio). No se declaran otros idiomas oficialmente, aunque se evalua regresion en ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un transformer decoder-only de la familia Qwen3.5 orientado a generacion de texto. Sobre el modelo base se aplico un ajuste LoRA con `lora_r` = 16, `lora_alpha` = 32, `lora_dropout` = 0,05 y modulos lineales completos (`gate_proj`, `up_proj`, `down_proj`, `q_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z` y `out_proj`), lo que indica que el modelo base incorpora proyecciones de atencion de tipo lineal o hibrida con estado (`in_proj_*`), aunque la informacion disponible no detalla el mecanismo.

El entrenamiento usa KTO como funcion de perdida (`loss_type` = `kto`, `beta` = 0,1) sobre el dataset `sanggusti/gsm8k-id-rft-pairs` (revision `8452b953...`, 388 filas, cobertura 0,388). Hiperparametros: `learning_rate` = 5e-06, `batch_size` = 4 con `per_device_batch_size` = 2 y `gradient_accumulation_steps` = 2, 3 epocas, `lr_scheduler_type` = cosine con `scheduler_num_cycles` = 0,5, `warmup_ratio` = 0,03, `weight_decay` = 0,0, `max_grad_norm` = 1,0, `max_length` = 3072, `train_on_inputs` = True. Semilla 88. La configuracion de la serie es `configs/series/s01c_language_medium.yaml`.

## Capacidades

- Generacion de texto conversacional en indonesio y, de forma indirecta, en ingles (se evalua regresion en ingles con 0,7991 de exactitud en GSM8K-en).
- Razonamiento aritmetico de varios pasos orientado a problemas tipo GSM8K, evaluado con `numeric_match_locale`.
- Ajuste por preferencias: el checkpoint incorpora senal KTO sobre pares de respuesta, orientada a alinear la salida con preferencias humanas en el idioma objetivo.
- Formato de chat conversacional (tag `conversational` en la model card).
- Compatibilidad con endpoints (`endpoints_compatible`), es decir, puede servirse a traves de la infraestructura de confusion de Hugging Face.
- No disponible: soporte de tool calling, function calling, capacidades de agente, vision, audio o modo de razonamiento extendido (etiquetas think) en la informacion proporcionada.

## Casos de uso

- Evaluacion de metodos de preferencia en LLM: el checkpoint sirve como referencia reproducible para comparar KTO frente a DPO u otras tecnicas sobre un modelo de 2B en un idioma de bajos recursos, usando el split de evaluacion `sanggusti/gsm8k-id@4123fdb5`.
- Investigacion sobre regresion multilingue: al incluir una evaluacion de regresion en ingles (`sanggusti/gsm8k-en@675872dd`) con delta +0,83 puntos, permite medir si el ajuste en indonesio degrada o mejora el rendimiento en ingles.
- Reproduccion de experimentos: los hiperparametros, revisiones de dataset y semilla estan documentados, de modo que un equipo de investigacion puede reentrenar el checkpoint y verificar los numeros publicados.
- Prototipado de asistentes de resolucion de problemas aritmeticos en indonesio: con 0,6603 de exactitud en GSM8K-id sobre 1319 ejemplos, el modelo es util para demos locales y pruebas de concepto de tutoria matematica en ese idioma, no para uso en produccion sin validacion adicional.
- Generacion de datos sinteticos para investigacion: un checkpoint ajustado con KTO puede emplearse para producir respuestas candidatas en indonesio que despues se filtran manualmente o con un scorer numerico, como paso previo a la construccion de nuevos pares de preferencias.
- Servicio de bajo coste en entornos con recursos limitados: al derivar de un modelo de 2B, puede desplegarse en una unica GPU de consumo para tareas de generacion de texto en indonesio con fines de investigacion o evaluacion interna.
- Comparativa de series experimentales: sirve como punto de control (semilla 88) dentro de la serie `s01c_language_medium` para analizar varianza entre semillas y configuraciones.

## Benchmarks y rendimiento

Evaluacion publicada en la model card. Scorer `numeric_match_locale`, temperatura de decodificacion 0,0, `max_tokens` = 2048. Intervalos de confianza de Wilson al 95 %. El delta se mide en puntos de exactitud respecto al base fijado evaluado en el mismo split.

| Evaluacion | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0,7991 [0,777; 0,820] | 1319 | 0,7908 | +0,83 | `sanggusti/gsm8k-en@675872dd` |
| id | Checkpoint KTO nativo | 0,6603 [0,634; 0,685] | 1319 | 0,6619 | -0,15 | `sanggusti/gsm8k-id@4123fdb5` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para un modelo base de 2B en precision completa (fp16/bf16) se situa en torno a 4-5 GB de pesos mas la cache KV; en cuantizacion de 8 bits, aproximadamente 2-3 GB, y en 4 bits, en torno a 1,5-2 GB. El tamano del repo es de 3,9 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16 (RTX 3060 12 GB, RTX 4070, RTX 4090); para lotes grandes o contexto largo, A100 o H100. En cuantizacion 4/8 bits cabe en GPUs de 8 GB o menos.
- Cabe en GPU de consumo: si, presumiblemente en tarjetas con 8 GB o mas en cuantizacion, y en 12-16 GB en fp16; no se proporcionan mediciones verificadas en la informacion disponible.
- Opciones de despliegue: `transformers` (libreria declarada en la model card); por el formato safetensors y la compatibilidad de endpoints, tambien es desplegable mediante vLLM o TGI, aunque la informacion disponible no confirma configuraciones probadas. No se declaran pesos GGUF para llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (`sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r8`) | Base 2B (recuento no verificado) | No disponible (entrenamiento con max_length 3072) | MIT | Hugging Face, 78 descargas | GSM8K-id 0,6603; GSM8K-en 0,7991 |
| `Qwen/Qwen3.5-2B` (base) | ~2B | No disponible | Segun Qwen (no disponible en la informacion) | Hugging Face | Base de referencia: GSM8K-id 0,6619; GSM8K-en 0,7908 |
| Otros checkpoints de la serie `s01c_language_medium` | ~2B | No disponible | MIT | No disponible | No se detallan en la informacion disponible |
| Modelos de 2B ajustados con DPO en indonesio | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara explicitamente ("Research artifact; see the study reports for scope"). No es un modelo apto para produccion sin validacion adicional.
- El ajuste KTO no mejora la tarea objetivo: en indonesio se observa un delta de -0,15 puntos, con intervalos de confianza que se solapan con los del base (0,6603 frente a 0,6619). La mejora en ingles (+0,83 puntos) tambien cabe dentro del solapamiento de intervalos.
- Numero de ejemplos de entrenamiento muy reducido: 388 filas de `gsm8k-id-rft-pairs` con `n_epochs` = 3, lo que aumenta el riesgo de sobreajuste y de alta varianza frente a la eleccion de semilla.
- Riesgo de alucinacion: como modelo de generacion de texto de 2B sin mecanismos de verificacion, puede producir razonamientos plausibles con respuestas numericas incorrectas; la exactitud en GSM8K-id (0,6603) implica que aproximadamente uno de cada tres problemas se resuelve mal.
- Sesgos conocidos: no se documentan analisis de sesgo en la informacion disponible.
- Limitaciones de idioma: el modelo declara solo `id`; su comportamiento en castellano u otros idiomas no esta evaluado ni soportado oficialmente.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial; no obstante, el modelo base `Qwen/Qwen3.5-2B` puede tener condiciones propias que deben verificarse antes de su uso comercial.
- Modulos LoRA: el checkpoint se entreno con adaptadores sobre modulos lineales concretos; no se especifica en la informacion disponible si los adaptadores estan fusionados en los pesos safetensors o se cargan por separado.
- No se documentan pruebas de despliegue en llama.cpp, Ollama, vLLM ni TGI, ni cuantizaciones publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluacion en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
