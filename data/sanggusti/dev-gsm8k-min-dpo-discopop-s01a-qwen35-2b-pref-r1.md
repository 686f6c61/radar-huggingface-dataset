# sanggusti/dev-gsm8k-min-dpo-discopop-s01a-qwen35-2b-pref-r1

## Resumen

`sanggusti/dev-gsm8k-min-dpo-discopop-s01a-qwen35-2b-pref-r1` es un checkpoint de ajuste fino por preferencias derivado de `Qwen/Qwen3.5-2B`. Lo publica el usuario `sanggusti` como parte de un estudio de "native preference tuning" (configuracion de serie `s01a_language_medium`, semilla 11) orientado a lenguas de bajos recursos, en concreto el idioma `min` (minangkabau). El metodo empleado es DiscOpop, una variante que combina la perdida DPO clasica con una perdida SFT adicional sobre la respuesta elegida del par de preferencias.

El modelo resuelve un problema muy acotado: mejorar el rendimiento en aritmetica de primaria en minangkabau (evaluado sobre una adaptacion de GSM8K) sin degradar en exceso el ingles. Se entrena con LoRA sobre un conjunto de solo 329 pares de preferencias generados por RFT (`sanggusti/gsm8k-min-rft-pairs`). Es un checkpoint de desarrollo (pilot/smoke run), con 56 descargas y sin likes, por lo que debe tratarse como material de investigacion reproducible mas que como modelo listo para produccion.

Su relevancia es metodologica: documenta de forma trazable hiperparametros, revisiones de datos y evaluaciones con intervalos de Wilson al 95 %, lo que permite auditar el efecto del ajuste por preferencias en un idioma de bajos recursos con una base de 2B parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (tag `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en `safetensors`; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | `min` (minangkabau) segun la model card; evaluado tambien en ingles (`en`) |
| Licencia | MIT (segun el frontmatter de la model card; el campo de licencia de la ficha de HF aparece como no disponible) |
| Formato de pesos | `safetensors` (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B` y se ajusta mediante LoRA con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y modulos lineales completos (`all-linear`). La lista de `target_modules` incluye proyecciones estandar (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`) ademas de modulos `in_proj_*` (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`), lo que sugiere la presencia de capas con estado o atencion lineal en la arquitectura base, aunque la model card no lo detalla.

El entrenamiento usa DiscOpop, es decir, perdida DPO combinada con perdida SFT sobre la respuesta elegida. Hiperparametros registrados: `batch_size=4`, `learning_rate=2e-4`, `lr_scheduler_type=cosine` con `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, `min_lr_ratio=0.0`, `n_epochs=3` y `train_on_inputs=True`. El dataset de entrenamiento es `sanggusti/gsm8k-min-rft-pairs` (revision `1294e188107fd28a43e02ba1e38356f1cab8009e`), con 329 filas y una cobertura declarada de 0.329. No se documenta numero de tokens de entrenamiento, composicion del corpus base ni uso de RLHF adicional.

## Capacidades

- Generacion de texto y resolucion de problemas aritmeticos de estilo GSM8K, con enfasis en el idioma `min`.
- Razonamiento paso a paso orientado a problemas de matematicas de primaria (el dataset de entrenamiento proviene de pares RFT sobre GSM8K).
- Capacidad multilingue limitada: la evaluacion reportada cubre `min` y `en`.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso mas alla del propio CoT aritmetico.
- No se documenta modo de razonamiento explicito (etiquetas think), vision, audio ni otras modalidades.
- Al ser un ajuste LoRA sobre Qwen3.5-2B, hereda las capacidades del modelo base, pero la model card no las certifica ni las evalua.

## Casos de uso

- Investigacion en ajuste por preferencias para lenguas de bajos recursos: sirve como punto de comparacion reproducible (semilla 11, configuracion `s01a_language_medium`) frente a otros checkpoints de la misma serie para medir el efecto de DiscOpop sobre DPO puro.
- Evaluacion de transferencia entre idiomas: el par de resultados `min` (0.2820) y `en` (0.7908) permite estudiar cuanto conocimiento aritmetico en ingles se conserva tras el ajuste en minangkabau.
- Generacion de datos sinteticos de entrenamiento en `min`: el modelo puede producir soluciones aritmeticas paso a paso que luego se filtran con un scorer numerico (`numeric_match_locale`) para ampliar el conjunto de pares de preferencias.
- Bancos de pruebas de pipelines de evaluacion: su integracion con `transformers` y la disponibilidad de splits fijados (`sanggusti/gsm8k-min@d468efb6`, `sanggusti/gsm8k-en@7b1298ef`) lo hacen util para validar harness de evaluacion con decodificacion greedy (`temperature=0.0`, `max_tokens=2048`).
- Docencia y divulgacion sobre DPO y LoRA: el repositorio expone todos los hiperparametros y la trazabilidad de datos, lo que facilita reproducir el experimento en un aula o taller.
- Prototipado de asistentes educativos en minangkabau: con 2B parametros y pesos `safetensors`, puede desplegarse en una GPU de consumo para pruebas de concepto de tutoria aritmetica, siempre que se acepte su precision actual (28,20 % en `min`).
- Analisis de sensibilidad de hiperparametros: al existir varias ejecuciones de la misma serie, se puede aislar el impacto de `lora_r`, `learning_rate` o `n_epochs` sobre la exactitud en `min` y `en`.

## Benchmarks y rendimiento

Evaluacion declarada en la model card con el scorer `numeric_match_locale`, decodificacion `temperature=0.0` y `max_tokens=2048`. Los intervalos son Wilson al 95 %.

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| `min` | dev eval (fuera de la matriz) | 0.2820 [0.258, 0.307] | 1319 | ? | ? | `sanggusti/gsm8k-min@d468efb6` |
| `en` | dev eval (fuera de la matriz) | 0.7908 [0.768, 0.812] | 1319 | ? | ? | `sanggusti/gsm8k-en@7b1298ef` |

Los valores de referencia del modelo base y los deltas no estan registrados en el repositorio (aparecen como `?`). No se publican resultados de MMLU, HumanEval ni otros benchmarks fuera de los dos anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El tamano del repo es de 3,9 GB en `safetensors`; el recuento de parametros no esta verificado y la model card no lo declara, por lo que no se debe inferir VRAM a partir del nombre del checkpoint.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado. Con un modelo base de 2B y pesos en `safetensors`, es plausible en GPUs de consumo de gama media-alta, pero no hay datos oficiales que lo respalden.
- Opciones de despliegue: la libreria declarada es `transformers`. No se publican pesos GGUF, por lo que `llama.cpp` u `Ollama` requeririan conversion previa. No hay configuracion documentada para vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/dev-gsm8k-min-dpo-discopop-s01a-qwen35-2b-pref-r1` | No disponible (base Qwen3.5-2B) | No disponible | 0.2820 en `min`, 0.7908 en `en` (dev eval) | MIT | Hugging Face, 56 descargas |
| `Qwen/Qwen3.5-2B` (base) | 2B (segun nombre del modelo) | No disponible | No disponible en esta ficha | No disponible | Hugging Face |
| Otros checkpoints de la serie `s01a_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas externas de la misma categoria (ajustes por preferencias para lenguas de bajos recursos) mas alla de la referencia al modelo base.

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): la propia model card advierte de que los hiperparametros mas alla del nombre de la ejecucion no estan registrados en el repo.
- Exactitud baja en el idioma objetivo: 0.2820 en `min` con un intervalo de confianza del 95 % de [0.258, 0.307], lo que limita su uso en produccion.
- Dataset de entrenamiento muy pequeno: 329 pares de preferencias con cobertura 0.329, lo que aumenta el riesgo de sobreajuste y de alucinacion en dominios fuera de GSM8K.
- Riesgo de alucinacion en razonamiento aritmetico: el modelo puede producir cadenas de razonamiento plausibles con resultados incorrectos; se recomienda validacion con un scorer numerico.
- Cobertura idiomatica limitada: solo se evalua `min` y `en`; no hay datos sobre otros idiomas.
- Sesgos: no se documentan analisis de sesgo ni de seguridad.
- Restricciones de licencia: MIT segun el frontmatter de la model card, lo que permite uso comercial, pero el campo de licencia de la ficha de HF aparece como no disponible; conviene verificar la licencia del modelo base `Qwen/Qwen3.5-2B` antes de desplegar.
- Caveat de produccion: no hay datos de latencia, throughput ni cuantizaciones publicadas, y el checkpoint no esta verificado en pipelines de inferencia de alto rendimiento (vLLM, TGI).

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-dpo-discopop-s01a-qwen35-2b-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluacion en `min`: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion en `en`: https://huggingface.co/datasets/sanggusti/gsm8k-en
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
