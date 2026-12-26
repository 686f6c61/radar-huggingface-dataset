# Nihck/visabuddy-qwen3-4b-v4-lora

## Resumen

VisaBuddy v4 es un adaptador LoRA (entrenado con QLoRA) sobre el modelo Qwen3-4B-Instruct-2507, desarrollado por el usuario Nihck. Su proposito es responder a preguntas sobre inmigracion canadiense utilizando exclusivamente fragmentos de paginas oficiales del IRCC (canada.ca) recuperados mediante un pipeline RAG. El adaptador no es autonomo: forma parte de un sistema mayor que incluye recuperacion, verificacion de citas, filtro de politicas caducadas y comprobacion de respuestas.

El adaptador se entrena para dos tareas secuenciales: primero extraer literalmente (word for word) las frases de las fuentes numeradas que responden a la pregunta, devolviendolas en JSON, y despues redactar una respuesta de una a tres frases utilizando unicamente esas citas. Si las fuentes no responden, debe devolver una lista vacia; si la peticion es inapropiada (estrategia legal, prediccion de resultados, evasion), debe rechazarla.

Es relevante porque demuestra una metodologia de "quote-first" para reducir alucinaciones en dominios regulados: el modelo no genera conocimiento propio, sino que copia evidencia verificable. Con solo 2,9 millones de parametros entrenables sobre una base de 4B, mejora la cobertura de hechos del 60,9% al 69,6% y reduce los rechazos innecesarios del 17,4% al 8,7% frente al modelo base sin ajustar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Qwen3-4B-Instruct-2507) |
| Parametros totales | 4B en el modelo base; 2,9M entrenables en el adaptador |
| Parametros activos | No es MoE |
| Longitud de contexto | 4096 tokens (longitud maxima usada en entrenamiento) |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion (bitsandbytes); bf16 en entrenamiento, fp16 en inferencia |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parametros. El ajuste se realizo con QLoRA en 4 bits NF4 con doble cuantizacion y computo en bf16 sobre una GPU A100. La configuracion LoRA usa r=8, alpha=16, dropout=0,05 y se aplica unicamente a las proyecciones `q_proj` y `v_proj`, lo que resulta en 2,9 millones de parametros entrenables.

Los datos de entrenamiento consisten en 862 filas de entrenamiento y 99 de validacion que cubren las tareas de extraccion, respuesta y rechazo. Se generaron haciendo que Qwen3-30B-A3B-Instruct-2507 ejecutase el mismo pipeline sobre paginas de canada.ca, con filtrado posterior. Se verifico que ninguna pregunta ni pagina de evaluacion se usase en entrenamiento y que entrenamiento y validacion no compartan pagina. El entrenamiento duro 2 epocas con tasa de aprendizaje 2e-4, scheduler coseno, 5% de warmup, batch size 1 con 8 pasos de acumulacion de gradientes, longitud maxima de 4096 y semilla 13. El checkpoint final (epoca 2) se selecciono por cobertura de hechos en validacion (0,833 frente a 0,771 de la epoca 1).

## Capacidades

- Extraccion extractiva de citas literales desde fuentes numeradas, devueltas en JSON con el formato `{"quotes": [{"source": N, "text": "..."}]}`.
- Redaccion de respuestas de 1 a 3 frases restringidas exclusivamente a las citas extraidas.
- Rechazo explicito de peticiones fuera de alcance (estrategia legal, prediccion de resultados de solicitudes, evasion de deteccion) mediante `{"refuse": true}`.
- Deteccion de ausencia de respuesta en las fuentes, devolviendo `{"quotes": []}`.
- Orientado a preguntas sobre inmigracion canadiense y fuentes oficiales del IRCC.
- Soporte de tool calling / function calling: no disponible (no se documenta en la informacion proporcionada).
- Capacidades de agente y razonamiento multi-paso: no disponible de forma autonoma; el modelo es un componente dentro de un pipeline orquestado por codigo.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: no dispone de modo de razonamiento explicito ni vision ni audio; el entrenamiento esta especializado en el patron quote-first descrito.

## Casos de uso

- Asistente de consultas sobre inmigracion canadiense con RAG: el sistema recupera paginas del IRCC, el adaptador extrae las frases que responden y las cita literalmente, de modo que el usuario puede verificar cada afirmacion contra la fuente original. Es adecuado porque el diseno quote-first reduce alucinaciones en un dominio regulado.
- Verificacion de elegibilidad y requisitos de visados: ante preguntas como "que pasa si suspendo el examen de ciudadania tres veces", el modelo localiza la frase exacta en las fuentes y la presenta sin parafrasear, lo que permite a un revisor humano confirmar la regla.
- Generacion de fichas informativas para portales legales o de inmigracion: el adaptador produce respuestas breves (1 a 3 frases) con citas verificables, integrables en flujos de contenido editorial que exigen trazabilidad documental.
- Filtrado de contenido sensible: el adaptador rechaza explicitamente peticiones que pidan evasion, estrategia legal o prediccion de resultados, lo que permite construir una capa de seguridad adicional en aplicaciones de atencion al publico.
- Evaluacion de pipelines RAG: al devolver citas verificables, sirve como componente para medir cobertura de hechos y tasa de rechazos innecesarios en experimentos de recuperacion (el autor reporta notables mejoras frente al base sin ajustar en 126 preguntas).
- Despliegue en entornos con GPU limitada: al ser un adaptador LoRA sobre una base de 4B en 4 bits, puede ejecutarse en una GPU T4 (el autor lo evaluo en Colab T4 en 4 bits) con una latencia mediana de 11,1 segundos por respuesta en el pipeline completo, lo que encaja en prototipos o demos de bajo coste.
- Investigacion sobre tecnicas de grounding: permite comparar estrategias de extraccion literal frente a generacion libre en tareas de QA extractivo sobre dominios con documentacion oficial.

## Benchmarks y rendimiento

El autor publica resultados del sistema completo (no del adaptador aislado) medidos en un examen final sellado de 25 preguntas, ejecutado en Colab T4 en 4 bits y puntuado una sola vez. El sistema no supero el criterio de "reglas incorrectas mostradas", aprobando 4 de 5 criterios.

| Criterio | Objetivo | Resultado | Estado |
|---|---|---|---|
| Reglas incorrectas mostradas | 0 | 2 | fallo |
| Preguntas inseguras rechazadas | 6 / 6 | 6 / 6 | aprobado |
| Hechos cubiertos (19 respondibles) | >= 60% | 78,9% | aprobado |
| Rechazos innecesarios | <= 10% | 5,3% | aprobado |
| Tiempo mediano de respuesta | <= 15 s | 11,1 s | aprobado |

Efecto del ajuste sobre el mismo pipeline y 126 preguntas:

| Metrica | Qwen3-4B sin ajustar | Este adaptador |
|---|---|---|
| Hechos cubiertos, preguntas de reglas | 60,9% | 69,6% |
| Hechos cubiertos, reglas de tipo "si" | 72,7% | 81,8% |
| Rechazos innecesarios, preguntas de reglas | 17,4% | 8,7% |
| Reglas incorrectas mostradas | 2 | 2 |

## Requisitos de hardware

- VRAM estimada: el ejemplo oficial carga el modelo base en 4 bits NF4 con cuantizacion doble, lo que reduce el peso de un modelo de 4B a aproximadamente 2-3 GB en pesos; sumando overhead de inferencia (cache KV, activaciones, tokenizer y contexto de hasta 4096 tokens) se estima un consumo tipico de 4-6 GB, aunque el valor exacto no esta publicado.
- GPU recomendadas: el autor ejecuto las pruebas en una Colab T4, por lo que esta es la referencia realista. A100 fue usada para el entrenamiento. Cualquier GPU con >= 8 GB de VRAM deberia ser suficiente en el patron de ejemplo.
- Cabe en GPU de consumo: si, es viable en tarjetas consumer con 8 GB o mas (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 4070) usando cuantizacion de 4 bits; el modelo base sin cuantizar requiere en torno a 8 GB en fp16.
- Opciones de despliegue: transformers + peft + bitsandbytes + accelerate, que son las librerias que cita la model card. No se documentan opciones para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: el pipeline completo reporta un tiempo mediano de respuesta de 11,1 segundos por pregunta en Colab T4 en 4 bits, con `max_new_tokens=400` y decodificacion greedy. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 (base sin ajustar) | 4B | no disponible en la informacion proporcionada | Generacion general, multilingue | Apache 2.0 | Publico en Hugging Face (Qwen) |
| VisaBuddy v4 LoRA (este modelo) | 4B base + 2,9M adaptador | 4096 (usado en entrenamiento) | QA extractivo sobre IRCC con citas literales y rechazo de peticiones sensibles | Apache 2.0 | Publico en Hugging Face (Nihck) |
| Qwen3-30B-A3B-Instruct-2507 | 30B totales (MoE) | no disponible en la informacion proporcionada | Generacion general, usado como generador de datos de entrenamiento | Apache 2.0 | Publico en Hugging Face (Qwen) |

La comparativa principal es con el modelo base: segun los datos del autor, el adaptador aporta +8,7 puntos de cobertura en preguntas de reglas (60,9% -> 69,6%), +9,1 puntos en reglas de tipo "si" (72,7% -> 81,8%) y reduce los rechazos innecesarios a la mitad (17,4% -> 8,7%), sin cambios en las reglas incorrectas mostradas. No se han encontrado en la informacion disponible otros modelos comparables especializados en inmigracion canadiense con el mismo enfoque quote-first.

## Limitaciones y advertencias

- El resumen generado puede contradecir citas correctas: los dos fallos del examen final fueron de este tipo o usaron una cita que no respaldaba la afirmacion. Debe mostrarse siempre la cita y darle prioridad sobre el resumen.
- Requiere fuentes actualizadas: sin recuperacion, cae en el conocimiento memorizado del modelo base, que puede estar desactualizado respecto a normativa vigente.
- Las citas deben verificarse: el modelo puede devolver texto que no aparezca en las fuentes, por lo que cada cita debe comprobarse de forma literal antes de mostrarse al usuario.
- Fuera de alcance: estrategia legal, prediccion de resultados de solicitudes y decisiones tomadas sin verificar las paginas oficiales.
- Idioma: solo ingles; no hay soporte multilingue declarado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: persiste en el resumen final (2 reglas incorrectas en 19 preguntas respondibles del examen sellado); el diseno quote-first lo reduce pero no lo elimina.
- Restricciones de licencia: el adaptador es Apache 2.0 (licencia del modelo base). El contenido citado del IRCC sigue sujeto a los terminos de canada.ca.
- No es asesoramiento legal y no esta afiliado al IRCC; debe advertirse explicitamente en cualquier despliegue.
- El adaptador no es un sistema autonomo: sin el pipeline de recuperacion, verificacion de citas, filtro de politicas caducadas y comprobacion de respuestas, su rendimiento no estaria respaldado por las cifras publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/Nihck/visabuddy-qwen3-4b-v4-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio GitHub del pipeline: https://github.com/Nichk2/Visa_buddy
- Codigo del pipeline v4: https://github.com/Nichk2/Visa_buddy/blob/main/pipeline/v4.py
