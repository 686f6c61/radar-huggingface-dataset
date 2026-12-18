# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r4

## Resumen
`sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r4` es un checkpoint de ajuste fino por preferencias (preference tuning) publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste fino nativo por preferencias denominado `s01c_language_medium`, con el idioma de entrenamiento `id` (indonesio), la semilla 44 y el metodo DiscOpop, que combina una perdida DPO con una perdida SFT sobre la respuesta elegida.

El modelo se ha entrenado con adaptadores LoRA (r=16, alpha=32, dropout=0.05) sobre todos los modulos lineales del transformer, usando el dataset `sanggusti/gsm8k-id-rft-pairs` (388 filas) durante 3 epocas con una longitud maxima de 3072 tokens. Se distribuye como adaptador en formato safetensors compatible con `transformers` y con endpoints, bajo licencia MIT.

Su relevancia es acotada: se trata de un artefacto de investigacion para evaluar tecnicas de preference tuning en un idioma de bajos recursos (indonesio) sobre un modelo pequeno de 2B. Los resultados publicados muestran que el ajuste no mejora la precision en indonesio respecto al modelo base (delta +0.00) y solo aporta una mejora marginal en ingles (+0.08 puntos), por lo que su interes es metodologico mas que de rendimiento.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-2B), con adaptadores LoRA sobre todos los modulos lineales |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; tamano del repo: 3.9 GB) |
| Parametros activos | No disponible (no es MoE segun la informacion proporcionada) |
| Longitud de contexto | No disponible (max_length de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Indonesio (`id`) como idioma de entrenamiento; evaluado tambien en ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA compatible con `transformers`) |

## Arquitectura y entrenamiento
El checkpoint parte de `Qwen/Qwen3.5-2B`, un transformer decoder-only de 2B parametros, y aplica un ajuste fino con LoRA de rango 16 y alpha 32 sobre todos los modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` e `in_proj_*`). El metodo de entrenamiento es DiscOpop, que combina una perdida DPO (beta=0.1, tau=0.05) con una perdida SFT sobre la respuesta elegida, ambas con peso 1.0.

El entrenamiento se realizo sobre `sanggusti/gsm8k-id-rft-pairs` (revision `8452b953798faa5f9a3fcbc00afdb335d270a1b3`, 388 filas, cobertura 0.388), con batch size efectivo de 4 (per_device 1, acumulacion 4), learning rate 5e-6, scheduler coseno con warmup del 3%, weight decay 0.0, max_grad_norm 1.0, 3 epocas, truncation_mode `keep_end` y `train_on_inputs=True`. No se indica en la informacion disponible si hubo RLHF adicional, decodificacion especulativa u otras innovaciones tecnicas.

## Capacidades
- Generacion de texto conversacional en indonesio e ingles, orientada a tareas de razonamiento matematico tipo GSM8K.
- Razonamiento aritmetico de varios pasos, evaluado con el scorer `numeric_match_locale`.
- Ajuste por preferencias (DPO + SFT) para alinear respuestas con pares de preferencia.
- Compatibilidad con `transformers` y con endpoints de inferencia.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso general: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al indonesio (entrenamiento) y al ingles (evaluacion de regresion).
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso
- Evaluacion de tecnicas de preference tuning: el checkpoint sirve como punto de comparacion controlado (misma semilla, mismo dataset, mismo metodo) para medir el efecto de DiscOpop frente a DPO puro o SFT puro en un modelo de 2B.
- Investigacion en modelos para idiomas de bajos recursos: permite reproducir experimentos de alineacion en indonesio con un dataset pequeno (388 filas) y un presupuesto de computo reducido.
- Razonamiento matematico escolar en indonesio: el modelo genera soluciones paso a paso a problemas aritmeticos de tipo GSM8K, util como linea base en benchmarks locales.
- Regresion multilingue: al evaluarse tambien en ingles, puede usarse para comprobar si el ajuste en indonesio degrada el rendimiento en otro idioma (el delta medido es +0.08 puntos, sin degradacion apreciable).
- Prototipado de asistentes conversacionales en indonesio: con 2B parametros y licencia MIT, es viable desplegarlo en entornos de desarrollo para validar flujos conversacionales antes de escalar a modelos mayores.
- Generacion de datos sinteticos de preferencia: el checkpoint puede usarse para muestrear respuestas candidatas en indonesio que alimenten posteriores rondas de anotacion o filtrado.

## Benchmarks y rendimiento
Evaluacion con scorer `numeric_match_locale`, temperatura de decodificacion 0.0, max tokens 2048, intervalos de confianza Wilson al 95%. El delta es la diferencia en puntos de precision entre el checkpoint y el modelo base evaluado en el mismo split.

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DiscOpop | 0.7915 [0.769, 0.813] | 1319 | 0.7908 | +0.08 | `sanggusti/gsm8k-en@7b1298ef` |
| id | Checkpoint nativo DiscOpop | 0.6619 [0.636, 0.687] | 1319 | 0.6619 | +0.00 | `sanggusti/gsm8k-id@4123fdb5` |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada (el recuento de parametros no esta verificado y no se debe inferir tamano de pesos ni VRAM a partir de el).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: `transformers` (libreria declarada) y endpoints compatibles; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento GSM8K-id | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r4` | No disponible (base 2B) | No disponible (entrenamiento 3072) | 0.6619 (n=1319) | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | 2B (segun nombre del modelo) | No disponible | 0.6619 (n=1319) | No disponible | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa documentada en la informacion disponible es frente al propio modelo base, que obtiene exactamente la misma precision en indonesio y 0.7908 en ingles. No se han proporcionado datos de otros modelos comparables.

## Limitaciones y advertencias
- Artefacto de investigacion: la propia model card lo declara como tal y remite a los informes del estudio para conocer su alcance.
- Sin mejora medible en el idioma objetivo: el delta en indonesio es +0.00 puntos, por lo que el ajuste no aporta ganancias de precision frente al modelo base.
- Riesgo de alucinacion: no se han publicado metricas especificas de fidelidad o alucinacion en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Cobertura de idiomas limitada: solo indonesio (entrenamiento) e ingles (evaluacion); no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, aunque el modelo base `Qwen/Qwen3.5-2B` puede tener condiciones propias que deben verificarse antes de produccion.
- Caveat de produccion: el checkpoint es un adaptador LoRA, no un modelo completo; requiere cargar el modelo base y aplicar el adaptador.
- Datos de entrenamiento reducidos: 388 filas con cobertura 0.388, lo que limita la generalizacion del ajuste.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
