# Xylolabs/Qwen3-8B-Uncensored-MLX-4bit

## Resumen

Xylolabs/Qwen3-8B-Uncensored-MLX-4bit es una version cuantizada a 4 bits en formato MLX del modelo Qwen3-8B de Alibaba, publicada por el usuario Xylolabs. Se trata de un fine-tune de tipo "abliterated" o "uncensored", es decir, con las capas de rechazo eliminadas o atenuadas, lo que permite obtener respuestas sin las negativas habituales del modelo original ante solicitudes sensibles. El modelo esta pensado para ejecutarse en Apple Silicon mediante la libreria MLX.

La relevancia de esta publicacion reside en que combina tres factores: un modelo base moderno de la familia Qwen3 (8.000 millones de parametros, arquitectura transformer densa con soporte de modo de razonamiento), una cuantizacion de 4 bits que reduce el peso del repositorio a 4,7 GB, y un proceso de abliteracion que modifica el comportamiento de seguridad del modelo original. Todo ello con licencia Apache 2.0, aunque el acceso esta restringido y requiere aceptar condiciones en Hugging Face.

Al tratarse de una modificacion no oficial del modelo base, no se han publicado detalles sobre el proceso de abliteracion, los datos de calibracion de la cuantizacion ni evaluaciones de rendimiento. La ficha recoge la informacion disponible y marca explicitamente los datos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Qwen3-8B; detalles de la arquitectura base no disponibles en la informacion proporcionada) |
| Parametros totales | 8.000 millones (segun el modelo base Qwen/Qwen3-8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits (formato MLX) |
| Idiomas soportados | Ingles (segun la etiqueta del modelo) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (cuantizado a 4 bits) |

Otros datos del repositorio: tamano del repo 4,7 GB; libreria MLX; pipeline text-generation; acceso restringido (gated); 401 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo es una adaptacion del Qwen3-8B original, un transformer denso de 8.000 millones de parametros desarrollado por Alibaba. La modificacion aplicada por Xylolabs consiste en un proceso de abliteration, una tecnica que identifica y elimina las direcciones de activacion asociadas al rechazo de peticiones en el espacio de representaciones del modelo, con el objetivo de reducir las negativas ante contenido sensible. No se dispone de informacion sobre la metodologia exacta de abliteracion, el dataset utilizado, ni si se aplicaron tecnicas adicionales como RLHF o DPO en el proceso de modificacion.

La cuantizacion a 4 bits se ha realizado en formato MLX, el framework de Apple para ejecucion de modelos en chips Apple Silicon (M1, M2, M3, M4 y derivados). No se han publicado detalles sobre el esquema de cuantizacion (por ejemplo, group size o si se aplico cuantizacion mixta), ni sobre calibracion con datos especificos. Tampoco hay informacion sobre innovaciones tecnicas propias de esta variante mas alla del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen3-8B.
- Razonamiento y resolucion de problemas, presumiblemente con soporte del modo de pensamiento de Qwen3 (no confirmado en la informacion disponible).
- Generacion de codigo y matematicas, capacidades propias de la familia Qwen3 (no evaluadas en esta variante).
- Comportamiento "uncensored": respuestas sin las negativas de seguridad del modelo original ante solicitudes sensibles.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta del modelo, aunque el base Qwen3 soporta multiples idiomas.
- Capacidades especiales (vision, audio, thinking mode): no confirmadas para esta variante.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el efecto de la abliteration en el comportamiento del modelo, comparando respuestas con el Qwen3-8B original para analizar que tipos de contenido se ven afectados y como cambia la calidad general.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa que aborde temas sensibles (violencia, conflictos, personajes moralmente ambiguos) sin las negativas del modelo original, ejecutandose localmente en un Mac con Apple Silicon.
- Desarrollo y pruebas en local en macOS: gracias al formato MLX y a los 4 bits, el modelo se puede cargar en un Mac con 16-24 GB de memoria unificada para prototipar aplicaciones de texto sin depender de la nube.
- Evaluacion de jailbreaks y robustez: util como referencia para comparar con modelos alineados en estudios de red teaming, midiendo la facilidad con la que un modelo sin capas de rechazo produce contenido restringido.
- Procesamiento de textos largos y analisis de documentos en ingles: aunque la longitud de contexto no esta documentada, el modelo base Qwen3-8B ofrece ventanas amplias; se usaria para resumen y extraccion de informacion en flujos locales.
- Aplicaciones de asistente personal en ingles: conversaciones multi-turno en un entorno de escritorio macOS, donde la privacidad local es prioritaria y el usuario asume la responsabilidad sobre el contenido generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 4,7 GB en pesos cuantizados a 4 bits; con overhead de ejecucion (KV cache, buffers) se estima un consumo de entre 6 y 8 GB de memoria unificada, aunque no se han publicado mediciones oficiales.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con al menos 16 GB de memoria unificada; el modelo esta disenado para MLX, no para CUDA.
- Compatibilidad con GPU de consumo: si cabe en Mac con 16 GB o mas de memoria unificada; no es ejecutable directamente en GPUs NVIDIA con MLX (requeriria conversion a otro formato).
- Opciones de despliegue: MLX (mlx-lm) es la via nativa; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI para este formato concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Acceso |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-Uncensored-MLX-4bit | 8.000 M | No disponible | 4 bits MLX | Apache 2.0 | Restringido (gated) |
| Qwen/Qwen3-8B (original) | 8.000 M | No disponible en esta ficha | No cuantizado | Apache 2.0 | Abierto |
| Otras variantes abliterated de Qwen3-8B | 8.000 M | No disponible | Variable | Apache 2.0 (segun base) | Variable |

No se dispone de datos de rendimiento comparativos ni de listado verificado de alternativas abliterated en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina o atenua las capas de rechazo: el modelo puede generar contenido sensible, ofensivo o peligroso sin advertencias, lo que traslada toda la responsabilidad al usuario.
- Riesgo de alucinacion: como cualquier modelo de 8.000 millones, puede inventar datos; la cuantizacion a 4 bits puede degradar ligeramente la precision respecto al modelo en precision completa.
- La cuantizacion a 4 bits puede reducir la calidad en tareas de razonamiento y codigo respecto al Qwen3-8B original; no hay evaluaciones publicadas que cuantifiquen esta perdida.
- Idioma: la etiqueta indica solo ingles, por lo que el rendimiento en castellano no esta garantizado.
- Licencia Apache 2.0: permite uso comercial, pero al ser un fine-tune no oficial conviene revisar las condiciones de acceso gated y las politicas de uso responsable de Hugging Face.
- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de descargar.
- Formato MLX: no es portable directamente a ecosistemas CUDA; para otros entornos seria necesario convertir los pesos.
- No hay informacion sobre la metodologia de abliteration ni sobre posibles efectos secundarios en la coherencia del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
