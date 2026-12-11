# Xylolabs/clairic-GGUF

## Resumen

Clairic GGUF es la distribucion cuantizada en formato GGUF del modelo Cloudflare/clairic, un fine-tune de Qwen/Qwen3.8-27B orientado a extraccion estructurada de informacion a partir de texto e imagenes. Lo publica Xylolabs, que ha convertido los pesos originales a llama.cpp e incorporado el codificador visual para entrada de imagen, con el objetivo de que el modelo pueda ejecutarse en hardware de consumo y estaciones de trabajo sin GPU de datacenter. El modelo base tiene 26.895.998.464 parametros (aproximadamente 27B) y una ventana de contexto que, segun la tabla de hardware del autor, llega hasta 256K tokens en configuraciones de alta memoria.

La relevancia de esta publicacion es practica: ofrece nueve cuantizaciones (desde Q2_K hasta Q8_0) con metricas de divergencia KL y acuerdo top-1 frente a inferencia en f32 sobre pesos BF16, lo que permite elegir el compromiso entre tamano y fidelidad con datos medidos en lugar de estimaciones. Ademas incluye el proyector multimodal mmproj en BF16, de modo que el pipeline image-text-to-text se mantiene operativo en llama.cpp.

Es un modelo pensado para tareas de extraccion tipada y salida estructurada (JSON con esquema), no como modelo generalista de proposito multiple. La licencia Apache 2.0 facilita su uso comercial, aunque conviene revisar las limitaciones derivadas de la cuantizacion y de la omision de la cabeza de extraccion tipada original de Cloudflare.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto), fine-tune de Qwen/Qwen3.8-27B; en esta distribucion se omite el bloque de prediccion multi-token del checkpoint original |
| Parametros totales | 26.895.998.464 (aproximadamente 27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 256K tokens segun la tabla de hardware del autor; 32K en configuracion RTX 4090/3090 |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M, Q2_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector multimodal mmproj en BF16 |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de Qwen/Qwen3.8-27B, por lo que hereda una arquitectura transformer densa de aproximadamente 27B parametros con capacidad multimodal (pipeline image-text-to-text). Cloudflare lo ajusto para extraccion estructurada, e incorpora una cabeza de extraccion tipada que no se incluye en estos archivos GGUF: la distribucion de Xylolabs contiene el cuerpo del modelo y el codificador visual, pero no esa cabeza ni el bloque de prediccion multi-token del checkpoint original.

La conversion a GGUF se realizo con llama.cpp e incluye un fichero imatrix (23,38 MB) que sugiere el uso de cuantizacion con importancia de matriz para las variantes IQ. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor documenta la fidelidad de cada cuantizacion frente a inferencia en f32 sobre pesos BF16, medida sobre texto mixto, mediante divergencia KL media y acuerdo top-1.

## Capacidades

- Generacion de texto y extraccion de informacion estructurada a partir de texto e imagenes.
- Salida estructurada guiada por esquema JSON: soporta `response_format` con `json_schema` en llama-server y `--json-schema` en llama-cli.
- Entrada multimodal de imagen mediante el proyector `mmproj-clairic-BF16.gguf`.
- Modo conversacional con plantilla de chat Jinja (`--jinja`), con opcion de desactivar el modo de razonamiento mediante `enable_thinking: false` en los kwargs de la plantilla.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de campos desde documentos escaneados: el modelo recibe la imagen de una factura o formulario y devuelve un JSON validado contra un esquema, gracias al pipeline image-text-to-text y a la salida estructurada con `json_schema`.
- Digitalizacion de tablas y registros en entornos de back office: con contexto de hasta 256K tokens en configuraciones de alta memoria, puede procesar lotes de documentos en una sola sesion y mantener coherencia entre extracciones.
- Procesamiento de documentos en local sin GPU de datacenter: la cuantizacion Q4_K_M (16,8 GB) permite ejecutar el modelo en una RTX 4090 o RTX 3090 de 24 GB con 32K de contexto, lo que encaja en equipos de desarrollo o estaciones de trabajo.
- Enriquecimiento de pipelines ETL: la salida JSON conforme a esquema se integra directamente en etapas posteriores de validacion y carga, reduciendo el post-procesado de texto libre.
- Extraccion de metadatos de imagenes tecnicas o capturas: el codificador visual permite obtener atributos estructurados de fotografias, diagramas o capturas de pantalla sin OCR intermedio.
- Prototipado rapido con llama.cpp: el repositorio ofrece variantes desde 11,1 GB (Q2_K) hasta 28,6 GB (Q8_0), lo que permite ajustar el modelo a portatiles, Mac con memoria unificada o servidores con una sola GPU H100 o B200.
- Despliegue en Apple Silicon: la tabla del autor contempla Mac Studio M5 Max y M5 Ultra con memoria unificada de 128 a 512 GB ejecutando Q8_0 con contexto de 256K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente proporciona metricas de fidelidad de cuantizacion (divergencia KL media y acuerdo top-1 frente a f32 sobre pesos BF16, medidas en texto mixto):

| Cuantizacion | Tamano | KL media (texto mixto) | Top-1 |
|---|---:|---:|---:|
| Q8_0 | 28,62 GB | 0,0100 | 98,25% |
| Q6_K | 22,11 GB | 0,0161 | 97,35% |
| Q5_K_M | 19,36 GB | 0,0237 | 95,97% |
| Q4_K_M | 16,78 GB | 0,0518 | 93,93% |
| Q4_K_S | 15,63 GB | 0,0566 | 93,55% |
| IQ4_XS | 15,35 GB | 0,0611 | 92,42% |
| Q3_K_M | 13,55 GB | 0,1333 | 89,36% |
| IQ3_M | 12,82 GB | 0,1393 | 88,59% |
| Q2_K | 11,10 GB | 0,2348 | 84,86% |

## Requisitos de hardware

- VRAM estimada: entre 11,1 GB (Q2_K) y 28,6 GB (Q8_0) solo para los pesos; hay que sumar el proyector visual mmproj (931 MB) y la memoria de la cache KV, que crece con el contexto.
- GPU recomendadas segun el autor: RTX 4090 o RTX 3090 (24 GB) con Q4_K_M y 32K de contexto; RTX 5090 (32 GB) con Q6_K y 64K; RTX 6000 Ada o dos GPU de 24 GB (48 GB) con Q8_0 y 128K; H100 (80 GB), RTX PRO 6000 Blackwell (96 GB) o B200 (192 GB) con Q8_0 y 256K.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M, y en RTX 5090 con Q6_K. Las variantes IQ3_M y Q2_K (12,8 y 11,1 GB) permiten GPUs de 16 GB o menos, a costa de una fidelidad notablemente menor (88,59% y 84,86% de top-1).
- Memoria unificada: el autor valida DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y Mac Studio M5 Ultra (256-512 GB) con Q8_0 y contexto de 256K.
- Opciones de despliegue: llama.cpp (llama-server y llama-cli), con el build e4b620af1 o posterior; requiere `--jinja` para la plantilla de chat y `--mmproj` para entrada de imagen.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Clairic GGUF (Xylolabs) | ~27B | hasta 256K (segun hardware) | Si (image-text-to-text) | Apache 2.0 | GGUF |
| Cloudflare/clairic (base) | ~27B | no disponible | Si | Apache 2.0 | safetensors |
| Qwen/Qwen3.8-27B (modelo de partida) | ~27B | no disponible | no disponible | no disponible | safetensors |

La comparacion con otras alternativas de la misma categoria (modelos de extraccion estructurada multimodal de ~27B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cabeza de extraccion tipada de Cloudflare y el bloque de prediccion multi-token del checkpoint original no estan incluidos en estos archivos GGUF, por lo que el comportamiento puede diferir del modelo base en tareas que dependian de esas componentes.
- Las cuantizaciones bajas degradan la fidelidad de forma marcada: Q2_K cae a 84,86% de top-1 y Q3_K_M a 89,36%, frente al 98,25% de Q8_0. Para extraccion estructurada en produccion conviene evitar Q2_K e IQ3_M.
- Las metricas de KL y top-1 se midieron sobre texto mixto; no hay datos equivalentes para entradas de imagen, de modo que el impacto de la cuantizacion en el pipeline multimodal es desconocido.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion especifico, idiomas soportados ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el aviso del autor indica que solo se han convertido y cuantizado los pesos; conviene verificar las condiciones del modelo base Cloudflare/clairic antes de un despliegue en produccion.
- El contexto maximo depende del hardware y de la cuantizacion elegida; la cifra de 256K solo se valida en configuraciones de 80 GB o mas de memoria.
- Requiere un build concreto de llama.cpp (e4b620af1 o posterior); versiones anteriores pueden no cargar correctamente el proyector multimodal o la plantilla de chat.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/clairic-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clairic
- Modelo de partida: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia: https://huggingface.co/Xylolabs/clairic-GGUF/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
