# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r8

## Resumen

`gsm8k-min-s01c_language_medium-qwen35-2b-kto-r8` es un checkpoint de ajuste fino por preferencias (KTO) publicado por el usuario sanggusti sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste fino con preferencias nativas (`s01c_language_medium`) orientado a lenguas de bajos recursos, en concreto el minangkabau (`min`), con semilla 88 y adaptadores LoRA entrenados sobre las capas lineales del transformer.

El problema que aborda es la mejora de la precisión en razonamiento aritmético escolar (GSM8K) en minangkabau sin pérdida excesiva de rendimiento en inglés. Según la evaluación del autor, el checkpoint sube la precisión en `min` de 0,2775 a 0,3404 (+6,29 puntos) a costa de una caída de 2,35 puntos en inglés (0,7908 a 0,7672), medido con el scorer `numeric_match_locale` a temperatura 0,0 y 2048 tokens máximos.

Es relevante como artefacto de investigación reproducible: documenta revisión exacta del dataset (`sanggusti/gsm8k-min-rft-pairs`, 329 filas), hiperparámetros completos de LoRA/KTO y referencias base fijadas, lo que permite auditar el compromiso entre idioma de destino y regresión en inglés. No obstante, se trata de un modelo de 2B parámetros con un ajuste pequeño y alcance limitado a tareas de aritmética numérica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`qwen3_5_text`), con adaptadores LoRA (r=16, alpha=32, all-linear) fusionados o asociados al base |
| Parametros totales | No disponible (modelo base `Qwen/Qwen3.5-2B`; el recuento del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (max_length de entrenamiento: 3072) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan GGUF ni otros) |
| Idiomas soportados | Minangkabau (`min`) como idioma objetivo; evaluacion de regresion en ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de `Qwen/Qwen3.5-2B`, un transformer decoder-only de la familia Qwen 3.5. Sobre esa base se aplico un ajuste fino por preferencias con KTO (Kahneman-Tversky Optimisation) mediante LoRA de rango 16 y alpha 32, con `lora_dropout` de 0,05 y modulos objetivo que incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones internas `in_proj_a`, `in_proj_b`, `in_proj_qkv` e `in_proj_z`. Este conjunto de modulos es coherente con una arquitectura que incorpora capas con estado recurrente o híbridas además de atención estándar.

El entrenamiento uso el dataset `sanggusti/gsm8k-min-rft-pairs` (revision `1294e188107fd28a43e02ba1e38356f1cab8009e`, 329 filas, cobertura 0,329), 3 epocas, `learning_rate` 5e-06, `batch_size` 4 con `per_device_batch_size` 2 y `gradient_accumulation_steps` 2, `beta` 0,1, `max_length` 3072, scheduler coseno con `warmup_ratio` 0,03, `weight_decay` 0,0, `max_grad_norm` 1,0 y `train_on_inputs` activado. No se documentan datos sobre RLHF adicional, composicion completa del dataset ni innovaciones técnicas propias del checkpoint.

## Capacidades

- Generacion de texto conversacional (tag `conversational`) en ingles y en minangkabau.
- Razonamiento aritmetico escolar (GSM8K), evaluado con coincidencia numerica (`numeric_match_locale`).
- Ajuste por preferencias KTO, que modela preferencias binarias util/inutil en lugar de pares comparativos.
- Capacidad multilingue limitada al par `min`/`en` documentado.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Investigacion sobre ajuste fino de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 88, revisiones fijadas) para medir el efecto de KTO sobre un modelo base Qwen 3.5-2B en minangkabau.
- Evaluacion del compromiso idioma objetivo / regresion en ingles: util para estudiar la caida de 2,35 puntos en GSM8K en ingles cuando se optimiza preferencias en `min`.
- Aplicaciones educativas en minangkabau: respuestas a problemas aritmeticos escolares asumiendo un entorno controlado y revision humana.
- Base para nuevos ajustes LoRA: al mantener el linaje del estudio (`configs/series/s01c_language_medium.yaml`), se puede partir de este checkpoint para continuar el entrenamiento con otros idiomas o rangos.
- Generacion de texto en contexto conversacional de bajo volumen: con 143 descargas, encaja en pruebas piloto y demos internas.
- Analisis comparativo de metodos de preferencias (KTO frente a DPO u otros) usando el mismo dataset y base.

## Benchmarks y rendimiento

Resultados publicados por el autor con el scorer `numeric_match_locale` (temperatura 0,0, `max_tokens` 2048, intervalos Wilson al 95 %):

| Eval | Condicion | Accuracy | n | Base | Delta | Datos de eval |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0,7672 [0,744; 0,789] | 1319 | 0,7908 | -2,35 | `sanggusti/gsm8k-en@675872dd` |
| min | KTO nativo | 0,3404 [0,315; 0,366] | 1319 | 0,2775 | +6,29 | `sanggusti/gsm8k-min@d468efb6` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el tamaño del repo (3,9 GB) incluye posibles artefactos de adaptador y datos auxiliares, y no debe usarse para inferir el tamaño real de pesos.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: compatible con `transformers` y con `endpoints_compatible` segun los tags; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Minangkabau (GSM8K) | Ingles (GSM8K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este checkpoint (`s01c_language_medium-qwen35-2b-kto-r8`) | Base 2B, LoRA r=16 | No disponible (max_length entreno 3072) | 0,3404 | 0,7672 | MIT | Hugging Face, 143 descargas |
| Base `Qwen/Qwen3.5-2B` | 2B (no verificado) | No disponible | 0,2775 | 0,7908 | No disponible en la informacion | Hugging Face |
| Otros metodos del estudio s01c | Base 2B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de otros modelos comparables en la informacion suministrada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card indica "Research artifact; see the study reports for scope"; no debe considerarse un modelo de produccion.
- Precisión absoluta baja en minangkabau (0,3404), insuficiente para uso educativo o de atencion al cliente sin supervision humana.
- Regresion medible en ingles (-2,35 puntos en GSM8K) tras el ajuste, por lo que el compromiso entre idiomas debe evaluarse antes de desplegar.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; en tareas aritmeticas el scorer de coincidencia numerica no detecta razonamientos erroneos que acierten el numero.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` puede tener condiciones propias no documentadas aqui; conviene verificar su licencia antes de explotar el derivado.
- El recuento de parametros no esta verificado y el tamanio del repo (3,9 GB) no debe usarse para estimar VRAM.
- La evaluacion se limita a GSM8K en `min` e `en`; no hay cobertura documentada de otros idiomas ni de tareas de codigo, tool calling o agentes.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion en minangkabau: https://huggingface.co/datasets/sanggusti/gsm8k-min
