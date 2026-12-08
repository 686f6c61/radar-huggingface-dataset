# richardyoung/Qwen2.5-7B-Instruct-DiM-heretic-MLX-4bit

## Resumen

Qwen2.5-7B-Instruct-DiM-heretic-MLX-4bit es una cuantizacion en 4 bits para el framework MLX de Apple de un modelo derivado de Qwen2.5-7B-Instruct, publicado por el usuario richardyoung en Hugging Face. El modelo base intermedio (Qwen2.5-7B-Instruct-DiM-heretic) parte del Qwen2.5-7B-Instruct oficial de Alibaba y le aplica una tecnica de "abliteration" (denominada heretic en los tags) orientada a eliminar los mecanismos de rechazo y moderacion del modelo original, dando lugar a una variante sin censura (uncensored/decensored).

La relevancia de esta ficha es doble: por un lado, ilustra el ecosistema de derivados no oficiales que se construyen sobre modelos abiertos de gran calidad como la familia Qwen2.5; por otro, muestra el flujo de cuantizacion a 4 bits para MLX, pensado para ejecutar modelos de 7.600 millones de parametros en hardware Apple Silicon con memoria unificada. El repositorio tiene 4,3 GB, 11 descargas y acceso restringido (gated), lo que obliga a aceptar condiciones en Hugging Face antes de descargarlo.

Se trata de un modelo de texto y conversacional, con licencia Apache 2.0 heredada del Qwen2.5 original, pero con las advertencias propias de un modelo abliterated: la eliminacion de rechazos no garantiza calidad ni seguridad en produccion. No se dispone de informacion sobre idiomas soportados ni de resultados de benchmarks especificos de esta variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, segun tag qwen2) |
| Parametros totales | 7.615.616.512 (7,6 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el Qwen2.5-7B-Instruct original soporta 32.768 tokens, dato no confirmado para esta variante) |
| Tipos de cuantizacion | 4 bits (MLX 4-bit); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, con 7.615.616.512 parametros, heredado de Qwen2.5-7B-Instruct. Sobre esa base se aplico un proceso de abliteration (etiquetado como heretic en los tags del repositorio), una tecnica que identifica las direcciones de activacion asociadas al comportamiento de rechazo y las proyecta fuera de los pesos, de modo que el modelo deja de negarse a responder a ciertas peticiones. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en esta variante; el Qwen2.5-7B-Instruct original si fue entrenado con alineamiento, pero el proceso de abliteration modifica ese comportamiento.

La innovacion tecnica principal de este repositorio concreto es la cuantizacion a 4 bits para MLX, el framework de Apple para inferencia en chips M-series. Esta cuantizacion reduce el peso del repositorio a 4,3 GB, lo que permite ejecutar el modelo en equipos con memoria unificada de 8-16 GB, a costa de una perdida de precision respecto a los pesos originales en bf16. No se documentan en la informacion disponible detalles sobre el esquema exacto de cuantizacion (group size, bits por grupo) ni sobre posibles tecnicas adicionales como decodificacion especulativa.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas de Qwen2.5-7B-Instruct.
- Razonamiento, matematicas y generacion de codigo, capacidades propias de la familia Qwen2.5.
- Comportamiento "uncensored": el proceso de abliteration elimina los rechazos, por lo que responde a peticiones que el modelo original declinaria.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion de esta variante, aunque el modelo base Qwen2.5-7B-Instruct lo soporta.
- Capacidades de agente y razonamiento multi-paso: no confirmadas para esta variante concreta.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de vision, audio ni modo thinking en esta variante.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo sirve para estudiar como la abliteration altera el comportamiento de rechazo respecto al Qwen2.5-7B-Instruct original, comparando respuestas ante el mismo conjunto de prompts.
- Prototipado local en Mac: gracias a la cuantizacion MLX 4-bit y sus 4,3 GB, se puede ejecutar en un MacBook con Apple Silicon para experimentar con generacion de texto sin depender de la nube.
- Generacion de texto creativo sin restricciones: util para escritura de ficcion, guiones o contenido donde los filtros del modelo original resultan limitantes, siempre con revision humana.
- Evaluacion de derivados no oficiales: permite medir la degradacion de calidad introducida por la cuantizacion 4-bit frente al modelo base en bf16 en tareas de razonamiento y codigo.
- Laboratorio de red teaming: al carecer de rechazos, es un banco de pruebas para estudiar respuestas a prompts adversarios y disenar contramedidas en sistemas posteriores.
- Experimentacion con MLX: sirve como ejemplo practico de carga y ejecucion de un modelo de 7,6 B en 4 bits con la libreria mlx, util para desarrolladores que quieran integrar inferencia local en aplicaciones macOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 4,3 GB en 4 bits; se recomienda al menos 8 GB de memoria unificada para cargar los pesos con margen para el contexto.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el uso de MLX; no esta pensado para GPU NVIDIA.
- Cabe en consumer hardware: si, en Mac con 8 GB o mas de memoria unificada; en 16 GB se puede usar contexto mas largo con comodidad.
- Opciones de despliegue: libreria mlx y mlx-lm en macOS; no es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversion previa de formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-DiM-heretic-MLX-4bit (este) | 7,6 B | No disponible | 4-bit MLX | Apache 2.0 | Derivado abliterated, acceso restringido, 11 descargas |
| Qwen2.5-7B-Instruct (original) | 7,6 B | 32.768 tokens | Multiples (bf16, GGUF, AWQ) | Apache 2.0 | Modelo oficial con alineamiento y rechazos |
| Qwen2.5-7B-Instruct-DiM-heretic (base) | 7,6 B | No disponible | bf16 | Apache 2.0 | Version sin cuantizar del mismo derivado |
| Llama-3.1-8B-Instruct | 8 B | 128.000 tokens | Multiples | Llama 3.1 Community License | Alternativa oficial con contexto mayor |

## Limitaciones y advertencias

- La abliteration elimina los rechazos del modelo, lo que aumenta el riesgo de generar contenido danino, ilegal o inapropiado sin filtros; no es apto para produccion orientada al publico sin una capa de moderacion externa.
- Riesgo elevado de alucinacion, agravado por la cuantizacion 4-bit, que puede degradar la precision en tareas de razonamiento y matematicas.
- No se dispone de informacion sobre idiomas soportados; no se debe asumir el multilingueismo del Qwen2.5 original sin verificacion.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del derivado; la responsabilidad legal del contenido generado recae en el usuario.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- Repositorio con muy poca traccion (11 descargas, 0 likes) y sin documentacion tecnica detallada; no hay evidencia de validacion por parte de la comunidad.
- Formato MLX exclusivo: no se puede desplegar en infraestructura NVIDIA sin conversion a otro formato.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Qwen2.5-7B-Instruct-DiM-heretic-MLX-4bit
- Modelo base (sin cuantizar): https://huggingface.co/richardyoung/Qwen2.5-7B-Instruct-DiM-heretic
- Paper referenciado en los tags (arxiv:2611.17846): https://arxiv.org/abs/2611.17846
- Qwen2.5-7B-Instruct original: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Framework MLX: https://github.com/ml-explore/mlx
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
