# vamskrish/shamverse-text-4b

## Resumen

ShamVerse Text 4B es un adaptador PEFT (LoRA con QLoRA en entrenamiento) sobre el modelo base Qwen/Qwen3.5-4B, publicado por el usuario vamskrish. Su objetivo es acotado: responder preguntas en ingles sobre registros cortos suministrados en el propio prompt (grounded question answering) devolviendo un objeto JSON con la respuesta exacta y el identificador del registro que la respalda, o una abstención explícita cuando la evidencia falta o los registros entran en conflicto.

El adaptador no es un ajuste de instrucciones general ni un modelo de razonamiento: es una prueba de concepto de investigacion (etiqueta research-preview) centrada en la fiabilidad de la citacion de fuentes. La ventana de contexto nativa de Qwen3.5-4B no se documenta; el entrenamiento se limito a secuencias de 512 tokens, por lo que las entradas mas largas no estan verificadas.

Con 35 descargas y una licencia Apache 2.0, es relevante para desarrolladores interesados en patrones de "answer with citation or abstain" sobre modelos de 4B y en evaluar la viabilidad de adaptadores LoRA pequenos (rango 8) sobre bases multimodales usando solo su ruta de texto.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank 8, alpha 16) sobre Qwen/Qwen3.5-4B, atencion de lenguaje; ruta de texto unicamente |
| Parametros totales | No disponible (adaptador PEFT; parametros del adaptador no documentados) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (entrenado con tope de 512 tokens; ventana nativa de la base no indicada) |
| Tipos de cuantizacion | No se publican pesos cuantizados; el entrenamiento uso QLoRA; existe verificacion de exportacion FP16 (9.08 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json), libreria PEFT |

## Arquitectura y entrenamiento

El flujo es: pregunta mas registros fuente numerados, plantilla de chat y tokenizador de Qwen3.5, ruta de texto del modelo base con LoRA en proyecciones query y value de la atencion de lenguaje, y salida JSON con la respuesta y el registro citado. Qwen3.5-4B es multimodal, pero solo se entrenó y evaluó su ruta de texto; no hay evaluación de vision. Los LoRA usan rango 8 y alpha 16.

El piloto consta de 60 pasos de actualizacion planificados, 2 microbatches por paso, tope de 512 tokens y 120 registros sinteticos de entrenamiento mas 36 de validacion con entidades y valores distintos, repartidos en tres porciones iguales: respuestas respaldadas, evidencia ausente y registros en conflicto. Una respuesta se considera correcta si el objeto JSON coincide de forma exacta en respuesta y evidencia, sin claves extra ni duplicadas. La ejecucion en Kaggle (version 383896228) duro 659.1 segundos en una Tesla T4.

## Capacidades

- Generacion de texto con salida estructurada en JSON exacta (claves `answer` y `evidence`).
- Question answering con evidencia: cita el identificador del registro fuente que sustenta la respuesta.
- Abstencion controlada: devuelve `{"answer":null,"evidence":null}` cuando la evidencia falta o los registros se contradicen.
- Cumplimiento de un contrato de respuesta estricto (formato JSON y exactitud de claves).
- Capacidades multimodales del base no verificadas ni entrenadas en este adaptador.
- No documentado: tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, audio ni otros idiomas.

## Casos de uso

- Extraccion de campos de registros cortos: dada una pregunta y una lista de registros numerados (p. ej. fechas de despacho, estados de pedido), el adaptador devuelve el valor exacto y el ID del registro. Adecuado porque el entrenamiento y la evaluacion se centran precisamente en ese formato.
- Pipelines con trazabilidad de fuentes: sistemas que exigen citar el origen de cada dato pueden usar la clave `evidence` para auditar la respuesta contra el registro original; la app debe verificar la coincidencia.
- Deteccion de contradicciones en registros: con registros en conflicto, el modelo devuelve abstención en lugar de elegir arbitrariamente; util para flujos de validacion de datos que derivan conflictos a revision humana.
- Asistencia de busqueda sobre ficheros cortos indexados: convertir consultas de usuario en respuestas JSON con ID de documento para integrar en un front-end de busqueda documental.
- Filtrado previo de preguntas sin soporte: clasificar consultas cuyas fuentes no contienen la respuesta y devolver `null`, evitando pasar preguntas no respondibles a un modelo mayor.
- Banquito de pruebas para adaptadores PEFT: tambien sirve como referencia reproducible (recipe, esquema JSON, evaluacion de 36 casos) para experimentar con LoRA sobre Qwen3.5-4B en entornos de una sola GPU T4.

## Benchmarks y rendimiento

Resultados del autor sobre el conjunto de validacion de 36 casos (coincidencia exacta de JSON con respuesta y evidencia):

| Slice | Baseline | Adaptado |
|---|---:|---:|
| Respaldada (Supported) | 0/12 | 10/12 |
| Evidencia ausente (Missing) | 0/12 | 9/12 |
| En conflicto (Conflicting) | 0/12 | 11/12 |
| Total | 0/36 | 30/36 |

Comparaciones de paridad e ingenieria en una Tesla T4:

| Prueba | Resultado |
|---|---|
| Paridad FP16 merge (greedy tokens) | 12/12 coincidencias exactas; diferencia maxima/media absoluta de logits de prompt 0.046875/0.008037 |
| Tiempo mediano forward + generacion | 1.2965 s (adaptador adjunto) vs 1.2520 s (merge) |
| Regresion export/reload FP16 | 12/12 secuencias greedy identicas; 9.08 GB safetensors; 256.6 s (41.12 s guardar, 2.74 s recargar) |

No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) publicados en la informacion disponible.

## Requisitos de hardware

- Entrenamiento y evaluacion documentados en una sola Tesla T4 (16 GB).
- Inferencia con adaptador FP16 sobre base Qwen3.5-4B: no se publica la VRAM exacta; la exportacion FP16 citada pesa 9.08 GB.
- Opciones de despliegue: `PeftModel.from_pretrained` con Transformers y la revision exacta del base (`851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`); merge local FP16 verificado; vLLM, llama.cpp, Ollama y TGI no aparecen probados.
- Latencia medida en T4 (merges): mediana de roughly 1.3 s en un caso de prueba; no hay datos de throughput agregado.
- No hay pesos cuantizados publicados, por lo que no se puede confirmar ejecucion en GPU de consumo con cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShamVerse Text 4B (adaptador) | Adaptador LoRA sobre Qwen3.5-4B (parametros no disponibles) | No disponible (tope de entrenamiento 512) | Grounded QA con cita o abstención | Apache 2.0 | Hugging Face, 35 descargas |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Modelo multimodal e instructivo general | Segun su propia licencia (no confirmada en esta informacion) | Hugging Face |
| PEFT-LoRA para QA extractivo | No disponible | No disponible | QA sobre contexto corto | Variable (no disponible) | no disponible |

No hay de momento datos publicados de este adaptador frente a alternativas en tareas generales; la comparacion se limita al enfoque (cita verificable y abstención frente a chat general).

## Limitaciones y advertencias

- El adaptador no es un modelo general: no estan establecidos usos en chat, tool calling, razonamiento de contexto largo ni tareas multilingues.
- Los resultados 30/36 incluyen la habilidad de emitir JSON exacto, no solo comprender la fuente; no demuestran generalizacion fuera de los registros sinteticos.
- Las alucinaciones y la evidencia erronea son posibles: el autor exige que la aplicacion verifique de forma independiente tanto la evidencia citada como la respuesta.
- Entrenado solo en ingles y con secuencias de 512 tokens; entradas mas largas no estan verificadas.
- La ruta multimodal (vision) no se entreno ni se evaluo.
- No se publican pesos fusionados (merged); hay que cargar el base mas el adaptador.
- Licencia Apache 2.0 permite uso comercial con las obligaciones habituales (atribeción, aviso de cambios); el autor senala que la redistribucion y las gates de serving en produccion siguen abiertas.
- Los resultados de paridad FP16 y reload son gates de ingenieria, no evidencia de calidad de produccion.
- El repositorio no incluye credenciales, chats de produccion ni estado de optimizador; los pesos publicos no implican un endpoint de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vamskrish/shamverse-text-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Esquema de peticion: `request.schema.json` (en el repositorio del modelo)
- Esquema de salida: `schema.json` (en el repositorio del modelo)
- Informe de paridad FP16 merge: `RELAY-FP16-MERGE-PARITY.md` (en el repositorio del modelo)
- Informe de regresion export/reload FP16: `RELAY-FP16-EXPORT-RELOAD.md` (en el repositorio del modelo)
