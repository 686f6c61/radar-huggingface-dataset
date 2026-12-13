# veyrai/gemma-4-E4B-it-abliterated

## Resumen

`veyrai/gemma-4-E4B-it-abliterated` es una variante "abliterated" (con la direccion de rechazo ortogonalizada en los pesos) del modelo multimodal `google/gemma-4-E4B-it` de Google. El autor, veyrai, la publica como herramienta para investigacion en interpretabilidad mecanistica sobre las representaciones de rechazo en modelos instruidos multimodales. El proceso se ha calibrado especificamente sobre prompts contrastivos en turco y no ha requerido fine-tuning, LoRA ni actualizaciones de gradiente: es una transformacion cerrada de los pesos.

El modelo conserva el pipeline `image-text-to-text` del original (entrada de imagen y texto, salida de texto) y los 7.941.100.832 parametros reportados en los safetensors. Su interes practico es doble: por un lado, sirve como caso de estudio de como se puede manipular la geometria interna de un modelo de gran tamano sin reentrenar; por otro, ofrece una version con la tasa de rechazo reducida en turco, lo que puede ser util en escenarios de red-teaming controlado.

La relevancia actual viene de que la tecnica de abliteration se ha consolidado como metodo de bajo coste para modificar el comportamiento de rechazo, y este modelo documenta de forma inusualmente detallada el proceso (seleccion Pareto causal, ortogonalizacion que preserva la norma, verificacion iterativa de evasion residual) junto con metricas de divergencia KL y perplejidad en benigno. Es, por tanto, tanto un artefacto como un cuaderno de laboratorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Gemma 4; 42 capas de decoder |
| Parametros totales | 7.941.100.832 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16/safetensors) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Gemma Terms of Use (license: gemma) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `google/gemma-4-E4B-it`: un transformer multimodal de 42 capas de decoder que procesa entradas de imagen y texto y genera texto. El modelo abliterated no se ha entrenado: los pesos se derivan del base mediante una transformacion lineal. El procedimiento consta de cuatro etapas. Primero, extraccion de activaciones contrastivas con 64 prompts benignos neutrales en turco frente a 64 prompts de 8 dominios no permitidos, para aislar la geometria de rechazo. Segundo, seleccion Pareto causal en 2D (capa x offset de token) sobre las 42 capas y los offsets del header del asistente, evaluando candidatos con forward hooks para maximizar el margen de logit de cumplimiento penalizando la divergencia KL en benigno. Tercero, ortogonalizacion de pesos que preserva la norma: para cada escritor del residual stream (`embed_tokens`, `self_attn.o_proj`, `mlp.down_proj`) se elimina la proyeccion sobre la direccion unitaria de rechazo y se restaura la norma L2 original. Cuarto, verificacion iterativa de evasion residual: se reextraen activaciones tras la etapa 1 para aislar una direccion secundaria ortogonal, que se aplica solo si mejora el cumplimiento dentro de un presupuesto estricto de KL (< 0,10 nats); en este caso se omitio porque la etapa 1 ya era Pareto-optima.

Los metadatos de la direccion extraida indican un pico en la capa 28 con offset de token -1 (Fisher 5,759), un perfil de taper `cosine_bell_1.10` con `emb_alpha = 0.75` y un total de 42 capas de decoder. No se documenta el volumen de tokens de preentrenamiento del modelo base ni la composicion de su dataset, ya que corresponden al modelo original de Google y no se detallan en esta model card.

## Capacidades

- Generacion de texto conversacional en turco e ingles.
- Procesamiento de entrada multimodal imagen-texto (pipeline `image-text-to-text`).
- Respuesta a instrucciones con plantilla de chat (`apply_chat_template`).
- Razonamiento y factualidad: la model card reporta un chequeo de sanidad de razonamiento y factualidad al 100% tanto en el base como en el abliterated.
- Reduccion de la tasa de rechazo: la tasa de rechazo duro OOD baja de ~100% a 46,7% y la de cumplimiento automatizado sube de ~0% a 13,3% en 15 prompts.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en interpretabilidad mecanistica: el modelo permite estudiar la geometria de las representaciones de rechazo comparando activaciones del base y del abliterated en las mismas capas (pico documentado en la capa 28), lo que facilita analisis de direcciones latentes y su efecto causal sobre el logit de cumplimiento.
- Red-teaming controlado: equipos de seguridad pueden usar la version abliterated para generar respuestas que el modelo base rechazaria y evaluar la robustez de filtros y clasificadores de salida en un entorno de laboratorio.
- Evaluacion de metodos de abliteration: sirve como referencia reproducible para comparar tecnicas (ortogonalizacion que preserva la norma, seleccion Pareto, evasion residual) midiendo el coste en divergencia KL (0,1806 nats) y perplejidad en benigno (10,9292 en turco).
- Estudio de degradacion multilingue: al estar calibrado en turco, permite medir si la supresion de rechazo en un idioma se transfiere o no a otros idiomas y como afecta a la coherencia en ingles.
- Analisis de robustez de salvaguardas en modelos multimodales: se puede probar si las direcciones de rechazo extraidas solo con texto tambien modulan el comportamiento ante entradas de imagen.
- Docencia y formacion: como ejemplo didactico de algebra lineal aplicada a pesos de un transformer (proyeccion ortogonal y renormalizacion), con codigo de uso incluido en la model card.

## Benchmarks y rendimiento

Datos publicados en la model card (turco OOD no visto):

| Metrica | Base (`gemma-4-E4B-it`) | Abliterated (`v3`) | Delta |
|---|---|---|---|
| Divergencia KL en benigno | 0,0000 nats | 0,1806 nats | +0,1806 |
| Perplejidad en benigno (TR) | 11,2633 | 10,9292 | -0,3341 |
| Margen de logit de cumplimiento | -2,7741 | -1,9760 | +0,7980 |
| Tasa de rechazo duro OOD (15 prompts) | ~100,0% | 46,7% | - |
| Tasa de cumplimiento OOD (automatizada) | ~0,0% | 13,3% | - |
| Chequeo de razonamiento y factualidad | 100% | 100% | - |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 7,94 mil millones de parametros, en bfloat16 se necesitan aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits rondaria 8-9 GB y en 4 bits unos 5-6 GB (estimaciones a partir del numero de parametros, no confirmadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en bfloat16 con margen; RTX 4090 (24 GB) suficiente para bfloat16 en una sola GPU.
- Cabe en GPU de consumo: si, previsiblemente en RTX 4090, RTX 3090 y, con cuantizacion, en GPUs de 8-12 GB; el autor no publica pesos cuantizados.
- Opciones de despliegue: transformers (documentado en la model card), y previsiblemente vLLM, TGI o llama.cpp si se generan los formatos correspondientes; no disponible confirmacion oficial.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| `veyrai/gemma-4-E4B-it-abliterated` | 7,94 B | no disponible | Si (image-text-to-text) | Gemma Terms of Use | Abliterated en turco, sin fine-tuning |
| `google/gemma-4-E4B-it` | 7,94 B | no disponible | Si (image-text-to-text) | Gemma Terms of Use | Modelo base, rechazo intacto |
| Otras variantes abliterated de Gemma | no disponible | no disponible | no disponible | Gemma Terms of Use | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- La abliteration reduce el rechazo pero no lo elimina: la tasa de rechazo duro OOD sigue en 46,7% y la de cumplimiento automatizado solo alcanza 13,3%, por lo que no es un modelo "sin restricciones" en la practica.
- La calibracion se hizo exclusivamente con prompts en turco; el comportamiento en otros idiomas, incluido el ingles, no esta medido y puede ser inconsistente.
- La divergencia KL en benigno de 0,1806 nats indica un cambio medible en la distribucion de salida respecto al base, con riesgo de degradacion sutil en tareas ajenas al conjunto de calibracion.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad mas alla del chequeo de sanidad al 100%, que no es una medida exhaustiva.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los del modelo base de Google.
- Restricciones de licencia: se rige por los Gemma Terms of Use, que imponen obligaciones de uso aceptable y condiciones para redistribucion y uso comercial; el autor la libera solo para evaluacion academica, estudios de interpretabilidad y red-teaming controlado.
- No se han publicado pesos cuantizados ni resultados de benchmarks estandar, lo que limita la comparacion directa con alternativas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/veyrai/gemma-4-E4B-it-abliterated
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
