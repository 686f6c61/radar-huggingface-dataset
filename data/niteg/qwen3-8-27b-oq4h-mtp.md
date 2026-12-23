# niteg/Qwen3.8-27B-oQ4h-mtp

## Resumen

Qwen3.8-27B-oQ4h-mtp es una cuantización en formato oQh trellis (oQh v2) del modelo Qwen/Qwen3.8-27B, publicada por el usuario niteg. El checkpoint está empaquetado para la librería MLX, el framework de Apple para ejecución de modelos en silicio de la compañía, y conserva el pipeline image-text-to-text del modelo original, es decir, mantiene capacidad de entrada de imagen junto con texto. La cuantización se realizó con oMLX 0.8.8 y requiere oMLX 0.8.6rc2 o posterior para cargarse.

El interés de esta ficha radica en que permite ejecutar un modelo de 27.000 millones de parámetros en entornos Apple con memoria unificada razonable: el repo ocupa 17,5 GB en disco, con el backbone de lenguaje en 16,283 GB, el codificador de visión en 0,921 GB y una cabeza de predicción multi-token (MTP) de 0,323 GB. La distribución de bits es mixta: 88 tensores a 4 bits, 303 a 5 bits y 9 a 6 bits, sobre un total de 400 tensores trellis.

La licencia Apache-2.0 del modelo base se mantiene en la cuantización, lo que facilita el uso comercial. No obstante, la información pública disponible sobre este checkpoint es muy limitada: no hay datos de idiomas, benchmarks ni descripción detallada de la arquitectura del modelo base en la información proporcionada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (modelo base Qwen3.8-27B; el tag qwen3_5 sugiere familia Qwen3.5) |
| Parametros totales | No disponible (el nombre indica 27B, pero el recuento de parámetros no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQh trellis v2 con distribución mixta: 4 bits (88 tensores, 22%), 5 bits (303 tensores, 75,75%), 6 bits (9 tensores, 2,25%) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería mlx) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Qwen/Qwen3.8-27B en la información proporcionada. Los tags del repositorio indican la familia qwen3_5, el pipeline image-text-to-text (lo que implica un codificador de visión acoplado a un backbone de lenguaje) y la presencia de una cabeza de predicción multi-token (MTP), que en la literatura de decodificación especulativa se emplea para proponer varios tokens por paso y acelerar la generación.

El proceso de cuantización sí está documentado: se aplicó oMLX 0.8.8 sobre el modelo base para producir un checkpoint en formato oQh trellis v2, con asignación de precisión variable por tensor (4, 5 y 6 bits) sobre 400 tensores trellis. El desglose de almacenamiento es de 16,283 GB para el backbone de lenguaje, 0,921 GB para el codificador de visión y 0,323 GB para la cabeza MTP, sumando 17,528 GB (16,325 GiB). No se detallan datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno (tag conversational).
- Entrada de imagen junto con texto (pipeline image-text-to-text), lo que habilita tareas de comprensión visual.
- Predicción multi-token (MTP) para decodificación especulativa y aceleración de la generación.
- Ejecución en MLX, orientada a Apple Silicon.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, modo thinking ni audio.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Asistente conversacional local en Mac: el checkpoint se carga con oMLX en Apple Silicon y permite conversaciones multi-turno sin salida a la nube, con un peso en disco de 17,5 GB que cabe en equipos con 32 GB de memoria unificada o más.
- Análisis de documentos con imágenes: al conservar el pipeline image-text-to-text, se puede usar para describir capturas, extraer información de diagramas o responder preguntas sobre imágenes acompañadas de texto.
- Prototipado de aplicaciones de visión y lenguaje en entornos de desarrollo Apple: útil para validar pipelines image-text-to-text antes de desplegar en infraestructura mayor.
- Generación asistida con decodificación especulativa: la cabeza MTP incluida permite experimentar con técnicas de aceleración de inferencia en MLX.
- Evaluación de cuantizaciones mixtas: el checkpoint sirve como referencia para medir el impacto de una distribución 4/5/6 bits frente al modelo base en tareas de lenguaje y visión.
- Investigación en eficiencia de memoria: el desglose por componentes (backbone, visión, MTP) facilita estudiar el coste de memoria de cada parte en despliegues locales.
- Uso comercial en productos propietarios: la licencia Apache-2.0 permite integrar el modelo en aplicaciones comerciales sin restricciones copyleft, siempre que se cumplan las condiciones de atribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 17,528 GB en disco; en inferencia se necesita aproximadamente esa cifra más la caché KV y overhead del runtime. Con 24 GB de memoria unificada es ajustado; 32 GB o más es recomendable.
- GPU recomendadas: hardware Apple Silicon (series M1/M2/M3/M4), dado que el checkpoint está en formato MLX. No está pensado para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en Mac con memoria unificada de 32 GB o superior; en equipos de 16 GB no es viable.
- Opciones de despliegue: oMLX 0.8.6rc2 o posterior (requisito explícito del autor). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-oQ4h-mtp (este) | 27B (no verificado) | No disponible | Apache-2.0 | safetensors / MLX | Cuantización oQh trellis v2, 17,5 GB, requiere oMLX |
| Qwen/Qwen3.8-27B (base) | 27B (no verificado) | No disponible | Apache-2.0 | safetensors | Modelo original sin cuantizar; mayor huella de memoria |
| Otras cuantizaciones MLX de la familia Qwen3 | No disponible | No disponible | Apache-2.0 | safetensors / MLX | No se dispone de datos concretos en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento con alternativas concretas.

## Limitaciones y advertencias

- Dependencia estricta de oMLX 0.8.6rc2 o posterior: versiones anteriores no pueden cargar el checkpoint.
- Formato MLX: no es portable a runtimes habituales de GPU NVIDIA (vLLM, TensorRT-LLM) sin reconversión.
- La cuantización mixta 4/5/6 bits introduce pérdida de precisión frente al modelo base; no hay benchmarks publicados que cuantifiquen esa degradación.
- El recuento de parámetros no está verificado; el tamaño "27B" procede del nombre y no debe usarse para inferir VRAM exacta.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos de este checkpoint.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- Aunque la licencia es Apache-2.0, conviene revisar el LICENSE del repositorio y las condiciones del modelo base antes de uso comercial.
- La cabeza MTP y el codificador de visión añaden complejidad de despliegue; no se documenta cómo desactivarlos si no se necesitan.

## Enlaces

- Hugging Face: https://huggingface.co/niteg/Qwen3.8-27B-oQ4h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- oMLX 0.8.8 (herramienta de cuantización): https://github.com/jundot/omlx/releases/tag/v0.8.8
