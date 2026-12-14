# qriton/hlm5-3b-base

## Resumen

HLM5 3B Base es un modelo de lenguaje de tipo decoder-only desarrollado por Qriton Technologies S.R.L., publicado en Hugging Face bajo el identificador `qriton/hlm5-3b-base`. Se trata de un modelo base (no instruido ni alineado) orientado a la generacion de texto en ingles, con 2.688.046.080 parametros (2,688B) y una longitud de contexto de tan solo 1.024 tokens. Su corpus de entrenamiento declarado es FineWeb y utiliza un vocabulario BPE de 65.536 tokens.

El modelo se distribuye en formato `safetensors` fragmentado, con un peso total del repositorio de 10,8 GB, e incluye una implementacion minima de inferencia (`modeling_hlm5.py`) pensada exclusivamente para ejecucion, no para entrenamiento. La perplexity de validacion reportada en el checkpoint publicado es de 15,3042, medida sobre el corpus de validacion interno del proyecto, un dato que el propio autor advierte que no es directamente comparable con otros resultados.

La relevancia de este lanzamiento es limitada pero con un matiz interesante: Qriton acompana el modelo con una CLI propietaria (Qriton CLI 0.6.2) que permite aplicar y deshacer ediciones de memoria de un solo token en prompts exactos, manteniendo las ediciones separadas de los pesos. Es una propuesta poco habitual en modelos abiertos y conviene evaluarla con cautela, dado que la validacion publicada se reduce a un ejemplo de dos rutas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal LM); detalles de capas y atencion no disponibles |
| Parametros totales | 2.688.046.080 (2,688B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible oficialmente; el autor menciona FP32 y BF16 como modos de carga |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Business Source License 1.1 (BSL 1.1) |
| Formato de pesos | `safetensors` fragmentado; implementacion de inferencia en PyTorch (`modeling_hlm5.py`) |

## Arquitectura y entrenamiento

La model card describe HLM5 3B Base como un modelo decoder-only causal entrenado sobre FineWeb, con un tokenizador BPE de 65.536 entradas y una ventana de contexto de 1.024 tokens. No se especifican el numero de capas, la dimension oculta, el numero de cabezas de atencion, el tipo de positional encoding ni las innovaciones arquitectonicas (no se mencionan attention lineal, MoE, SSM ni decodificacion especulativa). Tampoco se indica el volumen total de tokens de entrenamiento ni la composicion detallada del dataset mas alla de la referencia a FineWeb.

No hay evidencia de fases de RLHF, DPO o ajuste por preferencias: el autor declara explicitamente que es un modelo base sin alineamiento ni capa de seguridad. El repositorio publico contiene unicamente pesos y assets de inferencia; se excluyen estado del optimizador, estado de runtime, rutas de cluster, lanzadores de entrenamiento y artefactos experimentales internos. Los digests de los ficheros de release estan en `SHA256SUMS`.

## Capacidades

- Generacion de texto autoregresiva en ingles a partir de un prompt (modelo base, sin formato de chat).
- Modelado de lenguaje y calculo de perplexity sobre corpus en ingles.
- Continuacion de texto y experimentacion con decodificacion (temperatura, top-k, top-p) mediante el script `generate.py` incluido.
- Edicion de memoria reversible a traves de Qriton CLI 0.6.2: previsualizar, aplicar y deshacer la respuesta de un unico token en un prompt exacto, sin modificar los pesos.
- No dispone de tool calling, function calling ni soporte de agentes declarado.
- No dispone de modo thinking, vision, audio ni capacidades multimodales.
- Capacidad multilingue practicamente nula: solo se declara ingles.

## Casos de uso

- Investigacion sobre modelos base: el modelo sirve como sujeto de experimentos de interpretabilidad, analisis de representaciones o estudios de perplexity en ingles, al ser un checkpoint pequeno (2,688B) y con pesos abiertos en `safetensors`.
- Evaluacion de la propuesta de edicion de memoria de Qriton: util para reproducir y auditar el ejemplo de las dos rutas (cambiar la respuesta de la ruta 14 de martes a jueves manteniendo la ruta 15 en viernes) y comprobar si el mecanismo generaliza mas alla de los prompts documentados.
- Prototipado interno no comercial: generacion de texto de relleno, continuacion de parrafos o pruebas de pipeline de inferencia en un entorno de evaluacion, dado que la licencia BSL 1.1 permite uso interno y de evaluacion.
- Benchmarking de infraestructura: con 5,4 GB en BF16 para los pesos, es un candidato manejable para medir throughput y latencia en GPUs de gama media dentro de un laboratorio.
- Docencia y formacion: ejemplo practico de modelo causal pequeno para explicar tokenizacion BPE, perplexity y decodificacion en cursos de NLP.
- Analisis de licencias y gobernanza: caso de estudio de un lanzamiento con BSL 1.1, CLI propietaria y separacion entre pesos y estado de edicion, relevante para equipos que evaluan modelos con restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de evaluacion es la perplexity de validacion de 15,3042 sobre el corpus de validacion interno del proyecto, que el autor advierte que no debe compararse directamente con resultados obtenidos con otro tokenizador, corpus, construccion de contexto o protocolo de evaluacion.

| Metrica | Valor | Nota |
|---|---|---|
| Perplexity de validacion | 15,3042 | Corpus de validacion interno del proyecto; no comparable con otros protocolos |
| MMLU | No disponible | No se reclama ningun resultado downstream |
| HumanEval | No disponible | No se reclama ningun resultado downstream |
| GSM8K | No disponible | No se reclama ningun resultado downstream |

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,4 GB solo para los pesos en BF16; el autor recomienda al menos 8 GB de VRAM para prompts cortos y mas para secuencias largas.
- Carga en FP32 sobre CPU: requiere aproximadamente 20 GB de RAM de sistema disponible.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabe en tarjetas consumer con 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070) y en GPUs de datacenter (A100, H100) sin problema de capacidad.
- Despliegue: el repositorio incluye `generate.py` y `modeling_hlm5.py` para inferencia en PyTorch; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, y al ser una implementacion propia de inferencia es probable que requiera trabajo de adaptacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos de rendimiento publicados que permitan una comparacion rigurosa con alternativas de la misma categoria. La tabla siguiente recoge solo atributos verificables de la ficha y de modelos de tamano y proposito comparables, sin extrapolar resultados.

| Modelo | Parametros | Contexto | Licencia | Benchmark publicado |
|---|---|---|---|---|
| HLM5 3B Base | 2,688B | 1.024 | BSL 1.1 (comercial requiere licencia) | Solo perplexity interna (15,3042) |
| Alternativas de ~3B base | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible |

No disponible: no se dispone de informacion suficiente para comparar con modelos concretos de la misma categoria sin inventar datos.

## Limitaciones y advertencias

- Modelo base sin instruccion, sin preference tuning y sin capa de seguridad de despliegue: no es adecuado como asistente de usuario final.
- Contexto muy corto (1.024 tokens), lo que limita conversaciones multi-turno, resumen de documentos largos y tareas de recuperacion aumentada.
- Solo ingles declarado; el rendimiento en castellano u otros idiomas no esta garantizado ni evaluado.
- Riesgo de generar texto inexacto, sesgado u ofensivo, tal como reconoce el autor.
- No apto para decisiones autonomas de alto riesgo; requiere revision humana en aplicaciones consecuentes.
- Licencia BSL 1.1: permite investigacion no comercial, educacion, uso personal y evaluacion interna, pero el uso comercial exige una licencia separada. Revisar `LICENSE` antes de cualquier integracion en producto.
- La funcionalidad de edicion de memoria se valida unicamente con un ejemplo de dos prompts; no hay evidencia publicada de generalizacion.
- La CLI de Qriton es una dependencia externa propietaria (paquete npm) que no forma parte del repositorio de pesos; conviene auditar su comportamiento antes de usarla en entornos controlados.
- El autor no reclama rendimiento state-of-the-art y el modelo tiene un numero de descargas muy bajo (8 en el momento de la consulta), por lo que la comunidad y el soporte son practicamente inexistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qriton/hlm5-3b-base
- Snapshot fijado del release: https://huggingface.co/qriton/hlm5-3b-base/tree/d4b82f1c7073fe623e312d3ec28f30b1a2bd4b5a
- Qriton CLI 0.6.2: https://www.npmjs.com/package/qriton/v/0.6.2
- Ejemplo de ediciones de memoria (dos rutas): https://qriton.com/briefings/hlm5-memory-edits
