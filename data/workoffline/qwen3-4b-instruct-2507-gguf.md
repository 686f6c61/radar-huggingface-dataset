# WorkOffline/Qwen3-4B-Instruct-2507-GGUF

## Resumen

Qwen3-4B-Instruct-2507 es un modelo de lenguaje de 4.022 millones de parametros desarrollado por Alibaba Qwen, perteneciente a la familia Qwen3 y publicado en su revision de julio de 2025. Se trata de un transformer denso (no MoE) orientado a instrucciones, disenado para tareas conversacionales, razonamiento y generacion de codigo en un rango de tamano que permite despliegue en hardware de consumo. La version aqui documentada es un espejo GGUF creado por el usuario WorkOffline para la aplicacion WorkOffline, que redistribuye sin modificaciones los ficheros de cuantizacion generados por Unsloth a partir del modelo original.

El repositorio no aporta ninguna innovacion tecnica propia: es una copia byte a byte de los GGUF de Unsloth, fijada a una revision concreta y verificada mediante SHA-256, con el objetivo de ofrecer una fuente de descarga estable y auditable. El unico fichero incluido es la cuantizacion Q4_K_M, de 2.497.281.120 bytes (aproximadamente 2,5 GB), generada con imatrix.

Su relevancia practica radica en que permite ejecutar un modelo Instruct de la familia Qwen3 con licencia Apache 2.0 en equipos con 4-6 GB de VRAM o incluso en CPU, sin depender de la disponibilidad del repositorio upstream. Para desarrolladores que integran modelos en aplicaciones de escritorio o entornos sin conectividad, este espejo simplifica la distribucion y la verificacion de integridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3, decoder-only) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico fichero incluido en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base. Por la denominacion y la familia a la que pertenece, se trata de un transformer decoder-only denso de 4.022 millones de parametros, pero no se especifican en la documentacion proporcionada el numero de capas, dimensiones ocultas, cabezas de atencion, tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o aprendizaje por refuerzo con verifier. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

El unico detalle tecnico verificable en este repositorio es el proceso de cuantizacion: el fichero Q4_K_M fue generado por Unsloth con imatrix (matriz de importancia) y posteriormente copiado sin alteraciones. La integridad se garantiza mediante el hash SHA-256 `3605803b982cb64aead44f6c1b2ae36e3acdb41d8e46c8a94c6533bc4c67e597`, que corresponde a la revision upstream `a06e946bb6b655725eafa393f4a9745d460374c9`.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a instrucciones.
- Razonamiento y resolucion de problemas de complejidad media.
- Generacion y explicacion de codigo en lenguajes habituales.
- Aritmetica y matematicas basicas e intermedias.
- Capacidad multilingue: no disponible en la informacion proporcionada (la familia Qwen3 suele incluir varios idiomas, pero no se confirma aqui).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.
- Vision o audio: no disponible (modelo exclusivamente de texto segun la informacion disponible).

## Casos de uso

- Asistente conversacional local en aplicaciones de escritorio: el modelo puede gestionar dialogos multi-turno en un equipo con 4-6 GB de VRAM o en CPU, lo que lo hace adecuado para asistentes integrados que deben funcionar sin conexion.
- Generacion de codigo en entornos de desarrollo integrado: con 4.022 millones de parametros y cuantizacion Q4_K_M, es viable ejecutarlo en portatiles para autocompletado, explicacion de funciones y generacion de tests unitarios sin enviar codigo a servicios externos.
- Procesamiento de documentacion tecnica: resumen y reescritura de manuales, README y articulos en pipelines por lotes, aprovechando el bajo coste de inferencia del modelo cuantizado.
- Educacion y tutoria automatizada: explicacion de conceptos de programacion o matematicas en un chatbot que corre en el dispositivo del estudiante, sin dependencia de la nube.
- Prototipado rapido de aplicaciones LLM: al ser un GGUF de 2,5 GB, permite validar prompts, flujos de tool calling (si el modelo base lo soporta) y estrategias de chunking antes de migrar a modelos mayores.
- Distribucion en aplicaciones con requisito de integridad: el hash SHA-256 y la revision fijada permiten verificar que el fichero descargado es exactamente el esperado, util en entornos regulados o con cadena de suministro controlada.
- Traduccion y reescritura de textos: uso como motor de traduccion o parafraseo en herramientas ofimaticas locales, siempre que se confirme el soporte idiomatico del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,0-3,5 GB con la cuantizacion Q4_K_M incluida (2,5 GB de pesos mas overhead de contexto y cache KV).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM, como RTX 3050, RTX 4060, RTX 4090, A100 o H100. En GPUs de gama alta el modelo queda limitado por ancho de banda de memoria mas que por computo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU discreta moderna con 4 GB o mas. Tambien es viable en CPU con 8 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requeririan los pesos originales en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia orientativa, un modelo de 4B en Q4_K_M suele generar decenas de tokens por segundo en GPU de consumo, pero no se aportan mediciones verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 (este) | 4.022 M | no disponible | Apache 2.0 | GGUF Q4_K_M | Espejo verificado con SHA-256 |
| Qwen3-4B-Instruct-2507 original (Qwen) | 4.022 M | no disponible | Apache 2.0 | safetensors | Fuente upstream del modelo |
| Qwen3-4B-Instruct-2507-GGUF (Unsloth) | 4.022 M | no disponible | Apache 2.0 | GGUF (multiples cuantizaciones) | Origen de los ficheros copiados |
| Otros modelos de ~4B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa se limita a las variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de rendimiento ni especificaciones de alternativas de otros desarrolladores.

## Limitaciones y advertencias

- El repositorio es un espejo sin modificaciones: no aporta mejoras, ajustes ni garantias adicionales sobre el modelo original de Qwen.
- Solo se incluye la cuantizacion Q4_K_M; no hay versiones Q2, Q5, Q6, Q8 ni FP16 en este repositorio.
- La cuantizacion Q4_K_M introduce perdida de precision respecto a los pesos originales en safetensors, con posible degradacion en tareas de razonamiento complejo o generacion de codigo extenso.
- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones idiomaticas especificas en la informacion proporcionada; deben consultarse la model card original de Qwen y su documentacion tecnica.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base y las condiciones de la conversion GGUF de Unsloth.
- El autor del espejo no ofrece soporte tecnico ni garantias de disponibilidad futura del repositorio.
- El numero de descargas (181) y de likes (0) es bajo, lo que reduce la validacion comunitaria del espejo frente a los repositorios upstream.
- La fecha de creacion indicada (2026-11-06) es posterior a la fecha actual de referencia habitual; conviene verificar la coherencia temporal del repositorio antes de confiar en el para produccion.

## Enlaces

- Repositorio Hugging Face de este espejo: https://huggingface.co/WorkOffline/Qwen3-4B-Instruct-2507-GGUF
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- GGUF originales de Unsloth: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-GGUF
- Licencia Apache 2.0 del modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
- Revision upstream fijada: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/cdbee75f17c01a7cc42f958dc650907174af0554/LICENSE
