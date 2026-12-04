# Shockem/Qwen4-35B-A3B-Uncensored-Basalt

## Resumen

Shockem/Qwen4-35B-A3B-Uncensored-Basalt es un modelo publicado en Hugging Face por el usuario Shockem bajo licencia Apache 2.0. Por la nomenclatura del identificador (Qwen4-35B-A3B), se trata presumiblemente de un modelo derivado de la familia Qwen con arquitectura de mezcla de expertos (MoE), con 35 mil millones de parametros totales y aproximadamente 3 mil millones de parametros activos por token. El sufijo "Uncensored" indica que el autor declara haber eliminado o reducido los mecanismos de rechazo y alineamiento del modelo base, y "Basalt" parece ser un nombre de variante o version propio del autor.

La model card publicada no contiene informacion tecnica: unicamente incluye el campo de licencia Apache 2.0 y un aviso de contenido. No se documentan datos de entrenamiento, proceso de fine-tuning, idiomas soportados, contexto ni resultados de evaluacion. El repositorio registra cero descargas y cero "likes" en el momento de la consulta, y la fecha de creacion y actualizacion es la misma (4 de diciembre de 2026), lo que sugiere una publicacion reciente y sin validacion por parte de la comunidad.

La relevancia de este modelo es por tanto limitada y debe evaluarse con cautela: se trata de una publicacion sin documentacion, sin benchmarks y sin historial de uso. Cualquier afirmacion sobre su comportamiento real (calidad de generacion, adherencia a instrucciones, capacidades multilingues) carece de respaldo verificable en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida de la nomenclatura "A3B"); no confirmada en la model card |
| Parametros totales | 35B (inferidos del identificador); no confirmados |
| Parametros activos | ~3B (inferidos del sufijo "A3B"); no confirmados |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura en la model card. El identificador "Qwen4-35B-A3B" sugiere una arquitectura transformer con mezcla de expertos (MoE) de 35B parametros totales y aproximadamente 3B activos por token, siguiendo el patron de nomenclatura habitual en la familia Qwen (por ejemplo, variantes "A3B" en modelos MoE de Qwen). Sin embargo, esta inferencia no esta confirmada por el autor.

Tampoco se documentan los datos de entrenamiento: numero de tokens, composicion del dataset, uso de RLHF/DPO, ni el proceso de fine-tuning aplicado para la variante "Uncensored". Se desconoce si el modelo parte de un checkpoint oficial de Qwen o de un derivado de terceros, y no hay informacion sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- No hay informacion verificable sobre las capacidades del modelo en la documentacion proporcionada.
- Por la nomenclatura, cabe esperar generacion de texto y, presumiblemente, capacidades de razonamiento y codigo propias de la familia Qwen, pero esto no esta confirmado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento (etiquetas think), vision o audio: no disponible.
- La variante "Uncensored" implica, segun la practica habitual de este tipo de publicaciones, una reduccion de rechazos ante peticiones que el modelo base declinaria; el alcance exacto de esta modificacion no esta documentado.

## Casos de uso

Dada la ausencia de documentacion y de validacion por la comunidad, los casos de uso que se enumeran a continuacion son hipoteticos y deberian validarse empiricamente antes de cualquier despliegue en produccion:

- Experimentacion e investigacion sobre alineamiento: el modelo puede utilizarse como objeto de estudio para analizar como el fine-tuning "uncensored" altera la distribucion de respuestas y los mecanismos de rechazo respecto al modelo base.
- Evaluacion comparativa de robustez: util para probar tecnicas de red teaming y medir la eficacia de filtros de seguridad posteriores en un pipeline propio.
- Prototipado rapido en entornos controlados: si la arquitectura MoE de 3B activos se confirma, el coste de inferencia seria bajo en comparacion con modelos densos de 35B, lo que facilitaria pruebas exploratorias.
- Generacion de texto creativo sin restricciones tematicas: en casos donde se requiera explorar estilos o tematicas que los modelos alineados suelen rechazar, siempre con revision humana posterior.
- Fine-tuning adicional como base: al estar bajo Apache 2.0, puede servir como punto de partida para ajustes especificos, aunque la falta de documentacion sobre el modelo base incrementa el riesgo.
- Despliegue en local para pruebas de infraestructura: si se publican pesos en formato GGUF o safetensors (no confirmado), podria probarse en llama.cpp u Ollama para medir latencia y throughput reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. Como referencia orientativa, un modelo MoE de 35B totales requiere cargar todos los pesos en memoria; en cuantizacion de 4 bits (si estuviera disponible) rondaria los 18-20 GB, y en FP16 unos 70 GB. Estos calculos son estimaciones teoricas no confirmadas por el autor.
- GPU recomendadas: no disponible. Si se confirma el tamano, un despliegue en FP16 requeriria GPU de clase A100 80 GB o H100; en cuantizacion 4 bits podria caber en una RTX 4090 (24 GB) o RTX 3090.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: no disponible. No se confirma la publicacion de pesos en formatos compatibles con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Documentacion | Disponibilidad |
|---|---|---|---|---|---|
| Shockem/Qwen4-35B-A3B-Uncensored-Basalt | 35B (inferido) | no disponible | Apache 2.0 | Practicamente inexistente | Repositorio sin descargas ni validacion |
| Familia Qwen MoE (modelos oficiales) | Variable (p. ej. 30B-235B) | Documentado en model card | Apache 2.0 o licencia propia segun variante | Completa, con benchmarks | Amplia adopcion y soporte en frameworks |
| Otras variantes "uncensored" de la comunidad | Variable | Variable | Variable | Habitualmente escasa | Depende del autor |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas. La comparacion con la familia Qwen oficial es pertinente por la nomenclatura, pero no puede confirmarse que este modelo derive de un checkpoint oficial ni que conserve sus capacidades.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no se conocen datos de entrenamiento, contexto, idiomas ni proceso de alineamiento.
- Cero descargas y cero "likes": no hay evidencia de que el modelo haya sido probado por terceros.
- La etiqueta "Uncensored" implica la eliminacion de mecanismos de rechazo, lo que aumenta el riesgo de generar contenido danino, sesgado o inapropiado; requiere filtros y supervision en cualquier uso real.
- Riesgo elevado de alucinacion y de comportamiento impredecible al no existir evaluaciones publicadas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el origen de los datos de entrenamiento ni sobre posibles obligaciones derivadas del modelo base.
- No se confirma la disponibilidad de pesos en formatos estandar (safetensors, GGUF), lo que puede impedir el despliegue con herramientas habituales.
- La fecha de publicacion (diciembre de 2026) y la coincidencia entre creacion y actualizacion sugieren un repositorio recien creado y sin mantenimiento posterior.
- No debe asumirse que el modelo conserva las capacidades del Qwen original: el fine-tuning "uncensored" suele degradar el rendimiento en tareas de instruccion y razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Shockem/Qwen4-35B-A3B-Uncensored-Basalt
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
