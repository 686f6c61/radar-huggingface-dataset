# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r4

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r4` es un checkpoint de ajuste fino mediante LoRA sobre Qwen/Qwen3.5-2B, publicado por el usuario sanggusti como parte de un estudio de "preference tuning" nativo (`s01c_language_medium`, semilla 44). El modelo esta especializado en resolver problemas aritmeticos de tipo GSM8K en indonesio (`id`) y se entrena sobre el conjunto `sanggusti/gsm8k-id-rft` (807 filas), con evaluacion cruzada en varias lenguas de Indonesia (ban, bjn, jv, min, su) y control de olvido en ingles.

El objetivo del experimento es medir si un ajuste LoRA ligero en una lengua de bajos recursos mejora el rendimiento en idioma nativo y transfiere parcialmente a lenguas hermanas, sin degradar el ingles. La relevancia actual reside en que cuantifica el efecto de este ajuste con intervalos de confianza Wilson del 95% sobre 1.319 ejemplos por condicion, un detalle metodologico poco frecuente en checkpoints de investigacion.

El artefacto es de caracter academico y de investigacion: el repo ocupa 3,9 GB, declara licencia MIT y se distribuye en formato transformers (safetensors), con 105 descargas en Hugging Face en el momento de la consulta. No hay informacion publicada en la ficha sobre la arquitectura interna, la longitud de contexto nativa ni el proceso de entrenamiento de la base Qwen/Qwen3.5-2B, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen/Qwen3.5-2B (tipo `qwen3_5_text` en los tags de Hugging Face); arquitectura detallada no disponible |
| Parametros totales | No disponible (solo se conoce el modelo base Qwen/Qwen3.5-2B; el recuento de parametros del checkpoint no esta verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se publican versiones GGUF, AWQ ni GPTQ en la informacion facilitada) |
| Idiomas soportados | Indonesio (`id`) como idioma de entrenamiento; evaluado tambien en ban, bjn, jv, min, su y en ingles como control de olvido |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |
| Modelo base | Qwen/Qwen3.5-2B |
| Metodo de ajuste | LoRA (RFT-SFT), r=16, alpha=32, dropout=0,05, modulos lineales seleccionados (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj, in_proj_qkv, in_proj_z, in_proj_a, in_proj_b, out_proj) |
| Dataset de entrenamiento | sanggusti/gsm8k-id-rft, revision d5054faddb3ab733e15efc48a6542b4ed86cec1a, 807 filas, cobertura 0,807 |
| Semilla | 44 |
| Tamano del repo | 3,9 GB |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA (o un checkpoint derivado de LoRA) entrenado sobre Qwen/Qwen3.5-2B. La configuracion de entrenamiento registrada es `batch_size=4`, `learning_rate=2e-4`, `lora_r=16`, `lora_alpha=32`, `lora_dropout=0,05`, `lr_scheduler_type=cosine`, `scheduler_num_cycles=0,5`, `warmup_ratio=0,03`, `max_grad_norm=1,0`, `weight_decay=0,0`, `train_on_inputs=True` y 3 epocas. Los modulos objetivo cubren tanto las proyecciones de atencion y MLP estandar (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj, out_proj) como las proyecciones `in_proj_*` que Qwen3.5 incorpora en su capa de estado, lo que sugiere un bloque hibrido o con componentes recurrentes.

El entrenamiento se realizo en una sola lengua (`id`) sobre 807 filas del dataset GSM8K traducido y filtrado. No se especifica en la informacion disponible el numero total de tokens vistos, la composicion linguistica exacta del corpus preentrenado, ni si hubo etapas de RLHF o DPO adicionales; el nombre del metodo, RFT-SFT (rejection fine-tuning con SFT), implica generacion de candidatos y filtrado por recompensa antes del ajuste supervisado, pero no se detallan los detalles del pipeline de filtrado. La ficha no declara innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en indonesio con foco en resolucion de problemas aritmeticos y matematicos de estilo GSM8K.
- Razonamiento paso a paso (chain-of-thought) en lengua indigena; el entrenamiento usa `train_on_inputs=True`, por lo que el formato de respuesta espera incluir el enunciado.
- Evaluacion con decodificacion greedy (`temperature=0.0`, `max_tokens=2048`).
- Transferencia parcial de capacidades a lenguas de Indonesia relacionadas: ban, bjn, jv, min y su muestran mejoras consistentes frente a la base.
- Preservacion del ingles como control de olvido: la precision en `en` mejora ligeramente (+1,52 puntos) respecto a la base evaluada en el mismo split.
- No se documentan capacidades de tool calling, uso de agentes multi-paso, vision, audio ni otras modalidades en la informacion disponible.
- No se documenta un modo "thinking" ni etiquetas think de razonamiento en la ficha.

## Casos de uso

- Tigas de investigacion sobre transferencia linguistica: el checkpoint permite reproducir el delta de precision frente a Qwen/Qwen3.5-2B en 1.319 ejemplos por lengua y comparar su efecto en lenguas de bajos recursos.
- Evaluacion de forgetting en modelos multilingues: utilizar el resultado en `en` (0,8059 frente a 0,7908 de la base) como referencia para medir si el ajuste en una lengua no dominante degrada el ingles.
- Generacion de soluciones aritmeticas en indonesio para entornos educativos personales: el modelo produce respuestas paso a paso con decodificacion greedy y ventana de 2.048 tokens de salida, suficiente para problemas de primaria de varias operaciones.
- Benchmarking interno de pipelines de ajuste LoRA: al conocer r, alpha, modulos objetivo y dataset con revision fijada, es reproducible como control negativo o positivo en experimentos de preference tuning.
- Estudio comparativo de lenguas de Indonesia: con mismas metricas (Wilson 95%, `numeric_match_locale`), sirve para cuantificar la brecha entre `id` (0,6869) y lenguas como `ban` (0,2191) o `jv` (0,2987).
- Analisis de robustez de evaluadores numericos: el scorer `numeric_match_locale` y el formato de respuesta facilitan auditar como el ajuste cambia la precision en distintos locales sin alterar el modelo base.
- Docencia sobre workflow LoRA: la ficha publica todos los hiperparametros y las revisiones de dataset, lo que lo convierte en un ejemplo didactico de un ajuste reproductible con semilla fija.

## Benchmarks y rendimiento

Metrica primaria: `numeric_match_locale`, decodificacion con temperatura 0,0 y `max_tokens=2048`. Intervalos de confianza Wilson al 95%. Cada condicion tiene n=1.319.

| Eval | Condicion | Precision | IC 95% | Base | Delta (pt) | Dataset |
|---|---|---|---|---|---|---|
| ban | Pivote indonesio (entrenado en id) | 0,2191 | [0,198; 0,242] | 0,1827 | +3,64 | sanggusti/gsm8k-ban@cfd6043c |
| bjn | Pivote indonesio (entrenado en id) | 0,3912 | [0,365; 0,418] | 0,3450 | +4,62 | sanggusti/gsm8k-bjn@87328ed9 |
| en | Regresion en ingles (control de olvido) | 0,8059 | [0,784; 0,826] | 0,7908 | +1,52 | sanggusti/gsm8k-en@675872dd |
| id | Nativo (entrenamiento y evaluacion en id) | 0,6869 | [0,661; 0,711] | 0,6619 | +2,50 | sanggusti/gsm8k-id@4123fdb5 |
| id (pro1) | Nativo en la reinstanciacion pro1 | 0,6603 | [0,634; 0,685] | 0,6096 | +5,08 | sanggusti/gsm8k-id-pro1@a7e7dae6 |
| jv | Pivote indonesio (entrenado en id) | 0,2987 | [0,275; 0,324] | 0,2350 | +6,37 | sanggusti/gsm8k-jv@2b92d78b |
| min | Pivote indonesio (entrenado en id) | 0,2911 | [0,267; 0,316] | 0,2775 | +1,36 | sanggusti/gsm8k-min@d468efb6 |
| su | Pivote indonesio (entrenado en id) | 0,3177 | [0,293; 0,343] | 0,2441 | +7,35 | sanggusti/gsm8k-su@f1708e79 |

No se publican resultados de MMLU, HumanEval, GSM8K en formato estandar ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El tamano del repo es de 3,9 GB, lo que sugiere pesos en safetensors no cuantizados; no se debe inferir la VRAM exacta a partir de este dato.
- GPU recomendadas: no disponibles en la informacion proporcionada. La ficha no indica A100, H100, RTX 4090 ni otros modelos.
- Compatibilidad con GPU de consumo: no confirmada; el modelo base de 2B es habitualmente ejecutable en GPU de 8-16 GB, pero el autor no publica este dato.
- Opciones de despliegue: la libreria declarada es transformers. No se facilitan pesos GGUF ni cuantizaciones AWQ/GPTQ, por lo que no se puede confirmar compatibilidad con llama.cpp, Ollama o TGI. Los tags incluyen `endpoints_compatible`.
- Latencia y throughput: no disponibles; la unica referencia es la configuracion de evaluacion (`temperature=0.0`, `max_tokens=2048`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K-id | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r4 | Base Qwen/Qwen3.5-2B; adaptador LoRA | No disponible | 0,6869 (id); 0,8059 (en) | MIT | Hugging Face (105 descargas) |
| Qwen/Qwen3.5-2B (base) | 2B (segun nomenclatura del modelo base) | No disponible | 0,6619 (id); 0,7908 (en) | No verificada en el contexto | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32K (segun documentacion publica de Qwen, no verificada en esta ficha) | No disponible | Apache 2.0 (segun documentacion publica, no verificada) | Hugging Face |
| Otros adaptadores LoRA de la serie s01c_language_medium | Base Qwen/Qwen3.5-2B | No disponible | No disponibles | MIT (previsiblemente) | No disponibles en la informacion facilitada |

La comparativa con modelos externos a la familia Qwen no esta basada en datos publicados en la informacion disponible; las filas de Qwen2.5-1.5B-Instruct se incluyen como referencia general y sus datos deben verificarse externamente.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor lo etiqueta explicitamente como "research artifact" y remite a los informes del estudio para conocer su alcance; no esta validado para uso en produccion.
- Precisión baja fuera del indonesio nativo: en ban (0,2191), jv (0,2987), min (0,2911) y su (0,3177) la tasa de acierto es muy inferior a la del idioma de entrenamiento (0,6869).
- No se documentan sesgos de generacion ni analisis de toxicidad; al ser un adaptador sobre un modelo base no auditado, se hereda cualquier sesgo de este.
- Riesgo de alucinacion en problemas matematicos: el 11-30% de precisión en lenguas regionales implica respuestas incorrectas con formato plausible; no hay verificador externo.
- Restriccion de licencia: MIT declarada en la ficha, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia; el usuario debe verificar la compatibilidad antes de un uso comercial.
- No se publican datos sobre la longitud de contexto, lo que impide planificar entradas largas con seguridad.
- El tag `endpoints_compatible` no garantiza que los endpoints gestionados acepten el adaptador sin el modelo base.
- No hay version cuantizada oficial (GGUF, AWQ, GPTQ) en la informacion disponible.
- Se recomienda decodificacion greedy (`temperature=0.0`) para reproducir los resultados; con otras temperaturas los numeros publicados no son aplicables.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Dataset de evaluacion id: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Datasets de evaluacion por lengua: sanggusti/gsm8k-ban, sanggusti/gsm8k-bjn, sanggusti/gsm8k-en, sanggusti/gsm8k-jv, sanggusti/gsm8k-min, sanggusti/gsm8k-su, sanggusti/gsm8k-id-pro1 (todos bajo https://huggingface.co/datasets/)
- Referencias internas del autor citadas en la ficha: `configs/series/s01c_language_medium.yaml`, `data/dataset_revisions.json`, `docs/experiments.md` (seccion 3), `logs/<series>/<benchmark>/<lang>/<condition>/`. No se han facilitado URLs directas adicionales.
