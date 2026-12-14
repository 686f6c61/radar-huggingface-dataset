# Xylolabs/clairic-flash-GGUF

## Resumen

Clairic Flash GGUF es la distribucion cuantizada en formato GGUF de Cloudflare/clairic-flash, un modelo multimodal de aproximadamente 9.000 millones de parametros (8.953.803.264 segun metadatos del Hub) afinado a partir de Qwen/Qwen3.5-9B para tareas de extraccion estructurada de informacion. La publica Xylolabs, que se encarga de la conversion a GGUF y de la cuantizacion para llama.cpp, manteniendo el codificador visual para entrada de imagen. El modelo base lo desarrolla Cloudflare.

El interes practico esta en que combina tres cosas poco habituales en un mismo paquete: capacidad multimodal (image-text-to-text), salida estructurada guiada por esquema JSON y un tamano que cabe holgadamente en GPU de consumo. La model card indica soporte de contexto de hasta 256K tokens en los ejemplos de asignacion por hardware, y la ejecucion se hace mediante llama-server con `--jinja` y el proyector multimodal `mmproj-clairic-flash-BF16.gguf`.

Es relevante ahora porque ofrece una via de despliegue local de un extractor multimodal con salida JSON validada por esquema, sin depender de API externa, bajo licencia Apache 2.0. La distribucion incluye 20 cuantizaciones distintas, desde Q8_0 (9,53 GB) hasta IQ1_S (2,447 GB), con un imatrix propio y tablas de divergencia KL frente a inferencia f32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen/Qwen3.5-9B; incluye codificador visual |
| Parametros totales | 8.953.803.264 (aprox. 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K tokens (segun tabla de asignacion por hardware de la model card) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ4_NL, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S; proyector multimodal en BF16; fichero imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal GGUF BF16 separado |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de Qwen/Qwen3.5-9B orientado a extraccion estructurada, con una cabeza de extraccion tipada propia de Cloudflare y un bloque de prediccion multi-token que, segun la model card, no se incluye en los ficheros GGUF publicados por Xylolabs. La conversion conserva el codificador visual, de modo que el modelo acepta entrada de imagen ademas de texto. La nomenclatura de tags incluye `qwen3_5`, lo que confirma la familia arquitectonica del checkpoint original.

Sobre el entrenamiento no se aportan detalles en la informacion disponible: no se indica numero de tokens, composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica documentada por el distribuidor es el proceso de cuantizacion: uso de un fichero imatrix (`clairic-flash.imatrix.gguf`, 8,8 MB) y publicacion de metricas de fidelidad frente a inferencia f32 sobre pesos BF16, medidas en texto mixto (divergencia KL media y acuerdo top-1). La model card tambien documenta el modo thinking mediante `--chat-template-kwargs '{"enable_thinking":false}'`, es decir, etiquetas think controlables en el template de chat.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text) mediante el proyector `mmproj-clairic-flash-BF16.gguf`.
- Extraccion de informacion estructurada con salida JSON validada por esquema (`response_format` con `json_schema` en llama-server, `--json-schema` en llama-cli).
- Modo thinking activable o desactivable a traves de los kwargs del template de chat (etiquetas think).
- Soporte de plantillas de chat Jinja (`--jinja`).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de campos desde documentos escaneados: el modelo recibe la imagen de una factura, albaran o formulario y devuelve un JSON que cumple un esquema predefinido pasado en `response_format`. Es adecuado por la combinacion de vision y salida estructurada validada por esquema.
- Procesamiento de formularios y PDFs en lote: con contexto de hasta 256K tokens y despliegue en llama-server, se puede montar un servicio local que procese lotes de documentos sin salir de la infraestructura propia.
- Normalizacion de datos para pipelines ETL: el modelo convierte texto libre o capturas en registros tipados listos para insertar en base de datos, reduciendo el trabajo de parseo posterior.
- Digitalizacion de archivos historicos con imagenes: al conservar el codificador visual, puede leer documentos fotografiados o de baja calidad y emitir la estructura esperada.
- Asistente de extraccion en escritorio o estacion de trabajo: las cuantizaciones Q4_K_M (5,69 GB) o Q5_K_M (6,50 GB) caben en GPU de 24 GB junto con el proyector, lo que permite desplegar el modelo en una RTX 4090 o RTX 3090 para uso individual.
- Servicio de extraccion en edge o en equipos con memoria unificada: las variantes IQ2 e IQ3 (desde 2,447 GB) permiten ejecucion en maquinas con poca VRAM, a costa de menor fidelidad (acuerdo top-1 del 86-87 % en Q2_K e IQ3_M).
- Preprocesado de datos para entrenamiento de otros modelos: generar pares texto/JSON de forma masiva y local con salida validada por esquema.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Si publica metricas de fidelidad de cuantizacion frente a inferencia f32 sobre pesos BF16, en texto mixto:

| Cuantizacion | Tamano | KL media (texto mixto) | Acuerdo top-1 |
|---|---:|---:|---:|
| Q8_0 | 9,53 GB | 0,0072 | 97,95 % |
| Q6_K | 7,37 GB | 0,0132 | 96,94 % |
| Q5_K_M | 6,50 GB | 0,0203 | 95,98 % |
| Q4_K_M | 5,69 GB | 0,0293 | 94,72 % |
| Q4_K_S | 5,37 GB | 0,0507 | 93,13 % |
| IQ4_XS | 5,27 GB | 0,0562 | 92,61 % |
| Q3_K_M | 4,69 GB | 0,1636 | 87,62 % |
| IQ3_M | 4,48 GB | 0,1510 | 87,25 % |
| Q2_K | 3,93 GB | 0,1670 | 86,37 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 2,4 GB (IQ1_S) y 9,5 GB (Q8_0) para los pesos, mas 0,92 GB del proyector multimodal BF16. El espacio para KV cache depende del contexto configurado; la model card sugiere 256K tokens en GPUs de 24 GB o mas.
- GPU recomendadas segun la model card: RTX 4090 y RTX 3090 (24 GB) con Q8_0 y contexto 256K; RTX 5090 (32 GB); RTX 6000 Ada o dos GPUs de 24 GB (48 GB); H100 (80 GB); RTX PRO 6000 Blackwell (96 GB); B200 (192 GB); B300 (288 GB).
- Cabe en GPU de consumo: si. En 24 GB entra Q8_0 con contexto completo; en tarjetas de 8-12 GB conviene bajar a Q4_K_M, IQ4_XS o inferiores.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB), M5 Ultra (256 GB y 512 GB).
- Opciones de despliegue: llama.cpp (llama-server y llama-cli), con requisito de version e4b620af1 o superior. El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Salida estructurada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Clairic Flash GGUF (Xylolabs) | aprox. 9B | 256K | Si (image-text-to-text) | Si, JSON schema | Apache 2.0 | GGUF en Hugging Face |
| Cloudflare/clairic-flash (base) | aprox. 9B | no disponible | Si | Si, cabeza de extraccion tipada | Apache 2.0 | Pesos originales |
| Qwen/Qwen3.5-9B | aprox. 9B | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La diferencia principal entre Clairic Flash GGUF y su base es que la version GGUF omite la cabeza de extraccion tipada de Cloudflare y el bloque de prediccion multi-token, y anade cuantizaciones y proyector multimodal para llama.cpp.

## Limitaciones y advertencias

- La cabeza de extraccion tipada de Cloudflare y el bloque de prediccion multi-token no estan incluidos en los ficheros GGUF; el comportamiento de extraccion depende del esquema JSON que se pase en la peticion, no de esa cabeza.
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ3_S, IQ2_*, IQ1_*) estan pensadas para entornos con memoria limitada y pierden fidelidad: Q2_K baja al 86,37 % de acuerdo top-1 y las IQ1/IQ2 no tienen metricas publicadas (marcadas como pendientes).
- Las metricas de fidelidad se midieron solo en texto mixto; no hay datos de degradacion en tareas de vision ni en extraccion estructurada.
- No se documentan sesgos conocidos, tasas de alucinacion ni comportamiento multilingue.
- Requiere llama.cpp e4b620af1 o superior; versiones anteriores pueden no cargar correctamente el modelo o el proyector.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero LICENSE del repositorio y las condiciones del modelo base de Cloudflare.
- El repositorio ocupa 85,6 GB en total; descargar solo el fichero de cuantizacion necesario.
- No se indican garantias de soporte ni mantenimiento por parte de Xylolabs.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/clairic-flash-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clairic-flash
- Modelo del que deriva el base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de Xylolabs con assets: https://github.com/XylolabsInc/tensix-bfp-gptq
- Grafica de divergencia KL: https://huggingface.co/Xylolabs/clairic-flash-GGUF/resolve/main/kl-dark.png
- Grafica de acuerdo top-1: https://huggingface.co/Xylolabs/clairic-flash-GGUF/resolve/main/top1-dark.png
