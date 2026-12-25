# Zown/CacheArc-pair1-pair2

## Resumen

CacheArc-pair1-pair2 es un repositorio de pesos preentrenados publicado por el usuario Zown (organizacion independiente, sin trayectoria publica identificable) bajo licencia Apache 2.0. Contiene dos conjuntos de checkpoints controlados en formato `.safetensors` que siguen el esquema `CacheArc-2-pair`: el par 1 mapea desde Qwen2.5-7B-Instruct hacia Qwen3-32B y el par 2 desde Llama-3.2-3B-Instruct hacia Llama-3.1-8B-Instruct.

Cada par incluye tres ficheros de pesos: `CacheArc.safetensors` (variante `v11_compact`, de 10 capas con dimension 1280 en el par 1 y 8 capas con dimension 1024 en el par 2), `CacheLink.safetensors` (bloques `ridge.groups`, capas ridge por nivel con `x @ weight + bias` y cabeceras `heads.*`) y `SwaT.safetensors` (modulo `net.*`). Todos los artefactos corresponden al paso 1600 de un "Stage 2" y los ficheros CacheArc se guardan con EMA.

Por la nomenclatura (pares de modelos de distinto tamano, componentes de cache, enlace tipo ridge y modulos de pesos/adaptacion), se trata probablemente de un experimento de investigacion sobre transferencia o cache de estados entre modelos de tamanos distintos. No es un modelo generativo autonomo: no declara arquitectura de backbone, vocabulario ni pipeline de inferencia, y no se ha publicado informacion sobre el dataset, el proceso de entrenamiento ni evaluaciones. Su relevancia actual es limitada fuera del contexto de quien lo haya producido, dado que no hay documentacion de uso ni resultados reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (checkpoints auxiliares sobre esquema `CacheArc-2-pair`: `CacheArc` v11_compact de 10 capas dim=1280 / 8 capas dim=1024, `CacheLink` con capas ridge y `SwaT` con modulo `net.*`) |
| Parametros totales | No disponible (tamano del repositorio: 13.9 GB en `.safetensors`) |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo pesos en `.safetensors`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Detalle de los ficheros incluidos:

| Par | Modelo origen | Modelo destino | CacheArc | CacheLink | SwaT |
|---|---|---|---|---|---|
| 1 | Qwen2.5-7B-Instruct | Qwen3-32B | v11_compact, 10L, dim=1280, EMA step 1600 | `ridge.groups`, ridge por capa, `heads.*`, step 1600 | `net.*`, step 1600 |
| 2 | Llama-3.2-3B-Instruct | Llama-3.1-8B-Instruct | v11_compact, 8L, dim=1024, EMA step 1600 | `ridge.groups`, ridge por capa, `heads.*`, step 1600 | `net.*`, step 1600 |

## Arquitectura y entrenamiento

La informacion disponible no describe un backbone generativo, sino tres componentes de red entrenados por pares de modelos: `CacheArc` (una pila compacta de 10 capas con dimension 1280 para el par 1 y 8 capas con dimension 1024 para el par 2), `CacheLink` (bloques de regresion ridge por grupos y por capa, con transformaciones afines `x @ weight + bias` y cabeceras `heads.*`) y `SwaT` (red `net.*`). Los pesos provienen del paso 1600 de un "Stage 2"; los de `CacheArc` se almacenan promediados con EMA. No consta el detalle del Stage 1, la naturaleza exacta de las entradas y salidas de cada modulo ni el procedimiento de derivacion de CacheLink.

No se especifican dataset, numero de tokens, composicion, tecnicas de alineamiento (RLHF, DPO) ni hiperparametros de entrenamiento. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o attention lineal. La esquematizacion (emparejar modelos de distinta escala como 7B->32B y 3B->8B) sugiere experimentos de transferencia de representaciones o de cache entre modelos, pero es una interpretacion no confirmada por el autor.

## Capacidades

- No es un modelo de generacion de texto autonomo: es un conjunto de pesos auxiliares que debe ser consumido junto con los modelos base referenciados (Qwen2.5-7B-Instruct, Qwen3-32B, Llama-3.2-3B-Instruct, Llama-3.1-8B-Instruct).
- No se documenta soporte de tool calling o function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- No consta thinking mode, vision, audio ni capacidades especiales.
- Los componentes apuntan a funciones concretas: `CacheArc` como cache/representacion compacta, `CacheLink` como adaptador de alineacion entre espacios de representacion (ridge por capa y cabeceras) y `SwaT` como red adicional, sin especificacion de su cometido.

## Casos de uso

- Reproduccion de investigacion en transferencia entre modelos: usar los pares publicados para reejecutar el esquema `CacheArc-2-pair` con los backbones indicados y verificar las transformaciones ridge de `CacheLink` sobre las activaciones de origen y destino.
- Estudio de adaptadores de alineacion de representaciones: analizar la matriz ridge por capa (`x @ weight + bias`) para medir como se alinean los espacios ocultos de un modelo de 7B con los de un modelo de 32B.
- Evaluacion de caches compactas: contrastar `CacheArc` (10L x 1280 y 8L x 1024) frente a caches completas de los backbones en tareas de continuacion o recuperacion de contexto, si el autor aporta el codigo de inferencia.
- Investigacion sobre destilacion o compresion de estados entre familias: el par 2 (Llama 3.2-3B -> Llama 3.1-8B) permite pruebas controladas dentro de la misma familia y compararlas con el par 1 (Qwen, salto de 7B a 32B).
- Base para experimentos de fine-tuning de los modulos `SwaT` (`net.*`) manteniendo congelados los backbones, siempre que se disponga de scripts de carga del esquema `CacheArc-2-pair`.
- Validacion de artefactos en pipelines de investigacion: integrar los `.safetensors` (13.9 GB en total) en un repositorio de experimentos como referencia congelada del paso 1600 (EMA para `CacheArc`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los pesos ocupan 13.9 GB en `.safetensors`; adicionalmente hay que cargar los backbones referenciados. Un Qwen3-32B en BF16 requiere en torno a 64 GB de VRAM solo para pesos, y Llama 3.1 8B en BF16 en torno a 16 GB; Qwen2.5-7B Instruct y Llama 3.2 3B Instruct anaden aproximadamente 15 GB y 6,5 GB respectivamente si se cargan ambos lados del par.
- El par 1 (Qwen 7B -> Qwen3 32B) no cabe en una GPU de consumo como la RTX 4090 en BF16 si se cargan ambos modelos; el par 2 (3B y 8B) puede caber en una RTX 4090 de 24 GB solo con cuantizacion del modelo mayor.
- GPU recomendadas: A100 80 GB o H100 80 GB para el par 1 en BF16; A100 40 GB con cuantizacion o una unica H100 para cargar ambos backbones del par 1 con margen; RTX 4090 o A6000 para el par 2 con cuantizacion.
- Opciones de despliegue: no disponibles; el repositorio no declara pipeline ni integracion con vLLM, llama.cpp, Ollama o TGI. Los backbones Qwen y Llama si tienen soporte estandar en esas herramientas; los modulos CacheArc no.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | CacheArc-pair1-pair2 | Adaptadores LoRA/IA3 tipicos | Checkpoints de destilacion | No disponible |
|---|---|---|---|---|
| Tipo | Pesos auxiliares por pares de modelos | Adaptadores de bajo rango | Modelos completos destilados | No hay categoria equivalente publica identificada |
| Parametros | 13.9 GB en total, repartidos en tres ficheros por par | Millones a cientos de millones | Decenas de millones a miles de millones | No disponible |
| Contexto | No disponible | Heredado del backbone | Del backbone destino | No disponible |
| Rendimiento | No hay benchmarks publicados | Depende del backbone | Depende del backbone | No disponible |
| Licencia | Apache 2.0 | Variable | Variable | No disponible |
| Disponibilidad | Repositorio con 0 descargas y 0 likes | Amplia en el ecosistema | Amplia | No disponible |

No se conocen modelos comparables directos con el mismo esquema `CacheArc-2-pair`; se han usado como referencia general las categorias de adaptadores y destilacion. No se dispone de numeros de rendimiento propios del modelo para construir una comparativa cuantitativa.

## Limitaciones y advertencias

- No existe documentacion del proceso de entrenamiento ni de la calidad de los pesos; la ausencia de benchmarks impide cualquier afirmacion sobre rendimiento.
- Los pesos son inutilizables sin el codigo que implemente el esquema `CacheArc-2-pair` y sin los cuatro backbones referenciados; el repositorio no incluye scripts, configuraciones ni ejemplos de inferencia.
- Riesgo de alucinacion no evaluable directamente, pero relevante si se emplean los modulos fuera de los pares para los que fueron entrenados.
- Licencia Apache 2.0, permisiva para uso comercial, pero sin garantias sobre procedencia de datos de entrenamiento ni cumplimiento de licencias de los backbones (que se rigen por sus propias condiciones).
- Sesgos desconocidos: no hay informacion sobre datos, idioma ni evaluaciones.
- El repositorio muestra 0 descargas y 0 likes y una model card minima; no existe evidencia externa de validacion por terceros.
- El tamano de 13.9 GB obliga a planificar almacenamiento y a cargar backbones en paralelo, con el coste de VRAM correspondiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Zown/CacheArc-pair1-pair2
- Modelos base referenciados (en los nombres de carpeta): Qwen2.5-7B-Instruct, Qwen3-32B, Llama-3.2-3B-Instruct, Llama-3.1-8B-Instruct
- No se encontraron papers, blogs, repositorios de GitHub ni demos adicionales en la informacion proporcionada.
