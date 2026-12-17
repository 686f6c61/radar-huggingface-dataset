# Xylolabs/gemma-4-26B-A4B-GGUF

## Resumen

`Xylolabs/gemma-4-26B-A4B-GGUF` es una coleccion de cuantizaciones GGUF del modelo `google/gemma-4-26B-A4B`, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal y CPU. El modelo base es un Gemma 4 de 26B de parametros totales con arquitectura de mezcla de expertos (MoE), de la que derivan 4B de parametros activos por token, segun el sufijo A4B de la nomenclatura. El repositorio se centra en una cuantizacion Q4_K_M de referencia con calibracion mediante imatrix.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de 26B en GPUs de 24 GB o en Apple Silicon manteniendo una divergencia KL muy baja respecto al BF16 original (0,007356 en WikiText-2 y 0,003755 en el conjunto de chat), lo que lo hace viable para despliegues locales con contexto de hasta 64K. Se distribuye bajo licencia Apache 2.0 y soporta entrada multimodal mediante un proyector `mmproj` separado.

El repo ocupa 179,4 GB en total, lo que indica la presencia de multiples variantes y ficheros auxiliares, aunque el fichero principal Q4_K_M pesa 16,783 GB. La ficha se centra en el modelo cuantizado y en su modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun nomenclatura A4B del modelo base |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | 4B (inferido del sufijo A4B; no confirmado en la model card) |
| Longitud de contexto | Hasta 64K segun la model card (con Q4_K_M) |
| Tipos de cuantizacion | Q4_K_M (referencia), mmproj en BF16 y Q8_0 |
| Idiomas soportados | Ingles (en) y coreano (ko); el tag de metadatos incluye tambien arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26B-A4B` es un Gemma 4 publicado por Google en 2026, documentado en el informe tecnico arXiv:2607.02770. La nomenclatura "26B A4B" indica 26 mil millones de parametros totales con 4 mil millones activos por token, lo que corresponde a una arquitectura de mezcla de expertos (MoE) dispersa. La model card del repositorio cuantizado no detalla el numero de expertos, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO; esos datos deben consultarse en el informe tecnico original.

La aportacion de Xylolabs es la cuantizacion: una conversion a GGUF Q4_K_M calibrada con imatrix, con evaluacion de fidelidad frente al BF16 original mediante divergencia KL y precision top-1 en WikiText-2, un conjunto de chat y un conjunto held-out. El modelo soporta entrada multimodal a traves de un proyector `mmproj` independiente (en BF16 o Q8_0), lo que sugiere capacidad de vision en el modelo base, aunque la model card no especifica la naturaleza exacta de la modalidad.

## Capacidades

- Generacion de texto autoregresiva en ingles y coreano.
- Razonamiento y generacion de codigo (capacidades propias de la familia Gemma 4; no detalladas en la model card).
- Entrada multimodal mediante `mmproj` con `llama-mtmd-cli` (vision u otra modalidad, no especificada).
- Contexto largo de hasta 64K tokens con la cuantizacion Q4_K_M.
- Ejecucion en llama.cpp b8730 o superior, con soporte CUDA, Metal y CPU.
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documenta en la model card soporte explicito de tool calling, function calling ni modo de razonamiento extendido.

## Casos de uso

- Despliegue local en estacion de trabajo con GPU de 24 GB: el fichero Q4_K_M (16,8 GB) cabe en una RTX 4090 o A5000 y permite contexto de hasta 64K, adecuado para asistentes de codigo o analisis de documentos largos sin depender de la nube.
- Inferencia en Apple Silicon: la model card confirma compatibilidad con Macs de memoria unificada, lo que permite ejecutar el modelo en portatiles y equipos de sobremesa con Metal.
- Procesamiento de documentos largos en ingles o coreano: el contexto de 64K y la baja divergencia KL (0,007356 en WikiText-2) permiten resumen y extraccion sobre contratos, informes o articulos extensos.
- Pipelines de generacion de texto en produccion con llama.cpp: la compatibilidad con el formato GGUF y la etiqueta `endpoints_compatible` facilitan su integracion en servidores de inferencia autoalojados.
- Analisis multimodal con `llama-mtmd-cli`: el proyector `mmproj` en BF16 o Q8_0 habilita tareas de descripcion de imagenes o extraccion de informacion visual, aunque la model card no detalla el alcance exacto.
- Evaluacion comparativa de cuantizaciones: el repositorio publica metricas de KL y top-1 frente a BF16, util para equipos que necesitan justificar una cuantizacion concreta en un despliegue con restricciones de VRAM.
- Prototipado de agentes en local: la ventana de 64K y el bajo coste de memoria de la cuantizacion permiten mantener historiales largos de conversacion o contexto de herramientas en entornos de desarrollo.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion Q4_K_M frente al BF16 original, no benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.):

| Metrica | Q4_K_M | Tamano |
|---|---|---|
| WikiText-2 KL | 0,007356 | 16,783 GB |
| WikiText-2 top-1 | 96,735% | 16,783 GB |
| Chat KL | 0,003755 | 16,783 GB |
| Chat top-1 | 97,761% | 16,783 GB |
| Held-out KL | 0,009609 | 16,783 GB |
| Held-out top-1 | 96,480% | 16,783 GB |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M pesa 16,783 GB; con overhead de contexto y KV cache se recomienda un minimo de 24 GB para contexto de hasta 64K, segun la propia model card.
- GPU recomendadas: RTX 4090 (24 GB), RTX A5000 (24 GB), A6000 (48 GB), A100 (40/80 GB), H100 (80 GB). Cabe en GPUs consumer de 24 GB.
- Apple Silicon: compatible via Metal, con memoria unificada suficiente para 16,8 GB de pesos mas contexto.
- Opciones de despliegue: llama.cpp b8730 o superior (CUDA, Metal, CPU), con `llama-completion` y `llama-mtmd-cli` para multimodal. No se mencionan vLLM, Ollama ni TGI en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / licencia | Notas |
|---|---|---|---|---|
| Xylolabs gemma-4-26B-A4B-GGUF (Q4_K_M) | ~25,2B totales / 4B activos | 64K | GGUF, Apache 2.0 | Cuantizacion de referencia con metricas KL publicadas |
| google/gemma-4-26B-A4B (BF16) | ~25,2B totales / 4B activos | 64K | Safetensors, Apache 2.0 | Modelo base sin cuantizar; requiere mas VRAM |
| Otras cuantizaciones GGUF de Gemma 4 26B A4B | ~25,2B totales / 4B activos | 64K | GGUF, Apache 2.0 | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables de otros autores (por ejemplo, familias Qwen o Llama de tamano similar) en la informacion proporcionada, por lo que no se incluyen cifras de rendimiento comparado.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; deben consultarse en el informe tecnico de Gemma 4.
- Riesgo de aluhinacion no cuantificado en la informacion disponible; como todo modelo generativo, requiere validacion en produccion.
- Idiomas: solo se declaran ingles y coreano; el rendimiento en castellano no esta garantizado ni documentado.
- La cuantizacion Q4_K_M introduce una divergencia medible (KL 0,007356 en WikiText-2, 0,009609 en held-out); para tareas sensibles a precision puede ser preferible una cuantizacion mayor o el BF16.
- La licencia Apache 2.0 permite uso comercial, pero la model card advierte de que el release original de Google no incluye un fichero legal raiz y que el LICENSE del repo contiene el texto estandar de Apache; conviene verificar los terminos del modelo base.
- El contexto de 64K solo esta confirmado para Q4_K_M; otras variantes del repo no tienen datos publicados.
- El soporte multimodal depende de ficheros `mmproj` adicionales y de `llama-mtmd-cli`; no se detalla la calidad ni el alcance de la modalidad.
- Requiere llama.cpp b8730 o superior; versiones anteriores pueden no cargar el modelo correctamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
