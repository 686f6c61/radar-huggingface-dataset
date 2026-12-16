# youdotcom/reflex-search

## Resumen

Reflex Search v0.5.0 · D0 es un checkpoint especializado para busqueda y reranking desarrollado por You.com, construido sobre el modelo base google/embeddinggemma-2. No es un modelo generativo ni un pipeline de embeddings autonomo: esta disenado para funcionar conjuntamente con el Reflex Search SDK v0.7.0, que se encarga del preflight de consultas, la fusion de resultados, la seleccion de evidencia y el enrutado.

El checkpoint incorpora cabezales de clasificacion compartidos, adaptadores LoRA para ranking consolidado (D0) y un contrato de calibracion (`d0-v1`) que vincula la huella del checkpoint con los valores por defecto del invocador. Su objetivo es mejorar la seleccion de evidencia en pipelines de busqueda aumentada por recuperacion (RAG) y en flujos agenticos que necesitan decidir que fragmentos merecen ser leidos.

Con 271 millones de parametros y un repositorio de 1,0 GB, el modelo esta optimizado para inferencia en CPU con cuantizacion INT8, lo que reduce los requisitos de hardware frente a modelos de busqueda basados en LLM. Su licencia Apache-2.0 facilita la integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en google/embeddinggemma-2 con cabezales de clasificacion y adaptadores LoRA |
| Parametros totales | 271.002.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens por pasada de estado (hasta tres pasadas para reduccion de busqueda) |
| Tipos de cuantizacion | INT8 para inferencia en CPU (empaquetado por el runtime) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (SDK y servidor stdio: MIT) |
| Formato de pesos | safetensors (config.json, model.safetensors, tokenizer.json, heads.json, heads.safetensors, cons.json, cons_heads.safetensors, lora2.json, lora2.safetensors, calibration.json) |

## Arquitectura y entrenamiento

El checkpoint parte de google/embeddinggemma-2 y anade cabezales de clasificacion compartidos, un adaptador LoRA para ranking consolidado D0 y un segundo adaptador LoRA que codifica la lista fusionada de busqueda con cabecera compartida, bloques de candidatos aislados y posiciones de reinicio. El runtime verifica diez ficheros por SHA-256 y empaqueta los pesos para inferencia INT8 en CPU. La reduccion de busqueda usa como maximo tres pasadas de estado, mientras que el prompt, el preflight y la extraccion se procesan por separado; la extraccion selecciona fragmentos compactos de la fuente y recurre a BM25 como respaldo.

El entrenamiento D0 utilizo estados de busqueda publicos agrupados, calibracion separada e inferencia cuantizada. Para personalizacion del invocador, un estudio offline ajusto residuales de preferencia de lectura de 768 dimensiones a partir de juicios prospectivos explicitos con predicciones out-of-fold agrupadas. Se compararon residuales, ediciones de contraste, cambios de politica acotados y variantes combinadas. El estudio empleo material publico de question answering, incluidos BoolQ, Natural Questions y TyDi QA. La atribucion de datos de entrenamiento de los cabezales compartidos se documenta en la model card previa.

## Capacidades

- Clasificacion de texto orientada a busqueda y reranking de resultados.
- Seleccion de evidencia compacta a partir de fragmentos de fuente.
- Ranking consolidado D0 mediante adaptadores LoRA dedicados.
- Calibracion por invocador con el contrato `d0-v1` y la herramienta `you-calibrate` del SDK.
- Presets automaticos para 13 invocadores conocidos; los desconocidos y la identidad explicita usan D0 sin correcciones personalizadas.
- Respaldo a BM25 cuando la extraccion no encuentra fragmentos adecuados.
- Inferencia en CPU con cuantizacion INT8.
- Integracion con servidor stdio y flujos MCP.
- No es un modelo generativo: no produce texto libre ni respuestas, solo puntuaciones y seleccion de evidencia.

## Casos de uso

- Reranking en pipelines RAG: el modelo puntua y reordena fragmentos recuperados por un buscador vectorial o lexico antes de pasarlos a un LLM generador, usando los adaptadores D0 para consolidar la lista fusionada.
- Seleccion de evidencia en agentes de busqueda: el SDK usa el checkpoint para decidir que fragmentos compactos de la fuente se incluyen en el contexto del agente, con respaldo a BM25 cuando la extraccion falla.
- Busqueda web asistida por MCP: el servidor stdio permite exponer el pipeline de busqueda como herramienta MCP para agentes que necesitan recuperar y filtrar informacion antes de razonar.
- Personalizacion de ranking por invocador: los 13 presets conocidos ajustan la puntuacion segun preferencias de lectura del usuario, y `you-calibrate` permite ajustar una correccion unica a partir de etiquetas agrupadas de `worth_reading` o `extract_relevance`.
- Filtrado de resultados en atencion al cliente: el modelo clasifica y prioriza articulos de ayuda o tickets recuperados antes de que un LLM redacte la respuesta, reduciendo ruido en el contexto.
- Preflight de consultas en buscadores internos: el SDK utiliza el checkpoint para decidir si una consulta requiere recuperacion adicional o si la evidencia disponible es suficiente, evitando pasos innecesarios.
- Evaluacion de relevancia en estudios de recuperacion: los cabezales de clasificacion permiten anotar pares consulta-fragmento con puntuaciones calibradas para analizar calidad de corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona un estudio interno con 471 grupos invocador/tarea posteriores a la interrupcion, en el que los presets seleccionados retrospectivamente superaron 370 tareas frente a 340 de la identidad. El propio autor advierte que estos resultados reutilizan el panel de descubrimiento para seleccion y puntuacion, por lo que son optimistas y no constituyen confirmacion independiente.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el runtime empaqueta pesos para inferencia INT8 en CPU, lo que sugiere un consumo de memoria en el rango de 1-2 GB en funcion del empaquetado.
- GPU recomendadas: no disponible; el checkpoint esta optimizado para CPU y no se documentan requisitos de GPU.
- Cabe en GPU consumer: no disponible; el diseno prioriza CPU.
- Opciones de despliegue: Reflex Search SDK v0.7.0, servidor stdio y flujos MCP. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La reduccion de busqueda usa como maximo tres pasadas de estado de hasta 4.096 tokens cada una.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| youdotcom/reflex-search (D0) | 271 M | 4.096 tokens por pasada | Clasificacion, reranking, seleccion de evidencia | Apache-2.0 | Hugging Face + SDK |
| google/embeddinggemma-2 | no disponible | no disponible | Embeddings | no disponible | Hugging Face (modelo base) |
| Modelos de reranking genericos | no disponible | no disponible | Reranking | variable | Hugging Face |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada. El unico modelo directamente relacionado es google/embeddinggemma-2, del que Reflex Search deriva y cuyos datos completos no se detallan en esta ficha.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el Reflex Search SDK v0.7.0 y no debe mezclarse con ficheros o adaptadores firmados de otras versiones.
- Los resultados del estudio de personalizacion son optimistas porque reutilizan el panel de descubrimiento para seleccion y puntuacion; ningun candidato cumplio todas las salvaguardas preregistradas.
- Los presets por defecto deben evaluarse en tareas independientes antes de confiar en ellos en produccion.
- Una ventana seleccionada puede omitir evidencia complementaria; si cambia el objetivo, conviene reconsiderar la fuente original.
- Un adaptador modifica el ranking o el consejo, no la capacidad del modelo consumidor de usar la evidencia correctamente.
- No se distribuye clave de firma del runtime.
- Los idiomas soportados no estan documentados.
- El riesgo de alucinacion no aplica directamente al ser un modelo de clasificacion, pero si la seleccion de evidencia es deficiente, el LLM consumidor puede generar respuestas incorrectas.
- La licencia Apache-2.0 permite uso comercial; el SDK y el servidor stdio son MIT.

## Enlaces

- Hugging Face: https://huggingface.co/youdotcom/reflex-search
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- SDK: https://github.com/youdotcom-oss/reflex-search
- Model card previa: https://huggingface.co/youdotcom/reflex-search/blob/2ef7ba54e798781772537c886786d1b2a411fbcf/README.md
