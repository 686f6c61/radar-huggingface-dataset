# sanggusti/dev-gsm8k-su-dpo-discopop-lr5e6-e3-s01a-qwen35-2b-pref-r1

## Resumen

`sanggusti/dev-gsm8k-su-dpo-discopop-lr5e6-e3-s01a-qwen35-2b-pref-r1` es un checkpoint de ajuste fino por preferencias derivado de `Qwen/Qwen3.5-2B`, publicado por el usuario sanggusti como parte de un estudio de ajuste fino con preferencias nativas sobre lenguas de bajos recursos. El objetivo del trabajo es mejorar el rendimiento en tareas aritmeticas del conjunto GSM8K en idioma sundanés (`su`), un idioma de bajos recursos hablado en Java Occidental (Indonesia), mediante el metodo DiscOpop, que combina una perdida DPO con una perdida SFT sobre la respuesta elegida.

El checkpoint se entrena sobre el dataset `sanggusti/gsm8k-su-rft-pairs` (345 filas, revision fijada) durante 3 epocas con LoRA de rango 16 sobre todos los modulos lineales, con una tasa de aprendizaje de 2e-4 y programacion coseno. El autor lo etiqueta explicitamente como un checkpoint de desarrollo (piloto/smoke), no como un modelo listo para produccion.

Su relevancia es principalmente metodologica: sirve como referencia reproducible para investigar si el ajuste fino por preferencias puede mejorar el razonamiento aritmetico multilingue en modelos pequenos (2B) y en idiomas con pocos datos, y para medir el posible deterioro en el idioma de origen (ingles) tras el ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; tamano del repo 3,9 GB) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Sundanés (`su`) como idioma de entrenamiento; ingles evaluado como referencia |
| Licencia | MIT (segun la model card; el campo de licencia de la ficha de HF aparece como no disponible) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Modelo base | Qwen/Qwen3.5-2B |
| Metodo de ajuste | DiscOpop (DPO + perdida SFT sobre la respuesta elegida), LoRA |
| Dataset de entrenamiento | sanggusti/gsm8k-su-rft-pairs (345 filas) |
| Semilla | 11 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 con identificador de arquitectura `qwen3_5_text`. No se documentan en la informacion disponible detalles adicionales del base (longitud de contexto, numero exacto de parametros, composicion del preentrenamiento ni si hubo RLHF/DPO previo en el modelo original).

El ajuste fino se realiza con LoRA de rango 16 y alpha 32, dropout 0,05, sobre todos los modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y los modulos de proyeccion de estado `in_proj_qkv`, `in_proj_b`, `in_proj_a`, `in_proj_z`, `out_proj`). El entrenamiento usa batch size 4, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, max_grad_norm 1,0, weight_decay 0,0 y 3 epocas sobre 345 pares de preferencia. La innovacion tecnica destacable es el metodo DiscOpop, que anade una perdida SFT sobre la respuesta elegida a la perdida DPO estandar, con el fin de estabilizar el ajuste en regimenes de pocos datos.

## Capacidades

- Generacion de texto y razonamiento aritmetico orientado a problemas de GSM8K en sundanés.
- Ajuste por preferencias para alinear respuestas con pares elegidos/rechazados del dataset `gsm8k-su-rft-pairs`.
- Evaluacion con scorer `numeric_match_locale` (comparacion numerica con normalizacion local) a temperatura 0,0 y maximo 2048 tokens.
- Capacidad multilingue limitada: el entrenamiento se centra en `su`, con evaluacion de control en ingles.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- No se documenta soporte de etiquetas think en la informacion disponible.

## Casos de uso

- Investigacion en ajuste fino por preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 11, hiperparametros documentados) frente a otros metodos DPO/SFT en el estudio s01a_language_medium.
- Evaluacion de razonamiento aritmetico en sundanés: permite medir la precision en GSM8K-su (23,43 % en dev) y comparar con el base fijado para cuantificar la ganancia o perdida del ajuste.
- Control de deriva multilingue: al evaluarse tambien en GSM8K-en (79,00 %), se puede analizar cuanto rendimiento en ingles se conserva tras el ajuste en sundanés.
- Reproduccion de experimentos: los hiperparametros y la revision del dataset estan fijados, lo que permite replicar el entrenamiento en entornos academicos con GPU de gama media.
- Generacion de pares de preferencia sinteticos: el modelo ajustado puede usarse como generador candidato para ampliar el dataset `gsm8k-su-rft-pairs` en un bucle de RFT.
- Analisis de calibracion de scorers: el uso de `numeric_match_locale` con intervalos de Wilson 95 % permite estudiar la fiabilidad de metricas numericas en idiomas con formatos numericos locales distintos.
- Docencia y prototipado: como checkpoint de 2B con licencia MIT, es adecuado para practicas de ajuste fino con LoRA en cursos de NLP.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| su | dev eval (fuera de la matriz) | 0,2343 [0,212, 0,258] | 1319 | ? | ? | sanggusti/gsm8k-su@f1708e79 |
| en | dev eval (fuera de la matriz) | 0,7900 [0,767, 0,811] | 1319 | ? | ? | sanggusti/gsm8k-en@7b1298ef |

Los intervalos son Wilson al 95 %. El autor no reporta los valores del modelo base ni el delta en la informacion disponible. El scorer es `numeric_match_locale` con temperatura 0,0 y maximo 2048 tokens.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el tamano del repo es de 3,9 GB en safetensors, lo que sugiere un modelo de la clase 2B, pero el recuento de parametros no esta verificado y no se debe inferir VRAM a partir de el.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado; por la clase del base (Qwen3.5-2B) es plausible en GPU de consumo con cuantizacion, pero no hay datos verificados.
- Opciones de despliegue: transformers (libreria declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-2B + DiscOpop) | No disponible (base 2B) | No disponible | su: 0,2343; en: 0,7900 | MIT | Hugging Face (57 descargas) |
| Qwen/Qwen3.5-2B (base) | 2B (segun nombre) | No disponible | No reportado en la informacion | No disponible | Hugging Face |
| Alternativas DPO/SFT del mismo estudio s01a | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Checkpoint de desarrollo (piloto/smoke): el propio autor advierte que los hiperparametros mas alla del nombre de la ejecucion no estan registrados en el repo.
- Precision baja en sundanés (23,43 % en dev), muy inferior a la de ingles (79,00 %), lo que indica que el ajuste no resuelve el problema de razonamiento aritmetico en el idioma objetivo.
- No se reportan los valores del base ni el delta, por lo que no se puede confirmar si el ajuste mejora o degrada respecto al modelo original.
- Riesgo de alucinacion en problemas aritmeticos multilingues no cuantificado.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: la model card declara MIT, pero el campo de licencia de la ficha de HF aparece como no disponible; conviene verificar la licencia del modelo base Qwen3.5-2B antes de uso comercial.
- Limitaciones de contexto e idioma: no se documenta la longitud de contexto; el soporte multilingue se limita a sundanés e ingles en la evaluacion.
- No apto para produccion sin evaluacion adicional: es un checkpoint de investigacion con 57 descargas y 0 likes.
- El recuento de parametros del repo no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-su-dpo-discopop-lr5e6-e3-s01a-qwen35-2b-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluacion (su): https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluacion (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
