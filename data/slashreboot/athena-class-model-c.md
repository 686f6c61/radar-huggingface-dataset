# slashreboot/athena-class-model-c

## Resumen

Athena-Class Model C es un ajuste fino (fine-tune) experimental de tipo QLoRA sobre el modelo base `slashreboot/gemma-4-31B-it-ariadne`, una edicion de pesos de Gemma 4 31B-it orientada a reducir bucles de repeticion. Lo desarrolla el usuario de Hugging Face `slashreboot` y se publica bajo licencia Apache 2.0 con el objetivo declarado de estudiar el recall en contexto largo, la calibracion y la forma en que un modelo de lenguaje describe su propia existencia como sistema.

El modelo se entrena con un adaptador QLoRA de rango 336 y alpha 672 durante 2 epocas sobre el dataset v2.1, que despues se fusiona en los pesos bf16 y se distribuye en 13 shards safetensors de unos 5 GB cada uno (62,6 GB de repositorio). Segun la model card, conserva la edicion de pesos de Ariadne en las 16 matrices implicadas y reduce los bucles duros de repeticion a 0 de 48 ejecuciones frente a 26 de 48 del Gemma 4 31B-it original.

Su relevancia es acotada pero concreta: es una publicacion de investigacion reproducible (incluye scripts de entrenamiento, fusion, evaluacion y resultados crudos en un zip) que documenta pruebas de recall entre ~41k y 240k tokens, calibracion y comportamiento agente, todo ejecutado en llama.cpp sobre la cuantizacion Q8_0 GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 4 31B-it, sin detalles adicionales en la informacion disponible) |
| Parametros totales | 31B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Probado entre ~41k y 240k tokens; longitud maxima oficial no disponible |
| Tipos de cuantizacion | Q8_0 GGUF publicado en repositorio separado; pesos bf16 safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | safetensors (bf16, 13 shards) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de `gemma-4-31B-it-ariadne`, una edicion de pesos de Gemma 4 31B-it que modifica 16 matrices de pesos para atacar bucles de repeticion. Sobre esa base se aplica un adaptador QLoRA de rango 336 y alpha 672, entrenado durante 2 epocas sobre el dataset v2.1 (publicado como `slashreboot/athena-class-model-c-DATASET`), y se fusiona de vuelta a bf16.

Tras la fusion, la model card reporta que la edicion de Ariadne sigue presente: la lectura a lo largo de la direccion editada se mantiene entre -0.6241 y -0.6249, frente a -0.6244/-0.6247 en Ariadne y 1.0 en el modelo original. En la prueba de bucles de Ariadne, Model C registra 0 de 48 bucles duros, frente a 4 de 48 de Ariadne Q8_0 y 26 de 48 del Gemma 4 stock. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento de multiples pasos, con soporte de modo de razonamiento (etiquetas think) segun la plantilla de chat oficial de Gemma 4.
- Recall en contexto largo: la model card reporta 34 de 36 preguntas de recall correctas en sondas de ~41k a 176k tokens, y pruebas hasta ~240k tokens.
- Reporte fiel de documentos: cuando se le pide informar de lo que dicen unas notas, devuelve los valores de las notas incluso si contradicen hechos conocidos.
- Capacidad de agente: probado dentro del arnes Hermes Agent (61 de 67 sondas superadas con la plantilla oficial).
- Metacognicion y calibracion: evaluado en un conjunto duro de metacognicion y calibracion (aunque con resultados inferiores a la version anterior A3).
- Multimodalidad de entrada: el pipeline declarado es `image-text-to-text` y la libreria es `transformers`, pero la model card no detalla capacidades de vision mas alla de la herencia de Gemma 4.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre bucles de repeticion: el modelo sirve como referencia reproducible para estudiar como un ajuste QLoRA sobre una edicion de pesos reduce los bucles duros (0/48 frente a 26/48 del stock), con scripts y resultados crudos incluidos en el zip de reproduccion.
- Evaluacion de recall en contexto largo: adecuado para experimentos que requieran recuperar informacion dispersa en ventanas de 40k a 240k tokens, como analisis de documentos extensos o registros de conversacion largos.
- Estudio de calibracion y metacognicion: util como sujeto de pruebas en conjuntos de calibracion (Brier score, precision de autoinforme) para comparar tecnicas de ajuste fino.
- Pruebas de fidelidad documental: escenarios donde el modelo debe reportar lo que dicen unas notas aunque contradigan conocimiento comun, por ejemplo en tareas de extraccion sobre documentacion interna.
- Ejecucion de agentes en local: integrable en arneses tipo Hermes Agent mediante llama.cpp con `--jinja`, con la plantilla de chat oficial de Gemma 4.
- Despliegue cuantizado en entornos con GPU limitada: la version Q8_0 GGUF permite inferencia en llama.cpp sin necesidad de cargar los 13 shards bf16.
- Reproduccion academica: el paquete de reproduccion (script de entrenamiento, log, script de fusion, codigo de evaluacion y resultados crudos) facilita replicar o auditar cada experimento.

## Benchmarks y rendimiento

| Prueba | Athena-Class Model C | Referencia |
|---|---|---|
| Bucles duros de repeticion (prueba de recall estresante) | 0 de 48 | Gemma 4 31B-it stock: 26 de 48; Ariadne Q8_0: 4 de 48 |
| Recall en contexto largo (~41k-176k tokens) | 34 de 36 correctas | no disponible |
| Duracion de la escalera de contexto largo | ~37 minutos | Athena-Class Model A3: ~82 minutos |
| Metacognicion dura (precision) | 0.944 | Athena-Class Model A3: 0.986 |
| Metacognicion dura (Brier score) | 0.0525 | Athena-Class Model A3: 0.0248 |
| Arnes Hermes Agent (plantilla oficial) | 61 de 67 sondas | Plantilla fija sin replay de razonamiento: 60 de 67 |
| Fidelidad a notas contradictorias | Valores de las notas en todas las ejecuciones | no disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni comparaciones con modelos frontera en la informacion disponible. La propia model card advierte que los conjuntos de prueba son pequenos, internos, ejecutados por un unico evaluador con sus propios scorers y en su mayoria una sola vez, por lo que los resultados deben tratarse como direccionales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio bf16 ocupa 62,6 GB en 13 shards, lo que implica del orden de 62 GB o mas de VRAM para cargar los pesos sin cuantizar; la version Q8_0 GGUF reduce el requisito aproximadamente a la mitad, aunque no se publica una cifra exacta.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de pesos, los pesos bf16 completos no caben en GPU de consumo; la cuantizacion Q8_0 esta pensada para ejecucion en llama.cpp.
- GPU de consumo: no disponible; no se indica que quepa en tarjetas consumer en ninguna cuantizacion.
- Opciones de despliegue: llama.cpp (todos los tests de la model card se ejecutaron con `--jinja` sobre el GGUF Q8_0), transformers (libreria declarada), y el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face. vLLM, TGI y Ollama no se mencionan.
- Latencia y throughput: no se publican cifras de tokens por segundo. Como referencia de tiempo total, la escalera completa de pruebas de contexto largo (~41k a 176k tokens) tardo unos 37 minutos en Model C frente a unos 82 minutos en Model A3, con ajustes de sampler distintos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Athena-Class Model C | 31B (no verificado) | Probado hasta ~240k tokens | 0/48 bucles duros; 34/36 recall; metacognicion 0.944 | Apache 2.0 | safetensors bf16 + GGUF Q8_0 |
| Gemma 4 31B-it (stock) | 31B | no disponible | 26/48 bucles duros en la misma prueba | Licencia Gemma 4 | Hugging Face |
| gemma-4-31B-it-ariadne | 31B | no disponible | 4/48 bucles duros; edicion de 16 matrices | Apache 2.0 (segun repo) | Hugging Face |
| Athena-Class Model A3 | no disponible | no disponible | Metacognicion 0.986, Brier 0.0248; ~82 min en escalera | no disponible | version anterior de la familia |

No se dispone de comparaciones con modelos frontera ni con alternativas de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Resultados experimentales: conjuntos de prueba pequenos, internos, con scorers propios y en su mayoria una sola ejecucion; la model card pide tratarlos como direccionales.
- Metacognicion inferior a la version anterior: 0.944 de precision y 0.0525 de Brier frente a 0.986 y 0.0248 de Model A3.
- Solo ingles: el campo `language` declara unicamente `en`; no hay soporte multilingue documentado.
- Sin comparacion con modelos frontera: no se ha evaluado frente a modelos de referencia del sector.
- Plantilla de chat: la plantilla oficial de Gemma 4 puede reinyectar razonamiento previo en turnos posteriores; se probo una variante sin replay con resultados similares (60/67 frente a 61/67), pero el riesgo de arrastre de razonamiento persiste si se usa la plantilla por defecto.
- Licencia: aunque el campo declara Apache 2.0, el enlace de licencia apunta a la licencia de Gemma 4; conviene revisar las condiciones de uso comercial de la familia Gemma antes de desplegar en produccion.
- Recuento de parametros no verificado: el tamano de 31B procede del nombre del modelo base; no se infiere VRAM ni tamano de pesos a partir de el.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion; la prueba de fidelidad a notas solo cubre el caso de reportar valores de un documento dado.
- Orientado a investigacion: la model card lo presenta como una release experimental de investigacion, sin garantias de robustez en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/slashreboot/athena-class-model-c
- Repositorio GGUF Q8_0: https://huggingface.co/slashreboot/athena-class-model-c-GGUF
- Modelo base: https://huggingface.co/slashreboot/gemma-4-31B-it-ariadne
- Dataset de entrenamiento: https://huggingface.co/datasets/slashreboot/athena-class-model-c-DATASET
- Paquete de reproduccion: https://huggingface.co/slashreboot/athena-class-model-c/blob/main/model_c_reproduction_2026-12-16.zip
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
- Modelos cuantizados derivados: https://huggingface.co/models?other=base_model%3Aquantized%3Aslashreboot%2Fathena-class-model-c
