# OnlyTextLLMs/Qwen4-35B-A3B-OnlyText

## Resumen

Qwen4-35B-A3B-OnlyText es una variante derivada del modelo multimodal Qwen/Qwen4-35B-A3B del equipo Qwen, publicada por el usuario OnlyTextLLMs. La modificacion consiste en eliminar las torres y proyectores de vision y audio, conservando intactos el backbone de texto, la cabeza del modelo de lenguaje (LM head) y la cabeza de borrador MTP (multi-token prediction). No se ha realizado entrenamiento adicional: es una poda estructural de pesos, no un fine-tuning.

El modelo emplea la arquitectura Qwen4MoeForCausalLM, una mezcla de expertos (MoE) con 40 capas y un tamano oculto de 2048. Los pesos safetensors reales suman 56.376.690.595 parametros (56,38B), aunque el nombre comercial hace referencia a 35B y a 3B activos, lo que sugiere una discrepancia entre el etiquetado y el conteo efectivo de parametros almacenados. Los pesos se distribuyen en bfloat16 y el repositorio ocupa 112,8 GB.

Su relevancia es practica: ofrece un modelo de lenguaje puro derivado de un modelo multimodal, lo que reduce requisitos de memoria y simplifica el despliegue en pipelines de solo texto, manteniendo la licencia Apache 2.0 y la compatibilidad con endpoints. La fecha de creacion del repositorio (diciembre de 2026) y la ausencia de descargas o likes indican que es una publicacion muy reciente y sin validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForCausalLM (transformer MoE, 40 capas, hidden size 2048) |
| Parametros totales | 56.376.690.595 (56,38B) |
| Parametros activos | no disponible (el nombre indica 3B, sin confirmacion en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |
| Cabeza MTP | preservada |
| Modalidades | solo texto (vision y audio eliminados) |
| Tamano del repositorio | 112,8 GB |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) de tipo transformer causal con 40 capas y dimension oculta de 2048, implementada en la clase Qwen4MoeForCausalLM. La variante OnlyText conserva el vocabulario original, incluidos los tokens especiales multimodales, porque la arquitectura deriva caracteristicas directamente de los ids de token. Se han eliminado las torres de vision y audio y sus proyectores, pero se mantiene la cabeza de borrador MTP, lo que permite decodificacion especulativa con prediccion multi-token.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion. Esta variante no anade entrenamiento nuevo: es una poda estructural del modelo base Qwen/Qwen4-35B-A3B. Tampoco se documentan innovaciones adicionales mas alla de la mencionada cabeza MTP.

## Capacidades

- Generacion de texto causal y conversacional en modo solo texto.
- Razonamiento y generacion de codigo heredados del modelo base (no verificados en esta variante).
- Decodificacion especulativa mediante la cabeza MTP preservada, que puede acelerar la inferencia.
- Compatibilidad con la libreria transformers y con endpoints (tag endpoints_compatible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Vision y audio: eliminados explicitamente en esta variante.
- Modo thinking: no disponible.

## Casos de uso

- Despliegue de chat de solo texto: al eliminar las torres multimodales, el modelo reduce el consumo de memoria frente al base y puede servir conversaciones multi-turno en infraestructura sin necesidad de procesar imagenes o audio.
- Generacion de codigo en pipelines de integracion: el backbone de texto del modelo base puede integrarse en herramientas de autocompletado o revision, siempre que se valide su rendimiento real en esta variante podada.
- Procesamiento por lotes de documentos: un modelo MoE de solo texto permite clasificar, resumir o extraer informacion de grandes volumenes de texto con un coste de activacion menor que un modelo denso equivalente.
- Investigacion sobre poda de modelos multimodales: sirve como caso de estudio para medir cuanto rendimiento de texto se conserva al eliminar las modalidades de vision y audio sin reentrenar.
- Base para fine-tuning de dominio: al estar bajo Apache 2.0 y en formato transformers, puede ajustarse para tareas especificas de texto sin cargar los pesos multimodales.
- Inferencia con decodificacion especulativa: la cabeza MTP preservada permite experimentar con tecnicas de aceleracion en servidores de inferencia.
- Evaluacion comparativa de MoE: util para comparar el comportamiento de un MoE de gran tamano en tareas de solo texto frente a alternativas densas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 113 GB solo para pesos (112,8 GB de repositorio), mas memoria para cache KV y activaciones; requiere multiple GPU o una GPU de gran capacidad.
- Cuantizacion: no se publican versiones cuantizadas; habria que generarlas a partir de los pesos bfloat16.
- GPU recomendadas: para bfloat16 completo, configuraciones multi-GPU tipo A100 80 GB o H100 80 GB; no cabe en una unica GPU de consumo.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas de 48 GB en bfloat16; solo seria viable tras cuantizacion agresiva, no disponible.
- Opciones de despliegue: transformers (soporte nativo declarado); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-OnlyText | 56,38B (MoE) | no disponible | Apache 2.0 | Hugging Face, transformers |
| Qwen/Qwen4-35B-A3B (base) | no disponible (nombre indica 35B, 3B activos) | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de solo texto del mismo tamano | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para comparar con alternativas; la unica comparacion fiable es con el modelo base, del que esta variante elimina las modalidades de vision y audio.

## Limitaciones y advertencias

- Sesgos: no documentados; al heredar los pesos del modelo base, puede reproducir los sesgos de este.
- Alucinacion: riesgo no evaluado en esta variante; no hay benchmarks que lo cuantifiquen.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no se especifican en la model card.
- Discrepancia de parametros: el nombre indica 35B-A3B, pero los safetensors suman 56,38B; conviene verificar el conteo real antes de planificar el despliegue.
- Rendimiento no validado: al ser una poda sin reentrenamiento, el comportamiento en tareas de texto puede diferir del modelo base y no hay evaluaciones publicadas.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.
- Uso comercial: la licencia Apache 2.0 lo permite, pero conviene revisar las condiciones del modelo base y la atribucion exigida por el autor.
- Tokens especiales multimodales conservados: aunque las modalidades se han eliminado, el vocabulario mantiene esos tokens, lo que puede generar comportamientos inesperados si se invocan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OnlyTextLLMs/Qwen4-35B-A3B-OnlyText
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Equipo Qwen en Hugging Face: https://huggingface.co/Qwen
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
