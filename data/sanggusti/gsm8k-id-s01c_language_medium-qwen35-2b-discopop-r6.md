# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r6

## Resumen

Checkpoint de ajuste fino por preferencias desarrollado por el usuario sanggusti sobre el modelo base Qwen/Qwen3.5-2B. Se trata de un adaptador LoRA entrenado con el metodo DiscOpop (una combinacion de DPO y perdida SFT sobre la respuesta elegida) dentro de un estudio de ajuste fino con preferencias nativas para lenguas de bajos recursos, en concreto indonesio (codigo `id`). El objetivo del experimento es mejorar el rendimiento del modelo base en tareas de razonamiento matematico en indonesio, usando el conjunto de datos `sanggusti/gsm8k-id-rft-pairs` (388 filas, subconjunto de GSM8K traducido al indonesio).

El modelo tiene 2.000 millones de parametros (heredados del base Qwen3.5-2B), un contexto de hasta 3.072 tokens durante el entrenamiento y se distribuye en formato safetensors compatible con transformers. Es un artefacto de investigacion, no un modelo listo para produccion: los resultados de evaluacion muestran que el ajuste no mejora al base (incluso lo empeora ligeramente en indonesio, con un delta de -1,36 puntos, y en ingles con -0,08 puntos).

Su relevancia radica en documentar de forma reproducible (revisiones fijadas de datasets, hiperparametros completos, intervalos de confianza Wilson) un caso negativo de ajuste fino por preferencias en un idioma de bajos recursos, lo que resulta util para investigadores que quieran entender cuando el DPO/LoRA no aporta ganancias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-2B; detalles internos no disponibles en la model card) |
| Parametros totales | 2.000 millones (modelo base Qwen3.5-2B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 3.072 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | No disponible (solo safetensors en el repo) |
| Idiomas soportados | Indonesio (`id`) como idioma de entrenamiento; ingles evaluado como regresion |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |
| Tamano del repo | 3,9 GB |
| Metodo de ajuste | LoRA (r=16, alpha=32, dropout=0.05, all-linear) + DiscOpop (DPO + SFT) |
| Dataset de entrenamiento | `sanggusti/gsm8k-id-rft-pairs` (388 filas, revision 8452b953) |
| Semilla | 66 |
| Epocas | 3 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de 2.000 millones de parametros. Sobre el se aplica un adaptador LoRA con rango 16, alpha 32 y dropout 0,05, con modulos entrenables de tipo all-linear que incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones especificas del bloque de atencion del base (`in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`).

El metodo de entrenamiento es DiscOpop, que combina una perdida DPO (con beta=0,1 y tau=0,05) y una perdida SFT sobre la respuesta elegida, ambas con peso 1,0. Se entrenan 3 epocas con batch efectivo de 4 (batch 4 x acumulacion de gradiente 4, batch por dispositivo 1), learning rate 5e-06, scheduler coseno con 0,5 ciclos, warmup del 3 %, weight decay 0,0 y max_grad_norm 1,0. La longitud maxima de secuencia es 3.072 tokens, con truncamiento `keep_end` y `train_on_inputs=True`. El dataset contiene 388 pares de preferencia derivados de GSM8K en indonesio.

## Capacidades

- Generacion de texto conversacional en indonesio e ingles (heredadas del base).
- Razonamiento matematico de nivel escolar (GSM8K), aunque el ajuste no mejora el rendimiento del base.
- Ajuste fino por preferencias documentado y reproducible.
- Soporte de tool calling / function calling: no disponible en la model card (depende del base Qwen3.5-2B).
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card.
- Capacidades multilingues: limitadas al indonesio y al ingles evaluado.
- Capacidades especiales (vision, audio, modo thinking): no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre ajuste fino por preferencias en lenguas de bajos recursos: el checkpoint sirve como referencia reproducible (con revisiones de dataset e hiperparametros fijados) para comparar el efecto de DiscOpop frente a DPO puro o SFT en indonesio.
- Estudio de regresion multilingue: permite medir cuanto degrada un ajuste en `id` el rendimiento en ingles (delta de -0,08 puntos en GSM8K-en), util para disenar estrategias de entrenamiento que preserven capacidades del base.
- Reproduccion de experimentos academicos: los datos de linaje (`configs/series/s01c_language_medium.yaml`, `data/dataset_revisions.json`, `logs/<series>/...`) permiten replicar el entrenamiento y la evaluacion con el scorer `numeric_match_locale`.
- Analisis de metodos de alineacion: comparar DiscOpop (DPO + SFT sobre la respuesta elegida) con otras variantes de preferencia en un modelo de 2B, usando los intervalos de confianza Wilson publicados.
- Evaluacion de pipelines LoRA: el adaptador demuestra el uso de `all-linear` con modulos especificos de Qwen3.5, util como plantilla para otros ajustes sobre el mismo base.
- Docencia y formacion: ejemplo claro de caso negativo de ajuste fino (el checkpoint no supera al base), valioso para ensenar a interpretar deltas y intervalos de confianza en evaluaciones.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura 0,0, max tokens 2048. Intervalos de confianza Wilson al 95 %. La referencia base es el modelo Qwen/Qwen3.5-2B evaluado en el mismo split.

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DiscOpop | 0,7900 [0,767; 0,811] | 1319 | 0,7908 | -0,08 |
| id | Checkpoint DiscOpop nativo | 0,6482 [0,622; 0,674] | 1319 | 0,6619 | -1,36 |

El checkpoint no mejora al base en ninguna de las dos condiciones evaluadas; en indonesio el delta es de -1,36 puntos porcentuales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El repo pesa 3,9 GB en safetensors; el tamano de pesos no debe inferirse del recuento de parametros sin verificar.
- GPU recomendadas: no disponible. Para un modelo de 2B, cabria esperar GPU consumer (por ejemplo RTX 3090/4090) en cuantizaciones bajas, pero no hay datos confirmados en la informacion proporcionada.
- Cabe en GPU consumer: no disponible (no se especifica cuantizacion ni requisitos).
- Opciones de despliegue: transformers (libreria declarada en la model card); vLLM, llama.cpp, Ollama o TGI no estan documentados para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K-en | GSM8K-id | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r6 | 2B | 3.072 (entrenamiento) | 0,7900 | 0,6482 | MIT | Hugging Face (122 descargas) |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | 0,7908 | 0,6619 | No disponible | Hugging Face |
| Otras variantes del estudio s01c_language_medium | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

El unico comparable con datos en la informacion proporcionada es el modelo base Qwen/Qwen3.5-2B, que supera ligeramente al checkpoint en ambas evaluaciones. No se dispone de datos de otros modelos de la misma categoria en la informacion suministrada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal ("Research artifact; see the study reports for scope").
- El ajuste empeora al modelo base: delta de -1,36 puntos en GSM8K-id y -0,08 puntos en GSM8K-en.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no documentado; al ser un modelo de 2B ajustado con datos limitados (388 filas), el riesgo en dominios fuera de GSM8K es previsiblemente alto.
- Limitaciones de contexto: max_length de entrenamiento de 3.072 tokens; no se especifica la longitud de contexto nativa del base.
- Restricciones de licencia: MIT, permite uso comercial sin restricciones explicitas adicionales en la model card.
- Caveats para produccion: no se documentan cuantizaciones, requisitos de hardware ni pruebas de despliegue; no se recomienda su uso en produccion sin evaluacion adicional.
- Idioma: solo se ha entrenado y evaluado en indonesio e ingles; el comportamiento en otros idiomas no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluacion en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Repositorio de configuracion del estudio: no disponible como enlace directo en la informacion proporcionada (referencias `configs/series/s01c_language_medium.yaml`, `docs/experiments.md` seccion 3).
