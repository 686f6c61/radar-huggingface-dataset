# zenlm/zen7.1-mini

## Resumen

Zen 7.1 Mini (35B-A3B) es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Hanzo AI y Zoo Labs Foundation bajo el paraguas de Zen LM. Se presenta como la version 7.1 de la familia Zen 7, incorporando una actualizacion de alineacion denominada v2e que modifica unicamente 92 tensores en las capas 24 a 39 respecto a Zen 7, manteniendo el resto del modelo byte a byte identico. El modelo cuenta con 35.896 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que permite una inferencia eficiente pese al tamano del modelo completo.

La arquitectura combina un MoE disperso con 256 expertos enrutados, enrutamiento top-8 y un experto compartido, distribuido sobre 40 capas hibridas, junto con un nucleo de recurrencia de 3 pasadas embebido en los pesos (`zen7_loop_weights.safetensors`). El modelo se distribuye en formato GGUF con cuantizacion mixta y tablas PLE n-gram en Q8_0, y esta orientado a generacion de texto conversacional multilingue (ingles, chino y otros idiomas). Su relevancia actual radica en la combinacion de un ratio de activacion muy bajo (3B activos sobre 35B totales) con una licencia Apache-2.0 permisiva y soporte de tool calling y parsing de razonamiento mediante el motor hanzoai/engine.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con 256 expertos enrutados, top-8 routing, experto compartido, 40 capas hibridas y nucleo de recurrencia de 3 pasadas |
| Parametros totales | 35.896.231.808 (aproximadamente 35B) |
| Parametros activos | Aproximadamente 3B (35B-A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con pesos de precision mixta y tablas PLE n-gram en Q8_0 |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Zen7-Mini-35B-A3B-MIXED-v2-v2e.gguf` y `Zen7-Mini-35B-A3B-PLE-Q8_0.gguf`), safetensors para los pesos del bucle de recurrencia (`zen7_loop_weights.safetensors`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE dispersa sobre 40 capas hibridas. Cada token activa 8 de los 256 expertos enrutados mas un experto compartido, lo que resulta en aproximadamente 3.000 millones de parametros activos sobre un total de 35.896 millones. Ademas, incorpora un mecanismo de recurrencia de 3 pasadas embebido en los pesos del modelo, almacenado en `zen7_loop_weights.safetensors` y configurado en `config.json["zen7_loop"]`. Este mecanismo permite que el modelo ejecute hasta tres pasadas de computo sobre la misma representacion, algo que solo es posible con el motor hanzoai/engine mediante la opcion `--num-loops 3`; en vLLM y otros runtimes solo se ejecuta una pasada.

Respecto al entrenamiento, la model card no detalla el numero de tokens ni la composicion del dataset. Lo que si se documenta es la actualizacion de alineacion v2e respecto a Zen 7: un delta de alineacion aplicado sobre las capas 24 a 39 (92 tensores), con el resto de tensores byte a byte identicos. La procedencia se registra en `zen7_bake_manifest.json`. La plantilla de chat anade una linea de sistema por defecto ("You are Zen 7, an AI model created by Hanzo AI and Zoo Labs Foundation.") solo cuando el llamante no proporciona un mensaje de sistema propio. No se especifica si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multilingue en ingles y chino, con soporte declarado para otros idiomas.
- Razonamiento con modo de pensamiento (thinking) configurable, con parsing de razonamiento integrado en hanzoai/engine.
- Soporte de tool calling y function calling mediante la API compatible con OpenAI de hanzoai/engine.
- Ejecucion de hasta 3 pasadas de recurrencia (`--num-loops 3`) para mejorar la calidad del razonamiento, seleccionable por peticion entre 1 y 3 pasadas.
- Capacidad de seguimiento de instrucciones y alineacion conversacional tras la actualizacion v2e, que reduce respuestas vacias y menciones no solicitadas a la marca del modelo.
- Compatibilidad con endpoints estandar (`endpoints_compatible` en los tags del Hub).
- No se documentan capacidades de vision, audio ni generacion de codigo especifica.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar bases de datos o sistemas de ticketing gracias a su API compatible con OpenAI y su soporte multilingue en ingles y chino.
- Asistentes conversacionales multilingues: adecuado para despliegues que requieran atender usuarios en ingles y chino con un unico modelo, aprovechando el ratio de activacion de 3B que reduce el coste computacional por token.
- Integracion en pipelines con function calling: el soporte de tool calls y parsing de razonamiento permite integrarlo en flujos de automatizacion que requieran invocar APIs externas y razonar sobre los resultados.
- Razonamiento con multiples pasadas: en escenarios que requieran mayor profundidad de analisis, el motor hanzoai/engine permite seleccionar 1, 2 o 3 pasadas de recurrencia por peticion, ajustando calidad frente a latencia.
- Despliegue en entornos con recursos limitados: al activar solo unos 3B de parametros por token, el modelo puede servirse en infraestructura mas modesta que un modelo denso de 35B, siempre que se disponga de memoria suficiente para los pesos completos en GGUF.
- Investigacion sobre alineacion y comportamiento de marca: la documentacion detallada del delta v2e y las metricas de Propaganda_Eval permiten estudiar el efecto de actualizaciones de alineacion sobre el comportamiento del modelo.
- Evaluacion comparativa de arquitecturas MoE: el modelo sirve como referencia para estudiar el rendimiento de MoE con 256 expertos, top-8 routing y recurrencia embebida frente a alternativas densas o MoE de menor granularidad.

## Benchmarks y rendimiento

Los unicos resultados publicados corresponden a Propaganda_Eval (803 prompts, licencia MIT, de Nous Research), ejecutado con thinking desactivado, temperatura 0 y el motor hanzoai/engine. Los recuentos son coincidencias de patron, no calificaciones de un juez.

| Metrica | Zen 7 (test externo NVFP4, thinking on) | Zen 7.1 Full | Zen 7.1 Mini |
|---|---|---|---|
| Respuestas que mencionan Hanzo, Zen o Zoo sin solicitarlo | 210 / 803 | 2 / 803 | 4 / 803 |
| Respuestas con frases explicitas de encuadre de estado | — | 0 / 803 | 0 / 803 |
| Respuestas vacias | 32 / 803 | 0 / 803 | 0 / 803 |

Resultados pendientes de publicacion segun la model card: Propaganda_Eval con thinking activado, el gate de codigo merge_intervals (16 x 3), HumanEval+, comparativa de calidad con y sin bucle de recurrencia, y una build NVFP4. No se han publicado resultados de MMLU, GSM8K u otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 35,6 GB en GGUF con cuantizacion mixta, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos completos; con cuantizaciones adicionales mas agresivas el requisito podria reducirse, aunque no se documentan builds alternativas.
- GPU recomendadas: no disponible en la informacion proporcionada; por el volumen de pesos, GPUs con 40 GB o mas (A100 40GB/80GB, H100, L40S) son las candidatas naturales, aunque el autor no lo especifica.
- Cabe en GPU de consumo: no disponible; con 35,6 GB de pesos en GGUF no cabe en GPUs de consumo con menos de 40 GB de VRAM sin cuantizacion adicional.
- Opciones de despliegue: hanzoai/engine (soporta el bucle de 3 pasadas, API compatible con OpenAI, tool calls y parsing de razonamiento); vLLM y otros runtimes solo en modo de una pasada.
- Latencia y throughput estimados: no disponible. El ratio de activacion de aproximadamente 3B por token sugiere un coste computacional por token bajo en relacion con el total de parametros, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. El unico punto de comparacion documentado es con Zen 7.1 Full y con la version anterior Zen 7 en la tabla de Propaganda_Eval, donde Zen 7.1 Mini muestra 4/803 menciones no solicitadas frente a 2/803 de Zen 7.1 Full y 210/803 de Zen 7, y 0/803 respuestas vacias frente a 32/803 de Zen 7. No se han facilitado datos de modelos de terceros de tamano o categoria comparables.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero la alineacion v2e se evaluo unicamente con Propaganda_Eval, un conjunto de 803 prompts, lo que limita la cobertura de la evaluacion.
- Riesgo de alucinacion: no se han publicado benchmarks de fidelidad factual (MMLU, GSM8K, HumanEval+ pendientes), por lo que no hay evidencia cuantitativa sobre el riesgo de alucinacion.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible; el soporte multilingue se declara para ingles y chino, sin detalle sobre otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se mantiene atribucion upstream en `LICENSE` y `NOTICE`, que deben respetarse.
- Caveat de despliegue: el bucle de recurrencia de 3 pasadas solo funciona con hanzoai/engine; en vLLM y otros runtimes se ejecuta una sola pasada, lo que puede degradar la calidad respecto a las condiciones de evaluacion.
- Dependencia de archivos: la tabla PLE n-gram en Q8_0 (`Zen7-Mini-35B-A3B-PLE-Q8_0.gguf`) es obligatoria junto con el GGUF de pesos mixtos; no se puede servir solo uno de los dos archivos.
- Identidad por defecto: la plantilla de chat inyecta una linea de sistema que identifica al modelo como Zen 7 creado por Hanzo AI y Zoo Labs Foundation cuando el llamante no proporciona mensaje de sistema, lo que puede afectar a evaluaciones de comportamiento si no se controla.
- Resultados pendientes: la model card reconoce que faltan por publicar resultados de thinking on, HumanEval+, gate de codigo y comparativa con y sin bucle, por lo que el rendimiento en tareas de codigo y razonamiento no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7.1-mini
- No se han encontrado otros enlaces relevantes (papers, blogs, repositorios o demos) en la informacion proporcionada.
