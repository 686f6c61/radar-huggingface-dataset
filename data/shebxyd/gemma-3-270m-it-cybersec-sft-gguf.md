# shebxyd/gemma-3-270m-it-cybersec-sft-GGUF

## Resumen

`shebxyd/gemma-3-270m-it-cybersec-sft-GGUF` es la distribucion en formato GGUF del ajuste fino supervisado (Full SFT) de `google/gemma-3-270m-it`, orientado a ciberseguridad defensiva y auditoria de codigo. Lo publica el usuario `shebxyd` y deriva de un entrenamiento sobre el dataset `scthornton/securecode-v2`, con instrucciones en ingles y castellano.

El modelo base es Gemma 3 en su variante de 270 millones de parametros (268.098.176 segun los metadatos del Hub), la mas pequena de la familia. Al estar cuantizado en GGUF, el objetivo practico es ejecutar respuestas especializadas en seguridad sobre CPU o GPU de gama baja, con un peso de apenas 234 a 526 MB segun la cuantizacion elegida.

Su relevancia ahora es acotada pero clara: demuestra el patron de especializar un modelo diminuto con SFT sobre un dataset de codigo seguro y distribuirlo listo para Ollama y `llama.cpp`, lo que permite embeber asistentes de auditoria en entornos con recursos muy limitados. El repositorio no registra descargas ni likes en el momento de la consulta y no publica benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Gemma 3; detalles de capas y atencion no disponibles en la informacion proporcionada) |
| Parametros totales | 268.098.176 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K |
| Idiomas soportados | Ingles (en) y castellano (es) |
| Licencia | Gemma Terms of Use (licencia `gemma`) |
| Formato de pesos | GGUF (repositorio derivado; el modelo fuente se distribuye en safetensors) |

## Arquitectura y entrenamiento

El modelo es un Full SFT de `google/gemma-3-270m-it`, la variante instruct de 270M de Gemma 3. El ajuste se realizo sobre el dataset `scthornton/securecode-v2`, enfocado en ciberseguridad defensiva y auditoria de codigo. La model card no detalla el numero de capas, el mecanismo de atencion, la ventana de contexto nativa ni el volumen de tokens de entrenamiento, por lo que esos datos deben consultarse en el repositorio fuente.

Las metricas declaradas por el autor son loss de entrenamiento de 1,5418, loss de evaluacion de 1,2668 y precision de token en evaluacion de 0,7300. No se documenta si hubo etapas adicionales de RLHF o DPO mas alla del SFT supervisado.

En la distribucion GGUF se ofrecen siete ficheros: F16 (526 MB) como referencia sin cuantizar, Q8_0 (286 MB) recomendado por el autor, Q6_K (278 MB), Q5_K_M (256 MB), Q4_K_M (250 MB), Q3_K_M (239 MB) y Q2_K (234 MB). El autor advierte de perdida de calidad notable en Q3_K_M y significativa en Q2_K.

## Capacidades

- Generacion de texto conversacional en ingles y castellano con plantilla de turnos de Gemma (`start_of_turn` / `end_of_turn`).
- Asistencia en ciberseguridad defensiva: identificacion de practicas inseguras y recomendaciones de codigo seguro.
- Auditoria de codigo y respuesta a preguntas concretas de seguridad (el ejemplo de la model card es la prevencion de inyeccion SQL en Python Flask).
- Formato de chat multi-turno mediante plantilla de conversacion.
- Ejecucion local en CPU o GPU gracias a la cuantizacion GGUF y a un `Modelfile` listo para Ollama.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Revision de fragmentos de codigo en busca de patrones inseguros (inyeccion SQL, validacion insuficiente de entradas, manejo de secretos) en editores o pre-commit hooks, aprovechando que el modelo pesa menos de 300 MB y se ejecuta sin GPU dedicada.
- Ayuda contextual en IDE para desarrolladores: respuestas breves sobre como securizar una API o un formulario, con latencia baja por el reducido numero de parametros.
- Filtro de primera pasada en pipelines de CI/CD que marque diffs sospechosos antes de la revision humana, usando el fichero Q4_K_M o Q5_K_M por su tamano reducido.
- Despliegue en entornos aislados o air-gapped: el GGUF y el `Modelfile` pueden copiarse a una maquina sin acceso a red y servirse con Ollama o `llama.cpp`.
- Material de formacion interna en seguridad: generacion de explicaciones y ejemplos de codigo seguro en ingles y castellano para equipos de desarrollo.
- Prototipado rapido de un asistente de seguridad en aplicaciones de escritorio o embebidas donde no cabe un modelo de 7B o superior.
- Evaluacion comparativa de tecnicas de SFT sobre modelos pequenos frente al Gemma 3 270M instruct original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Las unicas metricas reportadas son de entrenamiento y evaluacion: loss de entrenamiento 1,5418, loss de evaluacion 1,2668 y precision de token en evaluacion 0,7300. No hay datos de MMLU, HumanEval, GSM8K ni de suites especificas de seguridad, ni comparaciones con modelos de la misma categoria.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 234 MB (Q2_K) y 526 MB (F16) solo para los pesos; con cache KV y overhead de ejecucion conviene reservar del orden de 0,5 a 1 GB.
- Cabe sin problema en cualquier GPU de consumo, incluidas integradas, y funciona plenamente en CPU.
- GPU recomendadas: no requiere GPU dedicada; sirve cualquier RTX, GTX o acelerador integrado. Para maximizar el rendimiento, una RTX 4090 o una A100 estan sobredimensionadas para 270M de parametros.
- Opciones de despliegue: Ollama (con el `Modelfile` incluido), `llama.cpp` (`llama-cli`), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles; por el tamano del modelo se espera interaccion en tiempo real en CPU moderna, pero no hay medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shebxyd/gemma-3-270m-it-cybersec-sft-GGUF | 268.098.176 | No disponible | Metricas SFT: eval loss 1,2668, accuracy 0,7300 | Gemma Terms of Use | GGUF en Hugging Face, compatible con Ollama y llama.cpp |
| shebxyd/gemma-3-270m-it-cybersec-sft | 268.098.176 (mismo modelo base) | No disponible | Las mismas metricas SFT | Gemma Terms of Use | Safetensors en Hugging Face |
| google/gemma-3-270m-it | 270M aprox. | No disponible en la informacion proporcionada | Sin datos comparables aqui | Gemma Terms of Use | Hugging Face |

Los dos primeros son el mismo modelo en formatos distintos; la comparativa con el instruct original no puede cuantificarse porque no hay benchmarks publicados para ninguno de los dos en esta ficha.

## Limitaciones y advertencias

- Con 270M de parametros, la capacidad de razonamiento, la cobertura de lenguajes y la precision factica son muy limitadas; no es un sustituto de modelos de mayor tamano en tareas complejas ni de herramientas de analisis estatico.
- Riesgo alto de alucinacion, especialmente al citar APIs, vulnerabilidades concretas, CVE o recomendaciones fuera del dominio de entrenamiento.
- La especializacion en ciberseguridad proviene de un unico dataset (`scthornton/securecode-v2`) y de una sola pasada de SFT; no hay evaluacion de seguridad publicada.
- El modelo esta orientado a defensa: puede generar codigo o explicaciones utiles para ataques si se le pregunta directamente, sin filtros de seguridad documentados.
- Solo se declaran ingles y castellano; otros idiomas no estan verificados.
- La cuantizacion Q3_K_M y Q2_K degradan la calidad de forma apreciable segun el propio autor; para produccion se recomienda Q8_0 o Q6_K.
- Licencia Gemma Terms of Use: el uso comercial esta sujeto a los terminos de Google, con obligaciones de redistribucion; no es una licencia permisiva tipo Apache 2.0.
- Repositorio sin traccion publica (0 descargas, 0 likes en la consulta) y creado y actualizado el mismo dia: recomendable auditar el proceso de entrenamiento antes de usarlo en produccion.
- Longitud de contexto no documentada: no asumir ventanas superiores a las del Gemma 3 270M instruct original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/shebxyd/gemma-3-270m-it-cybersec-sft-GGUF
- Repositorio del modelo fuente en safetensors: https://huggingface.co/shebxyd/gemma-3-270m-it-cybersec-sft
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de entrenamiento: https://huggingface.co/datasets/scthornton/securecode-v2
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
