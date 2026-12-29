# tensorwire/Qwen3-0.6B-proposition-extractor-int5k32

## Resumen

`tensorwire/Qwen3-0.6B-proposition-extractor-int5k32` es una cuantizacion a 5 bits del modelo `agentlans/Qwen3-0.6B-proposition-extractor`, un fine-tune de Qwen3-0.6B especializado en extraer proposiciones (afirmaciones atomicas) de un parrafo y devolverlas en un formato HTML-like definido por el autor original. El trabajo de cuantizacion lo ha realizado Tensorwire, que reformatea los pesos para su propio motor de inferencia en lugar de producir un GGUF generico.

El modelo original deriva de `dnotitia/Smoothie-Qwen3-0.6B`, que a su vez es un fine-tune de `Qwen/Qwen3-0.6B`. Esta variante aplica cuantizacion de bloque de 5 bits (formato propietario `int5k32`, analogo en estructura a Q5_K de llama.cpp) a las capas lineales y a la cabeza de salida, manteniendo el embedding y las normalizaciones en FP16. El repositorio ocupa 0.98 GB.

Su relevancia es acotada pero concreta: interesa a quien necesite ejecutar tareas de extraccion estructurada de proposiciones en local con muy pocos recursos, aceptando la dependencia del motor Tensorwire. No es un modelo de proposito general ni sustituye a Qwen3-0.6B en conversacion abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (28 capas segun los ficheros por capa L00000-L00027); detalles internos no disponibles |
| Parametros totales | no disponible (el recuento de parametros no esta verificado y no debe inferirse) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int5k32 (5.5 bits por peso, bloques de 32 con escala y minimo de 6 bits, grupos de 256 con dos factores FP16); embedding y normas en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con layout propio de Tensorwire (un fichero por capa L00000.safetensors-L00027.safetensors mas skeleton.safetensors), mas chain-freeze.json, model.safetensors.index.json y MANIFEST.md5 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-0.6B, un transformer de 28 capas con embedding y cabeza de salida que en el original comparten matriz. En esta variante Tensorwire separa esa matriz en dos tensores: el embedding se conserva en FP16 y la cabeza de salida se cuantiza a int5k32. Las capas lineales tambien pasan a int5k32; el total son 197 tensores cuantizados (0.41 GB) y 114 tensores en F16 (0.31 GB).

Sobre el entrenamiento del modelo original (numero de tokens, composicion del dataset, proceso de RLHF o DPO, datos especificos del fine-tune de extraccion de proposiciones) no se ha proporcionado informacion. Si se sabe que el modelo original es un fine-tune de `dnotitia/Smoothie-Qwen3-0.6B`, que a su vez parte de `Qwen/Qwen3-0.6B`. La innovacion tecnica de esta version es exclusivamente la cuantizacion: bloque de 5 bits con estructura de bloque Q5_K de llama.cpp pero con orden de bytes propio; los valores BF16 de los tensores que pasan a FP16 se truncan, lo que afecta a valores muy pequenos.

## Capacidades

- Extraccion de proposiciones: el modelo toma las afirmaciones de un parrafo y las devuelve en el formato HTML-like descrito en la model card del modelo original.
- Generacion de texto autoregresiva con pipeline `text-generation`.
- Modo conversacional: el repositorio incluye `chat_template.jinja` y los ficheros de tokenizer del autor original.
- No es un modelo de chat general: la propia model card advierte que hace una sola tarea.
- Soporte de tool calling, agentes, vision, audio o razonamiento multi-paso: no disponible / no documentado.
- Capacidades multilingues: no disponible.

## Casos de uso

- Extraccion de proposiciones para bases de conocimiento: procesar parrafos de documentacion tecnica y obtener afirmaciones atomicas normalizadas en el formato HTML-like, lo que facilita indexarlas y enlazarlas en grafos de conocimiento.
- Construccion de datasets de entrenamiento para verificacion de hechos: generar conjuntos de proposiciones a partir de corpus de texto para alimentar modelos de fact-checking o de recuperacion.
- Analisis de documentos legales o normativos: fragmentar clausulas en proposiciones independientes para su revision sistematica y comparacion entre versiones.
- Preprocesamiento en pipelines RAG: descomponer fragmentos largos en unidades mas pequenas y trazables, mejorando la granularidad de la recuperacion y las citas.
- Deteccion de cambios entre revisiones de texto: extraer proposiciones de dos versiones de un documento y comparar los conjuntos para identificar modificaciones semanticas.
- Prototipado en local con requisitos minimos: al tratarse de un modelo de 0.6B cuantizado a unos 0.72 GB de pesos, es adecuado para pruebas en una estacion de trabajo sin GPU dedicada, siempre que se use el motor Tensorwire.
- Filtrado de contenido estructurado en ingesta documental: extraer afirmaciones de boletines, noticias o informes para alimentar un indice de busqueda por proposicion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card senala explicitamente que las puntuaciones de benchmark de la model card original corresponden a los pesos originales en el software del autor y no a esta version cuantizada.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0.72 GB de pesos en int5k32/FP16 segun el desglose de la model card (0.41 GB int5k32 + 0.31 GB F16), mas la sobrecarga de activaciones y contexto. No debe estimarse a partir del recuento de parametros, que no esta verificado.
- Cabe en cualquier GPU consumer moderna (por ejemplo RTX 3060 o superiores) y en CPU, con margen amplio.
- GPU recomendadas: no se han documentado recomendaciones especificas; cualquier GPU con un par de GB de memoria libre es suficiente por tamano.
- Opciones de despliegue: requiere el motor Tensorwire. Los `.safetensors` se abren con cualquier lector de safetensors, pero transformers y vLLM no pueden cargar este layout como modelo; para esos programas debe usarse el repositorio original (`agentlans/Qwen3-0.6B-proposition-extractor`). No es un GGUF y no funciona en llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| tensorwire/Qwen3-0.6B-proposition-extractor-int5k32 | no disponible (0.98 GB en repo) | no disponible | Apache-2.0 | safetensors con layout Tensorwire; requiere motor Tensorwire | Esta ficha; 5.5 bits por peso en lineales y cabeza de salida |
| agentlans/Qwen3-0.6B-proposition-extractor | no disponible | no disponible | Apache-2.0 | safetensors estandard; transformers, vLLM | Modelo base original sin cuantizar; misma tarea de extraccion de proposiciones |
| dnotitia/Smoothie-Qwen3-0.6B | no disponible | no disponible | Apache-2.0 (sin fichero LICENSE en el repo) | safetensors | Fine-tune previo del que deriva el extractor; no especializado en la misma tarea segun la informacion disponible |
| Qwen/Qwen3-0.6B | no disponible | no disponible | Apache-2.0 | safetensors, GGUF en variantes comunitarias | Modelo generalista; no hace extraccion de proposiciones en el formato del extractor |

## Limitaciones y advertencias

- Los pesos de 5 bits son aproximaciones de los originales: las respuestas pueden diferir respecto al modelo sin cuantizar.
- Especializacion estrecha: el modelo solo hace extraccion de proposiciones en un formato HTML-like concreto; no es un chat generalista.
- Dependencia total del motor Tensorwire: transformers y vLLM no pueden cargarlo; no hay GGUF para llama.cpp.
- El truncado de BF16 a FP16 en los tensores conservados en FP16 pierde precision en valores muy pequenos.
- Los benchmarks de la model card original no aplican a esta version.
- Sesgos y riesgo de alucinacion: no documentados de forma especifica en la informacion disponible; aplian las advertencias de la model card original.
- Cobertura de idiomas no disponible; no hay garantia documentada de soporte multilingue.
- Licencia Apache-2.0 permite uso comercial, pero el repo y el del modelo base no incluyen fichero LICENSE; la model card aclara que el `LICENSE` de Qwen3-0.6B (Apache-2.0, copyright Alibaba Cloud) es la referencia.
- El trabajo de cuantizacion es de Tensorwire y no ha sido revisado por el autor del modelo original.
- Integridad verificable con `md5sum -c MANIFEST.md5`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tensorwire/Qwen3-0.6B-proposition-extractor-int5k32
- Modelo base: https://huggingface.co/agentlans/Qwen3-0.6B-proposition-extractor (revision d251c2e7132745a48e7176523d14906349ada75d)
- Licencia referenciada por el modelo base: https://huggingface.co/agentlans/Qwen3-0.6B-proposition-extractor/blob/d251c2e7132745a48e7176523d14906349ada75d/README.md
- Fine-tune intermedio: https://huggingface.co/dnotitia/Smoothie-Qwen3-0.6B
- Modelo original de la familia: https://huggingface.co/Qwen/Qwen3-0.6B
