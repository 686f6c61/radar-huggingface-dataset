# Xylolabs/Mistral-7B-Instruct-v0.3-NPU40

## Resumen

Mistral-7B-Instruct-v0.3-NPU40 es un artefacto de despliegue publicado por Xylolabs Inc. que contiene el decodificador de texto de mistralai/Mistral-7B-Instruct-v0.3 (revision `c170c708c41dac9275d15a8fff4eca08d52bab71`) compilado para tarjetas NPU con interfaz PCIe mediante el compilador `xylo-npu-compiler`. No es un modelo nuevo ni un reentrenamiento: es un paquete binario propietario en formato `n40pack` con cuantizacion W8A16 (pesos de 8 bits y activaciones de 16 bits), pensado para cargarse con `xylo-npu-runtime` v0.16.0 o superior.

El modelo base resuelve tareas de generacion de texto e instrucciones en ingles y otros idiomas europeos, con 7,2 mil millones de parametros, arquitectura transformer densa y 32 768 tokens de contexto segun las especificaciones publicas de Mistral-7B-Instruct-v0.3. La relevancia de esta publicacion es de infraestructura: permite ejecutar un modelo de 7B sobre aceleradores NPU no NVIDIA con un unico fichero de 7,45 GB, algo relevante para equipos que despliegan inferencia en hardware alternativo.

Hay que subrayar que los ficheros compilados y los textos asociados quedan bajo la Xylolabs Proprietary License 1.0, mientras que el modelo original sigue bajo Apache 2.0. El repo tiene 0 descargas y 1 like en el momento de la consulta, por lo que se trata de un artefacto recien publicado (creado el 29 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Mistral-7B-Instruct-v0.3), compilado a formato NPU propietario |
| Parametros totales | 7,2 mil millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 768 tokens (modelo base) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits); en el nombre del fichero aparece adicionalmente el sufijo `had_global8` |
| Idiomas soportados | No disponible en la model card; el modelo base soporta principalmente ingles y varios idiomas europeos |
| Licencia | Xylolabs Proprietary License 1.0 para los ficheros compilados; Apache 2.0 para el modelo original |
| Formato de pesos | `.n40pack` (formato propietario de Xylolabs para NPU) |
| Tamano del artefacto | 7,45 GB (fichero unico `mistral7b_v03_w8a16o16_had_global8.n40pack`); repo de 7,4 GB |
| Runtime necesario | `xylo-npu-runtime` v0.16.0 o superior |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del transformer denso de Mistral-7B-Instruct-v0.3, con atencion de ventana deslizante, atencion agrupada por cabezales y tokenizador SentencePiece con vocabulario de 32 768 tokens. Sobre esa base, Xylolabs no reentrena ni modifica los pesos en terminos de conocimiento: aplica un proceso de cuantizacion a W8A16 (pesos en 8 bits, activaciones en 16 bits) y compila el grafo resultante con `xylo-npu-compiler` para su ejecucion en una tarjeta NPU PCIe. El sufijo `had_global8` del nombre del fichero sugiere el uso de transformadas Hadamard a nivel global en el proceso de cuantizacion, aunque la model card no detalla la metodologia.

No hay informacion sobre datasets de entrenamiento adicionales, RLHF, DPO ni tecnicas de decodificacion especulativa asociadas a esta publicacion. El proceso de ajuste por instrucciones procede del modelo original de Mistral AI, cuyos detalles no se reproducen en esta ficha. La innovacion de este artefacto es exclusivamente de formato y compilacion: empaquetar el decodificador de texto en un formato binario que un runtime especifico pueda cargar en hardware NPU.

## Capacidades

- Generacion de texto instruccional en ingles y otros idiomas europeos del modelo base.
- Razonamiento de varios pasos y respuesta a instrucciones conversacionales multi-turno.
- Generacion de codigo y resolucion de problemas matematicos a nivel del modelo base.
- Soporte de tool calling segun las capacidades documentadas del modelo base Mistral-7B-Instruct-v0.3.
- Ventana de contexto de 32 768 tokens para conversaciones y documentos extensos.
- Capacidad multilingue (principalmente ingles, frances, aleman, espanol e italiano, segun el modelo base).
- El artefacto solo contiene el decodificador de texto: no incluye capacidades de vision ni de audio.
- No se documenta en la model card ningun modo de razonamiento extendido ni etiquetas think propias.

## Casos de uso

- Inferencia en hardware NPU PCIe: despliegue de un asistente de texto en servidores con tarjetas NPU que no son NVIDIA, usando `xylo-npu-runtime` v0.16.0 o superior y cargando el unico fichero `n40pack`.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto de hasta 32 768 tokens, adecuado para historiales de soporte largos.
- Generacion de codigo asistida en editor o IDE: compleciones y explicaciones de codigo en un entorno local con NPU, evitando enviar datos a la nube.
- Procesamiento y resumen de documentos largos: informes, contratos o articulos de hasta 32 768 tokens con un modelo 7B cuantizado a 8 bits.
- Clasificacion y extraccion de informacion estructurada: resumen de tickets, extraccion de entidades o generacion de respuestas estandarizadas con tool calling.
- Enrutamiento de instrucciones en pipelines de agentes: uso como modelo ligero para planificacion o clasificacion de subtareas dentro de un sistema mayor.
- Prototipado de aplicaciones de IA en entornos con presupuesto de memoria reducido: el artefacto ocupa 7,45 GB en disco y reduce la huella de pesos respecto al modelo en 16 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card de esta publicacion no incluye mediciones de MMLU, HumanEval, GSM8K ni de throughput o latencia en la NPU objetivo. Tampoco se comparan metricas con el modelo base en formato original.

## Requisitos de hardware

- VRAM o memoria de dispositivo: el fichero de pesos ocupa 7,45 GB; hay que sumar el espacio para activaciones en 16 bits y buffering del runtime, por lo que se recomienda al menos 16 GB de memoria de dispositivo para un contexto largo.
- GPU recomendadas: no aplica a GPU NVIDIA; el artefacto esta compilado exclusivamente para tarjetas NPU PCIe de Xylolabs.
- Compatibilidad con GPU de consumo: no es posible cargar el fichero `n40pack` en una RTX 4090, RTX 3090 u otra GPU de consumo con vLLM o llama.cpp; para eso habria que usar el modelo base Mistral-7B-Instruct-v0.3 en formato original.
- Opciones de despliegue: unicamente `xylo-npu-runtime` v0.16.0 o superior. No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Requisitos de compilacion: el fichero se genero con `xylo-npu-compiler`, segun indica la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-Instruct-v0.3-NPU40 | 7,2 B (W8A16) | 32 768 tokens (modelo base) | `.n40pack` (propietario) | Xylolabs Proprietary 1.0 (artefacto); Apache 2.0 (modelo original) | Hugging Face, solo para NPU Xylolabs |
| mistralai/Mistral-7B-Instruct-v0.3 | 7,2 B | 32 768 tokens | safetensors | Apache 2.0 | Hugging Face, ampliamente soportado |
| Mistral-7B-Instruct-v0.3 cuantizado en GGUF | 7,2 B (Q4/Q5/Q8) | 32 768 tokens | GGUF | Apache 2.0 (modelo base) | Hugging Face, llama.cpp, Ollama |
| Mistral-7B-Instruct-v0.3 en AWQ o GPTQ | 7,2 B (4/8 bits) | 32 768 tokens | safetensors | Apache 2.0 (modelo base) | vLLM, TGI y otros |

La diferencia principal frente a las alternativas es el formato: los artefactos GGUF, AWQ o GPTQ se ejecutan en GPU NVIDIA o CPU, mientras que el `n40pack` solo es cargable en NPU Xylolabs con su runtime propietario. Cualquier comparacion de rendimiento numérico frente a esas alternativas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El artefacto solo contiene el decodificador de texto del modelo base; no incluye componentes de vision ni de audio.
- Licencia propietaria: los ficheros compilados y textos asociados estan bajo Xylolabs Proprietary License 1.0, lo que puede restringir el uso comercial, la redistribucion y la modificacion; hay que revisar el fichero `LICENSE` antes de usarlo en produccion.
- Dependencia de hardware y runtime propietarios: sin una tarjeta NPU Xylolabs y `xylo-npu-runtime` v0.16.0 o superior, el articulo no es utilizable.
- Riesgo de alucinacion inherente al modelo base de 7B, especialmente en tareas de razonamiento abierto o sin contexto.
- Sesgos conocidos del modelo base no documentados en esta model card; el proceso de cuantizacion W8A16 puede introducir perdidas adicionales de precision respecto al modelo en 16 bits.
- Idiomas: la model card no detalla el conjunto de idiomas soportados; el comportamiento en idiomas distintos del ingles debe validarse.
- Adopcion minima: el repo tiene 0 descargas en la fecha de consulta y un autor con un unico artefacto publicado, por lo que conviene validar el pipeline de compilacion y el runtime en entornos de prueba.
- No hay datos publicados de latencia, throughput ni benchmarks, por lo que cualquier afirmacion de rendimiento en produccion debe medirse localmente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-NPU40
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3/tree/c170c708c41dac9275d15a8fff4eca08d52bab71
- Compilador NPU: https://github.com/XylolabsInc/xylo-npu-compiler
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
