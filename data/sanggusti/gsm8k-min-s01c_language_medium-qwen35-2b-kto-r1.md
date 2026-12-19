# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r1

## Resumen

`gsm8k-min-s01c_language_medium-qwen35-2b-kto-r1` es un checkpoint de investigacion publicado por el usuario sanggusti, resultado de un estudio de ajuste por preferencias nativo sobre el modelo base Qwen/Qwen3.5-2B. El modelo aplica KTO (Kahneman-Tversky Optimisation) mediante un adaptador LoRA de rango 16 sobre todas las capas lineales del transformer base, con el objetivo de mejorar el rendimiento en razonamiento matematico en lengua minangkabau (codigo `min`), un idioma de Indonesia con pocos recursos.

Forma parte de una serie experimental (`s01c_language_medium`) que compara distintas configuraciones de ajuste por preferencias en idiomas de bajos recursos, usando el conjunto de datos `sanggusti/gsm8k-min-rft-pairs` (329 filas) derivado de GSM8K. El checkpoint completo ocupa 3,9 GB en el repositorio y se distribuye en formato safetensors compatible con la libreria transformers.

Su relevancia es acotada pero clara: demuestra que el ajuste por preferencias con LoRA y KTO puede producir mejoras medibles en un idioma de bajos recursos (delta de +4,85 puntos en precision en `min`) a costa de una ligera regresion en ingles (-1,59 puntos). Es un artefacto de investigacion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5 text), adaptador LoRA sobre Qwen/Qwen3.5-2B |
| Parametros totales | No disponible (el recuento del hub no esta verificado; el modelo base es de 2B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (max_length de entrenamiento: 3072) |
| Tipos de cuantizacion | No disponible (pesos en safetensors) |
| Idiomas soportados | Minangkabau (`min`); evaluado tambien en ingles |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repo | 3,9 GB |
| Modelo base | Qwen/Qwen3.5-2B |
| Metodo de ajuste | KTO con LoRA (r=16, alpha=32, dropout=0,05, all-linear) |
| Dataset | sanggusti/gsm8k-min-rft-pairs (329 filas, cobertura 0,329) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer denso de 2.000 millones de parametros, y le aplica un adaptador LoRA con rango 16, alpha 32 y dropout 0,05 sobre todos los modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`, `out_proj`). El ajuste usa KTO (`loss_type: kto`) con beta 0,1, learning rate 5e-6, cosine scheduler con 0,5 ciclos, warmup ratio 0,03, 3 epocas, batch efectivo de 4 (per_device_batch_size 2, gradient_accumulation_steps 2), max_length 3072 y max_grad_norm 1,0.

Los datos de entrenamiento son 329 pares de preferencia del dataset `sanggusti/gsm8k-min-rft-pairs` (revision `1294e188107fd28a43e02ba1e38356f1cab8009e`), con una cobertura de 0,329 sobre el conjunto de evaluacion. La evaluacion se realiza con el scorer `numeric_match_locale`, decodificacion a temperatura 0,0 y un maximo de 2048 tokens, con intervalos de confianza Wilson al 95%.

## Capacidades

- Generacion de texto en minangkabau (`min`) e ingles.
- Razonamiento matematico basico orientado a problemas de tipo GSM8K (aritmetica de varios pasos).
- Ajuste por preferencias para alinear respuestas hacia el formato esperado por el scorer numerico.
- Capacidad conversacional heredada del modelo base Qwen3.5-2B.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Investigacion academica en ajuste por preferencias para idiomas de bajos recursos: sirve como punto de comparacion reproducible (seed 11, hiperparametros documentados) frente a otras configuraciones de la serie `s01c_language_medium`.
- Evaluacion de tecnicas KTO con LoRA en modelos de 2B: permite medir el compromiso entre mejora en el idioma objetivo y regresion en ingles con datos publicos y revisiones fijadas.
- Generacion de respuestas aritmeticas en minangkabau para conjuntos de evaluacion tipo GSM8K: el modelo puede usarse como baseline para medir el impacto de futuros ajustes.
- Estudio de transferencia entre idiomas: al evaluar simultaneamente en `en` y `min`, permite analizar cuanto conocimiento matematico del modelo base se preserva tras el ajuste.
- Prototipado de pipelines de evaluacion con scorer numerico localizado (`numeric_match_locale`) y decodificacion determinista (temperatura 0,0).
- Base para experimentos de destilacion o ajuste adicional en minangkabau, dado que el adaptador LoRA es pequeno y el checkpoint completo esta disponible en safetensors.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0,7748 [0,752, 0,797] | 1319 | 0,7908 | -1,59 | sanggusti/gsm8k-en@7b1298ef |
| min | Checkpoint KTO nativo | 0,3260 [0,301, 0,352] | 1319 | 0,2775 | +4,85 | sanggusti/gsm8k-min@d468efb6 |

Intervalos de confianza Wilson al 95%. Delta en puntos de precision (checkpoint menos base). El modelo mejora en el idioma objetivo (`min`) y empeora ligeramente en ingles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 2B parametros y el repo pesa 3,9 GB, por lo que en fp16 rondaria los 4-5 GB de VRAM y en cuantizacion de 8 bits o 4 bits cabria en GPUs consumer.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del modelo base, una RTX 4090 o RTX 3090 seria suficiente en fp16, y GPUs de 8 GB podrian servir con cuantizacion.
- Cabe en GPU consumer: previsiblemente si, aunque no se documenta en la ficha.
- Opciones de despliegue: transformers (libreria declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El propio estudio define como referencia el modelo base Qwen/Qwen3.5-2B, con los resultados mostrados en la tabla de benchmarks (base en `min`: 0,2775; base en `en`: 0,7908).

| Modelo | Parametros | Contexto | `min` | `en` | Licencia |
|---|---|---|---|---|---|
| Este checkpoint (KTO) | 2B (base) + LoRA r=16 | no disponible | 0,3260 | 0,7748 | MIT |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | 0,2775 | 0,7908 | no disponible |
| Otros modelos de la serie s01c | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Artefacto de investigacion: la model card indica explicitamente "Research artifact; see the study reports for scope", por lo que no esta pensado para uso en produccion.
- Precision absoluta baja en el idioma objetivo: 0,3260 en `min` sobre 1319 ejemplos, insuficiente para aplicaciones reales de resolucion de problemas matematicos.
- Regresion en ingles: -1,59 puntos respecto al base, lo que indica perdida de capacidades generales tras el ajuste.
- Conjunto de entrenamiento muy pequeno (329 filas, cobertura 0,329), lo que limita la generalizacion.
- Riesgo de alucinacion y de respuestas incorrectas en aritmetica no documentado, pero esperable en un modelo de 2B ajustado con datos escasos.
- La evaluacion usa un scorer de coincidencia numerica (`numeric_match_locale`), que no captura la calidad del razonamiento intermedio.
- No se documentan sesgos conocidos ni restricciones adicionales de licencia; la licencia MIT permite uso comercial, pero el estado de investigacion desaconseja hacerlo.
- Idiomas soportados: solo se declara `min`; no hay garantia sobre otros idiomas distintos del ingles evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion en minangkabau: https://huggingface.co/datasets/sanggusti/gsm8k-min
