# ZR0Z/evr-model-b-code

## Resumen

evr-model-b-code es un modelo de lenguaje de la familia EVR publicado por el usuario ZR0Z en Hugging Face. Se distribuye en formato MLX, orientado a inferencia en Apple Silicon, y se presenta en dos variantes escalonadas: `v0.1.0-stage1` con 48M parametros en int8 (384 dimensiones ocultas, 8 capas, 6 cabezas de atencion, vocabulario de 32.768 tokens) y `v0.2.0-stage2` con 179M parametros en int8 (768 dimensiones ocultas, 12 capas, 12 cabezas, mismo vocabulario). El nombre del repositorio sugiere una especializacion en codigo, aunque la model card no lo confirma explicitamente.

El modelo resuelve el caso de uso de ejecucion local de un LLM pequeno en hardware Apple mediante la libreria MLX, con pesos cuantizados a int8 y un formato propio denominado "evrbin". La relevancia actual es limitada: el repositorio no tiene descargas ni likes, la model card es minima y no se publican resultados de evaluacion, datos de entrenamiento ni documentacion de la arquitectura mas alla de las dimensiones.

La licencia es propietaria (`evr-custom-attribution-royalty-1.0`), con requisitos de atribucion y pago de regalias, lo que condiciona su uso comercial. No se dispone de informacion sobre idiomas soportados, pipeline ni contexto maximo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles; dimensiones declaradas: 384h/8L/6H y 768h/12L/12H) |
| Parametros totales | 48M (v0.1.0-stage1) y 179M (v0.2.0-stage2), en int8 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (unico formato declarado) |
| Idiomas soportados | no disponible |
| Licencia | evr-custom-attribution-royalty-1.0 (other) |
| Formato de pesos | MLX / evrbin (formato propio del autor) |

## Arquitectura y entrenamiento

La informacion disponible solo permite inferir una arquitectura transformer densa a partir de las dimensiones declaradas: 8 capas con 384 dimensiones ocultas y 6 cabezas de atencion en la variante pequena, y 12 capas con 768 dimensiones ocultas y 12 cabezas en la variante mayor. Ambas comparten un vocabulario de 32.768 tokens y se distribuyen cuantizadas a int8. No se especifica si emplea atencion multi-cabeza clasica, GQA, atencion lineal u otra variante.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineamiento, ni sobre innovaciones como decodificacion especulativa. La nomenclatura "stage1" y "stage2" sugiere un entrenamiento por fases o un escalado progresivo del modelo, pero el autor no lo documenta.

## Capacidades

- Generacion de texto autoregresiva (capacidad basica esperada en un modelo de lenguaje, no confirmada en la model card).
- Especializacion en codigo: el sufijo "code" del identificador lo sugiere, pero no hay evidencia documentada ni ejemplos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Prototipado local en Mac con Apple Silicon: el formato MLX y la cuantizacion int8 permiten cargar el modelo de 179M en memoria unificada de un Mac moderno para pruebas de generacion de texto sin GPU dedicada.
- Experimentacion con el formato evrbin: util para desarrolladores que quieran evaluar el ecosistema de pesos propietario del autor y su integracion con MLX.
- Generacion de codigo en entornos con recursos muy limitados: si la especializacion en codigo se confirma, el modelo de 48M podria emplearse para autocompletado simple en editores ligeros.
- Educacion e investigacion sobre modelos pequenos: las dimensiones conocidas permiten estudiar el comportamiento de transformers de menos de 200M parametros.
- Pruebas de integracion con MLX: como caso de referencia para pipelines de inferencia en Apple Silicon con pesos int8.
- Evaluacion de licencias propietarias: util para equipos juridicos y de compliance que analicen modelos con requisitos de atribucion y regalias antes de adoptarlos en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 0.2 GB, coherente con pesos int8 de 48M y 179M parametros; en la practica, ambos caben en memoria unificada de cualquier Mac con Apple Silicon.
- GPU recomendadas: no aplica GPU dedicada; el modelo esta pensado para MLX sobre Apple Silicon (series M1, M2, M3, M4).
- Cabe en GPU consumer: si, en cualquier Mac con Apple Silicon; en GPUs NVIDIA o AMD no hay soporte declarado por el formato MLX/evrbin.
- Opciones de despliegue: MLX (libreria declarada). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| evr-model-b-code (v0.2.0-stage2) | 179M | no disponible | evr-custom-attribution-royalty-1.0 | MLX/evrbin | Hugging Face |
| Modelos comparables de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa fiable con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre datos de entrenamiento, sesgos y alineamiento.
- Riesgo de alucinacion no evaluado; no hay benchmarks que permitan estimarlo.
- Contexto maximo desconocido, lo que impide planificar su uso en tareas de contexto largo.
- Idiomas soportados no declarados; no se puede asumir un rendimiento aceptable en castellano.
- Licencia propietaria con atribucion y regalias: requiere revision legal antes de cualquier uso comercial.
- Formato de pesos propio (evrbin) y dependencia de MLX, lo que limita la portabilidad a ecosistemas no Apple.
- Repositorio sin descargas ni validacion de la comunidad; madurez y soporte inciertos.
- Fecha de creacion futura (2026) en los metadatos, lo que sugiere posibles inconsistencias en la publicacion.

## Enlaces

- Hugging Face: https://huggingface.co/ZR0Z/evr-model-b-code
- Licencia (referenciada en la model card): LICENSE dentro del repositorio
- Paper, blog o demo: no disponible
