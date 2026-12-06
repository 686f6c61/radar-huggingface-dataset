# ssv555/gemma-4-26B-A4B-it

## Resumen

Gemma 4 26B-A4B-it es un modelo de lenguaje multimodal desarrollado por Google, distribuido originalmente bajo licencia Apache-2.0. Se trata de un modelo Mixture of Experts (MoE) con aproximadamente 25.230 millones de parametros totales y, segun la nomenclatura "A4B", del orden de 4.000 millones de parametros activos por token. Esta pensado para tareas de instruccion conversacional con capacidad de vision, lo que lo situa en la gama de modelos abiertos de proposito general con soporte de imagen.

El repositorio que nos ocupa, `ssv555/gemma-4-26B-A4B-it`, no es un modelo nuevo: es una redistribucion en formato GGUF del modelo oficial de Google, cuantizada en UD-Q4_K_M y acompanada de un proyector de vision en F16, ambos generados por Unsloth. El autor (ssv555) unicamente anade metadatos y renombra el fichero del proyector; los pesos no se modifican. Su interes practico reside en que permite ejecutar el modelo con llama.cpp en hardware local, incluyendo GPU de consumo.

La relevancia actual es doble: por un lado, ofrece una via sencilla para desplegar un MoE multimodal de 26B en entornos con VRAM limitada gracias a la cuantizacion Q4; por otro, sirve como registro reproducible del origen y las sumas de verificacion (sha256) de los ficheros, algo util en pipelines que requieren trazabilidad de artefactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; multimodal con proyector de vision |
| Parametros totales | 25.233.142.046 (aprox. 25,23B) |
| Parametros activos | aprox. 4B (inferido de la nomenclatura A4B; no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_M (pesos); proyector de vision en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas de mezcla de expertos (MoE), disenado para activar solo una fraccion de sus parametros por token (alrededor de 4B de los 25,23B totales), lo que reduce el coste computacional en inferencia manteniendo una capacidad de representacion propia de un modelo de mayor tamano. Incorpora ademas un proyector de vision que permite procesar entradas de imagen junto con texto, siguiendo el patron habitual de los modelos multimodales abiertos.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones especificas de atencion o decodificacion del modelo original de Google. La model card de esta redistribucion solo documenta el proceso de cuantizacion (UD-Q4_K_M y proyector F16, ambos de Unsloth) y la adicion de metadatos (`general.author = ssv555ssv`), sin alterar los pesos.

## Capacidades

- Generacion de texto conversacional en modo instruccion (sufijo `-it`).
- Razonamiento y respuesta multi-turno.
- Procesamiento de imagenes mediante el proyector de vision incluido (mmproj F16).
- Capacidad de codigo y matematicas propia de un modelo de proposito general (sin datos de benchmark disponibles en esta ficha).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking explicito: no confirmado en la informacion disponible.

## Casos de uso

- Asistente local en GPU de consumo: al estar cuantizado en Q4_K_M (unos 16,9 GB de pesos), puede cargarse en tarjetas con 24 GB de VRAM y ofrecer respuestas conversacionales sin depender de la nube.
- Analisis de imagenes en local: el proyector de vision F16 permite tareas como descripcion de capturas, extraccion de texto de imagenes o respuesta a preguntas sobre figuras, sin enviar datos a terceros.
- Prototipado rapido con llama.cpp: util para integrar un modelo multimodal en aplicaciones de escritorio o scripts mediante la API de llama.cpp y validar flujos antes de migrar a infraestructura mayor.
- Entornos con requisitos de trazabilidad: los ficheros incluyen sumas sha256 documentadas, lo que facilita la verificacion de integridad en pipelines de CI/CD o en despliegues regulados.
- Educacion e investigacion: permite estudiar el comportamiento de un MoE multimodal de 26B en hardware asequible, comparando resultados con el modelo original en fp16/bf16.
- Procesamiento por lotes de documentos con imagen: combinando texto e imagenes en un mismo prompt para tareas de resumen o clasificacion en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos Q4_K_M ocupan unos 16,9 GB; el proyector de vision anade unos 1,19 GB. Con cache KV y overhead, se recomienda un minimo de 20-24 GB de VRAM para contexto moderado.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 40/80 GB, H100 para despliegues de mayor throughput.
- GPU de consumo: cabe en tarjetas de 24 GB; en 16 GB requeriria reducir contexto o usar cuantizaciones menores (no incluidas en este repo).
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (si se importa el GGUF), asi como servidores compatibles con la API de llama.cpp. vLLM y TGI no soportan GGUF de forma directa en todos los casos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ssv555/gemma-4-26B-A4B-it (esta ficha) | 25,23B totales / ~4B activos | no disponible | Apache-2.0 | GGUF Q4_K_M | Redistribucion de Google via Unsloth |
| google/gemma-4-26B-A4B-it | 25,23B totales / ~4B activos | no disponible | Apache-2.0 | safetensors | Modelo original de Google |
| unsloth/gemma-4-26B-A4B-it-GGUF | 25,23B totales / ~4B activos | no disponible | Apache-2.0 | GGUF (varias cuantizaciones) | Fuente de la cuantizacion usada aqui |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo original; puede degradar tareas sensibles como matematicas o codigo complejo.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas para esta cuantizacion.
- Sesgos conocidos del modelo base: no documentados en la informacion disponible.
- Idiomas soportados y calidad multilingue: no disponibles.
- Longitud de contexto maxima: no disponible; conviene verificarla en la model card del modelo original antes de usarlo en produccion.
- Soporte de tool calling y agentes: no confirmado; verificar en la documentacion de Google.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar la licencia especifica de Gemma 4 enlazada por el autor para confirmar terminos adicionales.
- Este repositorio es una redistribucion con 0 descargas y 0 likes; no hay garantia de mantenimiento ni soporte por parte del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ssv555/gemma-4-26B-A4B-it
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Cuantizacion de origen (Unsloth): https://huggingface.co/unsloth/gemma-4-26B-A4B-it-GGUF
