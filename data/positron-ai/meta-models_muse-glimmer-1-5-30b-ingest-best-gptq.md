# positron-ai/meta-models_Muse-Glimmer-1.5-30B-ingest-best-gptq

## Resumen

Muse-Glimmer-1.5-30B-ingest-best-gptq es una version cuantizada en 4 bits mediante GPTQ del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por positron-ai el 28 de diciembre de 2026. El artefacto esta optimizado para el runtime propietario "tron" de Positron AI sobre hardware FPGA, dentro de lo que el autor denomina ruta de "ingest-serving", donde prima la fidelidad numerica frente a la portabilidad en GPU de proposito general. El pipeline declarado es text-generation, aunque los tags del repositorio incluyen image-text-to-text y el modelo base se distribuye con licencia Apache 2.0.

La cuantizacion usa precision de pesos de 4 bits, activaciones sin cuantizar, tamano de grupo 64, cuantizacion simetrica, desc_act desactivado y reordenamiento consciente de grupo activado. El calibrado se realizo con 256 muestras de 2048 tokens de secuencia sobre el dataset calib-muse-glimmer-2048, aplicando la plantilla de chat a las filas de mensajes. El autor reporta una divergencia KL media de 0.0311 nats por token frente al original en bf16 y un 95.1% de acuerdo top-1.

El interes inmediato para desarrolladores es doble: por un lado, muestra el estado del arte en cuantizacion de 4 bits para modelos de 30B con perdida documentada y medible (84.03% a 83.11% en MMLU-Pro); por otro, es un ejemplo de artefacto atado a un runtime concreto (FPGA + tron) cuya utilidad fuera de ese entorno debe validarse antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre indica 30B y el tag de pipeline text-generation; no se detalla si es transformer denso o MoE) |
| Parametros totales | no disponible (el identificador indica 30B, no verificado) |
| Parametros activos | no disponible (el campo "MoE experts per token" aparece como n/a) |
| Longitud de contexto | no disponible (la calibracion uso secuencias de 2048 tokens, no es una especificacion de contexto) |
| Tipos de cuantizacion | GPTQ 4-bit, cuantizacion simetrica, grupo 64, desc_act=false, act_group_aware=true, damp 0.05 |
| Idiomas soportados | no disponible (la evaluacion incluye prompts en ingles, arabe, chino, japones y espanol) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (quantized, gptq); libreria transformers |

Datos adicionales del artefacto:

| Parametro | Valor |
|---|---|
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Fecha de publicacion | 2026-12-28 |
| Runtime objetivo | tron (Positron FPGA-serving) |
| Hardware objetivo | FPGA |
| Precisión de origen | no disponible (n/a en la ficha del autor; la comparacion usa bf16) |
| Herramienta de cuantizacion | GPTQModel 7.12.2, transformers 5.15.1, torch 2.10.0, CUDA 12.8 |
| Dataset de calibracion | calib-muse-glimmer-2048, 256 muestras, secuencia 2048, plantilla de chat aplicada |
| Tamano del repo | 22.8 GB |
| Descargas / likes | 59 / 1 |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo base: la informacion disponible se limita a la cuantizacion y a los resultados de fidelidad frente al original. El identificador apunta a un modelo de aproximadamente 30.000 millones de parametros, pero no se documenta si emplea attention estandar, atencion lineal, mecanismos hibricos o mezcla de expertos; de hecho, el unico campo relacionado con MoE ("MoE experts per token") figura como n/a. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del corpus ni si se aplicaron fases de RLHF, DPO o aprendizaje con refuerzo.

Lo que si esta documentado es el procedimiento de cuantizacion: GPTQ con pesos a 4 bits y grupo de 64, cuantizacion simetrica, desc_act desactivado para evitar el coste de reordenacion durante la inferencia y act_group_aware activado para un reordenamiento consciente de grupo. El calibrado se hizo sobre 256 muestras de 2048 tokens renderizadas con la plantilla de chat, con un 0.05 de damp percent, lo que suaviza la matriz de Hessian durante el ajuste de pesos. La evaluacion de fidelidad se ejecuto sobre los pesos exactos publicados, en hardware FPGA de Positron con el runtime tron: el original en bf16 genero respuestas avidas a 13 prompts fijos (codigo, texto tecnico y cientifico en ingles, chat multi-turno, uso de herramientas y prompts en arabe, chino, japones y espanol) y la version cuantizada puntuo los mismos 12.349 tokens, obteniendo una KL media de 0.0311 nats por token, un percentil 95 de 0.161 y un 95.1% de acuerdo top-1.

## Capacidades

- Generacion de texto conversacional, con pipeline declarado text-generation y tags conversational y endpoints_compatible.
- Razonamiento y conocimiento general medidos indirectamente via MMLU-Pro (83.11% frente a 84.03% del original), lo que sugiere preservacion de capacidades de razonamiento tras la cuantizacion.
- Capacidad de image-text-to-text declarada por los tags del repositorio, aunque el listado de acciones de la model card no la desarrolla.
- Uso de herramientas posible, segun la evaluacion de fidelidad, que incluye prompts de tool use.
- Multilingue al menos en ingles, arabe, chino, japones y espanol, segun los prompts de evaluacion (ningun listado formal de idiomas).
- Modo de razonamiento configurable: la comparacion de MMLU-Pro se ejecuto con "default reasoning effort" en vLLM.
- La model card menciona prompts multi-turno, por lo que se asume soporte de conversacion con historia; no se indica el esquema de tool calling ni si el modelo emite etiquetas think.

## Casos de uso

- Inferencia sobre FPGA con Positron tron: el caso principal es desplegar este artefacto tal cual en la ruta ingest-serving de Positron, donde la cuantizacion 4-bit reduce la huella de memoria y el ancho de banda de pesos frente al bf16 manteniendo un 95.1% de acuerdo top-1 con el original.
- Evaluacion de fidelidad de cuantizacion en pipelines propios: reutilizar la metodologia publicada (13 prompts fijos, 12.349 posiciones, KL por token y percentil 95) para medir otros artefactos GPTQ frente a su modelo bf16, solo si se dispone de hardware FPGA/tron para replicar las condiciones.
- Servicio de chat multi-turno moderado: al estar calibrado con plantilla de chat y secuencias de 2048 tokens, encaja en asistentes conversacionales con turnos cortos y medios, siempre que se valide la latencia real en el runtime objetivo.
- Tareas de codigo y texto tecnico: los prompts de evaluacion cubren codigo y texto tecnico y cientifico, por lo que es razonable usar el modelo para asistencia de codigo en entornos internos controlados, aceptando la perdida de hasta 2,2 puntos en tareas tipo MMLU-Pro.
- Benchmark interno de infraestructura: como artefacto de referencia para comparar el rendimiento de FPGA/tron frente a GPU con vLLM; la propia model card indica que la comparacion MMLU-Pro se hizo en GPU con pesos expandidos a bf16, asi que sirve de linea base.
- Despliegue experimental con `endpoints_compatible`: el tag sugiere compatibilidad con endpoints gestionados tipo servidor de inferencia, util para pruebas de integracion con APIs OpenAI-compatibles (aunque no se detalla el esquema de la API).
- Evaluacion comparativa de cuantizaciones: util para equipos que deciden entre exportar el base model a GPTQ 4-bit, GGUF u otras opciones, ya que documenta un metodo de calibrado y sus cifras de degradacion.

## Benchmarks y rendimiento

Unico benchmark de tarea publicado:

| Benchmark | Original (bf16) | Este build (GPTQ 4-bit) | Condiciones |
|---|---|---|---|
| MMLU-Pro (1.196 preguntas) | 84.03% | 83.11% | GPU con vLLM, esfuerzo de razonamiento por defecto, pesos del build expandidos a bf16 |

Metricas de fidelidad frente al modelo en bf16 (medidas en FPGA con runtime tron, 12.349 posiciones sobre 13 prompts):

| Metrica | Este build |
|---|---|
| Divergencia KL media (nats/token) | 0.0311 |
| Percentil 95 de KL (media por prompt) | 0.161 |
| Acuerdo top-1 con el original | 95.1% |

Advertencia del autor: estas cifras miden acuerdo con el original, no exactitud en una tarea, y dependen del texto evaluado; no deben compararse con KL medidas sobre WikiText u otros corpus. En MMLU-Pro el autor indica que la diferencia observada esta dentro de la variabilidad entre ejecuciones repetidas y que no se descarta una perdida de hasta 2,2 puntos.

## Requisitos de hardware

- Hardware objetivo declarado: FPGA de Positron con runtime tron. El artefacto no esta pensado para GPU de proposito general.
- VRAM estimada: no disponible como cifra oficial. Como referencia aritmetica (no inferida del recuento de parametros, que el repositorio marca sin verificar), un modelo de 30B a 4 bits con grupo 64 almacenaria en torno a 15-16 GB de pesos, mas activaciones y cache KV; el repositorio pesa 22.8 GB, lo que incluye ficheros adicionales.
- GPU recomendadas: no disponible en la documentacion. El autor advierte de que, para inferencia general en GPU, debe compararse con el modelo original y otros formatos cuantizados antes de desplegar.
- Cabe en GPU de consumo: no disponible de forma oficial; con pesos de unos 15-16 GB solo cabria en tarjetas de 24 GB o superiores en configuraciones ajustadas, y esta estimacion no esta respaldada por pruebas del autor.
- Opciones de despliegue: runtime tron (FPGA) como via principal; vLLM se menciona en la evaluacion de MMLU-Pro tras expandir los pesos a bf16, por lo que el uso en vLLM no esta validado para los pesos cuantizados.
- Latencia y throughput: no disponibles. Las cifras publicadas son de fidelidad y exactitud, no de rendimiento temporal.

## Comparativa con modelos similares

Datos publicados para el propio linaje y alternativas de la misma familia de cuantizacion:

| Modelo | Parametros | Contexto | Licencia | MMLU-Pro | Formato |
|---|---|---|---|---|---|
| meta-models/Muse-Glimmer-1.5-30B (bf16) | ~30B (no disponible detallado) | no disponible | apache-2.0 | 84.03% | safetensors bf16 |
| positron-ai/...-ingest-best-gptq (este) | ~30B (no disponible detallado) | no disponible | apache-2.0 | 83.11% | safetensors GPTQ 4-bit |
| Otras cuantizaciones del mismo base (GGUF, AWQ, etc.) | no disponible | no disponible | apache-2.0 (heredada) | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de otros desarrolladores en la misma categoria (30B, multimodal, cuantizados a 4 bits); por tanto, la comparativa fuera del linaje Muse-Glimmer queda como no disponible.

## Limitaciones y advertencias

- Orientado a un runtime propietario: el artefacto esta optimizado para FPGA y tron; la portabilidad en GPU no esta garantizada y el propio autor recomienda comparar antes de usarlo en GPU.
- Degradacion medida: entre 0 y 2,2 puntos de perdida en MMLU-Pro no quedan descartados; la KL media de 0.0311 nats/token y un percentil 95 de 0.161 indican colas de divergencia apreciables.
- Las metricas de fidelidad no son metricas de exactitud en tareas y dependen del texto evaluado; no son comparables con otras mediciones de KL.
- Riesgo de alucinacion: no documentado por el autor; debe asumirse el tipico de modelos de 30B conversacionales y validarse en el dominio de despliegue.
- Sesgos: no se publica informacion sobre sesgos, composicion del dataset ni evaluaciones de seguridad.
- Idiomas: no hay listado oficial de idiomas soportados; la evaluacion solo cubre ingles, arabe, chino, japones y espanol.
- Contexto: no se documenta la longitud maxima de contexto; la calibracion a 2048 tokens no implica soporte de contexto largo.
- Licencia: apache-2.0 en el repositorio, con la advertencia explicita del autor de que la licencia y las restricciones de uso del modelo original siguen vigentes.
- Recuento de parametros sin verificar: el repositorio indica que el conteo de parametros no esta verificado, por lo que no deben inferirse tamano de pesos ni requisitos de VRAM a partir de el.
- Capacidades multimodales: el tag image-text-to-text no esta desarrollado en la documentacion; cualquier uso de vision requiere validacion previa.
- Madurez: 59 descargas y 1 like; es un artefacto reciente (publicado y actualizado en diciembre de 2026) con soporte comunitario limitado.

## Enlaces

- Hugging Face: https://huggingface.co/positron-ai/meta-models_Muse-Glimmer-1.5-30B-ingest-best-gptq
- Modelo base: no disponible (referencia meta-models/Muse-Glimmer-1.5-30B en el campo base_model)
- Paper, blog, repositorio de codigo y demo: no disponibles en la informacion proporcionada
