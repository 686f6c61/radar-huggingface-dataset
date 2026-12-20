# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r2

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r2` es un checkpoint de ajuste fino por preferencias publicado por el usuario sanggusti sobre el modelo base Qwen/Qwen3.5-2B. Se trata de un adaptador LoRA entrenado con el metodo KTO (Kahneman-Tversky Optimization) dentro de un estudio denominado "native-preference-tuning" (configuracion `s01c_language_medium`), orientado a mejorar el razonamiento matematico en javanes (`jv`), un idioma de bajos recursos.

El modelo deriva de Qwen3.5-2B, un transformer de aproximadamente 2.000 millones de parametros, y se entrena sobre un subconjunto de 325 filas del dataset `sanggusti/gsm8k-jv-rft-pairs`. Su relevancia radica en que documenta de forma reproducible el efecto de un ajuste por preferencias con LoRA sobre un modelo pequeno y multilingue en una tarea concreta (GSM8K en javanes), con evaluaciones comparativas frente al modelo base tanto en javanes como en ingles.

Es un artefacto de investigacion mas que un modelo de produccion: la propia model card lo etiqueta como "research artifact" y no proporciona informacion detallada sobre arquitectura interna, datos de preentrenamiento ni cuantizaciones disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | No disponible (el modelo base es Qwen/Qwen3.5-2B; el recuento de parametros del checkpoint no esta verificado) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (la configuracion de entrenamiento usa `max_length` de 3072 tokens) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors en el repo) |
| Idiomas soportados | Javanes (`jv`) como idioma objetivo; el modelo base Qwen3.5-2B es multilingue, pero no se detalla la cobertura |
| Licencia | MIT |
| Formato de pesos | Safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B y aplica un ajuste fino con LoRA de rango 16 (`lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`) sobre todos los modulos lineales, incluyendo proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`), proyecciones de la MLP (`gate_proj`, `up_proj`, `down_proj`) y proyecciones especificas de la arquitectura Qwen3.5 (`in_proj_z`, `in_proj_qkv`, `in_proj_b`, `in_proj_a`, `out_proj`), lo que sugiere componentes hibridos o de atencion lineal en el modelo base.

El entrenamiento usa KTO como funcion de perdida (`loss_type=kto`, `beta=0.1`), con un regimen de 3 epocas, `learning_rate=5e-06`, `batch_size=4` (con `per_device_batch_size=2` y `gradient_accumulation_steps=2`), scheduler coseno con `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0` y `max_length=3072`. Se entrena sobre 325 filas del dataset `sanggusti/gsm8k-jv-rft-pairs` (revision `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`), con `train_on_inputs=True` y semilla 22. No se documenta el uso de RLHF adicional, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento matematico en javanes, evaluado con el scorer `numeric_match_locale` sobre GSM8K traducido.
- Ajuste por preferencias orientado a respuestas correctas en problemas de aritmetica de nivel escolar (GSM8K).
- Capacidad multilingue heredada del modelo base Qwen3.5-2B, con evaluacion de regresion en ingles (0.7983 de precision frente a 0.7908 del base).
- Soporte de conversacion multi-turno segun la etiqueta `conversational` del repositorio.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Investigacion academica sobre ajuste por preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 22, configuracion `s01c_language_medium`) para medir el efecto de KTO con LoRA sobre GSM8K en javanes frente al modelo base.
- Evaluacion de regresion multilingue: permite comprobar que el ajuste en javanes no degrada el rendimiento en ingles (delta de +0.76 puntos en el split de evaluacion en ingles).
- Prototipado de tutoria matematica en javanes: el modelo puede resolver problemas aritmeticos de nivel escolar en ese idioma, aunque con una tasa de acierto del 28,28 %, adecuada solo para experimentacion, no para uso educativo real sin validacion humana.
- Generacion de datos sinteticos en javanes: como modelo de 2B ajustado por preferencias, puede emplearse para producir pares de respuestas candidatas que alimenten pipelines de destilacion o filtrado en proyectos de investigacion.
- Estudio de metodos de alineacion: la configuracion de hiperparametros (LoRA r=16, KTO con beta=0.1, 3 epocas) sirve de receta base para replicar el experimento con otros idiomas o datasets.
- Benchmarking de adaptadores LoRA: el repo (3,9 GB, safetensors) permite integrar el adaptador en pipelines de `transformers` para comparar latencia y precision frente a otros checkpoints de la misma serie.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura de decodificacion 0.0, maximo de 2048 tokens e intervalos de confianza Wilson al 95 %. La referencia base es el modelo Qwen/Qwen3.5-2B evaluado en el mismo split.

| Eval | Condicion | Precision | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0.7983 [0.776, 0.819] | 1319 | 0.7908 | +0.76 | `sanggusti/gsm8k-en@7b1298ef` |
| jv | Checkpoint KTO nativo | 0.2828 [0.259, 0.308] | 1319 | 0.2350 | +4.78 | `sanggusti/gsm8k-jv@2b92d78b` |

El delta se expresa en puntos de precision (checkpoint menos base). El ajuste mejora el rendimiento en javanes en 4,78 puntos y mantiene (con una ligera mejora) el rendimiento en ingles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El modelo base es de 2B parametros; el repo ocupa 3,9 GB en safetensors, lo que sugiere pesos en precision de 16 bits o similar, pero el recuento de parametros del checkpoint no esta verificado y no se debe inferir VRAM a partir del tamano del repo.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del modelo base (2B), cabria esperar ejecucion en GPUs consumer de gama media-alta, pero no hay datos confirmados.
- Opciones de despliegue: la libreria declarada es `transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r2 (este) | Base 2B (checkpoint no verificado) | No disponible | MIT | Checkpoint KTO con LoRA sobre Qwen3.5-2B, orientado a GSM8K en javanes |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | No disponible en esta ficha | Referencia de evaluacion: 0.2350 en jv y 0.7908 en en |
| Otros checkpoints de la serie `s01c_language_medium` | Base 2B | No disponible | MIT (segun este repo) | Misma configuracion de estudio con distintas semillas o metodos; no se detallan en la informacion disponible |

No se dispone de datos suficientes para comparar con alternativas externas de la misma categoria (modelos de 2B ajustados para matematicas en idiomas de bajos recursos).

## Limitaciones y advertencias

- Artefacto de investigacion: la model card lo declara explicitamente como "Research artifact" y remite a los informes del estudio para conocer el alcance; no esta pensado para uso en produccion.
- Precision baja en javanes: 28,28 % de acierto en GSM8K-jv, insuficiente para aplicaciones reales sin supervision humana.
- Datos de entrenamiento muy reducidos: solo 325 filas del dataset `gsm8k-jv-rft-pairs`, lo que limita la generalizacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta; en tareas aritmeticas de nivel escolar el modelo falla en aproximadamente el 72 % de los casos en javanes.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, aunque el caracter de investigacion del checkpoint desaconseja su despliegue directo.
- Cobertura de idiomas: solo se evalua javanes e ingles; no hay datos de otros idiomas.
- No se documentan cuantizaciones (GGUF, AWQ, GPTQ) ni formatos optimizados para inferencia local.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluacion en javanes: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
