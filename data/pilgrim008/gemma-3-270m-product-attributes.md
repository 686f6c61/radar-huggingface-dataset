# pilgrim008/gemma-3-270m-product-attributes

## Resumen

Gemma 3 270M product attribute extractor es un ajuste fino completo de google/gemma-3-270m-it, publicado por el usuario pilgrim008 en Hugging Face. Su proposito es extraer los valores de atributos de una oferta de producto (categoria, marca, tipo de producto, etc.) y devolverlos como un unico objeto JSON. Se desarrollo para la competicion White Circle Halo, pista ft-gemma, y su writeup esta disponible como Space en Hugging Face.

El modelo parte de la arquitectura Gemma 3 en su variante de 270 millones de parametros (268.098.176 pesos segun los metadatos del Hub) y se ha entrenado con el trainer SFT de Halo sobre 28.454 ofertas, cada una en dos modos de prompt (con esquema de atributos y sin esquema). El resultado es un extractor especializado que obtiene un micro F1 de 0,887 en el conjunto de test de WDC-PAVE con nombres de atributo dados, frente a 0,184 del modelo base.

Su relevancia practica reside en que demuestra que un modelo de menos de 300 millones de parametros, ajustado de forma dirigida, puede resolver una tarea de extraccion de informacion estructurada con una calidad muy superior a la de su modelo base, y puede desplegarse tanto en Transformers y vLLM como en llama.cpp sobre CPU de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3, variante de texto gemma3_text) |
| Parametros totales | 268.098.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (safetensors) y Q8_0 (GGUF) |
| Idiomas soportados | no disponible (entrenado y evaluado con ofertas en ingles) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (bf16), GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tune) de google/gemma-3-270m-it, un transformer decoder-only de la familia Gemma 3 en su variante de texto. El entrenamiento se realizo con el trainer SFT de Halo, usando la receta extract/recipes/sft-gemma3-270m.yaml: 28.454 ofertas, cada una en los dos modos de prompt, 3 epocas con tasa de aprendizaje 1e-4, filas empaquetadas a 16k tokens y una sola GPU H200 durante 10 minutos.

El conjunto de datos combina 789 ofertas de entrenamiento de WDC-PAVE etiquetadas por humanos y 27.665 ofertas web del corpus de productos de Web Data Commons etiquetadas por DeepSeek-V4-Flash a traves de Hugging Face Inference Providers. Se eliminaron las ofertas que coincidian o casi coincidian con alguna oferta del conjunto de test para evitar filtraciones. No se documenta en la informacion disponible el uso de RLHF o DPO, ni innovaciones de decodificacion mas alla de la recomendacion de usar decodificacion greedy con la plantilla de chat.

## Capacidades

- Extraccion de atributos de producto a partir de titulo y descripcion, devolviendo un unico objeto JSON.
- Dos modos de operacion: con esquema de atributos dado (lista de nombres de atributo) y sin esquema (auto), donde el modelo infiere los atributos declarados en la oferta.
- Copia literal de valores: instruido para copiar cada valor tal cual aparece en el titulo o descripcion, como el fragmento mas corto que lo enuncia, y usar "n/a" cuando la oferta no declara el atributo.
- Conocimiento de las cinco categorias de WDC-PAVE en modo sin esquema: Computers And Accessories, Home And Garden, Office Products, Jewelry y Grocery And Gourmet Food.
- Generacion de texto general heredada del modelo base gemma-3-270m-it, aunque el ajuste esta orientado a la tarea de extraccion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la evaluacion se limita a ofertas en ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Extraccion de fichas de producto en catalogos de comercio electronico: el modelo recibe titulo y descripcion de una oferta y devuelve un JSON con tipo de producto, marca, numero de modelo y tipo de metal, lo que permite poblar bases de datos estructuradas de forma automatica.
- Normalizacion de datos de proveedores: en un pipeline de ingestion, cada oferta se procesa con el esquema de atributos de la categoria correspondiente y el resultado se valida contra el catalogo interno antes de publicarse.
- Enriquecimiento de resultados de busqueda: dado que el modelo cabe en CPU con la version GGUF Q8_0, puede ejecutarse junto al motor de busqueda para generar facetas de filtrado a partir de descripciones no estructuradas.
- Etiquetado asistido de datos a gran escala: con un micro F1 de 0,887 en WDC-PAVE, las extracciones pueden usarse como preetiquetado que revise un humano, reduciendo el coste de anotacion en dominios de producto similares.
- Extraccion sin esquema sobre categorias conocidas: cuando no se dispone de una lista de atributos por categoria, el modo auto permite obtener categoria y atributos declarados en las cinco categorias de WDC-PAVE.
- Despliegue en entornos con recursos limitados: al pesar 0,9 GB el repositorio y existir una version GGUF de 8 bits, puede servirse con llama-server en un equipo de escritorio con CPU, sin GPU dedicada.
- Prototipado rapido de tareas de extraccion de informacion: sirve como linea base economica para comparar con modelos mayores antes de invertir en inferencia a mayor escala.

## Benchmarks y rendimiento

Resultados en el conjunto de test de WDC-PAVE (354 ofertas, micro F1 sobre valores exactos, media de tres ejecuciones):

| Configuracion | Micro F1 | Modelo base |
|---|---|---|
| Con nombres de atributo dados (bf16) | 0,887 | 0,184 |
| Sin esquema (bf16) | 0,862 | 0 |
| Con nombres de atributo dados (GGUF Q8_0, CPU de escritorio) | 0,885 | no disponible |
| Sin esquema (GGUF Q8_0, CPU de escritorio) | 0,859 | no disponible |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio completo ocupa 0,9 GB; los pesos en bf16 son de aproximadamente 0,54 GB (268 millones de parametros a 2 bytes), por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre; el entrenamiento se realizo en una H200, pero la inferencia no requiere hardware de datacenter.
- Cabe en GPU consumer: si, en practicamente cualquier modelo actual (por ejemplo, RTX 3060, RTX 4060, RTX 4090) y tambien en CPU.
- Opciones de despliegue: vLLM (vllm serve pilgrim008/gemma-3-270m-product-attributes), llama.cpp (llama-server con el GGUF Q8_0, -t 8 --jinja) y Transformers. El modelo esta etiquetado como text-generation-inference y endpoints_compatible.
- Latencia y throughput estimados: no disponibles; la model card solo indica que la version GGUF Q8_0 se evaluo en una CPU de escritorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 en WDC-PAVE (con esquema) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pilgrim008/gemma-3-270m-product-attributes | 268 M | no disponible | 0,887 | Gemma Terms of Use | Hugging Face (safetensors y GGUF) |
| google/gemma-3-270m-it (base) | 268 M | no disponible | 0,184 | Gemma Terms of Use | Hugging Face |
| Alternativas especializadas en extraccion de atributos de producto | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de otros modelos comparables de la misma categoria o tamano con resultados en WDC-PAVE.

## Limitaciones y advertencias

- Evaluado en un unico benchmark: cinco categorias de producto y ofertas en ingles; el rendimiento en otros dominios o idiomas no esta documentado.
- La mayoria de los errores restantes son de delimitacion del fragmento de un valor correcto (por ejemplo, "Mugs" frente a "Mug"), lo que puede requerir postprocesado o normalizacion.
- Riesgo de alucinacion: el modelo esta instruido para copiar valores literalmente y usar "n/a", pero no se documenta una evaluacion especifica de valores inventados fuera del benchmark.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto: la longitud de contexto no esta documentada; el entrenamiento empaqueto filas a 16k tokens, pero no se especifica la ventana efectiva del modelo.
- Restricciones de licencia: se distribuye bajo los Gemma Terms of Use (ai.google.dev/gemma/terms); es una modificacion de Gemma 3 270M y esta sujeta a los mismos terminos, por lo que el uso comercial debe revisarse contra dichos terminos.
- El modelo se publica con 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay evidencia de uso en produccion ni validacion independiente.
- El ajuste esta orientado a la tarea de extraccion; su calidad como generador de texto general puede haberse degradado respecto al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pilgrim008/gemma-3-270m-product-attributes
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Writeup de la competicion (Space): https://huggingface.co/spaces/pilgrim008/gemma-3-270m-product-attributes-writeup
- Dataset de entrenamiento: https://huggingface.co/datasets/pilgrim008/gemma-3-270m-product-attributes-data
- Repositorio Halo: https://github.com/whitecircle/halo
- Prompts de extraccion (rama ft-gemma): https://github.com/AdelZakirov/halo/tree/ft-gemma
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
