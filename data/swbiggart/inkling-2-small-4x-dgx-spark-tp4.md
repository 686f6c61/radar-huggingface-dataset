# swbiggart/Inkling-2-Small-4x-DGX-Spark-TP4

## Resumen

Inkling-2-Small-4x-DGX-Spark-TP4 es una receta de despliegue (serving recipe) publicada por Scott Biggart, no un modelo con pesos propios. Sirve el modelo `thinkingmachines/Inkling-2-Small` de Thinking Machines con sus bytes de checkpoint exactos (revision `aac974122acd33ddb0d3e1f54433a9c5dd2249ce`) distribuidos en paralelo tensorial (TP4) sobre cuatro hosts DGX Spark con GPU GB10 y red RoCE de 200 Gbps, exponiendo APIs HTTP compatibles con OpenAI y Anthropic con entrada de texto e imagen.

El objetivo es ofrecer un despliegue determinista y verificable: las respuestas no dependen de la temporizacion, el drafting, el cacheado, la concurrencia, el chunking de prompt, la paginacion de KV ni los CUDA graphs. La atencion computa en fp32 y redondea a bf16 una sola vez en su salida. Incluye decodificacion especulativa DSpark con el drafter propio del checkpoint, cache exacta de prompts persistente en NVMe y salida estructurada.

La version v0.3 (noviembre de 2026) anade entrada de imagen activada por defecto con la torre de vision del checkpoint en el rank 0, soporte de contexto completo de 1.048.576 tokens y una reserva de memoria reducida a 6 GiB. Es relevante para quienes necesitan servir un modelo grande con garantias de reproducibilidad sobre hardware de escritorio de gama alta en cluster.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y torre de vision; pesos del checkpoint `thinkingmachines/Inkling-2-Small` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 (capas 0-39), MXFP8 (capas 40-47); drafter con copia FP8 de sus pesos |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoint original por rank (aprox. 92 GiB por host); sin GGUF ni safetensors consolidados |
| Paralelismo | Tensor parallel TP4 sobre 4 hosts GB10 con RoCE 200G |
| Precision de atencion | Scores y probabilidades en fp32, redondeo unico a bf16 en salida |
| Decodificacion especulativa | DSpark (drafter propio del checkpoint), activada por defecto |
| Streams maximos | 4 por defecto, hasta 8 (`MAX_STREAMS`) |
| Entrada de imagen | PNG, JPEG, WebP; hasta 4.096 px por lado y 10.816 tokens de imagen por peticion |
| Reserva de memoria | 6 GiB (antes 8 GiB en v0.2) |

## Arquitectura y entrenamiento

La receta no entrena ningun modelo: sirve el checkpoint de Thinking Machines con su cuantizacion original. La arquitectura subyacente es un transformer con mezcla de expertos que cuantiza activaciones segun especifica el checkpoint: capas 0-39 en NVFP4 y capas 40-47 en MXFP8, ejecutadas sobre tensor cores con escalado por bloques. La atencion mantiene scores y probabilidades en fp32 sobre tensor cores y redondea a bf16 una sola vez a la salida, con la aritmetica `tf_ik_attention` de kortexa-ai y divisiones fijas de 256 claves para contextos largos. Las sumas parciales de cada rank se agregan en orden fijo de rank en fp32, lo que garantiza respuestas independientes de la temporizacion.

El despliegue incluye decodificacion especulativa DSpark con el drafter propio del checkpoint, activa en todos los contextos y con coste proporcional a la profundidad de cada stream. El servidor comparte un unico pool de paginas KV dimensionado a partir de la memoria libre de los hosts: `CONTEXT` define la peticion mas larga (hasta 1.048.576 tokens) y se ejecutan tantos streams como quepan, con un maximo de `MAX_STREAMS`. La cache exacta de prompts persiste en NVMe de cada host y sobrevive a reinicios. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO, ya que la model card es una receta de servicio y no una model card del modelo base.

## Capacidades

- Generacion de texto con contexto de hasta 1.048.576 tokens, con velocidad sostenida de 19,43 tok/s por defecto en una obra de 1.038.466 tokens.
- Entrada de imagen (PNG, JPEG, WebP) mediante la torre de vision del checkpoint en el rank 0, con hasta 4.096 px por lado y 10.816 tokens de imagen por peticion.
- Salida estructurada: objeto JSON o esquema, llamadas a herramientas requeridas o con nombre.
- APIs HTTP compatibles con OpenAI y Anthropic, lo que facilita la integracion con clientes existentes.
- Decodificacion especulativa DSpark activada por defecto en todos los contextos.
- Cache exacta de prompts en NVMe que sobrevive a reinicios (128.581 tokens respondidos en 0,394 s tras reinicio frente a 95,87 s en frio).
- Endpoint `/health` que informa del estado del pool y de la admision de peticiones.
- Soporte de multiples streams concurrentes (4 por defecto, hasta 8).
- Idioma: unicamente ingles segun los metadatos del repositorio.

## Casos de uso

- Analisis de documentos largos: el contexto de 1.048.576 tokens permite procesar libros completos o expedientes extensos en una sola peticion; la velocidad de 19,43 tok/s en una obra de 1.038.466 tokens lo hace viable para resumenes y extraccion de informacion en produccion.
- Atencion al cliente con contexto persistente: la cache exacta de prompts en NVMe permite reanudar conversaciones multi-turno tras un reinicio con latencias de 0,394 s frente a 95,87 s en frio, adecuado para sesiones de soporte de larga duracion.
- Procesamiento de documentos escaneados con vision: la torre de vision integrada admite imagenes de hasta 4.096 px por lado y 10.816 tokens por peticion, util para digitalizacion de facturas, formularios o capturas de pantalla con extraccion estructurada en JSON.
- Pipelines de agentes con tool calling: la salida estructurada con llamadas a herramientas requeridas o con nombre y las APIs compatibles con OpenAI y Anthropic permiten integrar el modelo en frameworks de agentes existentes sin adaptadores.
- Despliegue en infraestructura de laboratorio: cuatro hosts DGX Spark con GB10 y RoCE 200G ofrecen una alternativa de bajo consumo frente a clusters de A100/H100 para servir un modelo grande con paralelismo tensorial exacto y resultados reproducibles.
- Evaluacion reproducible de modelos: el determinismo frente a temporizacion, concurrencia y cacheado permite usar el despliegue como banco de pruebas para comparar prompts, cuantizaciones o estrategias de decodificacion sin ruido de ejecucion.
- Generacion de codigo y razonamiento multi-paso: el soporte de contexto largo y la decodificacion especulativa DSpark favorecen tareas de refactorizacion sobre repositorios extensos y razonamiento encadenado con latencia controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card unicamente reporta mediciones de servicio de la propia receta:

| Metrica | Valor (v0.3) | Referencia v0.2 |
|---|---|---|
| Tokens por segundo, contexto completo (1.038.466 tokens, DSpark) | 19,43 tok/s | 12,5 tok/s (contexto sintetico de 1.048.000 tokens) |
| Time to first token en frio, 2k | -15,3% | linea base |
| Time to first token en frio, 32k | -14,5% | linea base |
| Respuesta tras reinicio, prompt de 128.581 tokens | 0,394 s | 95,87 s en frio |
| Instalacion en hosts con pesos ya presentes | 343 s | no disponible |
| Instalacion con `--container` desde carpeta vacia | 594 s | no disponible |

## Requisitos de hardware

- Cuatro hosts DGX Spark con GPU GB10, unidos por un switch de 200G RoCE (TP4, cuatro ranks).
- Aproximadamente 92 GiB de pesos por host en el checkpoint fijado; el rank 0 ademas carga la torre de vision (0,61 GiB, 422 tensores en un unico archivo).
- Reserva de memoria de 6 GiB por host (reducida desde 8 GiB en v0.2).
- No cabe en una GPU de consumo individual: requiere el cluster de cuatro GB10.
- Despliegue mediante `setup.sh HOSTS.conf --release URL --sha256 HEX`, en modo host o `--container`.
- Pool de paginas KV compartido dimensionado a partir de la memoria libre; `CONTEXT` hasta 1.048.576 tokens y `MAX_STREAMS` de 4 por defecto (hasta 8).
- Throughput medido: 19,43 tok/s en contexto completo con DSpark; 8 streams en modo plano sufren una caida del 0,7% frente a v0.2 y 8 streams con DSpark del 0,8%.
- Latencia de arranque hasta estado listo: +4,3% frente a v0.2.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento del modelo base `thinkingmachines/Inkling-2-Small` que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- No es un modelo: es una receta de servicio sin pesos propios; los pesos pertenecen a Thinking Machines y el proyecto no esta afiliado ni respaldado por ellos.
- Idioma limitado al ingles segun los metadatos; no se declara soporte multilingue.
- Solo se ha validado sobre cuatro hosts DGX Spark GB10 con RoCE 200G; no hay garantias de funcionamiento en otras topologias.
- El determinismo exacto depende de mantener el orden fijo de rank y la aritmetica de atencion especificada; modificaciones del despliegue pueden romper la reproducibilidad.
- La cuantizacion NVFP4/MXFP8 del checkpoint condiciona la fidelidad numerica; no se ofrecen variantes en otros formatos.
- Riesgo de alucinacion y sesgos: no se documentan en la model card de la receta; deben evaluarse sobre el modelo base.
- Limites de imagen: se rechazan peticiones por encima de 4.096 px por lado o 10.816 tokens de imagen, con mensaje de error numerico.
- El rendimiento medido en v0.3 es ligeramente inferior a v0.2 en instalacion en frio, arranque hasta listo y ocho streams concurrentes; conviene revisar las notas de version antes de actualizar.
- La licencia Apache-2.0 se aplica a la receta; el uso comercial del modelo base depende de los terminos de Thinking Machines.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/swbiggart/Inkling-2-Small-4x-DGX-Spark-TP4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Codigo e instalacion: https://github.com/swbiggart/inkling2-sparks
- Notas de version v0.3: https://github.com/swbiggart/inkling2-sparks/releases/tag/v0.3
- Thinking Machines: https://thinkingmachines.ai
- Perfil del autor en X: https://x.com/woolsey
