# sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-dpo-r2

## Resumen

`gsm8k-ban-s01c_language_medium-qwen35-2b-dpo-r2` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) publicado por el usuario sanggusti sobre el modelo base Qwen/Qwen3.5-2B. Forma parte de un estudio de "native-preference-tuning" (configuracion `s01c_language_medium`) orientado a mejorar el rendimiento en balines (`ban`), un idioma indonesio de bajos recursos, en tareas aritmeticas del tipo GSM8K.

El modelo se entrena con LoRA sobre un conjunto de 364 pares de preferencia derivados de `sanggusti/gsm8k-ban-rft-pairs` y se evalua con el scorer `numeric_match_locale` a temperatura 0.0. Segun la model card, mejora la precision en balines de 0,1827 a 0,2297 (+4,70 puntos) respecto al base, manteniendo practicamente intacto el rendimiento en ingles (0,7961 frente a 0,7908, +0,53 puntos).

Es relevante ahora porque documenta de forma reproducible una receta de alineamiento en un idioma de bajos recursos con muy pocos datos de preferencia, y porque publica intervalos de confianza (Wilson 95 %) y referencias fijadas del base, algo poco habitual en checkpoints de investigacion de este tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, etiqueta `qwen3_5_text`); adaptador LoRA sobre el base |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; el repo ocupa 3,9 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el entrenamiento uso `max_length` 3072) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | balines (`ban`); evaluado tambien en ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint se obtiene aplicando DPO con perdida sigmoide (`loss_types: ['sigmoid']`) mediante LoRA (`lora_r` 16, `lora_alpha` 32, `lora_dropout` 0,05, `lora_trainable_modules: all-linear`) sobre el modelo base Qwen/Qwen3.5-2B. Los modulos objetivo incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y los modulos `in_proj_a`, `in_proj_b`, `in_proj_z`, `in_proj_qkv` y `out_proj`, lo que sugiere componentes de proyeccion lineal propios de la arquitectura Qwen3.5.

Hiperparametros destacados: `beta` 0,1, `learning_rate` 5e-06, `batch_size` 4 con `gradient_accumulation_steps` 4 (`per_device_batch_size` 1), 3 epocas, scheduler coseno con `warmup_ratio` 0,03 y `scheduler_num_cycles` 0,5, `weight_decay` 0,0, `max_grad_norm` 1,0, `max_length` 3072, `truncation_mode: keep_end`, `train_on_inputs: True` y semilla 22.

Los datos de entrenamiento son 364 filas de `sanggusti/gsm8k-ban-rft-pairs` (revision `c8727510c990e33585e938b9f9c8461d2ec12a66`), con una cobertura de 0,364. No se documenta el numero de tokens de entrenamiento ni la composicion completa del dataset mas alla de esa referencia.

## Capacidades

- Generacion de texto conversacional en balines (`ban`), con soporte heredado del base para otros idiomas.
- Resolucion de problemas aritmeticos de estilo GSM8K en balines, evaluada con coincidencia numerica localizada (`numeric_match_locale`).
- Razonamiento numerico en ingles, con regresion minima respecto al base.
- Capacidad conversacional (tag `conversational`).
- No se documenta soporte explicito de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Evaluacion de recetas de alineamiento en idiomas de bajos recursos: sirve como punto de comparacion reproducible (mismo base, misma semilla, mismo split) para medir el efecto de DPO sigmoide con LoRA sobre balines.
- Investigacion academica sobre preference tuning: el checkpoint permite replicar el estudio `s01c_language_medium` y analizar el equilibrio entre mejora en `ban` y regresion en `en`.
- Generacion de respuestas aritmeticas en balines para prototipos educativos: el modelo puede resolver problemas sencillos de matematicas escolares en ese idioma, aunque con precision limitada (~23 %).
- Fine-tuning adicional como punto de partida: al estar en formato `transformers` y con licencia MIT, puede emplearse como base para experimentos posteriores de ajuste en idiomas indonesios.
- Analisis de sesgo linguistico y transferencia entre idiomas: comparar las salidas en `ban` e `en` ayuda a estudiar como el ajuste en un idioma de bajos recursos afecta al rendimiento multilingue.
- Validacion de pipelines de evaluacion locales: el scorer `numeric_match_locale` y los intervalos Wilson permiten montar un arnes de evaluacion reproducible para modelos de matematicas en idiomas minoritarios.

## Benchmarks y rendimiento

Datos publicados en la model card (scorer `numeric_match_locale`, temperatura 0.0, max tokens 2048, intervalos Wilson 95 %):

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| ban | checkpoint DPO sigmoide nativo | 0,2297 [0,208; 0,253] | 1319 | 0,1827 | +4,70 |
| en | regresion en ingles, checkpoint DPO | 0,7961 [0,773; 0,817] | 1319 | 0,7908 | +0,53 |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el recuento de parametros no esta confirmado. El repo ocupa 3,9 GB, lo que da una cota superior del espacio en disco.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` (libreria declarada) y endpoints compatibles (tag `endpoints_compatible`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-2B + DPO LoRA en `ban`) | no disponible (base 2B) | no disponible | MIT | Hugging Face, 30 descargas | Mejora +4,70 pp en `ban` sobre su base |
| Qwen/Qwen3.5-2B (base) | 2B (segun nombre) | no disponible | no disponible en esta ficha | Hugging Face | Referencia del estudio; 0,1827 en `ban` y 0,7908 en `en` |
| Otros checkpoints de la serie `s01c_language_medium` | no disponible | no disponible | MIT | Hugging Face (mismo autor) | No se detallan en la informacion disponible |

No se dispone de datos de benchmarks de terceros para comparar con modelos equivalentes en balines.

## Limitaciones y advertencias

- Es un artefacto de investigacion: la propia model card lo etiqueta como `research` y remite a los informes del estudio para conocer su alcance.
- Precision baja en balines: 0,2297 con intervalo [0,208; 0,253], insuficiente para uso en produccion sin validacion adicional.
- Datos de entrenamiento muy reducidos (364 filas de preferencia), lo que limita la generalizacion.
- Riesgo de alucinacion en respuestas aritmeticas y de deriva linguistica hacia el ingles u otros idiomas.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B puede tener condiciones propias que deben verificarse antes de desplegar.
- No se han publicado requisitos de hardware ni tiempos de inferencia, por lo que el despliegue requiere caracterizacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-dpo-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de preferencias: https://huggingface.co/datasets/sanggusti/gsm8k-ban-rft-pairs
- Dataset de evaluacion en balines: https://huggingface.co/datasets/sanggusti/gsm8k-ban
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
