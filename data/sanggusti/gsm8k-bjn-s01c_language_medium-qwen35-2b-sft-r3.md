# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r3

## Resumen

`sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r3` es un checkpoint de ajuste fino (LoRA, SFT por RFT) derivado de `Qwen/Qwen3.5-2B`, publicado por el usuario sanggusti dentro de un estudio de ajuste de preferencias nativo en lenguas de bajos recursos. El objetivo concreto es mejorar el rendimiento en aritmetica de nivel escolar (GSM8K) en banjar (codigo ISO `bjn`), un idioma de Indonesia con pocos recursos, partiendo de un modelo base de 2B parametros.

El modelo se entrena sobre el dataset `sanggusti/gsm8k-bjn-rft` (529 filas) y se evalua con el scorer `numeric_match_locale`, obteniendo un 42,61 % de exactitud en banjar frente al 34,50 % del base (+8,11 puntos), a costa de una caida de 3,34 puntos en la comprobacion de olvido en ingles (75,74 % frente a 79,08 %). Es relevante como evidencia reproducible de que el ajuste fino de bajo coste con LoRA puede recuperar capacidad aritmetica en un idioma de bajos recursos sin destruir por completo el rendimiento en ingles.

La ficha se limita a los datos publicados en la model card; el tamano del repo (3,9 GB) corresponde al conjunto de pesos safetensors del checkpoint y no se usa para inferir parametros ni VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer texto (`qwen3_5_text`, familia Qwen3.5); detalles internos no disponibles |
| Parametros totales | no disponible (modelo base Qwen/Qwen3.5-2B; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | banjar (`bjn`) como idioma de entrenamiento; ingles (`en`) como referencia de evaluacion; lista oficial de idiomas no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B` y aplica un ajuste LoRA (r=16, alpha=32, dropout=0,05) sobre todos los modulos lineales, incluidos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y las proyecciones lineales internas (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`). El metodo es RFT-SFT (rejection fine-tuning seguido de SFT) con semilla 33, 3 epocas, batch size 4, learning rate 2e-4 con scheduler coseno (warmup ratio 0,03, `max_grad_norm` 1,0, weight decay 0,0) y `train_on_inputs=True`.

Los datos de entrenamiento son 529 filas de `sanggusti/gsm8k-bjn-rft` (revision `790e4430`), con una cobertura declarada de 0,529. La evaluacion se realiza con decodificacion determinista (temperatura 0,0) y un maximo de 2048 tokens generados.

## Capacidades

- Generacion de texto conversacional en banjar (`bjn`), orientada a problemas aritmeticos de nivel escolar (GSM8K).
- Razonamiento aritmetico basico y generacion de soluciones paso a paso en el idioma de entrenamiento.
- Capacidad de continuar respondiendo en ingles, aunque con una caida medible respecto al base.
- No se documenta soporte de tool calling, function calling, uso de agentes ni razonamiento multi-paso fuera del dominio aritmetico.
- No se documenta capacidad de vision, audio ni modo de razonamiento explicito (etiquetas think).
- Capacidades multilingues mas alla de `bjn` y `en`: no disponibles.

## Casos de uso

- Investigacion de bajo recursos: servir como punto de partida reproducible para estudios de ajuste de preferencias en idiomas con poca representacion, comparando el delta frente al base en el mismo split.
- Evaluacion de forgetting: usar la metrica en ingles (75,74 % frente a 79,08 %) para medir el compromiso entre especializacion linguistica y retencion general en modelos de 2B.
- Tutoria aritmetica en banjar: generar explicaciones paso a paso de problemas GSM8K en el idioma local, con un 42,61 % de exactitud numerica en la evaluacion publicada.
- Linea base para RFT/SFT: comparar hiperparametros (r=16, alpha=32, 3 epocas) en experimentos reproducibles con semilla fija 33.
- Generacion de datos sinteticos en banjar: producir soluciones candidatas que luego se filtran con el scorer `numeric_match_locale` para ampliar el dataset de entrenamiento.
- Prototipado de despliegue ligero: al ser un adaptador sobre un modelo de 2B en safetensors, permite servir el modelo con `transformers` o endpoints compatibles en entornos con recursos limitados.

## Benchmarks y rendimiento

Scorer `numeric_match_locale`, temperatura 0,0, max tokens 2048. Intervalos Wilson al 95 %. La columna "Base" es el modelo base evaluado en el mismo split; "Delta" es la diferencia en puntos de exactitud.

| Eval | Condicion | Exactitud | n | Base | Delta | Eval data |
|---|---|---|---|---|---|---|
| bjn | nativo (idioma de train y eval coinciden) | 0,4261 [0,400; 0,453] | 1319 | 0,3450 | +8,11 | `sanggusti/gsm8k-bjn@87328ed9` |
| bjn (pro1) | nativo en la reinstanciacion pro1 | 0,4033 [0,377; 0,430] | 1319 | 0,3161 | +8,72 | `sanggusti/gsm8k-bjn-pro1@7133d325` |
| en | regresion en ingles (comprobacion de olvido) | 0,7574 [0,734; 0,780] | 1319 | 0,7908 | -3,34 | `sanggusti/gsm8k-en@675872dd` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base es Qwen/Qwen3.5-2B y el repo ocupa 3,9 GB en safetensors, pero no se publican cifras de VRAM ni cuantizaciones.
- GPU recomendadas: no disponibles.
- Encaje en GPU de consumo: no confirmado; depende del tamano efectivo del checkpoint y de la cuantizacion, datos no publicados.
- Opciones de despliegue: `transformers` (libreria declarada) y endpoints compatibles (tag `endpoints_compatible`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r3` | no disponible (base 2B) | no disponible | 42,61 % en GSM8K banjar; 75,74 % en GSM8K ingles | MIT | Hugging Face, 73 descargas |
| `Qwen/Qwen3.5-2B` (base) | 2B | no disponible | 34,50 % en GSM8K banjar; 79,08 % en GSM8K ingles | no disponible en esta ficha | Hugging Face |
| Otros checkpoints del mismo estudio (`s01c_language_medium`, distintas semillas/metodos) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El idioma de entrenamiento `bjn` es provisional: la model card indica que la deteccion de idioma (LID) queda por debajo del umbral de 0,90 (`pool_exclude`), por lo que la calidad linguistica en banjar puede ser irregular.
- Riesgo de alucinacion en problemas aritmeticos: la exactitud publicada es del 42,61 %, lejos de ser fiable para uso autonomo en produccion.
- Olvido en ingles: caida de 3,34 puntos en GSM8K en ingles respecto al base (75,74 % frente a 79,08 %).
- Contexto y longitudes maximas no documentados; la evaluacion usa 2048 tokens de generacion maxima, pero no se especifica la ventana de contexto del modelo.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia, no detallada en esta ficha; conviene verificar la compatibilidad antes de uso comercial.
- Naturaleza de investigacion: el checkpoint esta etiquetado como `research` y procede de un estudio de ajuste de preferencias; no se documentan pruebas de robustez, seguridad ni sesgos.
- No se documentan capacidades de tool calling, agentes ni multimodalidad; no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft
- Dataset de evaluacion (banjar): https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluacion (banjar pro1): https://huggingface.co/datasets/sanggusti/gsm8k-bjn-pro1
- Dataset de evaluacion (ingles): https://huggingface.co/datasets/sanggusti/gsm8k-en
