# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r7

## Resumen

`gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r7` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoid) publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de "native-preference-tuning" orientado a lenguas de bajos recursos, en concreto el idioma min (etiqueta `min`, vinculada al tag `indonesian-languages`), con el objetivo de mejorar el razonamiento aritmetico de tipo GSM8K en ese idioma sin degradar el rendimiento en ingles.

El ajuste se realiza mediante LoRA (rango 16, alpha 32, todos los modulos lineales) sobre un conjunto de 329 filas de pares de preferencia derivados de `sanggusti/gsm8k-min-rft-pairs`. El modelo es un artefacto de investigacion: la model card lo declara explicitamente como tal y remite a los informes del estudio para conocer su alcance. Su relevancia radica en documentar una receta reproducible de alineamiento de bajo coste para un modelo de 2B en un idioma de bajos recursos, con evaluacion comparativa frente al base en el mismo split.

El repo ocupa 3,9 GB y se distribuye en formato `safetensors` bajo libreria `transformers`, con licencia MIT y compatibilidad con endpoints. No se publican datos de arquitectura, contexto ni cuantizaciones en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Qwen/Qwen3.5-2B; tag de arquitectura `qwen3_5_text`) |
| Parametros totales | no disponible (el recuento de parametros figura como no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (max_length de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | min (etiqueta de idioma de la model card); tag `indonesian-languages`; evaluado tambien en ingles |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Modelo base | Qwen/Q3.5-2B (Qwen/Qwen3.5-2B) |
| Metodo de ajuste | DPO sigmoid con LoRA (r=16, alpha=32, dropout=0.05, all-linear) |
| Dataset de entrenamiento | sanggusti/gsm8k-min-rft-pairs (329 filas, revision 1294e188107fd28a43e02ba1e38356f1cab8009e) |
| Tamano del repo | 3.9 GB |
| Descargas / likes | 125 / 0 |

## Arquitectura y entrenamiento

La arquitectura no se detalla en la informacion disponible; el checkpoint hereda la del modelo base `Qwen/Qwen3.5-2B`, etiquetado como `qwen3_5_text` y orientado a generacion de texto. El ajuste se aplica como adaptador LoRA sobre todos los modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y los modulos `in_proj_*`), con rango 16, alpha 32 y dropout 0,05.

El entrenamiento usa DPO con perdida sigmoid (`beta=0.1`), 3 epocas, `learning_rate=5e-6`, `batch_size=4` con `per_device_batch_size=1` y `gradient_accumulation_steps=4`, scheduler coseno con `warmup_ratio=0.03` y `scheduler_num_cycles=0.5`, `max_grad_norm=1.0`, `weight_decay=0.0`, `max_length=3072`, `truncation_mode=keep_end` y `train_on_inputs=True`. La semilla es 77. El conjunto de datos tiene 329 filas con una cobertura de 0,329 respecto al split original. No se indica numero de tokens de entrenamiento ni composicion detallada del dataset.

## Capacidades

- Generacion de texto conversacional en el idioma `min` (tag `indonesian-languages`), con soporte tambien en ingles.
- Razonamiento aritmetico y resolucion de problemas de tipo GSM8K en `min` e ingles, evaluado con el scorer `numeric_match_locale`.
- Ajuste por preferencias orientado a alinear respuestas con pares de preferencia (DPO sigmoid).
- Capacidad de conversacion multi-turno (tag `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- No se documentan capacidades multilingues mas alla de `min` e ingles.

## Casos de uso

- Investigacion en alineamiento de bajo coste: el checkpoint sirve como punto de partida para reproducir o comparar recetas de DPO con LoRA sobre modelos de 2B en idiomas de bajos recursos, gracias a los hiperparametros y revisiones de datos documentados.
- Evaluacion comparativa base vs. ajustado: util para medir el efecto del ajuste DPO en un benchmark concreto (GSM8K) en dos condiciones linguisticas (`en` y `min`), con intervalos de confianza Wilson al 95 %.
- Razonamiento aritmetico en `min`: aplicable a tareas de resolucion de problemas numericos en ese idioma, donde el checkpoint mejora al base en +3,94 puntos de exactitud sobre el split evaluado.
- Prototipado de asistentes conversacionales en `min`: el modelo puede integrarse en demos de chat multi-turno para validar la calidad linguistica antes de escalar a modelos mayores.
- Generacion de datos sinteticos de preferencia: los pares de preferencia del dataset y el checkpoint resultante pueden reutilizarse para generar nuevos pares en `min` y ampliar el corpus.
- Docencia y formacion: ejemplo practico de pipeline completo (dataset de pares, LoRA, DPO sigmoid, evaluacion con scorer numerico y intervalos de confianza) para cursos de ajuste fino.
- Baseline para modelos mayores: el checkpoint permite fijar una referencia de rendimiento en `min` frente a la cual comparar modelos de mayor tamano o metodos alternativos (SFT, RLHF, ORPO).

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale` (primario), temperatura de decodificacion 0,0 y maximo de 2048 tokens. Intervalos de confianza Wilson al 95 %. Delta expresado en puntos de exactitud frente al base evaluado en el mismo split.

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8105 [0,788; 0,831] | 1319 | 0,7908 | +1,97 | sanggusti/gsm8k-en@675872dd |
| min | Checkpoint DPO-sigmoid nativo | 0,3169 [0,292; 0,343] | 1319 | 0,2775 | +3,94 | sanggusti/gsm8k-min@d468efb6 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parametros figura como no verificado y no debe inferirse del tamano del repo (3,9 GB), que incluye pesos y artefactos del adaptador.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` (libreria declarada) y endpoints compatibles; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r7 | no disponible | no disponible (max_length de entrenamiento: 3072) | en: 0,8105; min: 0,3169 | MIT | Hugging Face (125 descargas) |
| Qwen/Qwen3.5-2B (base) | no disponible | no disponible | en: 0,7908; min: 0,2775 (mismo split) | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion disponible en la informacion es frente al modelo base, que es el mismo checkpoint sin el ajuste DPO. No se proporcionan datos de otros modelos comparables.

## Limitaciones y advertencias

- La model card lo declara explicitamente como artefacto de investigacion ("Research artifact") y remite a los informes del estudio para conocer su alcance; no esta pensado para produccion sin validacion adicional.
- La exactitud en `min` es baja en terminos absolutos (0,3169), aunque mejora al base (+3,94 puntos); el margen de error (intervalo 0,292-0,343) indica que la diferencia debe interpretarse con cautela.
- El conjunto de entrenamiento es muy pequeno (329 filas, cobertura 0,329), lo que limita la generalizacion fuera del dominio GSM8K.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser un ajuste sobre un modelo base de 2B, el riesgo de alucinacion en razonamiento numerico y en contextos fuera de dominio debe asumirse como relevante.
- Cobertura linguistica limitada a `min` e ingles; no se documentan otros idiomas.
- La licencia MIT permite uso comercial, pero la ausencia de evaluaciones de seguridad y de robustez desaconseja su despliegue directo en entornos de produccion.
- No se documentan cuantizaciones ni formatos alternativos de pesos, lo que puede complicar el despliegue en hardware limitado.
- El recuento de parametros no esta verificado; no deben extraerse conclusiones de VRAM a partir del tamano del repo.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Datos de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Datos de evaluacion en `min`: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
