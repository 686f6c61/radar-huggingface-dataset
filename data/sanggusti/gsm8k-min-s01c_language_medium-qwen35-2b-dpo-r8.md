# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r8

## Resumen

`gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r8` es un checkpoint de ajuste fino por preferencias (DPO con pérdida sigmoide) publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste fino de preferencias nativo denominado `s01c_language_medium`, orientado a idiomas de bajos recursos, en concreto el idioma `min` (minangkabau), con semilla 88. El ajuste se realizó mediante LoRA (r=16, alpha=32, todas las capas lineales) sobre el conjunto de datos `sanggusti/gsm8k-min-rft-pairs` (329 filas, cobertura 0,329).

El modelo resuelve un problema acotado: mejorar el rendimiento en aritmética de nivel escolar (GSM8K) en minangkabau sin degradar el rendimiento en inglés. Según la evaluación del autor, el checkpoint mejora la precisión en `min` en +3,94 puntos (de 0,2775 a 0,3169) y en inglés en +0,91 puntos (de 0,7908 a 0,7998), medido con el scorer `numeric_match_locale` a temperatura 0,0 y 2048 tokens máximos. Es relevante como artefacto de investigación reproducible sobre ajuste de preferencias en lenguas de bajos recursos, no como modelo listo para producción.

El repositorio ocupa 3,9 GB y se distribuye en formato safetensors con la librería `transformers`, bajo arquitectura `qwen3_5_text`. La model card se declara bajo licencia MIT (aunque el campo de licencia de Hugging Face figura como no disponible), y el idioma declarado es únicamente `min`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (transformer, segun tag de Hugging Face) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; `max_length` de entrenamiento: 3072 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | `min` (minangkabau) declarado; evaluado tambien en ingles |
| Licencia | MIT segun la model card; campo de licencia de Hugging Face: no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint deriva del modelo base `Qwen/Qwen3.5-2B` (familia Qwen 3.5, tag `qwen3_5_text`), por lo que hereda su arquitectura de transformer de texto. El ajuste se realizó con DPO de pérdida sigmoide (`loss_types: ['sigmoid']`), con beta 0,1, learning rate 5e-06, scheduler coseno con `min_lr_ratio` 0,0, warmup ratio 0,03, weight decay 0,0, `max_grad_norm` 1,0 y 3 épocas. El entrenamiento usó LoRA con r=16, alpha=32, dropout 0,05 y módulos objetivo lineales: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` e `in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`, `in_proj_q`. El batch efectivo fue de 16 (batch_size 4, gradient_accumulation_steps 4, per_device_batch_size 1), con `train_on_inputs` activado, truncación `keep_end` y `max_length` 3072.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-min-rft-pairs` (revisión `1294e188107fd28a43e02ba1e38356f1cab8009e`), con 329 filas y cobertura 0,329. No se detalla la composición del dataset ni si hubo etapas previas de SFT o RLHF. La innovación técnica destacable es el propio protocolo de evaluación: scorer `numeric_match_locale`, temperatura 0,0, 2048 tokens máximos e intervalos de confianza de Wilson al 95 %, con referencia al modelo base fijado y evaluado en el mismo split, lo que permite medir deltas de precisión con incertidumbre acotada.

## Capacidades

- Generación de texto y razonamiento aritmético de nivel escolar (GSM8K) en minangkabau e inglés.
- Resolución de problemas matemáticos verbales con respuesta numérica verificable mediante `numeric_match_locale`.
- Capacidad multilingüe limitada: el idioma declarado es `min`, con evaluación de regresión en inglés.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá de la cadena de resolución de problemas matemáticos.
- No se documenta modo de razonamiento explícito (etiquetas think), visión, audio ni otras modalidades.
- El ajuste LoRA conserva los pesos del modelo base más el adaptador fusionado; el comportamiento fuera del dominio GSM8K no está evaluado.

## Casos de uso

- Evaluación de investigación en ajuste de preferencias: el checkpoint sirve como punto de comparación reproducible (semilla 88, configuración `s01c_language_medium`) frente a otros métodos de DPO y otras semillas dentro del mismo estudio.
- Estudio de regresión multilingüe: permite medir si el ajuste en un idioma de bajos recursos degrada el rendimiento en inglés, usando el par de evaluaciones `en` y `min` con intervalos de Wilson.
- Generación de problemas aritméticos en minangkabau: el modelo puede resolver enunciados GSM8K traducidos a `min`, con una precisión de referencia del 31,69 % en ese idioma.
- Línea base para experimentos de destilación o RFT: al estar entrenado sobre `gsm8k-min-rft-pairs`, sirve como referencia para comparar políticas generadas por rechazo frente a preferencias.
- Análisis de calibración de decodificación: la evaluación a temperatura 0,0 y 2048 tokens máximos permite replicar el protocolo y estudiar la sensibilidad a la longitud de generación.
- Docencia y divulgación sobre DPO: la model card documenta hiperparámetros completos (beta, LoRA, scheduler), lo que facilita reproducir el pipeline en un curso o taller.
- Prototipado de asistentes matemáticos en lenguas de Indonesia: únicamente como prueba de concepto, dado el rendimiento bajo y la ausencia de evaluación fuera de GSM8K.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (scorer `numeric_match_locale`, temperatura 0,0, 2048 tokens máximos, intervalos de Wilson al 95 %):

| Evaluacion | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,7998 [0,777; 0,821] | 1319 | 0,7908 | +0,91 |
| min | Checkpoint DPO-sigmoid nativo | 0,3169 [0,292; 0,343] | 1319 | 0,2775 | +3,94 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parámetros no está verificado y no se debe inferir del tamaño del repositorio (3,9 GB, que incluye pesos y artefactos del adaptador).
- GPU recomendadas: no disponible; el modelo base se denomina `Qwen3.5-2B`, pero no se confirma el número real de parámetros.
- Compatibilidad con GPU de consumo: no confirmada; no se publican requisitos de memoria.
- Opciones de despliegue: la librería declarada es `transformers`; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r8 | no disponible (base Qwen3.5-2B) | no disponible (entreno 3072) | min 0,3169; en 0,7998 | MIT (model card) | Hugging Face |
| Qwen/Qwen3.5-2B (base) | no disponible | no disponible | min 0,2775; en 0,7908 | no disponible | Hugging Face |
| Otros checkpoints del estudio s01c_language_medium | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables de terceros en la información proporcionada; la única comparación fiable es frente al modelo base fijado, que se incluye en la tabla.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como tal y remite a los informes del estudio para el alcance; no está validado para producción.
- Rendimiento bajo en el idioma objetivo: precisión de 0,3169 en `min`, insuficiente para aplicaciones reales de atención al usuario.
- Sesgos conocidos: no documentados; al ser un ajuste sobre un dataset pequeño (329 filas), el riesgo de sobreajuste y de sesgo de dominio es alto.
- Riesgo de alucinación: no evaluado; el modelo no tiene datos de calibración fuera de GSM8K.
- Limitaciones de contexto e idioma: solo se declara `min`; el contexto máximo de entrenamiento fue 3072 tokens y no se especifica el contexto de inferencia.
- Restricciones de licencia: la model card indica MIT, pero el campo de licencia de Hugging Face figura como no disponible; conviene verificar la licencia del modelo base `Qwen/Qwen3.5-2B` antes de cualquier uso comercial.
- Caveat de producción: no hay evaluación de tool calling, agentes, seguridad ni robustez frente a entradas adversariales; el checkpoint no debe desplegarse sin validación adicional.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs (revisión `1294e188107fd28a43e02ba1e38356f1cab8009e`)
- Dataset de evaluación en inglés: `sanggusti/gsm8k-en@7b1298ef`
- Dataset de evaluación en minangkabau: `sanggusti/gsm8k-min@d468efb6`
- Configuración del estudio: `configs/series/s01c_language_medium.yaml` (referenciada en la model card, sin URL pública)
- Libro de experimentos: `docs/experiments.md` sección 3 (referenciado en la model card, sin URL pública)
