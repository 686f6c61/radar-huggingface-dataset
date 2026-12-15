# Tsotchke-Corporation/Qwen3-Coder-30B-A3B-GeoRefine-C30-abl-GGUF

## Resumen

Qwen3-Coder-30B-A3B-GeoRefine-C30-abl-GGUF es un artefacto GGUF experimental de precisión mixta creado por Tsotchke-Corporation a partir de Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated, una variante abliterada del Qwen3-Coder-30B-A3B-Instruct de Alibaba. El modelo conserva la arquitectura MoE de Qwen3-Coder con 30.532.122.624 parámetros totales en un único fichero de 18,59 GB, pensado para su ejecución en llama.cpp, Ollama y LM Studio.

La característica diferencial del artefacto es su mezcla de cuantizaciones: el 85,42 % de los elementos lógicos usa Q4_K, el 11,57 % Q6_K, el 2,97 % Q8_0 y el 0,04 % F32, lo que permite reducir el peso manteniendo los tensores más sensibles en mayor precisión. El autor lo publica explícitamente como candidato no certificado, sin garantías de equivalencia funcional con el modelo base ni de capacidades concretas.

Su relevancia radica en que ofrece una versión sin censura (abliterated) y con cuantización mixta de un modelo de código de 30B con activaciones de 3B, orientada a flujos agénticos y de generación de código en hardware de consumo, aunque su naturaleza experimental exige validación propia antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 MoE (transformer con mezcla de expertos), etiqueta `qwen3_moe` |
| Parametros totales | 30.532.122.624 |
| Parametros activos | No disponible en la informacion proporcionada (el nombre del modelo indica 3B activos) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Mezcla: Q4_K (85,42 % de elementos), Q6_K (11,57 %), Q8_0 (2,97 %), F32 (0,04 %) |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3, 579 tensores, 47 entradas de metadatos, alineacion de 32 bytes |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion lossy de precision mixta derivada de `huihui-ai/Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated` (revision `b84c58d52ac44041774fe9542e1943e4d971b5f4`), que a su vez parte de `Qwen/Qwen3-Coder-30B-A3B-Instruct`. La arquitectura subyacente es Qwen3 MoE, con 30.532.122.624 parametros totales y una distribucion de tensores que, segun el autor, corresponde a F32 241, Q8_0 192, Q4_K 129 y Q6_K 17 tensores.

El autor declara que el fichero GGUF emplea una mezcla de tipos: Q4_K concentra el mayor numero de elementos logicos (26.080.968.704), seguido de Q6_K (3.532.390.400), Q8_0 (905.969.664) y F32 (12.793.856). El nombre del fichero registra Q4_K por ser el tipo cuantizado dominante por elementos, aunque Q8_0 es el mas frecuente por numero de tensores. No se documentan en la informacion disponible los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO; la componente abliterated procede del modelo padre de huihui-ai, cuyo procedimiento de entrenamiento tampoco se detalla.

## Capacidades

- Generacion de texto y codigo, heredada de la familia Qwen3-Coder.
- Capacidades agénticas y de razonamiento multi-paso, segun las etiquetas `agentic` del repositorio.
- Soporte multilingue con enfasis en ingles y chino.
- Ejecucion en runtimes GGUF: llama.cpp, Ollama y LM Studio.
- Variante abliterated orientada a reducir rechazos en las respuestas.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo de razonamiento explicito; deben verificarse en el modelo base Qwen3-Coder-30B-A3B-Instruct.

## Casos de uso

- Asistente de codigo en local: el modelo puede integrarse en editores o flujos CLI mediante llama.cpp u Ollama para autocompletado y explicacion de fragmentos de codigo, aprovechando el formato GGUF y el tamano manejable en GPU de consumo.
- Generacion de codigo en pipelines de desarrollo: al estar orientado a tareas de programacion, puede emplearse para generar pruebas unitarias, refactorizaciones o scripts a partir de especificaciones, siempre con revision humana por su caracter experimental.
- Prototipado de agentes: las etiquetas `agentic` sugieren uso en bucles de razonamiento multi-paso; puede servir para experimentar con agentes que planifican y ejecutan tareas de codigo en entornos controlados.
- Evaluacion de cuantizaciones mixtas: el artefacto permite estudiar el impacto de combinar Q4_K, Q6_K y Q8_0 en un mismo modelo MoE, comparando calidad y velocidad frente a cuantizaciones uniformes.
- Despliegue en estaciones de trabajo sin conexion: al ser un GGUF autocontenido de 18,59 GB, puede ejecutarse en equipos sin acceso a la nube, util en entornos con requisitos de confidencialidad.
- Investigacion sobre modelos abliterated: sirve para analizar el comportamiento de variantes sin censura en tareas de generacion de codigo, con las advertencias de seguridad correspondientes.
- Chat tecnico multilingue: con soporte de ingles y chino, puede emplearse en conversaciones tecnicas bilingues en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no existe una evaluacion completa de capacidades ni certificacion SAE, y que los resultados proxy numericos historicos no constituyen pruebas de capacidad.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF ocupa 18,59 GB; con overhead de contexto y KV cache se recomienda al menos 24 GB de VRAM para ejecucion completa en GPU.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB) o superiores; A100 y H100 para mayor margen y throughput.
- Cabe en GPU de consumo de 24 GB con cuantizacion Q4_K mixta; en GPUs de 16 GB requeriria descarga parcial a CPU o contextos reducidos.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio, segun las etiquetas del repositorio; tambien es compatible con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el autor senala que la cualificacion en runtime no ha sido probada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-Coder-30B-A3B-GeoRefine-C30-abl-GGUF | 30,53B totales (MoE) | No disponible | Apache-2.0 | GGUF mixto Q4_K/Q6_K/Q8_0/F32 | Experimental, no certificado, abliterated |
| Qwen/Qwen3-Coder-30B-A3B-Instruct | 30,53B totales (MoE) | No disponible | Apache-2.0 | Safetensors (original) | Modelo base oficial de Alibaba |
| huihui-ai/Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated | 30,53B totales (MoE) | No disponible | Apache-2.0 | Safetensors | Padre directo, variante abliterated |

La comparativa se limita a los modelos referenciados en la informacion disponible; no se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Artefacto experimental y no certificado: el autor no garantiza equivalencia con el modelo padre ni capacidades concretas.
- Cuantizacion lossy de precision mixta: puede degradar la calidad frente al modelo original en safetensors.
- Variante abliterated: reduce los rechazos, lo que incrementa el riesgo de generar contenido inapropiado o inseguro; requiere filtros y supervision en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones que lo cuantifiquen.
- Cualificacion en runtime no probada: el comportamiento en llama.cpp, Ollama o LM Studio no esta verificado por el autor.
- Longitud de contexto no documentada en la informacion disponible; debe consultarse en el modelo base.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache-2.0 permisiva para uso comercial, pero el caracter experimental y la componente abliterated aconsejan revision legal y de seguridad antes de desplegarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tsotchke-Corporation/Qwen3-Coder-30B-A3B-GeoRefine-C30-abl-GGUF
- Modelo padre abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Coleccion Selenite-Qwen4-35B-A3B: https://huggingface.co/collections/Tsotchke-Corporation/selenite-qwen4-35b-a3b-6b21835578928de6f579d9d7
- Coleccion Selenite-Qwen3.8-27B: https://huggingface.co/collections/Tsotchke-Corporation/selenite-qwen38-27b-6b2183548286e6dede91dad6
- Coleccion Selenite Clear: https://huggingface.co/collections/Tsotchke-Corporation/selenite-clear-bit-exact-lossless-6b218353034ac9b7321ed056
- Coleccion Selenite Facet: https://huggingface.co/collections/Tsotchke-Corporation/selenite-facet-certified-lossless-6b2183537564a803f36f1af0
