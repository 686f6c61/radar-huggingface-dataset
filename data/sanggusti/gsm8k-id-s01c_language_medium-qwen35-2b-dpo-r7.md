# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r7

## Resumen

`gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r7` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) derivado de `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como artefacto de investigacion dentro de un estudio denominado "native-preference-tuning" (configuracion de serie `s01c_language_medium`, semilla 77). El modelo esta especializado en razonamiento aritmetico en indonesio (`id`) sobre el conjunto de datos `sanggusti/gsm8k-id-rft-pairs`, con 388 filas utilizadas, y se evalua tambien en ingles para medir regresion.

El problema que aborda es el ajuste de preferencias en entornos de bajos recursos linguisticos: comprobar si un DPO ligero (LoRA de rango 16 sobre todas las capas lineales) mejora la precision en GSM8K en indonesio sin degradar el rendimiento en ingles. Segun los datos de la model card, el checkpoint gana 3,03 puntos de precision en indonesio (0,6922 frente a 0,6619 de la base) y 2,43 puntos en ingles (0,8150 frente a 0,7908), con intervalos de confianza de Wilson al 95 % sobre 1319 ejemplos por condicion.

Su relevancia es acotada: se trata de un artefacto de investigacion con 82 descargas y 0 likes, no de un modelo listo para produccion. Resulta util como referencia reproducible de una receta concreta de DPO sobre un modelo de 2B para tareas de matematicas en indonesio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (tag `qwen3_5_text`, `Qwen/Qwen3.5-2B`); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento de parametros del Hub no esta verificado; el nombre del base sugiere 2B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible como limite oficial; `max_length` de entrenamiento = 3072 tokens |
| Tipos de cuantizacion | No disponible (pesos en `safetensors`; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Indonesio (`id`) como idioma de entrenamiento; evaluado tambien en ingles (`en`) |
| Licencia | MIT (segun la model card); el campo de licencia del Hub figura como no disponible |
| Formato de pesos | `safetensors` (libreria `transformers`; tamano del repo 3,9 GB) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 orientado a texto. Sobre ese base se aplica un ajuste fino por preferencias con DPO y perdida sigmoide (`loss_types: ['sigmoid']`), con `beta = 0.1`, 3 epocas, `learning_rate = 5e-06`, `weight_decay = 0.0`, `warmup_ratio = 0.03` y planificador coseno con `scheduler_num_cycles = 0.5` y `min_lr_ratio = 0.0`. El entrenamiento usa `batch_size = 4`, `per_device_batch_size = 1` y `gradient_accumulation_steps = 4`, con `max_grad_norm = 1.0`, `max_length = 3072` y `truncation_mode = keep_end`.

El ajuste es de tipo LoRA: `lora_r = 16`, `lora_alpha = 32`, `lora_dropout = 0.05` y modulos lineales completos (`all-linear`), con `target_modules` que incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`. La presencia de modulos `in_proj_*` sugiere componentes adicionales en la arquitectura del base, aunque la model card no los describe. Se entrena con `train_on_inputs = True`.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-id-rft-pairs` en la revision `8452b953798faa5f9a3fcbc00afdb335d270a1b3`, con 388 filas y una cobertura indicada de 0,388. No se documenta el volumen de tokens, la composicion completa del dataset ni si hubo etapas previas de SFT o RLHF adicionales.

## Capacidades

- Generacion de texto en indonesio e ingles, con foco en resolucion de problemas aritmeticos de estilo GSM8K.
- Razonamiento matematico de varios pasos, evaluado con el scorer `numeric_match_locale` a temperatura 0,0 y un maximo de 2048 tokens de generacion.
- Ajuste de preferencias aplicado sobre respuestas de tipo RFT (rejection fine-tuning), orientado a mejorar la calidad de las cadenas de razonamiento.
- Capacidad multilingue limitada: el entrenamiento es en indonesio y la evaluacion cubre indonesio e ingles; no hay datos de otros idiomas.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Evaluacion de recetas de DPO en bajos recursos: usar el checkpoint como punto de comparacion reproducible frente al base `Qwen/Qwen3.5-2B` para medir el efecto de un DPO sigmoide con LoRA r=16 sobre GSM8K en indonesio.
- Investigacion academica sobre ajuste de preferencias: replicar la configuracion de la serie `s01c_language_medium` (semilla 77, 3 epocas, lr 5e-06) y contrastar los deltas publicados (+3,03 en `id`, +2,43 en `en`).
- Generacion de soluciones aritmeticas en indonesio para conjuntos de validacion: ejecutar el modelo a temperatura 0,0 con hasta 2048 tokens y comparar la respuesta numerica final mediante `numeric_match_locale`.
- Estudio de regresion entre idiomas: analizar como un ajuste en indonesio afecta al rendimiento en ingles, usando los splits `sanggusti/gsm8k-en@7b1298ef` y `sanggusti/gsm8k-id@4123fdb5`.
- Base para experimentos de destilacion o fusion: al ser un checkpoint LoRA sobre un 2B, puede servir como punto de partida para probar tecnicas de merging de adaptadores.
- Analisis de robustez de evaluacion: con intervalos de Wilson al 95 % sobre 1319 ejemplos, el checkpoint permite estudiar la varianza de la metrica de coincidencia numerica en tareas de matematicas.
- Prototipado de tutoria matematica en indonesio: validar en un entorno controlado la calidad de explicaciones paso a paso antes de invertir en un modelo mayor.

## Benchmarks y rendimiento

Datos publicados en la model card (scorer `numeric_match_locale`, temperatura 0,0, max tokens 2048, intervalos de Wilson al 95 %, n = 1319 por condicion):

| Evaluacion | Condicion | Precision | n | Base | Delta (pp) | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8150 [0,793, 0,835] | 1319 | 0,7908 | +2,43 | `sanggusti/gsm8k-en@7b1298ef` |
| id | Checkpoint DPO sigmoide nativo | 0,6922 [0,667, 0,717] | 1319 | 0,6619 | +3,03 | `sanggusti/gsm8k-id@4123fdb5` |

No se publican resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 3,9 GB en `safetensors`; el recuento de parametros del Hub no esta verificado y la model card no detalla el tamano efectivo de los pesos, por lo que la VRAM estimada no puede darse con precision.
- Como referencia orientativa basada en el nombre del base (`Qwen3.5-2B`), un modelo de 2B en `bfloat16` requiere del orden de 4-5 GB de VRAM solo para pesos, mas el coste de la cache KV para hasta 3072 tokens de contexto; estas cifras son estimaciones, no datos publicados.
- GPU recomendadas: no disponibles. No hay informacion sobre pruebas en A100, H100, RTX 4090 ni otras.
- Compatibilidad con GPU de consumo: no confirmada por el autor; por tamano del repo (3,9 GB) seria plausible en tarjetas con 8 GB o mas, pero no hay validacion publicada.
- Opciones de despliegue: la model card solo declara `transformers` como libreria. No se publican recetas para vLLM, llama.cpp, Ollama ni TGI, ni variantes GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r7` | No disponible (base 2B) | No disponible (entrenamiento a 3072) | id 0,6922; en 0,8150 (n=1319) | MIT | Hub, 82 descargas |
| `Qwen/Qwen3.5-2B` (base) | 2B (segun nombre) | No disponible | id 0,6619; en 0,7908 (misma evaluacion) | No disponible | Hub |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa con datos verificables es frente al modelo base, que es la referencia declarada en la model card. No se dispone de informacion sobre alternativas externas de la misma categoria con metricas comparables.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo etiqueta como "Research artifact" y remite a los informes del estudio para conocer su alcance; no esta pensado para produccion.
- Volumen de entrenamiento muy reducido: 388 filas del dataset `gsm8k-id-rft-pairs`, lo que limita la generalizacion mas alla de la tarea y el dominio evaluados.
- Sesgos conocidos: no documentados. Al entrenarse solo en indonesio e ingles, cabe esperar un comportamiento degradado en otros idiomas.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en tareas aritmeticas, la metrica de coincidencia numerica no captura errores en el razonamiento intermedio.
- Restricciones de licencia: la model card declara MIT, pero el campo de licencia del Hub figura como no disponible; conviene verificar la licencia del modelo base `Qwen/Qwen3.5-2B` antes de cualquier uso comercial.
- Longitud de contexto: no se documenta un limite oficial; el unico dato es `max_length = 3072` durante el entrenamiento, y `truncation_mode = keep_end` implica que se descartan tokens del inicio en secuencias largas.
- Evaluacion con un unico scorer (`numeric_match_locale`) y temperatura 0,0: no hay datos de robustez con muestreo, ni de otros benchmarks.
- El recuento de parametros del Hub no esta verificado; no deben inferirse tamano de pesos ni requisitos de VRAM a partir de el.
- No se publican pesos en formatos cuantizados ni recetas de despliegue, lo que anade trabajo de integracion para cualquier uso fuera de `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluacion en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
