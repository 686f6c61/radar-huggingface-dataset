# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r6

## Resumen

`gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r6` es un checkpoint experimental de ajuste fino por preferencias desarrollado por el usuario sanggusti sobre el modelo base Qwen/Qwen3.5-2B. El modelo se ha entrenado con el metodo DiscOpop (una combinacion de DPO y perdida SFT sobre la respuesta elegida) para mejorar el razonamiento aritmetico en el idioma min (minangkabau), una lengua de Indonesia con pocos recursos. El conjunto de datos empleado es `sanggusti/gsm8k-min-rft-pairs`, con 329 filas de pares de preferencia derivados de GSM8K traducido a min.

Se trata de un artefacto de investigacion, no de un modelo de proposito general: forma parte de un estudio mas amplio sobre ajuste fino nativo por preferencias (serie `s01c_language_medium`), con semilla 66. El entrenamiento se realizo mediante LoRA (r=16, alpha=32, todos los modulos lineales) durante 3 epocas con una longitud maxima de 3072 tokens. Su relevancia radica en documentar si el ajuste por preferencias mejora el rendimiento en un idioma de bajos recursos sin degradar el ingles, y en publicar resultados de evaluacion con intervalos de confianza de Wilson.

El checkpoint esta publicado con licencia MIT, en formato safetensors y compatible con la libreria transformers. El tamaño del repositorio es de 3,9 GB, aunque el autor advierte que el recuento de parametros no esta verificado y no debe inferirse de el.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura Qwen3.5, segun el modelo base `Qwen/Qwen3.5-2B`) |
| Parametros totales | no disponible (el recuento no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenamiento con `max_length` = 3072) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | min (minangkabau); evaluacion tambien en ingles |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-2B |
| Metodo de ajuste | LoRA (r=16, alpha=32, dropout=0.05, todos los modulos lineales) + DiscOpop (DPO + SFT) |
| Dataset de entrenamiento | sanggusti/gsm8k-min-rft-pairs (329 filas, revision 1294e188...) |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5. Sobre el se aplica un ajuste fino con LoRA sobre todos los modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` e `in_proj_*`), lo que indica que el modelo base incorpora proyecciones de atencion lineal o hibridas (in_proj_a, in_proj_b, in_proj_qkv, in_proj_z). El rango de LoRA es 16, con alpha 32 y dropout 0.05.

El entrenamiento emplea el metodo DiscOpop, una variante de optimizacion por preferencias que combina una perdida DPO (beta=0.1, tau=0.05) con una perdida SFT sobre la respuesta elegida, ambas con peso 1.0. Los hiperparametros incluyen batch efectivo de 4 (batch 1 por dispositivo, acumulacion 4), learning rate 5e-6, scheduler coseno con 0.5 ciclos, warmup ratio 0.03, weight decay 0.0, 3 epocas, `max_length` 3072, truncation `keep_end` y `train_on_inputs` activado. El conjunto de datos contiene 329 filas con cobertura 0.329 sobre el split de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento aritmetico orientado a problemas de tipo GSM8K (problemas verbales de matematicas de primaria).
- Capacidad multilingue limitada: entrenado especificamente para min (minangkabau) y evaluado tambien en ingles.
- Ajuste por preferencias (DiscOpop) para alinear las respuestas con pares elegidos/rechazados.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- Soporte de conversacion segun los tags (`conversational`), aunque no se detallan formatos de prompt en la model card.

## Casos de uso

- Investigacion sobre ajuste por preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 66, revisiones fijadas de datasets) para medir el efecto de DiscOpop frente al modelo base en min.
- Evaluacion de regresion en ingles: al incluir resultados en GSM8K en ingles, permite analizar si el ajuste en min degrada el rendimiento en ingles (delta de -0.30 puntos).
- Generacion de soluciones aritmeticas en minangkabau: util para prototipos de tutoria matematica en escuelas locales donde se ensena en min.
- Baseline para estudios de transferencia entre idiomas: comparar el rendimiento nativo en min (0.2858) con el rendimiento en ingles (0.7877) para cuantificar la brecha de recursos.
- Experimentos de ablacion de hiperparametros: el checkpoint documenta exhaustivamente LoRA, beta, tau y scheduler, lo que facilita reproducir o variar configuraciones.
- Generacion de pares de preferencia sinteticos: como modelo ajustado con DPO, puede usarse para generar respuestas candidatas en pipelines de anotacion de datos en min.

## Benchmarks y rendimiento

Los resultados publicados en la model card usan el scorer `numeric_match_locale`, decodificacion con temperatura 0.0, max tokens 2048 e intervalos de confianza de Wilson al 95%. La referencia base es el modelo base fijado evaluado en el mismo split.

| Evaluacion | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DiscOpop | 0.7877 [0.765, 0.809] | 1319 | 0.7908 | -0.30 | sanggusti/gsm8k-en@675872dd |
| min | Checkpoint nativo DiscOpop | 0.2858 [0.262, 0.311] | 1319 | 0.2775 | +0.83 | sanggusti/gsm8k-min@d468efb6 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El autor advierte explicitamente que no se infiera el tamaño de pesos ni la VRAM a partir del recuento de parametros no verificado. El repositorio ocupa 3,9 GB, lo que da una cota superior orientativa del peso en disco, pero no confirma el tamaño real de los tensores.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado; depende del tamaño real de pesos del modelo base Qwen3.5-2B, no verificado en esta ficha.
- Opciones de despliegue: compatible con transformers (pipeline `text-generation`). No se documentan soportes para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r6 (este) | no verificado | no disponible | MIT | LoRA + DiscOpop sobre Qwen3.5-2B, idioma min | Hugging Face, 121 descargas |
| Qwen/Qwen3.5-2B (modelo base) | 2B (segun nombre del modelo) | no disponible en esta ficha | no disponible en esta ficha | Modelo base multilingue | Hugging Face |
| Otros checkpoints de la serie s01c_language_medium | no disponible | no disponible | MIT (segun este checkpoint) | Variantes de hiperparametros/semillas del mismo estudio | No referenciados en la informacion disponible |

No se dispone de datos de benchmarks para los modelos comparables dentro de la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa mas alla de las cifras del propio checkpoint frente a su base.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor indica explicitamente "Research artifact; see the study reports for scope". No esta pensado para uso en produccion sin validacion adicional.
- Rendimiento bajo en min: precision de 0.2858 en GSM8K-min, muy inferior al 0.7877 en ingles; la brecha de recursos persiste tras el ajuste.
- Regresion leve en ingles: delta de -0.30 puntos en GSM8K-en, dentro de los intervalos de confianza, pero debe monitorizarse en usos multilingues.
- Recuento de parametros no verificado: no debe inferirse tamaño de pesos, VRAM ni requisitos de despliegue a partir de el.
- Capacidades no documentadas: no hay evidencia de tool calling, agentes, vision, audio ni modo de razonamiento; no asumir su disponibilidad.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible, pero el entrenamiento con 329 filas de un unico dataset de preferencias limita la generalizacion.
- Licencia MIT: permite uso comercial, pero al ser un checkpoint de investigacion conviene revisar los terminos del modelo base Qwen3.5-2B, no incluidos en esta ficha.
- Idiomas: solo se documenta min y evaluacion en ingles; el comportamiento en otros idiomas no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r6
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion en min: https://huggingface.co/datasets/sanggusti/gsm8k-min
