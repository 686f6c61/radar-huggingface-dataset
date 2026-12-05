# pranil00/ONIX-granite-3.0-2b-instruct-GGUF

## Resumen

ONIX-granite-3.0-2b-instruct-GGUF es una cuantizacion en formato GGUF (variante Q5_K_M) del modelo instructivo granite-3.0-2b-instruct de IBM, publicada por el usuario pranil00 bajo la etiqueta "ONIX Community". No se trata de un modelo nuevo entrenado desde cero, sino de una conversion de los pesos originales a un formato optimizado para inferencia local con llama.cpp y Ollama, verificada como conversion autentica de tensores segun la model card.

El modelo base es un transformer decoder-only de aproximadamente 2.630 millones de parametros (2.634.201.088 exactos segun los pesos en safetensors), disenado por IBM para tareas de generacion de texto conversacional, razonamiento y uso empresarial. La version cuantizada ocupa 1,75 GB de pesos, lo que la hace desplegable en hardware de consumo modesto.

Su relevancia practica reside en que permite ejecutar el modelo de IBM en maquinas sin GPU dedicada de gama alta o con GPU de consumo, manteniendo una calidad cercana al original gracias a la cuantizacion de 5 bits. Esta pensada para desarrolladores que quieren probar o integrar granite-3.0-2b en entornos locales, prototipos o pipelines ligeros sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base granite-3.0-2b-instruct) |
| Parametros totales | 2.634.201.088 (~2,63 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q5_K_M (GGUF) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado Q5_K_M, 1,75 GB) |

## Arquitectura y entrenamiento

La informacion disponible sobre esta publicacion no incluye detalles sobre la arquitectura interna ni el proceso de entrenamiento del modelo base. Se sabe que el modelo subyacente es granite-3.0-2b-instruct de IBM, un transformer decoder-only de aproximadamente 2,63 mil millones de parametros, y que esta version es una cuantizacion realizada con llama.cpp en Apple Silicon (Metal), verificada como conversion autentica de tensores.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni de innovaciones tecnicas especificas del modelo base. Para esos detalles habria que consultar la model card oficial de ibm-granite/granite-3.0-2b-instruct.

## Capacidades

- Generacion de texto conversacional y asistencia en tareas de lenguaje natural.
- Razonamiento basico y respuesta a instrucciones (modelo de tipo instruct).
- Capacidad de ejecucion local mediante llama.cpp y Ollama.
- Inferencia compatible con endpoints (segun el tag endpoints_compatible).
- Idiomas y capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado local de asistentes conversacionales: permite probar el modelo de IBM en un portatil o equipo de escritorio sin GPU dedicada, gracias a sus 1,75 GB de pesos en Q5_K_M.
- Integracion en aplicaciones de escritorio con Ollama: el comando `ollama run pranil00/ONIX-granite-3.0-2b-instruct-GGUF` permite levantar un servicio de generacion de texto de forma sencilla para demos o herramientas internas.
- Generacion de texto en entornos con recursos limitados: adecuado para hardware de consumo donde no caben modelos de mayor tamano, manteniendo una ventana de contexto razonable segun el modelo base.
- Experimentacion e investigacion: util para comparar el comportamiento de granite-3.0-2b frente a otras alternativas en tareas de instruccion sin coste de API.
- Pipelines de procesamiento por lotes ligeros: la cuantizacion Q5_K_M reduce el uso de memoria y permite ejecutar tareas de resumen o clasificacion textual en CPU.
- Base para fine-tuning o evaluacion en local: al estar en GGUF y bajo licencia Apache 2.0, sirve como punto de partida para pruebas de calidad antes de escalar a la version completa del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta publicacion no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB para los pesos en Q5_K_M (1,75 GB) mas overhead de contexto y KV cache; en la practica, entre 2,5 y 4 GB segun longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; tarjetas de consumo como RTX 3060, RTX 4060 o superiores son suficientes. Tambien puede ejecutarse en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo e incluso en CPU con suficiente RAM.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama, y otros runners compatibles con GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ONIX-granite-3.0-2b-instruct-GGUF (esta ficha) | ~2,63 mil millones | no disponible | Apache 2.0 | GGUF Q5_K_M | Hugging Face |
| ibm-granite/granite-3.0-2b-instruct (base) | ~2,63 mil millones | no disponible | Apache 2.0 | safetensors | Hugging Face |
| Otros modelos de ~2-3B en GGUF | no disponible | no disponible | no disponible | GGUF | no disponible |

La comparativa con alternativas de la misma categoria no puede completarse con los datos proporcionados; se indica "no disponible" para los campos no documentados.

## Limitaciones y advertencias

- La cuantizacion Q5_K_M introduce una perdida de precision respecto a los pesos originales en safetensors; la calidad puede diferir ligeramente del modelo base.
- No se dispone de informacion sobre sesgos conocidos del modelo base en esta publicacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano; conviene validar las salidas en produccion.
- No se documentan los idiomas soportados ni las limitaciones de contexto en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo base de IBM para condiciones adicionales.
- La publicacion es de un tercero (pranil00 / ONIX Community), no oficial de IBM; la trazabilidad y soporte dependen del autor de la cuantizacion.
- No hay datos de benchmarks que permitan estimar el rendimiento real de esta cuantizacion frente al original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-granite-3.0-2b-instruct-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-2b-instruct
