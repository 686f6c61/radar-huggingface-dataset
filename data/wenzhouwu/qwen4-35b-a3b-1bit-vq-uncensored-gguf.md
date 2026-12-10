# wenzhouwu/Qwen4-35B-A3B-1bit-VQ-Uncensored-GGUF

## Resumen

El modelo identificado como `wenzhouwu/Qwen4-35B-A3B-1bit-VQ-Uncensored-GGUF` es un artefacto publicado en Hugging Face por el usuario wenzhouwu. Por la nomenclatura del repositorio, se trata de una cuantizacion a 1 bit mediante cuantizacion vectorial (VQ) de un supuesto modelo base de 35 000 millones de parametros totales con 3 000 millones de parametros activos (sufijo A3B, indicativo de arquitectura MoE), etiquetado como "uncensored" y distribuido en formato GGUF para inferencia local.

La model card publicada no contiene mas informacion que la linea de licencia (`license: mit`). No se documentan la arquitectura real, el proceso de entrenamiento, los datos utilizados, los idiomas soportados ni resultados de evaluacion. El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 10 de diciembre de 2026.

Por tanto, esta ficha solo puede describir lo que es deducible del identificador del repositorio y del formato de publicacion; cualquier dato sobre capacidades, rendimiento o calidad debe considerarse no verificado y no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el identificador sugiere transformer MoE, no confirmado) |
| Parametros totales | 35B (segun el identificador del repositorio; no confirmado en la model card) |
| Parametros activos | 3B (segun el sufijo A3B del identificador; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 1 bit con cuantizacion vectorial (VQ), segun el identificador; variantes adicionales no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No hay informacion en la model card sobre la arquitectura del modelo base. El identificador `Qwen4-35B-A3B` sugiere una familia Qwen de cuarta generacion con 35 000 millones de parametros totales y 3 000 millones activos, lo que implicaria una arquitectura de mezcla de expertos (MoE). Sin embargo, esta inferencia no esta respaldada por ningun dato publicado en el repositorio.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni el proceso de destilacion o ajuste que justifique la etiqueta "uncensored". La unica innovacion tecnica declarada implicitamente es la cuantizacion a 1 bit mediante cuantizacion vectorial (VQ), una tecnica de compresion agresiva que agrupa pesos en codebooks vectoriales en lugar de aplicar redondeo escalar, pero no se aportan detalles sobre el tamano del codebook, el error de reconstruccion ni el impacto en perplejidad.

## Capacidades

- Generacion de texto: no verificada; la model card no describe capacidades.
- Razonamiento, codigo y matematicas: no disponibles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- La etiqueta "uncensored" sugiere que el ajuste de alineamiento fue eliminado o reducido, pero no se especifica el metodo ni el alcance.

## Casos de uso

- Inferencia local en hardware con VRAM limitada: la cuantizacion a 1 bit reduciria drasticamente el peso en memoria de un modelo de 35B, permitiendo potencialmente su ejecucion en GPUs de consumo; sin embargo, no se han publicado mediciones de calidad ni de velocidad que permitan validar esta aplicacion.
- Experimentacion con tecnicas de cuantizacion extrema: util como objeto de estudio para comparar cuantizacion vectorial a 1 bit frente a tecnicas escalares (Q4_K_M, Q2_K) en terminos de perplejidad y degradacion.
- Pruebas de pipelines de inferencia GGUF: sirve para validar el soporte de llama.cpp u otros runners con modelos de muy baja precision.
- Investigacion sobre alineamiento y censura: la etiqueta "uncensored" puede interesar a quienes estudian el efecto de eliminar capas de rechazo, siempre con las cautelas eticas y legales correspondientes.
- Despliegue en entornos con restricciones de memoria extrema: un modelo de 35B comprimido a 1 bit ocuparia del orden de 4-5 GB, lo que lo haria candidato para dispositivos edge, aunque sin garantias de calidad.
- Prototipado rapido sin conexion: al ser GGUF y licencia MIT, podria integrarse en herramientas de escritorio, pero la ausencia de benchmarks impide recomendar su uso en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision. A 1 bit, 35B parametros ocuparian teoricamente unos 4,4 GB solo en pesos; con overhead de codebooks VQ y contexto, el consumo real podria ser mayor y no esta documentado.
- GPU recomendadas: no disponibles; no se han publicado pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: probablemente si, dado el tamano comprimido, pero no verificado.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) son los candidatos naturales por el formato GGUF; vLLM y TGI no soportan GGUF de forma nativa en todos los casos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables publicados con cuantizacion vectorial a 1 bit y arquitectura MoE de 35B/3B, y la ausencia de datos del repositorio impide establecer comparaciones fiables con alternativas como Qwen2.5-32B o Mixtral-8x7B.

## Limitaciones y advertencias

- La model card esta practicamente vacia: no hay informacion sobre arquitectura, entrenamiento ni evaluacion, lo que impide validar cualquier afirmacion sobre el modelo.
- La cuantizacion a 1 bit con VQ es extremadamente agresiva y previsiblemente degrada la coherencia, el razonamiento y la fidelidad factual; no hay mediciones que cuantifiquen esa perdida.
- La etiqueta "uncensored" implica que el modelo puede generar contenido sin filtros de seguridad; su uso en produccion conlleva riesgos legales y reputacionales.
- Riesgo elevado de alucinacion y de respuestas incoherentes por la baja precision de los pesos.
- No se especifican idiomas soportados; el rendimiento en castellano es desconocido.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias ni documentacion tecnica.
- El repositorio tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.
- No se debe asumir que el modelo base sea realmente "Qwen4": el nombre puede ser especulativo o no corresponder a un modelo oficial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wenzhouwu/Qwen4-35B-A3B-1bit-VQ-Uncensored-GGUF
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
