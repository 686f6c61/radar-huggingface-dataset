# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r8

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r8` es un checkpoint de ajuste fino por preferencias derivado de `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como artefacto de investigacion. El entrenamiento aplica el metodo DiscOpop, que combina una perdida DPO con una perdida SFT sobre la respuesta elegida, sobre el conjunto de datos `sanggusti/gsm8k-id-rft-pairs` (388 filas) en indonesio (`id`), dentro de la serie de experimentos `s01c_language_medium` con semilla 88.

El objetivo declarado es el ajuste nativo por preferencias en un escenario de bajos recursos linguisticos: mejorar el rendimiento aritmetico en indonesio manteniendo la competencia en ingles. Segun la evaluacion del autor con el scorer `numeric_match_locale`, el checkpoint obtiene 0,6710 de exactitud en indonesio (frente a 0,6619 del modelo base, +0,91 puntos) y 0,7938 en ingles (frente a 0,7908, +0,30 puntos), con 1319 ejemplos por condicion.

Se trata de un adaptador LoRA de rango 16 sobre modulos lineales, no de un modelo preentrenado desde cero. Su relevancia es metodologica: documenta de forma reproducible hiperparametros, revisiones de dataset y evaluacion con intervalos de Wilson, lo que permite auditar el efecto del ajuste de preferencias sobre un modelo pequeno de 2B en una lengua de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto (familia Qwen3.5, tag `qwen3_5_text`); adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (el modelo base es `Qwen/Qwen3.5-2B`; el recuento del checkpoint no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Indonesio (`id`) como idioma de entrenamiento; ingles evaluado como regresion. El modelo base tiene cobertura multilingue no detallada |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B` y aplica un adaptador LoRA con `lora_r=16`, `lora_alpha=32` y `lora_dropout=0.05` sobre todos los modulos lineales (`all-linear`), incluyendo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones de estado `in_proj_qkv`, `in_proj_z`, `in_proj_a` e `in_proj_b`, lo que indica que el modelo base incorpora componentes de tipo SSM o hibridos ademas de atencion estandar.

El metodo de entrenamiento es DiscOpop, definido en la model card como DPO mas perdida SFT sobre la respuesta elegida, con pesos `[1.0, 1.0]` y `beta=0.1`, `discopop_tau=0.05`. El entrenamiento usa `learning_rate=5e-06`, `batch_size=4` con `gradient_accumulation_steps=4` (`per_device_batch_size=1`), 3 epocas, scheduler coseno con `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, `train_on_inputs=True` y `truncation_mode=keep_end`. Los datos provienen de `sanggusti/gsm8k-id-rft-pairs` en la revision `8452b953798faa5f9a3fcbc00afdb335d270a1b3`, con 388 filas y cobertura 0,388. No se documenta el numero de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto conversacional en indonesio, con soporte de conversaciones multi-turno segun el tag `conversational`.
- Razonamiento aritmetico de tipo GSM8K: el ajuste se orienta explicitamente a problemas verbales de matematicas en indonesio.
- Capacidad de regresion en ingles: la evaluacion reporta 0,7938 de exactitud en `gsm8k-en`, por lo que conserva competencia en ingles tras el ajuste.
- Ajuste por preferencias: el checkpoint esta optimizado para alinear respuestas con pares de preferencia, no solo para imitacion supervisada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles mas alla de indonesio e ingles.
- Modo de razonamiento explicito (thinking), vision o audio: no disponible.

## Casos de uso

- Evaluacion de metodos de preferencia en lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible frente al modelo base en `gsm8k-id`, con delta medido y intervalos de Wilson, para estudiar si DPO+SFT mejora el rendimiento aritmetico sin degradar el ingles.
- Investigacion sobre ajuste eficiente con LoRA: al publicarse hiperparametros completos (`lora_r`, modulos objetivo, scheduler, semilla), permite replicar el experimento y aislar el efecto de cada decision de entrenamiento en un modelo de 2B.
- Generacion de respuestas a problemas matematicos escolares en indonesio: el modelo puede resolver problemas verbales de aritmetica en ese idioma con una exactitud del 67,1 % en el split de evaluacion, util para prototipos de tutoria o generacion de ejercicios.
- Filtrado y puntuacion de respuestas candidatas: al estar ajustado con pares de preferencia, puede usarse como modelo de referencia para ordenar o descartar respuestas generadas por otros modelos en indonesio.
- Banco de pruebas de regresion multilingue: la doble evaluacion en `id` y `en` permite usarlo como caso de estudio de olvido catastrofico al ajustar en un idioma minoritario.
- Prototipos de generacion conversacional en indonesio: el tag `conversational` y la libreria `transformers` permiten desplegarlo con la API estandar para pruebas de dialogo de bajo coste computacional.

## Benchmarks y rendimiento

Evaluacion del autor con scorer `numeric_match_locale`, temperatura de decodificacion 0,0 y `max_tokens=2048`. Los intervalos son Wilson al 95 %; la referencia base es el modelo base fijado y evaluado en el mismo split.

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DiscOpop | 0,7938 [0,771; 0,815] | 1319 | 0,7908 | +0,30 | `sanggusti/gsm8k-en@675872dd` |
| id | Checkpoint DiscOpop nativo | 0,6710 [0,645; 0,696] | 1319 | 0,6619 | +0,91 | `sanggusti/gsm8k-id@4123fdb5` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El modelo base es de 2B parametros y el repositorio ocupa 3,9 GB, pero el recuento de parametros del checkpoint no esta verificado y no se deben inferir tamanos de pesos ni VRAM a partir de el.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; no se publican requisitos ni mediciones.
- Opciones de despliegue: la model card declara `library_name: transformers` y el tag `endpoints_compatible`, por lo que el despliegue esperado es via `transformers` o endpoints compatibles. No se documentan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en `gsm8k-id` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r8` | Base 2B + adaptador LoRA (total no verificado) | No disponible (entrenado con `max_length` 3072) | 0,6710 [0,645; 0,696] | MIT | Hugging Face, 99 descargas, 0 likes |
| `Qwen/Qwen3.5-2B` (modelo base) | 2B (segun el identificador) | No disponible en la informacion proporcionada | 0,6619 | No disponible en la informacion proporcionada | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base frente al checkpoint ajustado.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como `Research artifact` y remite a los informes del estudio para conocer su alcance; no esta validado para produccion.
- Riesgo de alucinacion: no se documenta evaluacion de fidelidad ni de tasas de alucinacion; el ajuste sobre 388 filas es pequeno y puede sobreajustar al formato del dataset.
- Cobertura de idiomas: el entrenamiento se realiza solo en indonesio (`id`); el ingles se evalua unicamente como regresion. No hay datos de otros idiomas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` puede tener condiciones propias que deben verificarse por separado.
- Caveats de produccion: el checkpoint es un adaptador LoRA y requiere cargar el modelo base; no se publican cuantizaciones, requisitos de hardware ni mediciones de latencia.
- Tamano del dataset de entrenamiento reducido (388 filas, cobertura 0,388) y evaluacion con un unico scorer (`numeric_match_locale`), lo que limita la generalizacion de las conclusiones.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluacion en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
