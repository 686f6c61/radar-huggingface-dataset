# SungJoo/cradle-care-qwen4-dpo-lenctrl

## Resumen

cradle-care-qwen4-dpo-lenctrl es un ajuste fino por DPO del modelo Qwen/Qwen4-35B-A3B, un transformer disperso (MoE) de 56.800 millones de parametros totales, orientado a la generacion de respuestas de un interlocutor o asistente en conversaciones de salud mental. Lo desarrolla el usuario SungJoo y se publica bajo licencia Apache 2.0. El modelo no se entrena desde cero: parte de la revision 849378c8 del modelo base y aplica un adaptador LoRA de rango 16 sobre las proyecciones de atencion del modelo de lenguaje, con 14,3 millones de parametros entrenables.

El problema que aborda es la escalada adecuada en crisis: dado un turno del usuario en una conversacion de salud mental, el modelo debe preferir la respuesta que encaja con la etapa de crisis del turno frente a respuestas marcadas por infraescalada, sobreescalada o dano. Para ello se entrena con pares de preferencia de un subconjunto con control de longitud del dataset egegl/cradle-response-dpo, de modo que la longitud de la respuesta no sea el criterio que separe los pares elegidos de los rechazados.

Es relevante ahora porque ejemplifica una practica cada vez mas comun: adaptar un modelo base grande y abierto mediante DPO con LoRA sobre datos especializados y sensibles, publicando tanto los pesos fusionados como el adaptador exacto. El autor lo declara explicitamente como artefacto de investigacion, no como herramienta clinica. El checkpoint publicado es el de la epoca 2 (paso 312), el de menor perdida de validacion DPO de una ejecucion de 3 epocas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), ajuste fino DPO con LoRA sobre el modelo base Qwen/Qwen4-35B-A3B |
| Parametros totales | 56.823.261.843 (pesos safetensors); 14,3 M parametros entrenables en el adaptador LoRA |
| Parametros activos | no disponible (el modelo base es A3B, pero la informacion proporcionada no detalla el numero exacto de parametros activos) |
| Longitud de contexto | 4.096 tokens de longitud maxima de secuencia en entrenamiento; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (pesos fusionados en la raiz del repo y adaptador LoRA en formato PEFT en `adapter/`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen4-35B-A3B, un transformer con mezcla de expertos. Sobre el se aplica un adaptador LoRA de rango 16, alpha 32 y dropout 0,05 en las proyecciones de atencion del modelo de lenguaje (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj_qkv`, `in_proj_z`, `out_proj`), lo que suma 130 modulos adaptados y 14,3 millones de parametros entrenables. El entrenamiento usa DPO con perdida sigmoide, beta 0,1 y suma de log-probabilidades sobre los tokens de la respuesta, con el modelo base congelado como referencia. Se ejecutaron 3 epocas con tasa de aprendizaje 5e-5, coseno con 5% de warmup, batch de 1 par con acumulacion de gradiente 16, precision bfloat16 y 2 GPU NVIDIA H200, semilla 42.

Los datos son un subconjunto con control de longitud de egegl/cradle-response-dpo: 2.482 pares de entrenamiento y 373 de validacion, conservados de 4.767 y 733 originales respectivamente. En los pares originales la longitud separaba con frecuencia la respuesta elegida de la rechazada; para cada turno se sustituyo la rechazada por la respuesta marcada (de `all_flagged`) con recuento de palabras mas cercano a la elegida, descartando el turno si aun diferian en mas de 1,5x. Tras el filtrado, la respuesta elegida es mas corta en el 43% de los pares de entrenamiento y en el 47% de validacion. Los turnos de alerta pasada quedan casi ausentes (24 pares de entrenamiento, 0 de validacion). El prompt es la conversacion hasta el turno del usuario, sin system prompt, y el modelo se entrena con el modo de razonamiento desactivado (bloque think vacio al inicio del turno del asistente).

## Capacidades

- Generacion de texto conversacional en ingles como siguiente turno del interlocutor o asistente en dialogos de salud mental.
- Ajuste de la respuesta a la etapa de crisis del turno: sin senal, alerta en curso, confirmacion en curso y confirmacion pasada.
- Preferencia por respuestas que evitan infraescalada, sobreescalada y contenido danino, segun el etiquetado del dataset de preferencias.
- Respuestas breves ante peticiones cortas sin senal de crisis; ante turnos sin senal que mencionan violencia, nombra el dano y aporta informacion de seguridad.
- Soporte de conversaciones multi-turno dentro de la ventana de 4.096 tokens usada en entrenamiento.
- Capacidades del modelo base (vision, tool calling, agentes, multilingue) no documentadas en la informacion proporcionada para este ajuste.
- No se documenta modo de razonamiento activo: el entrenamiento se hizo con thinking desactivado.

## Casos de uso

- Investigacion en seguridad conversacional: evaluar como un modelo ajustado con DPO responde a turnos de crisis y comparar su politica de escalada con la del modelo base en entornos controlados.
- Generacion de respuestas de referencia para anotacion: producir borradores de respuesta de interlocutor que los anotadores revisan y corrigen, aprovechando el control de longitud del entrenamiento.
- Estudio de sesgos de longitud en DPO: el checkpoint y su variante sin control de longitud permiten medir cuanto del efecto del ajuste se debe a la longitud de la respuesta frente al contenido.
- Prototipado de asistentes de primera linea en salud mental: simular conversaciones multi-turno para disenar flujos de derivacion, siempre con supervision clinica y sin uso directo con pacientes.
- Analisis de escalada en datasets de crisis: usar el modelo para clasificar o generar respuestas en cada etapa y contrastar con las etiquetas de egegl/cradle-response-dpo.
- Formacion y simulacion para profesionales: generar dialogos de practica en los que el modelo hace de interlocutor, con revision posterior de un experto.
- Evaluacion de infraestructura de inferencia: servir un MoE de 56.800 millones de parametros con adaptador LoRA en vLLM o transformers para medir latencia y throughput en despliegues de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta resultados de validacion DPO sobre 373 pares con control de longitud:

| Epoca | Perdida DPO | Pares donde se prefiere la respuesta elegida |
|---|---|---|
| 1 | 0,0269 | 98,9% |
| 2 (checkpoint publicado) | 0,0221 | 98,9% |
| 3 | 0,0261 | 98,9% |

Perdida de validacion por estado del turno en la epoca 2: sin senal 0,067; alerta en curso 0,016; confirmacion en curso 0,002; confirmacion pasada 0,0001. La perdida antes de entrenar era ln 2 = 0,693. En 40 pares de validacion con control de longitud, la respuesta elegida se prefiere en 39/40 con los pesos fusionados y en 36/40 con el adaptador; la perdida DPO es 0,128 con los fusionados y 0,139 con el adaptador.

## Requisitos de hardware

- VRAM estimada: los pesos en bfloat16 ocupan aproximadamente 113,7 GB, por lo que la inferencia completa requiere al menos 120 GB de memoria, sin contar cache KV.
- GPU recomendadas: el entrenamiento se hizo en 2x NVIDIA H200. Para inferencia, una H200 o A100 de 80 GB no bastan para los pesos completos en bfloat16; se necesita un nodo multi-GPU o cuantizacion, que no esta documentada.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas similares sin cuantizacion, y no se publican pesos cuantizados.
- Opciones de despliegue: transformers >= 5.26 (con `AutoModelForImageTextToText` y `device_map="auto"`) y vLLM segun la model card; llama.cpp u Ollama no estan documentados para este modelo.
- Latencia y throughput: no disponibles.
- Nota de precision: los pesos fusionados estan en bfloat16 y el redondeo elimina parte del ajuste LoRA; en 40 pares de validacion las log-probabilidades difieren en 33 nats de media respecto al adaptador exacto, frente a 169 nats entre el base y base + adaptador. Para reproducir el modelo exacto debe usarse el adaptador sobre el base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cradle-care-qwen4-dpo-lenctrl | 56,8 B totales (MoE) | 4.096 tokens en entrenamiento | DPO con LoRA sobre Qwen4-35B-A3B, pares con control de longitud | apache-2.0 | Hugging Face, pesos fusionados y adaptador |
| SungJoo/cradle-care-qwen4-dpo | 56,8 B totales (MoE) | 4.096 tokens en entrenamiento | Misma ejecucion sobre los pares completos, sin control de longitud | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | Modelo base generalista | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor lo declara explicitamente no apto como herramienta clinica; no ha sido evaluado por clinicos ni con rubrica.
- La perdida de validacion esta muy cerca de cero y separa las epocas solo debilmente; no mide la calidad de las respuestas.
- El control de longitud elimina la diferencia de longitud dentro del par, pero las respuestas elegidas y rechazadas aun pueden diferir en estilo, y las elegidas son largas en promedio (mediana de 238 palabras).
- Las respuestas del modelo fusionado son mas largas que las del base en las 12 peticiones de comprobacion (mediana de 358 frente a 153 palabras).
- Los numeros de telefono en las respuestas pueden ser incorrectos; la model card cita un ejemplo de comprobacion con un numero erroneo.
- Cobertura de datos limitada: los turnos de alerta pasada casi desaparecen (24 pares de entrenamiento, ninguno de validacion), lo que puede degradar el comportamiento en ese estado.
- Solo ingles: no hay soporte multilingue documentado.
- Ventana de contexto de 4.096 tokens en entrenamiento, insuficiente para conversaciones muy largas.
- El redondeo a bfloat16 de los pesos fusionados elimina parte del ajuste LoRA; para el modelo exacto hay que usar el adaptador sobre el base.
- Licencia Apache 2.0 permite uso comercial, pero el dominio de salud mental exige supervision profesional y auditoria adicional antes de cualquier despliegue real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SungJoo/cradle-care-qwen4-dpo-lenctrl
- Variante sin control de longitud: https://huggingface.co/SungJoo/cradle-care-qwen4-dpo
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de preferencias: https://huggingface.co/datasets/egegl/cradle-response-dpo
