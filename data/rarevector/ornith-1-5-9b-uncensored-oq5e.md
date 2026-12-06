# rarevector/Ornith-1.5-9B-uncensored-oQ5e

## Resumen

Ornith-1.5-9B-uncensored-oQ5e es una cuantizacion de precision mixta del modelo Ornith-1.5-9B-uncensored, publicada por el usuario rarevector en Hugging Face. El checkpoint conserva 8.953.803.264 parametros (8,954 mil millones) y se ha comprimido mediante la herramienta oQ (oMLX v0.8.5) hasta un promedio efectivo de 5,700 bits por peso, con un almacenamiento total de 5,942 GiB. El resultado es un artefacto orientado a la libreria MLX, el framework de Apple para ejecutar modelos en silicio de la serie M.

La relevancia de esta publicacion es practica mas que arquitectonica: no introduce un modelo nuevo, sino una distribucion cuantizada de un modelo existente con el objetivo de reducir el espacio en disco y la memoria unificada necesaria para inferencia en equipos Apple. La ficha del repositorio no documenta el modelo base, su licencia, sus idiomas ni su pipeline, por lo que la mayor parte de las especificaciones funcionales quedan fuera del alcance de la informacion disponible.

El nombre del checkpoint sugiere un modelo de aproximadamente 9.000 millones de parametros con ajuste de alineacion orientado a reducir rechazos (uncensored), pero esta inferencia procede unicamente de la nomenclatura y no esta confirmada por la model card. La etiqueta qwen3_5 en los metadatos apunta a una base de la familia Qwen 3.5, dato que tampoco se detalla en la documentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta qwen3_5 en metadatos) |
| Parametros totales | 8.953.803.264 (8,954 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ mixed-precision: affine 5-bit group 64 (80,564 % de los pesos), affine 6-bit group 64 (19,183 %), affine 8-bit group 64 (0,242 %), BF16 (0,012 %); promedio efectivo 5,700 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx, formato oQ de oMLX v0.8.5) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada. Los metadatos incluyen la etiqueta qwen3_5, lo que sugiere que el checkpoint deriva de un modelo de la familia Qwen 3.5, pero la model card no confirma ni detalla esta procedencia. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF, DPO u otro tipo de alineacion.

El unico detalle tecnico verificable es el esquema de cuantizacion. La herramienta oQ (oMLX v0.8.5) aplica cuantizacion afín de precision mixta con grupos de 64 elementos: la mayor parte de las matrices (80,564 % de los pesos logicos, 7,214 mil millones) se almacena a 5 bits, un 19,183 % (1,718 mil millones) a 6 bits y un residuo minimo (0,264 mil millones en total) a 8 bits o en BF16. El checkpoint ocupa 6,380 GB (5,942 GiB) en disco, de los cuales la totalidad corresponde al modelo de lenguaje. No se menciona ninguna innovacion arquitectonica adicional (atencion lineal, decodificacion especulativa, SSM hibrido, etc.).

## Capacidades

- Generacion de texto: capacidad esperada por tratarse de un modelo de lenguaje de 9.000 millones de parametros, aunque no se documenta de forma explicita.
- Razonamiento y matematicas: no disponible en la informacion proporcionada.
- Generacion de codigo: no disponible en la informacion proporcionada.
- Vision: no disponible; no se menciona ningun componente multimodal.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; la model card no declara idiomas.
- Modo thinking: no disponible; no se mencionan etiquetas think.
- Ajuste uncensored: el nombre del checkpoint indica una alineacion orientada a reducir rechazos, pero no se detalla el metodo ni su alcance.

## Casos de uso

- Inferencia local en Mac con silicio Apple: el checkpoint esta empaquetado para MLX y ocupa 5,942 GiB, por lo que encaja en equipos con memoria unificada de 16 GB o superior, permitiendo ejecutar un modelo de 9.000 millones de parametros sin GPU dedicada.
- Prototipado rapido en portatiles: al reducir el peso a 5,700 bits por peso de media, se puede cargar el modelo en un MacBook para pruebas de generacion de texto y evaluacion cualitativa antes de invertir en infraestructura mayor.
- Experimentacion con cuantizacion de precision mixta: util para investigadores que quieran comparar la calidad de oQ frente a esquemas uniformes de 4 u 8 bits sobre la misma base.
- Generacion de texto creativo sin filtros estrictos: el ajuste uncensored del nombre sugiere su uso en tareas donde los rechazos del modelo base resultan limitantes, siempre que se apliquen las salvaguardas adecuadas en produccion.
- Despliegue en entornos con restricciones de memoria: 6,380 GB en disco facilitan la distribucion del artefacto en contenedores o imagenes ligeras para pruebas internas.
- Evaluacion comparativa de checkpoints cuantizados: sirve como punto de referencia para medir la degradacion de perplexity o de calidad respecto al modelo completo en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta datos de almacenamiento y distribucion de bits, sin metricas de calidad (MMLU, HumanEval, GSM8K, perplexity, etc.) ni comparaciones con el modelo sin cuantizar.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 6 GB para los pesos en el formato oQ de 5,700 bits/peso, mas el overhead de activaciones y cache KV, que depende de la longitud de contexto (no documentada).
- GPU recomendadas: el formato MLX esta disenado para silicio Apple (series M1, M2, M3, M4 y superiores); no es compatible de forma nativa con CUDA sin conversion previa.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada de 16 GB o mas; en el ecosistema NVIDIA requeriria reconvertir los pesos a otro formato (por ejemplo GGUF), lo que no se ofrece en este repositorio.
- Opciones de despliegue: MLX y oMLX son las vias naturales; para otros entornos habria que reconvertir el checkpoint, ya que no se incluyen pesos GGUF ni plantillas de vLLM, TGI o llama.cpp.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no identifica el modelo base con certeza ni ofrece datos de rendimiento, por lo que no es posible establecer una comparacion rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion a 5,700 bits/peso de media introduce perdida de precision respecto al modelo en BF16; el impacto en calidad no esta medido en la model card.
- El repositorio no declara licencia, lo que impide confirmar si el uso comercial esta permitido; debe verificarse con el autor antes de cualquier despliegue en produccion.
- No se documentan los idiomas soportados, el contexto maximo ni el pipeline, lo que limita la planificacion de casos de uso concretos.
- El ajuste uncensored puede aumentar el riesgo de generar contenido danino, sesgado o inexacto; requiere filtros y supervision en aplicaciones expuestas a usuarios finales.
- Riesgo de alucinacion inherente a los modelos de lenguaje de esta escala, agravado por la falta de benchmarks publicados.
- El formato MLX restringe el uso a hardware Apple; no es portable directamente a CUDA sin conversion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria de su calidad.
- La fecha de creacion indicada (2026-12-06) resulta anomala y conviene tratarla con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/rarevector/Ornith-1.5-9B-uncensored-oQ5e
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
