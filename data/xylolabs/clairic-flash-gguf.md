# Xylolabs/clairic-flash-GGUF

## Resumen

Clairic Flash GGUF es la distribucion cuantizada en formato GGUF de Cloudflare/clairic-flash, un modelo multimodal de 9B parametros afinado a partir de Qwen/Qwen3.5-9B especificamente para extraccion de informacion estructurada. Lo publica Xylolabs, que se ha encargado de la conversion a GGUF y de la generacion de las cuantizaciones, manteniendo el codificador de vision para entrada de imagen. El objetivo del modelo es convertir documentos e imagenes en salidas tipadas y conformes a un esquema JSON, un caso de uso donde los modelos generalistas suelen fallar por deriva de formato.

La relevancia practica de esta publicacion esta en que permite ejecutar un modelo multimodal de 9B con ventana de contexto de hasta 256K en hardware de consumo, algo impensable con los pesos originales en BF16. La model card incluye una tabla de precision por cuantizacion (divergencia KL y acuerdo top-1 frente a inferencia f32), lo que facilita elegir el compromiso tamano/calidad con datos medidos en lugar de estimaciones.

Es importante senalar que esta version GGUF no incluye la cabeza de extraccion tipada de Cloudflare ni el bloque de prediccion multi-token del checkpoint original, por lo que el comportamiento puede diferir del modelo base en las tareas para las que fue disenado. La licencia es Apache 2.0 y el formato esta pensado para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), fine-tune de Qwen3.5-9B; incluye codificador de vision |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 256K segun la tabla de hardware de la model card; el ejemplo de ejecucion usa 32768 |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ4_NL, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye mmproj BF16 para vision e imatrix |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de Qwen/Qwen3.5-9B, un transformer denso de aproximadamente 9B parametros con capacidades multimodales (entrada de imagen y texto). Cloudflare lo ajusto para extraccion estructurada, anadiendo una cabeza de extraccion tipada y un bloque de prediccion multi-token en el checkpoint original. La version GGUF conserva el codificador de vision (empaquetado aparte en `mmproj-clairic-flash-BF16.gguf`, 0,92 GB) pero omite tanto la cabeza tipada como el bloque de prediccion multi-token, que no se usan en inferencia con llama.cpp.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card tampoco detalla innovaciones de atencion o decodificacion mas alla de lo heredado de Qwen3.5. Si se documenta el uso de una imatrix (`clairic-flash.imatrix.gguf`, 8,8 MB) para guiar la cuantizacion, lo que mejora la fidelidad de los quants de baja precision.

## Capacidades

- Generacion de texto y razonamiento general, heredados de Qwen3.5-9B.
- Extraccion de informacion estructurada: salida JSON conforme a un esquema proporcionado en la peticion (`response_format` con `json_schema` en llama-server, `--json-schema` en llama-cli).
- Entrada multimodal de imagen y texto (pipeline image-text-to-text) mediante el proyector mmproj.
- Modo thinking configurable: la plantilla de chat acepta `enable_thinking` (el ejemplo de la model card lo desactiva).
- Soporte de plantilla Jinja (`--jinja`) para formateo de conversaciones.
- Capacidades multilingues: no disponible.
- Tool calling y comportamiento agentico: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Extraccion de datos de facturas y albaranes: se envia la imagen del documento junto con un esquema JSON de campos (importe, fecha, emisor, lineas) y el modelo devuelve la estructura rellenada, gracias al codificador de vision y a la salida guiada por esquema.
- Digitalizacion de formularios escaneados: conversion de formularios en papel a registros JSON validables en un pipeline de ingestión, usando Q4_K_M para reducir requisitos de memoria en servidores modestos.
- Procesamiento de tickets y justificantes en gestion de gastos: extraccion de importes, comercios y categorias con salida tipada que se inserta directamente en una base de datos sin postprocesado de cadenas.
- Analisis de documentos legales o contractuales con contexto largo: la ventana de hasta 256K permite procesar contratos extensos o expedientes completos en una sola pasada para extraer clausulas y metadatos.
- Enriquecimiento de catalogos de producto: a partir de fichas tecnicas o imagenes de producto, generar atributos estructurados (dimensiones, materiales, compatibilidades) para poblar un catalogo.
- Extraccion de entidades en imagenes de pantalla o capturas: conversion de tablas o listados visibles en capturas a JSON estructurado para automatizacion de back office.
- Despliegue en local para datos sensibles: al caber en una RTX 4090 en Q8_0 y en GPUs de 8-12 GB con cuantizaciones Q4/IQ4, permite procesar documentos confidenciales sin salir de la infraestructura propia.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K), pero si una tabla de fidelidad de cuantizacion frente a inferencia f32 sobre pesos BF16, medida en texto mixto:

| Cuantizacion | Tamano | KL media | Acuerdo top-1 |
|---|---:|---:|---:|
| Q8_0 | 9,53 GB | 0,0072 | 97,95% |
| Q6_K | 7,37 GB | 0,0132 | 96,94% |
| Q5_K_M | 6,50 GB | 0,0203 | 95,98% |
| Q4_K_M | 5,69 GB | 0,0293 | 94,72% |
| Q4_K_S | 5,37 GB | 0,0507 | 93,13% |
| IQ4_XS | 5,27 GB | 0,0562 | 92,61% |
| Q3_K_M | 4,69 GB | 0,1636 | 87,62% |
| IQ3_M | 4,48 GB | 0,1510 | 87,25% |
| Q2_K | 3,93 GB | 0,1670 | 86,37% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde unos 4 GB con Q2_K (3,93 GB) hasta unos 10,5 GB con Q8_0 (9,53 GB), sumando el proyector de vision (0,92 GB) y el margen para el contexto KV.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para Q8_0 con contexto de 256K; RTX 5090 (32 GB); RTX 6000 Ada o dos GPUs de 24 GB (48 GB); H100 (80 GB); B200 (192 GB); B300 (288 GB).
- Cabe en GPU de consumo: si. En 24 GB se ejecuta Q8_0 con contexto completo; en GPUs de 8-12 GB son viables Q4_K_M (5,69 GB) o IQ4_XS (5,27 GB) con contexto reducido.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), con soporte de `--jinja`, `-ngl` para offload y `--mmproj` para vision. Requiere llama.cpp e4b620af1 o posterior. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Clairic Flash GGUF (Xylolabs) | ~9B | hasta 256K | si | Apache 2.0 | GGUF |
| Cloudflare/clairic-flash (base) | ~9B | no disponible | si | Apache 2.0 | safetensors |
| Qwen/Qwen3.5-9B | ~9B | no disponible | no disponible | no disponible | safetensors |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La diferencia principal entre Clairic Flash GGUF y su modelo base es el formato (GGUF frente a safetensors) y la omision de la cabeza de extraccion tipada y del bloque de prediccion multi-token.

## Limitaciones y advertencias

- La version GGUF no incluye la cabeza de extraccion tipada de Cloudflare ni el bloque de prediccion multi-token; el comportamiento en extraccion estructurada puede diferir del modelo base original.
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ3_S, IQ3_XXS, IQ2_*, IQ1_*) estan marcadas como pendientes y pensadas para entornos con memoria muy limitada; la perdida de fidelidad es notable (acuerdo top-1 por debajo del 88% en Q3 y Q2).
- Riesgo de alucinacion inherente a los modelos de 9B, especialmente en extraccion de campos ausentes en el documento; conviene validar la salida contra el esquema y contra reglas de negocio.
- No hay informacion sobre sesgos conocidos ni sobre el conjunto de idiomas soportados; el rendimiento fuera del ingles o del chino (idiomas habituales en la familia Qwen) no esta documentado.
- El contexto maximo de 256K depende de la memoria disponible para la cache KV; en GPUs de 24 GB con Q8_0 el contexto completo es viable segun la model card, pero en cuantizaciones menores con GPUs mas pequenas habra que reducirlo.
- El uso comercial esta permitido por la licencia Apache 2.0, pero se recomienda revisar el fichero LICENSE incluido y las condiciones del modelo base Cloudflare/clairic-flash.
- Requiere una version concreta de llama.cpp (e4b620af1 o posterior); versiones anteriores pueden no cargar correctamente el modelo o el proyector de vision.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/clairic-flash-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clairic-flash
- Modelo Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia: https://huggingface.co/Xylolabs/clairic-flash-GGUF/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
