# sanggusti/dev-gsm8k-min-dpo-sigmoid-s01a-qwen35-2b-pref-r1

## Resumen

`sanggusti/dev-gsm8k-min-dpo-sigmoid-s01a-qwen35-2b-pref-r1` es un checkpoint experimental de ajuste fino por preferencias (DPO con funcion sigmoide) sobre el modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario `sanggusti` como parte de un estudio de "native-preference-tuning" (configuracion de serie `s01a_language_medium`) orientado a lenguas de bajos recursos, en concreto el idioma min (minangkabau, codigo ISO 639-3 `min`).

El modelo resuelve un problema muy acotado: mejorar el razonamiento aritmetico de un modelo de 2B en el conjunto GSM8K traducido al minangkabau, mediante un dataset de pares de preferencia derivado de GSM8K (`sanggusti/gsm8k-min-rft-pairs`, 329 filas). Es un checkpoint de desarrollo (pilot/smoke run), no un modelo de produccion, y su relevancia es fundamentalmente metodologica: documenta una receta reproducible de ajuste por preferencias con LoRA sobre un modelo pequeno para un idioma de bajos recursos.

La informacion publicada es escasa: no se detallan parametros totales, longitud de contexto, tipos de cuantizacion ni licencia en la ficha de Hugging Face (aunque la model card declara `license: mit` en su frontmatter). El repositorio ocupa 3.9 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo `qwen3_5_text` (familia Qwen3.5, segun tags y `base_model`) |
| Parametros totales | no disponible (el nombre del run indica base de 2B; el recuento de parametros del repo no esta verificado) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | min (minangkabau) segun la model card; el resto no disponible |
| Licencia | MIT (segun frontmatter de la model card); campo de licencia de la ficha HF: no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repo | 3.9 GB |
| Pipeline | text-generation |
| Dataset de entrenamiento | `sanggusti/gsm8k-min-rft-pairs` (329 filas, revision `1294e188...`) |
| Metodo de ajuste | LoRA + DPO (funcion sigmoide, segun nombre del run) |
| Seed | 11 |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 con capas de atencion y proyecciones lineales estandar. El ajuste se realizo con LoRA (`lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`, `lora_trainable_modules=all-linear`) sobre un conjunto amplio de modulos: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y los modulos de proyeccion `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj`, lo que sugiere que el modelo base incorpora componentes de tipo SSM o hibridos en algunas capas.

El entrenamiento emplea DPO con funcion de perdida sigmoide sobre pares de preferencia generados a partir de GSM8K en minangkabau (329 filas, cobertura 0.329). Hiperparametros registrados: `batch_size=4`, `learning_rate=2e-4`, 3 epocas, scheduler coseno con `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0` y `train_on_inputs=True`. No se documenta el numero total de tokens de entrenamiento ni la composicion completa del dataset mas alla de la tabla de cobertura.

## Capacidades

- Generacion de texto en minangkabau (idioma objetivo del ajuste) y, presumiblemente, en los idiomas del modelo base (no documentado).
- Razonamiento aritmetico y resolucion de problemas de tipo GSM8K, evaluado con el scorer `numeric_match_locale`.
- Ajuste por preferencias orientado a mejorar la calidad de las respuestas en tareas de matematicas elementales.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: solo se declara `min`; el resto no disponible.

## Casos de uso

- Investigacion en ajuste por preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de partida reproducible para comparar metodos DPO (sigmoide frente a otras variantes) sobre un modelo de 2B y un dataset pequeno de 329 pares.
- Evaluacion de tecnicas LoRA sobre modelos Qwen3.5: los hiperparametros y modulos entrenados estan documentados, lo que permite replicar el run y medir el efecto de cada modulo en el rendimiento aritmetico.
- Benchmarking de GSM8K en minangkabau: util para validar pipelines de evaluacion multilingue con scorer numerico y intervalos de Wilson.
- Educacion y tutoria matematica en minangkabau: el modelo puede generar explicaciones paso a paso de problemas aritmeticos elementales, aunque con precision limitada (28,28 % en dev min).
- Generacion de datos sinteticos: puede emplearse para producir pares de preferencia adicionales en minangkabau que alimenten iteraciones posteriores del estudio.
- Pruebas de concepto de despliegue en hardware modesto: al partir de un base de 2B, es viable ejecutarlo en GPU de consumo para experimentos de investigacion, no para produccion.

## Benchmarks y rendimiento

Resultados publicados en la model card (scorer `numeric_match_locale`, temperatura 0.0, max tokens 2048, intervalos de Wilson al 95 %):

| Eval | Condicion | Accuracy | n | Base | Delta |
|---|---|---|---|---|---|
| min | dev eval (fuera de la matriz) | 0.2828 [0.259, 0.308] | 1319 | ? | ? |
| en | dev eval (fuera de la matriz) | 0.7877 [0.765, 0.809] | 1319 | ? | ? |

No se proporcionan resultados comparativos con el modelo base ni con otros modelos; los campos `Base` y `Delta` aparecen como `?` en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa para un modelo de la familia Qwen3.5-2B en fp16, se situaria en torno a 4-5 GB de VRAM, pero el dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponible. Por tamano del base (2B), cabria esperar viabilidad en GPU de consumo (RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPU de datacenter (A100, H100) para experimentos por lotes.
- Despliegue: el repo usa `transformers` y safetensors; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. Como referencias de la misma categoria (modelos pequenos ajustados para lenguas de bajos recursos), podrian considerarse otros checkpoints de la serie `s01a_language_medium` del mismo autor y el modelo base `Qwen/Qwen3.5-2B`, pero no hay datos de rendimiento comparativo en la ficha.

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): los hiperparametros mas alla del nombre del run no estan registrados en el repo, lo que limita la reproducibilidad completa.
- Precision baja en minangkabau: 28,28 % en el split dev de GSM8K-min, frente al 78,77 % en ingles; el modelo no es fiable para uso productivo en ese idioma.
- Dataset de entrenamiento muy pequeno (329 filas), lo que aumenta el riesgo de sobreajuste y de alucinacion en problemas fuera de distribucion.
- No se documentan sesgos conocidos, pero al derivar de un modelo base entrenado mayoritariamente en otros idiomas, es esperable un sesgo hacia el ingles y hacia patrones de razonamiento del modelo base.
- Licencia: MIT segun la model card, pero el campo de licencia de la ficha de Hugging Face figura como no disponible; conviene verificar antes de uso comercial.
- Idiomas soportados: solo se declara `min`; no hay garantia de comportamiento en castellano ni en otros idiomas.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento, por lo que no es adecuado para pipelines que requieran esas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-dpo-sigmoid-s01a-qwen35-2b-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluacion (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
