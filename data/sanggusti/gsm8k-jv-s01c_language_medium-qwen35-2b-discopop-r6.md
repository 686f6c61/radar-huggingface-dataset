# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r6

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r6` es un checkpoint de ajuste fino supervisado y por preferencias derivado de `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti`. Forma parte de un estudio de ajuste fino nativo por preferencias (serie `s01c_language_medium`) orientado a mejorar el rendimiento en matematicas de nivel escolar en javanes (`jv`), un idioma de bajos recursos, usando el conjunto de datos `sanggusti/gsm8k-jv-rft-pairs` (325 filas, revision `0aacaf1a`).

El metodo empleado es DiscOpop, una variante de DPO combinada con una perdida SFT sobre la respuesta elegida (`loss_types: ['discopop', 'sft']`, pesos `[1.0, 1.0]`). Se entrenaron adaptadores LoRA (r=16, alpha=32, dropout=0.05) sobre todos los modulos lineales durante 3 epocas, con `beta=0.1`, `discopop_tau=0.05`, tasa de aprendizaje 5e-6 y longitud maxima de 3072 tokens.

Es relevante como artefacto de investigacion reproducible: publica hiperparametros completos, revisiones de datos fijadas y evaluaciones con intervalos de confianza Wilson al 95%, lo que permite auditar la ganancia real del ajuste por preferencias en un idioma de bajos recursos. La mejora medida es modesta (+0,30 puntos en javanes, +0,38 en ingles) y la precision absoluta en javanes sigue siendo baja (0,2381).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, `qwen3_5_text`); adaptadores LoRA sobre `Qwen/Qwen3.5-2B` |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado; el modelo base es de 2B) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la model card; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | javanes (`jv`) como idioma de entrenamiento; evaluado tambien en ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 con arquitectura `qwen3_5_text`. El ajuste se realiza mediante LoRA con rango 16, alpha 32 y dropout 0.05, aplicado a todos los modulos lineales, incluyendo las proyecciones de atencion y las proyecciones de estado del bloque (`in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `out_proj`) junto con `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. Esta lista de modulos sugiere un bloque con componentes de atencion lineal o hibrida, aunque la model card no detalla la arquitectura interna del bloque.

El entrenamiento usa el metodo DiscOpop: una perdida DPO con `beta=0.1` y `discopop_tau=0.05` combinada con una perdida SFT sobre la respuesta elegida, ambas con peso 1.0. Los datos provienen de `sanggusti/gsm8k-jv-rft-pairs` (325 filas, cobertura 0.325), un conjunto de pares de preferencia generados por rejection fine-tuning sobre GSM8K traducido al javanes. Hiperparametros: batch efectivo de 16 (batch 4 con acumulacion de gradiente 4, `per_device_batch_size=1`), 3 epocas, programador coseno con `warmup_ratio=0.03` y `scheduler_num_cycles=0.5`, `max_grad_norm=1.0`, `weight_decay=0.0`, `train_on_inputs=True` y truncado `keep_end`. Semilla 66.

## Capacidades

- Generacion de texto y resolucion de problemas matematicos de nivel escolar (GSM8K) en javanes e ingles.
- Razonamiento aritmetico de varios pasos con cadenas de razonamiento, evaluado con el scorer `numeric_match_locale` a temperatura 0.0 y hasta 2048 tokens de generacion.
- Ajuste por preferencias orientado a conversacion: el metodo DPO + SFT sobre la respuesta elegida favorece respuestas mas alineadas con el par preferido.
- Capacidad multilingue limitada: el entrenamiento se centra en javanes, con evaluacion de regresion en ingles.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Investigacion sobre ajuste por preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible dentro de la serie `s01c_language_medium`, con hiperparametros y revisiones de datos fijadas, para medir el efecto de DiscOpop frente a SFT puro.
- Evaluacion de regresion multilingue: al incluir una evaluacion en ingles sobre `sanggusti/gsm8k-en`, permite comprobar si el ajuste en javanes degrada la capacidad aritmetica en ingles (delta medido de +0,38 puntos, sin degradacion observada).
- Prototipado de tutoria matematica en javanes: el modelo puede resolver problemas aritmeticos de primaria en javanes para demostraciones academicas, aunque la precision de 0,2381 lo limita a entornos experimentales.
- Generacion de pares de preferencia sinteticos: puede usarse como generador candidato en pipelines de rejection fine-tuning para ampliar el conjunto `gsm8k-jv-rft-pairs` con nuevas respuestas a filtrar por verificacion numerica.
- Estudio de alineacion con LoRA: los adaptadores publicados permiten analizar el efecto de distintos rangos, tasas de aprendizaje y pesos de perdida sin reentrenar el modelo base completo.
- Base para experimentos de destilacion o ajuste adicional: al ser un adaptador sobre `Qwen/Qwen3.5-2B` con licencia MIT, puede combinarse con otros adaptadores o servir de inicializacion en estudios posteriores.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura 0.0, max tokens 2048, intervalos Wilson al 95%. La referencia base es el modelo base fijado evaluado sobre el mismo split; delta en puntos de precision.

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DiscOpop | 0.7945 [0.772, 0.815] | 1319 | 0.7908 | +0.38 | `sanggusti/gsm8k-en@675872dd` |
| jv | Checkpoint nativo DiscOpop | 0.2381 [0.216, 0.262] | 1319 | 0.2350 | +0.30 | `sanggusti/gsm8k-jv@2b92d78b` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base es de 2B parametros, por lo que en fp16 requeriria aproximadamente 4 GB de pesos mas memoria de activaciones y cache KV; en cuantizacion de 4 bits rondaria los 1,5-2 GB, pero estas cifras son estimaciones generales no confirmadas por el autor.
- GPU recomendadas: no disponible. Por tamano del modelo base, cabria en GPU de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090 en fp16; para despliegue en servidor, A100 o H100 no serian necesarias.
- Cabe en GPU de consumo: si, segun el tamano del modelo base de 2B, aunque no hay datos oficiales de memoria.
- Opciones de despliegue: la model card indica `transformers` y `endpoints_compatible`. No se documentan instrucciones para vLLM, llama.cpp, Ollama o TGI; al publicarse en safetensors, seria necesario convertir a GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`sanggusti/...discopop-r6`) | Base 2B + LoRA r=16 | No disponible (entrenamiento 3072) | jv 0.2381; en 0.7945 | MIT | Hugging Face, 126 descargas |
| `Qwen/Qwen3.5-2B` (base) | 2B | No disponible | jv 0.2350; en 0.7908 | No disponible en esta ficha | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | Base 2B + LoRA | No disponible | No disponible | MIT (segun la serie) | No disponible |

No se dispone de datos suficientes para comparar con alternativas de otros autores en la misma categoria (ajuste por preferencias para GSM8K en javanes).

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal y remite a los informes del estudio para el alcance; no esta pensado para produccion.
- Precision absoluta baja en javanes: 0,2381 sobre GSM8K-jv, muy por debajo de la precision en ingles (0,7945), lo que refleja la dificultad del idioma de bajos recursos y el tamano reducido del conjunto de entrenamiento (325 filas, cobertura 0.325).
- Mejora marginal: los deltas de +0,30 y +0,38 puntos estan dentro o cerca de los margenes de los intervalos de confianza, por lo que la significancia estadistica de la ganancia no esta establecida en la informacion disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion; en problemas aritmeticos, el scorer `numeric_match_locale` solo mide la respuesta final, no la correccion del razonamiento intermedio.
- Sesgos conocidos: no disponible.
- Cobertura idiomatica limitada: entrenado solo en javanes; el soporte de otros idiomas no esta garantizado y la evaluacion en ingles solo mide regresion en GSM8K.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificacion con atribucion; no obstante, el modelo base `Qwen/Qwen3.5-2B` puede tener sus propios terminos que deben verificarse.
- Caveats de produccion: el checkpoint se distribuye como adaptadores LoRA sobre el modelo base; es necesario cargar ambos. No hay datos de cuantizacion, latencia ni throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs (revision `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`)
- Conjunto de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en (revision `675872dd`)
- Conjunto de evaluacion en javanes: https://huggingface.co/datasets/sanggusti/gsm8k-jv (revision `2b92d78b`)
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios de codigo ni demos adicionales.
