# scottlowry/Qwen3.8-Flash-Next-oQ8e-mtp

## Resumen

Qwen3.8-Flash-Next-oQ8e-mtp es una cuantización mixta de 8 bits del modelo base Qwen/Qwen3.8-Flash-Next, publicada por el usuario scottlowry mediante la herramienta oQ (oMLX v0.7.4.dev1). El checkpoint resultante conserva los 180.000 millones de parámetros del modelo original, pero los almacena con una media efectiva de 8,660 bits por peso (8,525 si se excluye la tabla de embeddings N-gram), lo que reduce el espacio en disco hasta los 194,9 GB. Está pensado para ejecutarse con la librería MLX, el framework de Apple para silicio propio, en formato safetensors.

La relevancia de esta ficha radica en que documenta una variante cuantizada de un modelo Qwen de tercera generación presumiblemente orientado a velocidad ("Flash") con capacidad de decodificación especulativa mediante una cabeza MTP (multi-token prediction) y con un componente de visión. Al tratarse de una cuantización de terceros y no de un modelo oficial, muchos datos de la model card original (licencia, idiomas, benchmarks, contexto) no están disponibles en la información proporcionada.

Conviene subrayar que esta publicación es un artefacto de pesos, no un modelo entrenado desde cero: su calidad, comportamiento y limitaciones heredan las del modelo base Qwen/Qwen3.8-Flash-Next, sobre el que no se aportan detalles técnicos en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.8-Flash-Next; incluye modulo de vision y cabeza MTP) |
| Parametros totales | 179.999.981.459 (~180.000 millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion mixta oQ: affine 8-bit grupo 128, affine 8-bit grupo 64, BF16, N-gram affine 8-bit grupo 32; media efectiva 8,660 bits/peso (8,525 sin la tabla N-gram) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Qwen3.8-Flash-Next en los datos proporcionados. La model card de esta cuantizacion revela, sin embargo, la estructura de pesos del checkpoint: un modelo de lenguaje de 125.744 millones de parametros logicos (133,59 GB), una tabla de embeddings N-gram de 51.200 millones de parametros (57,60 GB), un modulo de vision de 449 millones (0,898 GB) y una cabeza MTP de 2.607 millones (2,770 GB), que suma el total de 180.000 millones. La presencia de una cabeza MTP sugiere soporte para prediccion multi-token, potencialmente util para decodificacion especulativa, aunque no se detalla su funcionamiento.

El entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO) no esta disponible en la informacion proporcionada. La unica innovacion documentada es el propio proceso de cuantizacion: oQ aplica precision mixta asignando 8 bits con grupo 64 al 69,9 % de los pesos, 9 bits efectivos (affine 8-bit grupo 32) al 28,4 % correspondiente a la tabla N-gram, 8 bits con grupo 128 al 1,3 % y manteniendo en BF16 un 0,3 % de los pesos. La model card indica que el checkpoint se recuantizo con oMLX v0.7.4.dev1 el 11 de noviembre de 2026.

## Capacidades

- Generacion de texto y razonamiento: capacidades heredadas del modelo base, sin detalle en la informacion disponible.
- Procesamiento de vision: el checkpoint incluye un modulo de vision de 449 millones de parametros, lo que indica soporte de entrada de imagenes.
- Prediccion multi-token: la cabeza MTP de 2.607 millones de parametros apunta a decodificacion especulativa o generacion acelerada, aunque no se especifica su uso.
- Embeddings N-gram: la tabla de 51.200 millones de parametros sugiere un mecanismo de embedding basado en n-gramas, posiblemente para mejorar la eficiencia o el manejo de vocabulario.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en Mac con silicio Apple: al estar empaquetado en formato MLX y safetensors, el modelo puede cargarse con la libreria MLX en equipos Apple Silicon con memoria unificada suficiente; es el escenario natural para el que se publico esta cuantizacion.
- Prototipado de aplicaciones multimodales: el modulo de vision integrado permite experimentar con tareas que combinen texto e imagen sin necesidad de un segundo modelo, siempre que se valide el comportamiento real del modelo base.
- Investigacion sobre cuantizacion: el checkpoint sirve como caso de estudio de precision mixta oQ, con una distribucion de bits documentada, para comparar calidad frente al modelo original en BF16.
- Evaluacion de decodificacion especulativa: la cabeza MTP permite probar tecnicas de prediccion multi-token en entornos MLX y medir su impacto en latencia.
- Despliegue en estaciones de trabajo con memoria unificada alta: con 194,9 GB de pesos, encaja en equipos con 256 GB o mas de memoria unificada, como Mac Studio o Mac Pro de gama alta.
- Experimentacion con embeddings N-gram: la tabla dedicada de 51.200 millones de parametros permite estudiar el efecto de este componente en tareas de recuperacion o generacion.
- Fine-tuning o adaptacion sobre la base cuantizada: aunque la cuantizacion complica el ajuste fino, el checkpoint puede servir de punto de partida para experimentos de adaptadores sobre MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 194,9 GB de pesos en disco; en memoria se requiere espacio adicional para el estado de ejecucion, por lo que se recomienda un minimo de 220-256 GB de memoria unificada.
- GPU recomendadas: no aplica GPU discreta en el sentido habitual, ya que MLX esta disenado para Apple Silicon; en Mac, se necesitan equipos con memoria unificada de 256 GB o superior (Mac Studio M3 Ultra, Mac Pro).
- Cabe en GPU consumer: no. Una RTX 4090 con 24 GB o una RTX 5090 con 32 GB no pueden alojar el checkpoint completo ni siquiera con cuantizaciones mas agresivas sin offloading.
- Opciones de despliegue: MLX (libreria nativa del checkpoint); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, que no soportan directamente este formato oQ/MLX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-oQ8e-mtp (este) | 180.000 M | no disponible | MLX safetensors, 8,66 bits/peso | no disponible | Hugging Face, 147 descargas |
| Qwen/Qwen3.8-Flash-Next (base) | 180.000 M | no disponible | no disponible | no disponible | Hugging Face |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones del modelo base que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion a 8,66 bits/peso puede introducir degradacion de calidad respecto al modelo base en BF16; no se aportan evaluaciones que la cuantifiquen.
- Al ser una publicacion de terceros (scottlowry), no hay garantia de mantenimiento, soporte ni actualizaciones mas alla de la recuantizacion de noviembre de 2026.
- La licencia no esta disponible, por lo que no puede confirmarse si se permite uso comercial; debe consultarse la licencia del modelo base Qwen/Qwen3.8-Flash-Next antes de cualquier despliegue en produccion.
- Los idiomas soportados no estan documentados; no se puede asumir un rendimiento multilingue concreto.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay datos especificos del modelo base en la informacion disponible.
- Sesgos conocidos: no disponibles.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a ecosistemas CUDA sin conversion.
- El tamano de 194,9 GB restringe su uso a equipos de gama muy alta; no es viable en portatiles convencionales ni en GPUs de consumo.
- No se documenta la longitud de contexto, lo que impide planificar aplicaciones con ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scottlowry/Qwen3.8-Flash-Next-oQ8e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio de la herramienta oQ (oMLX): https://github.com/jundot/omlx
