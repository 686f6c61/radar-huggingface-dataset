# Xylolabs/clairic-flash-GGUF

## Resumen

Clairic Flash GGUF es la distribucion cuantizada en formato GGUF de Cloudflare/clairic-flash, un modelo multimodal de 9B parametros derivado de Qwen/Qwen3.5-9B y ajustado especificamente para extraccion estructurada de informacion (structured extraction). La publica Xylolabs, que ha convertido los pesos originales a llama.cpp e incorporado el codificador visual para permitir entrada de imagen, ademas de generar matrices de importancia (imatrix) para las cuantizaciones de baja precision.

El modelo resuelve un problema concreto: obtener salidas JSON conformes a un esquema a partir de texto e imagenes en entornos de despliegue locales, con latencia controlada y sin dependencia de API. Al estar basado en Qwen3.5-9B, hereda un transformer denso de 8.953.803.264 parametros con una ventana de contexto que el autor cifra en 256K tokens en sus recomendaciones de hardware.

Su relevancia actual radica en la combinacion de tres factores: licencia Apache 2.0 para uso comercial, soporte de salida estructurada forzada por esquema (json_schema) y un abanico de cuantizaciones desde Q8_0 (9,53 GB) hasta Q2_K (3,93 GB) que permite ejecutarlo en GPUs de consumo. No incluye el cabezal de extraccion tipado de Cloudflare ni el bloque de multi-token prediction del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text), base Qwen3.5-9B |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256K tokens (segun tabla de hardware del autor); ejemplo de ejecucion con 32.768 |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M, Q2_K; mmproj en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 53,8 GB |
| Codificador visual | mmproj-clairic-flash-BF16.gguf (0,92 GB) |
| Matriz de importancia | clairic-flash.imatrix.gguf (8,8 MB) |
| Version minima de llama.cpp | e4b620af1 o superior |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de Qwen/Qwen3.5-9B orientado a extraccion estructurada, con un cabezal de extraccion tipado propio de Cloudflare que no se ha trasladado a esta conversion GGUF. La arquitectura es un transformer denso con torre visual para entrada de imagen; el checkpoint original incorpora un bloque de multi-token prediction que tampoco esta presente en los ficheros cuantizados. La conversion conserva el codificador visual en un fichero mmproj separado en BF16.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La innovacion tecnica destacable de esta distribucion es el uso de imatrix para calibrar las cuantizaciones de baja precision, con metricas de divergencia KL y acuerdo top-1 frente a inferencia en f32 sobre pesos BF16 medidas en texto mixto.

## Capacidades

- Extraccion de informacion estructurada con salida JSON conforme a esquema, forzada mediante response_format con json_schema en llama-server o --json-schema en llama-cli.
- Procesamiento multimodal image-text-to-text: acepta imagenes junto con texto mediante el fichero mmproj.
- Generacion de texto conversacional multi-turno (tag conversational).
- Modo thinking configurable: se desactiva con --chat-template-kwargs '{"enable_thinking":false}'.
- Integracion con llama.cpp y endpoints compatibles (tag endpoints_compatible).
- Capacidades de codigo, matematicas y tool calling: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Extraccion de datos de facturas y albaranes: el modelo recibe la imagen del documento mediante mmproj y devuelve un JSON validado contra el esquema de campos (importe, fecha, emisor), lo que elimina el parseo posterior y reduce errores de formato.
- Digitalizacion de formularios escaneados en lote: con contexto de hasta 256K tokens y cuantizacion Q4_K_M (5,69 GB), puede desplegarse en una RTX 4090 para procesar flujos continuos de documentos sin salir del entorno local.
- Enriquecimiento de tickets de soporte: extrae campos estructurados (categoria, prioridad, producto) de conversaciones multi-turno, aprovechando el modo conversacional y la salida por esquema para alimentar directamente un sistema de ticketing.
- Procesamiento de documentacion tecnica con imagenes: diagramas, capturas de pantalla o tablas escaneadas se convierten en registros estructurados para bases de datos o indices de busqueda.
- Pipelines de datos sensibles en local: al ejecutarse con llama.cpp en hardware propio, permite extraer informacion de documentos que no pueden enviarse a APIs externas por requisitos de cumplimiento.
- Prototipado rapido de agentes de extraccion: el despliegue con llama-server y response_format permite iterar sobre esquemas JSON sin reentrenar, ajustando el contrato de salida en cada peticion.
- Despliegue en estaciones de trabajo con GPU de consumo: las variantes IQ3_M (4,48 GB) y Q2_K (3,93 GB) permiten ejecutar el modelo en GPUs con 8-12 GB de VRAM para tareas de extraccion con menor exigencia de precision.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion (divergencia KL media y acuerdo top-1 frente a inferencia f32 sobre pesos BF16), medidas en texto mixto. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Cuantizacion | Tamano | KL media (texto mixto) | Top-1 |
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

## Requisitos de hardware

- VRAM estimada: desde 3,93 GB (Q2_K) hasta 9,53 GB (Q8_0) para los pesos; anadir 0,92 GB del mmproj BF16 si se usa entrada de imagen, mas el espacio de cache KV segun contexto.
- GPU recomendadas por el autor: RTX 4090 o RTX 3090 (24 GB) con Q8_0 y contexto de 256K; RTX 5090 (32 GB); RTX 6000 Ada o 2 x 24 GB (48 GB); H100 (80 GB); RTX PRO 6000 Blackwell (96 GB); H200 (141 GB); B200 (192 GB); B300 (288 GB).
- Cabe en GPU de consumo: si. El autor documenta RTX 4090 y RTX 3090 (24 GB) con Q8_0; las cuantizaciones Q4_K_M (5,69 GB) e inferiores reducen el requisito de VRAM por debajo de 8 GB para los pesos.
- Plataformas de memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB), Mac Studio M5 Ultra (256 GB y 512 GB), todas con Q8_0 y contexto de 256K.
- Opciones de despliegue: llama.cpp (llama-server y llama-cli), version e4b620af1 o superior. No se documentan otras opciones (vLLM, TGI, Ollama) en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Clairic Flash GGUF (Xylolabs) | 8,95B | 256K | Apache 2.0 | GGUF + mmproj | Fine-tune de Qwen3.5-9B para extraccion estructurada, con vision |
| Cloudflare/clairic-flash | 8,95B | no disponible | Apache 2.0 | safetensors (original) | Modelo base; incluye cabezal de extraccion tipado y bloque MTP que la version GGUF no conserva |
| Qwen/Qwen3.5-9B | 9B | no disponible | no disponible | no disponible | Modelo base de la familia; sin el ajuste para extraccion estructurada |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La version GGUF no incluye el cabezal de extraccion tipado de Cloudflare ni el bloque de multi-token prediction del checkpoint original; el comportamiento de extraccion depende del prompt y del esquema JSON pasado en la peticion, no de un cabezal dedicado.
- Las cuantizaciones por debajo de Q4_K_M degradan notablemente la fidelidad: Q3_K_M, IQ3_M y Q2_K caen a un acuerdo top-1 de entre el 86% y el 88%, frente al 94,72% de Q4_K_M. Para extraccion estructurada en produccion conviene Q5_K_M o superior.
- No hay informacion publicada sobre sesgos, tasas de alucinacion ni idiomas soportados; no se puede garantizar un comportamiento multilingue sin evaluacion previa.
- El contexto de 256K que indica el autor esta sujeto al hardware y a la memoria disponible para cache KV; el ejemplo de ejecucion de la model card usa 32.768 tokens.
- El modo thinking viene activado por defecto en el template; debe desactivarse explicitamente con enable_thinking:false si se busca latencia baja en extraccion.
- Requiere llama.cpp e4b620af1 o superior; versiones anteriores pueden no cargar correctamente el modelo o el mmproj.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B y el checkpoint de Cloudflare deben verificarse por separado para confirmar sus terminos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/clairic-flash-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clairic-flash
- Modelo Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia: https://huggingface.co/Xylolabs/clairic-flash-GGUF/blob/main/LICENSE
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
