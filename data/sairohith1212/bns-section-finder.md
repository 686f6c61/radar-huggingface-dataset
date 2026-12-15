# sairohith1212/bns-section-finder

## Resumen

BNS Section Finder es un adaptador LoRA publicado por sairohith1212 sobre el modelo base Qwen/Qwen3.5-4B, orientado a la conversion entre secciones del antiguo Codigo Penal de la India (IPC, 1860) y el nuevo Bharatiya Nyaya Sanhita (BNS, 2023), que entro en vigor el 1 de julio de 2024 y renombro la practica totalidad de los articulos. El adaptador responde con referencias de seccion (por ejemplo `BNS 303(2)`, varias separadas por punto y coma, o `NONE` cuando no existe provision equivalente) y esta especializado en consultas en ingles y en telugu, incluyendo telugu en escritura nativa, telugu transcrito con letras latinas y mezclas telugu-ingles.

El modelo se distribuye como adaptador PEFT en formato safetensors (0,2 GB) con licencia Apache 2.0, y fue entrenado con 17.172 pares pregunta-respuesta generados a partir de una tabla canonica extraida de fuentes oficiales (el BNS publicado en el Gazette). Se enmarca en el Adaptive Intelligence Challenge (Adaption y HackCulture), usando las herramientas Adaptive Data y AutoScientist de Adaption.

Su relevancia practica es acotada pero clara: los modelos generalistas siguen citando el IPC derogado, y este adaptador reduce ese error a 0,0% en el benchmark del autor, con un 89,1% de acierto global frente al 5,3% del Qwen 3.5 4B sin ajustar. No obstante, el propio autor advierte que es una ayuda de consulta, no asesoramiento legal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-4B; arquitectura del base no disponible en la informacion proporcionada |
| Parametros totales | No disponible (adaptador de 0,2 GB; parametros del base Qwen 3.5 4B no detallados) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el base puede cuantizarse segun soporte de Qwen 3.5 4B, no detallado) |
| Idiomas soportados | Telugu (te) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B mediante PEFT y se fusiona con `merge_and_unload()`. La model card no detalla la arquitectura interna del modelo base (tipo de transformer, atencion, etc.), por lo que ese dato queda como no disponible. El adaptador esta entrenado para un formato de instruccion fijo y con el modo de razonamiento desactivado (`enable_thinking=False`), y la salida esperada es unicamente la referencia de seccion, sin explicacion.

Los datos de entrenamiento consisten en 17.172 pares de prompt y respuesta. Todas las respuestas provienen de una tabla canonica parseada de fuentes oficiales: el BNS tal como se publico en el Gazette y documentacion gubernamental. El entrenamiento se realizo con Adaption AutoScientist y los datos se generaron con las herramientas Adaptive Data de Adaption. No se especifica en la informacion disponible si hubo RLHF, DPO u otras tecnicas de alineacion, ni el numero de tokens de entrenamiento.

## Capacidades

- Conversion de secciones IPC a BNS y de BNS a IPC, con soporte de subsecciones entre corchetes.
- Identificacion de secciones sin sucesor en el nuevo codigo (respuesta `NONE`), incluyendo secciones derogadas, eliminadas o inexistentes.
- Mapeo de titulos de seccion a referencias BNS.
- Sugerencia de secciones BNS aplicables a partir de un supuesto de hecho (fact pattern) redactado en ingles o telugu.
- Comprension de telugu en tres formas: escritura nativa, telugu transcrito en caracteres latinos y mezcla telugu-ingles.
- Salida estrictamente acotada a referencias de seccion, varias separadas por punto y coma.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento activado; de hecho, el razonamiento debe permanecer desactivado.

## Casos de uso

- Conversion masiva de expedientes antiguos: digitalizacion de sumarios y fichas policiales que citan articulos del IPC para reetiquetarlos con las secciones BNS equivalentes, aprovechando el 98,9% de exactitud en IPC a BNS del benchmark.
- Asistencia a abogados y fiscales en la India: consulta rapida de equivalencias y deteccion de secciones sin sucesor (traps) antes de redactar escritos, con la advertencia de verificar siempre contra el texto de la ley.
- Atencion ciudadana en telugu: orientacion inicial en lengua telugu (escrita o transliterada) sobre que seccion BNS podria aplicar a una denuncia, usando el 98,3% de acierto en preguntas en telugu del benchmark.
- Clasificacion preliminar de denuncias: generacion de una primera propuesta de secciones BNS a partir de un relato de hechos, util como sugerencia inicial en sistemas de triaje, dado que acierta al menos una seccion en un 33,6% de casos reales.
- Formacion y divulgacion juridica: herramienta de estudio para estudiantes de derecho que necesitan practicar el mapeo entre el IPC y el BNS, con respuestas concisas y sin citar el codigo derogado.
- Integracion en pipelines de documentos legales: como paso de normalizacion de referencias en un sistema de gestion documental, con salida parseable (referencias separadas por punto y coma) que facilita el postprocesado.

## Benchmarks y rendimiento

Resultados del benchmark propio del autor (641 preguntas con respuesta exacta):

| Metrica | Qwen 3.5 4B sin ajustar | Este modelo |
|---|---|---|
| Puntuacion global (media de las cuatro filas siguientes) | 5,3% | 89,1% |
| Supuestos de hecho (ejemplos no vistos de la ley) | 0,0% | 67,7% |
| Trampas (secciones derogadas o inexistentes, respuesta `NONE`) | 13,9% | 94,0% |
| Preguntas en telugu (tres formas de escritura) | 7,3% | 98,3% |
| Mapeo IPC/BNS y titulos de seccion en ingles | 0,0% | 96,4% |
| Cita el codigo derogado cuando se pide BNS | 42,9% | 0,0% |
| Inventa una seccion inexistente | 20,9% | 0,0% |

Por tarea (exact match): IPC a BNS 98,9%, BNS a IPC 93,1%, titulo de seccion a BNS 100,0%, trampas 94,0%, supuestos de hecho 59,6% exacto y 67,7% a nivel de seccion.

Casos reales (64 denuncias resumidas de autos de libertad bajo fianza de tribunales superiores, 128 prompts en ingles y telugu):

| Metrica | Qwen 3.5 4B sin ajustar | Este modelo |
|---|---|---|
| Al menos una seccion correcta | 3,9% | 33,6% |
| Precision / recall / F1 a nivel de seccion | 0,8% / 2,1% / 1,1% | 28,9% / 19,2% / 23,1% |
| Cita el codigo derogado | 27,3% | 0,0% |
| Inventa una seccion | 39,8% | 0,8% |
| Ingles / telugu: al menos una seccion correcta | 4,7% / 3,1% | 28,1% / 39,1% |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador ocupa 0,2 GB y el modelo base es de 4B parametros, por lo que en bfloat16 requiere aproximadamente 8-10 GB de VRAM para pesos e inferencia con overhead.
- GPU recomendadas: el autor documento ejecucion en dos GPU T4 en Kaggle con transformers 5.x; tambien cabe en A100, H100, L4 o RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8-10 GB de VRAM en bfloat16 o menos si se cuantiza el base (no se detallan recetas de cuantizacion).
- Opciones de despliegue: transformers con PEFT (ruta documentada y usada para todos los numeros); otras opciones como vLLM, llama.cpp u Ollama no estan documentadas para este adaptador.
- Latencia y throughput: no disponibles; la generacion esta limitada a `max_new_tokens=40` con decodificacion greedy (`do_sample=False`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BNS Section Finder (este adaptador) | 4B base + LoRA | No disponible | 89,1% global en benchmark propio | Apache 2.0 | Hugging Face |
| Qwen 3.5 4B sin ajustar | 4B | No disponible | 5,3% global; cita el IPC derogado en 42,9% | No disponible en la informacion | Hugging Face (base) |
| Otros modelos legales para India | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de terceros ni de comparativas con otros adaptadores legales indios en la informacion proporcionada.

## Limitaciones y advertencias

- No es asesoramiento legal: el autor lo define explicitamente como ayuda de consulta y recomienda verificar toda seccion sugerida contra el texto de la ley.
- Bajo rendimiento en supuestos de hecho reales: en denuncias reales solo acierta al menos una seccion en el 33,6% de los casos, con F1 de 23,1%; debe usarse como primera sugerencia, nunca como respuesta final.
- Formato de uso rigido: requiere la instruccion exacta de la model card y el razonamiento desactivado; desviarse del formato puede degradar la salida.
- Sesgos y cobertura: entrenado solo con el BNS y el IPC de la India; no cubre otras jurisdicciones ni legislacion estatal india.
- Idioma: solo telugu e ingles; el resto de idiomas oficiales de la India no estan soportados.
- Calidad del telugu en evaluacion: los resumenes en telugu del test de casos reales son de redaccion automatica y no han sido revisados linea a linea por un hablante nativo, por lo que el resultado en telugu es provisional.
- Riesgo de alucinacion: reducido pero no nulo; en el test de casos reales inventa una seccion en el 0,8% de los casos.
- Adopcion muy baja: 40 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni mantenimiento continuado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la responsabilidad legal del uso en contextos juridicos recae en el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sairohith1212/bns-section-finder
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento y benchmark: https://huggingface.co/datasets/sairohith1212/bns-section-finder-data
- Repositorio de codigo, constructores de datos, benchmark y scorers: https://github.com/sairohiththammana/bns-section-finder
- Demo en Kaggle: https://www.kaggle.com/code/sairohith/bns-section-finder-demo
