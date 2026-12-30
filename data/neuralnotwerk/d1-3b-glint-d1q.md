# NeuralNotwerk/d1-3B-Glint-d1q

## Resumen

d1-3B-Glint-d1q es una conversion cuantizada del modelo de lenguaje LiquidAI/d1-3B al formato entero `d1q` del Glint Decision Server (`gds`), un servidor ligero desarrollado por NeuralNotwerk que responde preguntas tipadas (`noul`, `choice`, `score`) sobre un estado dado. El modelo esta etiquetado para la tarea de clasificacion de texto y disenado para ejecutarse exclusivamente dentro de Glint, sobre hardware de matrices enteras de tarjetas Intel, AMD y NVIDIA, o sobre CPU.

La relevancia de esta publicacion es acotada: no se trata de un modelo nuevo, sino de un empaquetado cuantizado de un modelo base de tercera generacion de LiquidAI. El repositorio pesa 25,3 GB e incluye varias variantes de cuantizacion (8 bits enteros `w8a8`, formatos de 4 bits `int4`, `mxfp4` y `nvfp4`, y una torre de vision sin cuantizar de 853 MB). El archivo recomendado por el autor es `d1-3b-w8a8.d1q.safetensors`, de 3,0 GB.

La ficha tiene escaso soporte documental: la model card solo describe el proceso de cuantizacion y las metricas de fidelidad frente a float32, sin datos de arquitectura del modelo base, datos de entrenamiento, idiomas ni benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base LiquidAI/d1-3B; la model card no detalla la arquitectura) |
| Parametros totales | No disponible (nombre comercial de 3B; cifra exacta no publicada en la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `w8a8` (int8 pesos x int8 activaciones, 3,0 GB); `int4` (41% del trabajo de multiplicacion en 4 bits); `mxfp4` (28%); `nvfp4` (24%); variantes `-ffn` (81% en 4 bits); variante `int4-all`; formatos `fp8` con pesos en 4 bits adicionales; torre de vision sin cuantizar (853 MB) |
| Idiomas soportados | No disponible |
| Licencia | `lfm1.0` (LFM Open License v1.0); uso comercial limitado a entidades con menos de 10 millones de USD de ingresos anuales |
| Formato de pesos | `d1q.safetensors` (formato entero propietario de Glint Decision Server); los ficheros de `release/` conservan el formato original que lee `gds` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base LiquidAI/d1-3B ni sobre sus datos de entrenamiento en la informacion proporcionada. La model card solo especifica el proceso de cuantizacion aplicado sobre el modelo base, que se describe en `RECIPE.md`: 166 matrices del modelo de lenguaje se recodifican como codigos cuantizados en formato entero (`w8a8`) o en los formatos de 4 bits de la tabla de fidelidad. La torre de vision y el proyector se incluyen aparte, sin cuantizar, y solo son necesarios para tareas con imagenes.

El criterio de seleccion de matrices indica que estas pasan a 4 bits empezando por la ultima capa hacia atras. El autor probo la mayoria de proporciones por segunda vez dejando la ultima capa en 8 bits y eligio el orden mas cercano a float32 sobre la mitad de las peticiones usada para la seleccion. El autor advierte explicitamente que ninguno de los dos ordenes procede de una medida individual de cada matriz de este modelo. Las metricas de fidelidad se obtuvieron en tarjetas Intel Arc Pro con SYCL frente a float32, con metricas de distancia media, percentil 99, distancia maxima y numero de respuestas cambiadas sobre un conjunto de 259 respuestas (133 en retencion).

## Capacidades

- Clasificacion de texto y respuesta a preguntas tipadas (`noul`, `choice`, `score`) sobre un estado, segun el pipeline `text-classification` y la finalidad declarada del Glint Decision Server.
- Inferencia en hardware de matrices enteras de Intel, AMD y NVIDIA, o en CPU.
- Procesamiento de imagenes mediante la torre de vision y el proyector incluidos (`--vision`), aunque no cuantizados.
- No se documentan capacidades de generacion de texto libre, razonamiento, codigo, matematicas, tool calling, agentes, modo thinking ni audio en la informacion disponible.
- Soporte multilingue: no disponible.
- Ejecucion restringida: el modelo solo funciona dentro de Glint; no se documenta uso con otros motores de inferencia.

## Casos de uso

- Clasificacion de decisiones en servidores ligeros: el modelo responde preguntas tipadas sobre un estado dentro de `gds`, lo que permite integrar una capa de decision en servicios con requisitos de hardware reducidos.
- Despliegue en entornos con GPU de matriz entera: la variante `w8a8` (3,0 GB) puede ejecutarse en tarjetas Intel Arc Pro o equivalentes de AMD y NVIDIA con unidades de matrices enteras, sin necesidad de GPUs de altas prestaciones.
- Ejecucion en CPU: al estar orientado a motores de decision sobre formatos enteros, el modelo puede emplearse en escenarios sin acelerador, siempre que se acepte la latencia no publicada del servidor.
- Evaluacion de fidelidad de cuantizacion: el repositorio incluye tablas que permiten comparar `w8a8`, `int4`, `mxfp4` y `nvfp4` frente a float32, utiles para investigacion sobre cuantizacion de modelos de decision.
- Tareas con imagenes: añadiendo la torre de vision (`--vision`, 853 MB sin cuantizar) el modelo puede atender peticiones que incluyan imagenes, aunque el rendimiento en esa modalidad no esta medido en la informacion disponible.
- Comparativa de formatos de 4 bits: los ficheros `int4-all` y las variantes `-ffn` (81% del trabajo en 4 bits) sirven como material de pruebas y comparacion de perdida de precision, no de produccion.
- Prototipos de pipelines de clasificacion con requisitos de licencia reducidos: la licencia se limita a entidades con menos de 10 millones de USD de ingresos anuales, lo que acota el uso comercial a pequenas empresas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K y similares no aparecen). Si se documentan metricas de fidelidad de la cuantizacion frente a float32 sobre 259 respuestas (133 en retencion), con limites establecidos por el autor de 0,012 / 0,07 / 0,2 de distancia media / percentil 99 / maxima y 2% de respuestas cambiadas:

| Formato | Trabajo en 4 bits | Conjunto completo (dist. media / p99 / max; cambiadas) | Retencion (dist. media / p99 / max; cambiadas) |
|---|---|---|---|
| `w8a8` (int4 x int4, resto int8) | 0% | 0,0068 / 0,059 / 0,068; 5 (1,9%) | 0,0072 / 0,059 / 0,068; 2 (1,5%) |
| `int4` | 41% | 0,0296 / 0,142 / 0,190; 5 (1,9%) | 0,0298 / 0,137 / 0,138; 2 (1,5%) |
| `int4-all` | 81% | cambios en 29 de 259 respuestas (11,2%) | no disponible |
| `fp8` | 0% (MXFP4) | 0,0193 / 0,130 / 0,143; 8 (3,1%) | 0,0177 / 0,097 / 0,097; 2 (1,5%) |
| `mxfp4` | 28% | 0,0191 / 0,117 / 0,152; 9 (3,5%) | 0,0175 / 0,115 / 0,115; 2 (1,5%) |
| `mxfp4-ffn` | 81% | 0,0299 / 0,169 / 0,219; 10 (3,9%) | 0,0282 / 0,159 / 0,167; 2 (1,5%) |
| `nvfp4` | 24% | 0,0194 / 0,111 / 0,127; 7 (2,7%) | 0,0179 / 0,097 / 0,118; 1 (0,8%) |
| `nvfp4-ffn` | 81% | 0,0424 / 0,329 / 0,387; 18 (6,9%) | 0,0401 / 0,327 / 0,356; 7 (5,3%) |

Observaciones del autor recogidas en la model card: `fp8` queda fuera de sus limites en este modelo, `w4a8` cambia 10 de 259 respuestas (3,9%) y 1 de 133 en retencion, y `int4-all` cambia 29 de 259 respuestas (11,2%), por lo que no se recomienda. No se han comparado estas metricas con modelos externos.

## Requisitos de hardware

- VRAM estimada: el fichero recomendado `d1-3b-w8a8.d1q.safetensors` ocupa 3,0 GB; la torre de vision ocupa 853 MB adicionales. El repositorio completo ocupa 25,3 GB.
- GPU recomendadas: el autor mide en tarjetas Intel Arc Pro con SYCL. La model card indica compatibilidad con hardware de matrices enteras de Intel, AMD y NVIDIA, pero no detalla modelos concretos.
- Ejecucion en GPU de consumo: no disponible. No se confirma compatibilidad con RTX 4090 ni con otras tarjetas de consumo; el requisito declarado es hardware con soporte de matrices enteras o CPU.
- Opciones de despliegue: exclusivamente Glint Decision Server (`gds`), con los ficheros de `release/` que lee el servidor y la bandera `--vision` para imagenes. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| d1-3B-Glint-d1q (este modelo) | No disponible (nombre comercial 3B) | No disponible | LFM Open License v1.0, uso comercial limitado a ingresos anuales inferiores a 10 millones de USD | Repositorio Hugging Face de 25,3 GB |
| LiquidAI/d1-3B (base) | No disponible | No disponible | No disponible | Disponible en Hugging Face como modelo base |
| Alternativas cuantizadas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia `lfm1.0` restringe el uso comercial a entidades con menos de 10 millones de USD de ingresos anuales; el modelo no puede usarse comercialmente por encima de ese umbral.
- El modelo solo funciona dentro de Glint Decision Server; no es portable a otros motores de inferencia.
- `fp8` queda fuera de los limites de fidelidad establecidos por el autor en este modelo, por lo que todos los ficheros en coma flotante tambien quedan fuera.
- `int4-all` cambia 29 de 259 respuestas (11,2%); no se recomienda y se incluye solo para pruebas.
- `w4a8` cambia 10 de 259 respuestas (3,9%), fuera de los limites del autor en ambos criterios.
- `int4` esta dentro del limite de 2% de respuestas cambiadas en retencion y en el conjunto completo, pero muy fuera de los limites de distancia; no iguala a int8 en ninguno de los niveles de 4 bits.
- La seleccion de que matrices se cuantizan a 4 bits no procede de una medida individual de cada matriz del modelo.
- Las cifras de fidelidad se basan en conjuntos pequenos (259 respuestas, 133 en retencion), por lo que diferencias de pocas respuestas tienen poco poder estadistico.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Idiomas y longitud de contexto: no disponibles.
- El autor advierte de que las metricas se obtuvieron con SYCL en Intel Arc Pro y no se ha verificado el comportamiento en otras plataformas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NeuralNotwerk/d1-3B-Glint-d1q
- Modelo base: https://huggingface.co/LiquidAI/d1-3B
- Glint Decision Server: https://github.com/NeuralNotwerk/Glint-Decision-Server
- Receta de cuantizacion: `RECIPE.md` (incluido en el repositorio)
- Licencia: `LICENSE` (incluido en el repositorio)
