# peasantsmith/Ling-3.2-air-Maya-GGUF

## Resumen

Ling-3.2-air-Maya-GGUF es una distribucion de cuantizaciones GGUF del modelo Ling-3.2-air, desarrollado originalmente por inclusionAI y publicado en Hugging Face por el usuario peasantsmith bajo el nombre "Maya". El modelo base es un transformer de gran escala con 127.486.405.600 parametros totales (segun los safetensors del repositorio base), orientado a generacion de texto conversacional, razonamiento, codigo y uso de herramientas. Esta distribucion no aporta pesos nuevos, sino versiones comprimidas en formato GGUF para ejecucion local en hardware de consumo y estaciones de trabajo con multiples GPU.

La relevancia de esta ficha reside en que el autor publica una metodologia de cuantizacion con metricas objetivas (divergencia KL y porcentaje de coincidencia de siguiente token frente al modelo original), algo poco habitual en el ecosistema GGUF. Las tres variantes disponibles (Maya-S en IQ2_XXS, Maya-M en IQ2_S y Maya-L en IQ3_S) permiten elegir un compromiso entre tamano en disco y fidelidad al modelo de referencia, con tamanos que van de 36,9 GB a 59,2 GB.

El repositorio incluye tambien el codificador de imagenes del modelo en formato GGUF (mmproj en BF16, 0,87 GB), lo que indica que el modelo base es multimodal (texto e imagen). La licencia es MIT, igual que la del modelo original, lo que facilita su uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de atencion y capas no disponibles en la informacion proporcionada) |
| Parametros totales | 127.486.405.600 (127,49 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS (Maya-S), IQ2_S (Maya-M), IQ3_S (Maya-L, en 2 ficheros); mmproj en BF16 |
| Idiomas soportados | no disponible (la model card menciona evaluacion sobre texto multilingue, sin listar idiomas) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Ling-3.2-air: no se especifica si emplea atencion completa, atencion lineal, mezcla de expertos (MoE), capas recurrentes o una combinacion hibrida. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Lo unico confirmado es que se trata de un modelo de 127,49 mil millones de parametros con capacidad multimodal, dado que el repositorio incluye un codificador de imagenes (`vision/Ling-3.2-air-mmproj-BF16.gguf`).

La innovacion tecnica destacable de esta distribucion es el proceso de cuantizacion "Maya", que el autor evalua con dos metricas: el porcentaje de tokens siguientes identicos a los del modelo original y la divergencia KL media, calculadas sobre un conjunto mixto de conversaciones de chat, codigo, razonamiento, llamadas a herramientas, texto largo y multilingue. La model card incluye una comparativa grafica con las cuantizaciones de bartowski evaluadas con la misma metodologia, lo que permite contextualizar la perdida de calidad relativa.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el pipeline declarado (`text-generation`) y la etiqueta `conversational`.
- Razonamiento y cadenas de pensamiento: el conjunto de evaluacion de la cuantizacion incluye conversaciones de razonamiento, lo que sugiere que el modelo base esta entrenado para ello.
- Generacion de codigo: el conjunto de evaluacion incluye tareas de codigo.
- Llamada a herramientas (tool calling / function calling): el conjunto de evaluacion incluye conversaciones de tool-call, lo que indica soporte en el modelo base.
- Procesamiento de imagenes: el repositorio distribuye el codificador visual en GGUF, por lo que el modelo puede recibir entradas de imagen ademas de texto.
- Capacidades multilingues: el conjunto de evaluacion incluye texto multilingue, aunque no se enumeran los idiomas concretos.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integracion con infraestructuras de inferencia estandar.

## Casos de uso

- Asistente conversacional local con privacidad de datos: las cuantizaciones Maya-M y Maya-L permiten desplegar un modelo de 127 mil millones de parametros en estaciones de trabajo con 2-3 GPU, manteniendo las conversaciones dentro de la infraestructura propia. Es adecuado para sectores con requisitos de confidencialidad (legal, salud, banca).
- Generacion de codigo en entornos sin conectividad: al ejecutarse con llama.cpp u otros runners GGUF, el modelo puede asistir en autocompletado y explicacion de codigo en maquinas aisladas, sin depender de APIs externas.
- Automatizacion de agentes con tool calling: el modelo base soporta llamadas a funciones, por lo que puede integrarse en flujos de agente que consulten APIs, bases de datos o sistemas internos, orquestados con frameworks como LangChain o similares.
- Analisis de documentos con imagenes: gracias al codificador visual incluido, puede procesar capturas, diagramas o documentos escaneados junto con instrucciones de texto, util para extraccion de informacion en pipelines de digitalizacion.
- Razonamiento sobre contexto largo en tareas de investigacion: la evaluacion incluye texto largo, lo que sugiere capacidad para resumir y razonar sobre documentos extensos, aunque la longitud exacta de contexto no esta confirmada.
- Despliegue en laboratorios con GPU de generacion anterior: las pruebas de velocidad publicadas sobre Tesla V100-PCIE-32GB demuestran que el modelo es viable en hardware no puntero, lo que reduce el coste de experimentacion academica.
- Evaluacion comparativa de tecnicas de cuantizacion: investigadores pueden usar las metricas publicadas (KL y coincidencia de token) como referencia para estudiar el impacto de IQ2/IQ3 en modelos de gran escala.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad del modelo base (MMLU, HumanEval, GSM8K u otros). Lo que si se documenta es la fidelidad de cada cuantizacion respecto al modelo original y su velocidad de inferencia.

| Variante | Cuantizacion | Tamano | Coincidencia siguiente token | Divergencia KL media |
|---|---|---:|---:|---:|
| Maya-S | IQ2_XXS | 36,9 GB | 88,1 % | 0,150 |
| Maya-M | IQ2_S | 46,0 GB | 91,1 % | 0,081 |
| Maya-L | IQ3_S | 59,2 GB | 93,8 % | 0,039 |

Velocidad medida con Project Maya (`./maya.sh --bench`) sobre Tesla V100-PCIE-32GB (2x Xeon Gold 6138, PCIe 3.0), decodificacion especulativa activada, mediana de 3 ejecuciones:

| Variante | GPUs | Decodificacion | Prefill 2K / 8K |
|---|---:|---:|---:|
| Maya-S IQ2_XXS | 1 | 107,8 tok/s | 1.875 / 1.823 tok/s |
| Maya-S IQ2_XXS | 3 | 124,7 tok/s | 1.908 / 3.561 tok/s |
| Maya-M IQ2_S | 2 | 125,5 tok/s | 1.888 / 2.834 tok/s |
| Maya-M IQ2_S | 3 | 124,1 tok/s | 1.893 / 3.498 tok/s |
| Maya-L IQ3_S | 3 | 127,8 tok/s | 1.810 / 3.383 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el tamano del fichero GGUF es una cota inferior. Maya-S (36,9 GB) requiere al menos 40 GB de VRAM para residir completo en GPU; Maya-M (46,0 GB) unos 48 GB; Maya-L (59,2 GB) unos 64 GB. Con offloading parcial a RAM se puede ejecutar con menos VRAM a costa de latencia.
- GPU recomendadas: segun las mediciones del autor, funciona en Tesla V100-PCIE-32GB (1 a 3 unidades). Por capacidad de memoria, son adecuadas A100 40/80 GB, H100, L40S y RTX 6000 Ada. En consumer, una RTX 4090 (24 GB) no puede alojar ninguna variante completa; requeriria offloading a RAM o ejecucion en CPU.
- Cabe en consumer GPU: no de forma completa. Solo con offloading parcial (por ejemplo, expertos en RAM) o en configuraciones multi-GPU de gama alta.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio, koboldcpp), runners compatibles con GGUF; el autor usa Project Maya (`maya.sh`). La etiqueta `endpoints_compatible` sugiere compatibilidad con servidores de inferencia estandar.
- Latencia y throughput: decodificacion de 107,8 a 127,8 tok/s y prefill de 1.810 a 3.561 tok/s segun variante y numero de GPU, medidos en V100. En hardware mas moderno (A100/H100) el throughput deberia ser superior, aunque no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Ling-3.2-air (Maya GGUF) | 127,49 mil M | no disponible | MIT | GGUF | Distribucion evaluada; metricas de fidelidad publicadas |
| Ling-3.2-air (original, inclusionAI) | 127,49 mil M | no disponible | MIT | safetensors | Modelo de referencia; sin datos de benchmarks en la informacion disponible |
| Cuantizaciones de bartowski del mismo base | 127,49 mil M | no disponible | MIT | GGUF | Mencionadas en la model card como comparacion grafica; sin cifras detalladas |

No se dispone de informacion sobre otros modelos comparables de la misma categoria (mismo tamano o misma tarea) en la documentacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad por cuantizacion: incluso la variante mas fiel (Maya-L, IQ3_S) diverge del original en un 6,2 % de tokens siguientes y presenta KL media de 0,039; Maya-S (IQ2_XXS) alcanza una KL de 0,150, lo que puede degradar tareas sensibles como razonamiento complejo o generacion de codigo.
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad ni de tasa de alucinacion en la informacion disponible.
- Sesgos: no se publica ninguna evaluacion de sesgos del modelo base ni de las cuantizaciones.
- Idiomas: no se especifica la lista de idiomas soportados; la evaluacion menciona texto multilingue sin detallar cobertura ni calidad por idioma.
- Contexto: se desconoce la longitud maxima de contexto, lo que impide garantizar el rendimiento en tareas de contexto largo mas alla de lo que sugiere el conjunto de evaluacion.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Caveat de produccion: el rendimiento medido corresponde a V100 con decodificacion especulativa activada y un runner concreto (Project Maya); los resultados con otras herramientas (llama.cpp estandar, Ollama) pueden diferir.
- La fecha de creacion del repositorio (2026-11-26) y el numero de descargas (34.027) deben interpretarse con cautela; no se dispone de informacion adicional sobre el mantenimiento del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/peasantsmith/Ling-3.2-air-Maya-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Grafico comparativo de divergencia KL: https://huggingface.co/peasantsmith/Ling-3.2-air-Maya-GGUF/resolve/main/images/ling-kld.png
- Fichero de checksums: `SHA256SUMS` (incluido en el repositorio)
- Codificador visual: `vision/Ling-3.2-air-mmproj-BF16.gguf` (incluido en el repositorio)
