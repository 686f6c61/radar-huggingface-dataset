# strangelab/byline-9b-humanizer-GGUF

## Resumen

Byline-9B-humanizer-GGUF es la version cuantizada en formato GGUF del modelo strangelab/byline-9b-humanizer, un modelo de 8.953.803.264 parametros (aproximadamente 9B) disenado especificamente como "humanizador" de texto: reescribe borradores generados por IA para darles una cadencia mas natural y eliminar el llamado "slop". Lo desarrolla el usuario strangelab y se distribuye bajo licencia Apache 2.0, con foco declarado en ingles.

El modelo esta etiquetado como derivado de la familia Qwen 3.5 (tags qwen3.5 y qwen3.5-9b), con arquitectura transformer de 9B parametros, y orientado a casos de escritura asistida, transferencia de estilo y conversion de notas en prosa. Su relevancia practica radica en que se ofrece en cuantizaciones Q4_K_M (5,68 GB) y Q8_0 (9,53 GB) listas para ejecutarse en local con llama.cpp, Ollama o LM Studio, mientras el autor reporta conservacion del 100% de ciertas cadenas obligatorias (35/35) incluso en Q4.

Al ser un modelo recien publicado (diciembre de 2026) por un autor pequeno, la informacion disponible es limitada: no se detalla la longitud de contexto, los datos de entrenamiento se desconoce, y los benchmarks publicados son pruebas internas de preservacion de literales y numeros, no evaluaciones academicas estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de la familia Qwen 3.5 segun los tags) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (5,68 GB) y Q8_0 (9,53 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | strangelab/byline-9b-humanizer |
| Relacion con el modelo base | Cuantizado (quantized) |
| Tamano del repositorio | 30,4 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base es un transformer de 9B parametros que los tags asocian a Qwen 3.5 (qwen3.5-9b), aunque la model card no detalla la configuracion interna (numero de capas, dimensiones, atencion). Esta version concreta es una reempaquetacion en GGUF de los pesos originales, preparada para inferencia local con llama.cpp y sus derivados (Ollama, LM Studio).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se describen innovaciones tecnicas propias; si aparece una referencia a un modo de razonamiento mediante "etiquetas think" en el ejemplo de Ollama (`ollama run --think=false`), lo que sugiere que hereda el mecanismo de razonamiento de la familia Qwen. El trabajo del autor se centra en afinar el modelo para tareas de reescritura estilistica y preservacion factual en textos largos, con pruebas propias de conservacion de cadenas literales y de numeros.

## Capacidades

- Generacion y reescritura de texto en ingles con estilo natural y "deshumanizador" de borradores de IA (anti-slop).
- Transferencia de estilo y conversion de notas o esquemas en vinetas a prosa (notes-to-prose).
- Preservacion de hechos: mantiene cadenas y numeros del texto fuente al reescribir, segun las pruebas internas del autor.
- Asistencia de escritura tecnica y conversacional.
- Posible modo de razonamiento mediante "etiquetas think" (desactivado por defecto en el ejemplo de Ollama).
- Ejecucion local optimizada para llama.cpp, Ollama y LM Studio.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- No se declaran capacidades de vision, audio, tool calling ni uso agente.

## Casos de uso

- Humanizacion de borradores de IA antes de publicar: el modelo reescribe textos generados por otros LLM eliminando patrones repetitivos y mejorando cadencia; las pruebas del autor muestran conservacion total de literales, lo que reduce el riesgo de alterar datos clave.
- Redaccion tecnica a partir de notas: conversion de vinetas o esquemas de documentacion en parrafos coherentes para guias, wikis o release notes en ingles.
- Reescritura estilo "humanizer" en plataformas editoriales: ajuste de tono para articulos, newsletters o posts en formato ingles manteniendo terminologia exacta.
- Edicion local privada en equipos sin GPU dedicada: el archivo Q4_K_M (5,68 GB) permite procesar textos sensibles en un portatil Apple Silicon o en una GPU consumer sin enviar datos a la nube.
- Integracion en flujos de trabajo con Ollama o LM Studio: reescritura por lotes de documentos breves; el autor reporta un tiempo mediano de 4,0 s por llamada preset en un Mac M4 (12/12 completadas).
- Generacion de variantes de texto para A/B testing editorial: dado un texto fuente con cifras y citas obligatorias, el modelo produce versiones reescritas con preservacion verificable de numeros (19/20 en Q4).
- Preprocesado de contenido en pipelines de CMS: normalizar descripciones y parrafos generados automaticamente conservando los datos fuente antes de la publicacion.

## Benchmarks y rendimiento

Los unicos datos disponibles proceden del model-index declarado por el autor (no verificados de forma independiente). Las pruebas son internas ("Strange Lab"), no benchmarks academicos como MMLU o HumanEval.

| Prueba | Q4_K_M | Q8_0 |
|---|---|---|
| Tamano de pesos (GB) | 5,68 | 9,53 |
| Cadenas obligatorias preservadas en seis textos largos | 35/35 | 35/35 |
| Salidas sin numeros del fuente perdidos (20 prompts) | 19/20 | 18/20 |

Pruebas de velocidad en Apple M4 con llama.cpp b13269 (herramienta Writing Tools 6.1, servidor caliente; solo acuerdo de salida, no calidad):

| Metodo | 6 textos cortos (total s) | 6 textos en orden inverso (total s) | 3 extractos largos (total s) | Coincidencias con modo por defecto |
|---|---|---|---|---|
| Decodificacion por defecto | 26,77 | 28,25 | 32,40 | 15/15 (referencia) |
| Prompt lookup | 17,13 | 18,07 | 18,46 | 14/15 |
| DFlash Q4 | 13,22 | 12,43 | 12,72 | 14/15 |

Prueba de presets en Writing Tools 6.1 sobre Ollama 0.40.22, Q4 en M4 Mac:

| Prueba | Resultado |
|---|---|
| Llamadas preset con texto en menos de 25 s | 12/12 |
| Tiempo mediano por llamada preset (incluye primeras cargas) | 4,0 s |
| Llamadas por defecto completadas en menos de 25 s | 0/1 (timeout y detencion) |

Nota del autor: la presencia de numeros no mide significado, solo conservacion literal.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,7 GB para Q4_K_M y 9,5 GB para Q8_0 solo de pesos; con contexto amplio y overhead de KV cache se recomienda reservar algo mas (el autor no detalla la longitud de contexto, por lo que no se puede dar una cifra exacta).
- GPU recomendadas: no se publican recomendaciones del autor. Dado el tamano, cualquier GPU con 8 GB o mas de VRAM puede ejecutar Q4_K_M; Q8_0 requiere 10-12 GB o mas.
- GPU consumer: cabe en RTX 3070/3080, RTX 4060 Ti 16 GB, RTX 4080/4090 y en Apple Silicon (M4 probado por el autor y funcionando en Ollama).
- Opciones de despliegue: llama.cpp, Ollama (ejemplo `ollama run --think=false`), LM Studio y Unsloth Studio (el autor advierte que Unsloth puede seleccionar primero el Q8 de 9,53 GB; recomienda elegir Q4_K_M manualmente).
- Latencia y throughput: en M4 con llama.cpp b13269 y Q4, 6 reescrituras cortas en 26,77 s (aproximadamente 4,5 s cada una) por defecto, 17,13 s con prompt lookup y 13,22 s con DFlash Q4; tres extractos largos en 32,40 s por defecto y 12,72 s con DFlash. En Writing Tools con Ollama, mediana de 4,0 s por llamada preset. El autor indica que las llamadas no-deterministas solo miden acuerdo de salida, no calidad.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. Como contexto, el propio autor referencia enfoques alternativos de aceleracion (prompt lookup, DFlash Q4) en lugar de otros modelos, y los tags sugieren relacion de nombre con "smaug-humanizer" y "cadence-9b", pero no hay datos de esos modelos para comparar.

| Modelo | Parametros | Contexto | Licencia | Relevancia |
|---|---|---|---|---|
| byline-9b-humanizer-GGUF | 8,95B | no disponible | Apache 2.0 | Modelo objeto de esta ficha |
| Alternativas de humanizacion textual | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles segun los metadatos; el uso en castellano no esta respaldado y no debe asumirse.
- Longitud de contexto desconocida: no se puede garantizar el rendimiento en documentos muy largos; el autor solo prueba textos "largos" sin especificar tamano.
- Los benchmarks publicados son internos, no verificados y de autor, midiendo conservacion literal de cadenas y numeros; no hay datos de calidad estilistica objetiva ni de evaluaciones academicas.
- El autor advierte que la presencia de numeros no mide significado: puede conservar cifras pero alterar el sentido del texto.
- En una prueba por defecto la llamada no completo dentro de 25 s y se detubo tras el primer timeout, lo que indica posibles problemas de latencia en configuraciones concretas.
- Riesgo de alucinacion no cuantificado; para tareas criticas conviene revisar las salidas y usar la preservacion de literales solo como senal complementaria.
- Posible comportamiento no determinista: las pruebas de aceleracion solo miden acuerdo de salida y no calidad.
- Licencia Apache 2.0 permisiva para uso comercial, con las obligaciones habituales de atribucion y aviso de licencia; no se declaran restricciones adicionales.
- Repositorio grande (30,4 GB) aunque el archivo Q4 es manejable; Unsloth Studio puede seleccionar primero Q8, incrementando el consumo a 9,53 GB.
- Es un modelo de autor independiente y reciente (publicado en diciembre de 2026), sin comunidad ni validacion externa amplia: conviene tratarlo con cautela en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/byline-9b-humanizer-GGUF
- Descarga directa Q4_K_M: https://huggingface.co/strangelab/byline-9b-humanizer-GGUF/resolve/main/byline-9b-Q4_K_M.gguf?download=true
- Datos de pruebas de escritura: https://huggingface.co/strangelab/byline-9b-humanizer-GGUF/blob/main/writing-tools.json
- Datos de velocidad de reescritura: https://huggingface.co/strangelab/byline-9b-humanizer-GGUF/blob/main/rewrite-speed.json
- Model card (referencia de metricas): https://huggingface.co/strangelab/byline-9b-humanizer-GGUF/blob/8eba27b0466ef7c68688acc71e1bef2d18405d51/README.md
