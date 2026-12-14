# Xylolabs/clairic-GGUF

## Resumen

Clairic GGUF es la version cuantizada en formato GGUF de Cloudflare/clairic, un modelo multimodal de 27B parametros (26.895.998.464 pesos segun los metadatos del Hub) afinado a partir de Qwen/Qwen3.8-27B para tareas de extraccion estructurada de informacion. La conversion y cuantizacion la firma Xylolabs, que publica el modelo bajo licencia Apache 2.0 y lo orienta al ecosistema llama.cpp, incluyendo el codificador visual necesario para la entrada de imagenes.

El modelo resuelve el problema de obtener salidas JSON que respeten un esquema predefinido a partir de documentos, imagenes y texto, un caso de uso habitual en pipelines de extraccion de datos, procesamiento de facturas o digitalizacion de formularios. Frente al checkpoint original, estas cuantizaciones omiten la cabeza de extraccion tipada de Cloudflare y el bloque de prediccion multi-token no utilizado, de modo que el modelo resultante se apoya en el formato GGUF y en el esquema JSON pasado en la peticion para forzar la estructura de salida.

Es relevante ahora porque permite ejecutar un modelo multimodal de 27B en hardware de consumo: el quant Q4_K_M ocupa 16,8 GB y funciona en una RTX 4090 o RTX 3090 con 24 GB de VRAM y 32K de contexto, mientras que el Q8_0 (28,6 GB) se desplega en una unica H100 con hasta 256K de contexto. El repositorio acumula 14.727 descargas, lo que indica una adopcion notable pese a tener un solo like.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), fine-tune de Qwen/Qwen3.8-27B; sin cabeza de extraccion tipada ni bloque de prediccion multi-token en estos ficheros |
| Parametros totales | 26.895.998.464 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 256K segun hardware (32K en 24 GB, 64K en 32 GB, 128K en 48 GB, 256K en 80 GB o mas) |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyector visual en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con fichero mmproj separado para vision |

## Arquitectura y entrenamiento

El modelo base es Cloudflare/clairic, un fine-tune de Qwen/Qwen3.8-27B especializado en extraccion estructurada, con una cabeza de extraccion tipada propia de Cloudflare que no se conserva en estas cuantizaciones. La arquitectura subyacente es un transformer multimodal con codificador visual, empaquetado en llama.cpp como un fichero de pesos principal mas un proyector `mmproj-clairic-BF16.gguf` de 931,15 MB que habilita la entrada de imagenes.

Las cuantizaciones se han generado con una matriz de importancia (`clairic.imatrix.gguf`, 23,38 MB), lo que mejora la fidelidad de los quants bajos. El autor publica metricas de divergencia KL y acuerdo top-1 frente a inferencia en f32 sobre pesos BF16 con texto mixto: el Q8_0 alcanza KL 0,0100 y 98,25% de top-1, el Q4_K_M baja a KL 0,0518 y 93,93%, y el Q2_K cae a KL 0,2348 y 84,86%. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El modelo soporta un modo de razonamiento controlable mediante `enable_thinking`, que el ejemplo de ejecucion desactiva.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen3.8-27B.
- Entrada de imagenes y texto (pipeline image-text-to-text) mediante el proyector visual BF16.
- Extraccion de informacion estructurada con salida JSON que sigue un esquema proporcionado en la peticion (`response_format` con `json_schema` en llama-server o `--json-schema` en llama-cli).
- Soporte de plantillas de chat Jinja (`--jinja`) y control del modo de razonamiento con `enable_thinking`.
- Capacidades conversacionales multi-turno.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y de agentes multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de datos de facturas y albaranes: el modelo recibe la imagen del documento junto con un esquema JSON de campos (importe, fecha, CIF, lineas de detalle) y devuelve la estructura forzada por `json_schema`, lo que elimina el parseo posterior y encaja en un pipeline de contabilidad automatizada.
- Digitalizacion de formularios escaneados: con el proyector visual y 32K de contexto en una RTX 4090, se pueden procesar lotes de formularios y mapear cada campo a un esquema fijo para su carga en base de datos.
- Procesamiento de documentos contractuales largos: el Q8_0 desplegado en una H100 o en un Mac Studio con memoria unificada permite ventanas de hasta 256K tokens, suficientes para contratos completos con anexos, extrayendo clausulas y partes implicadas en JSON.
- Enriquecimiento de catalogo de productos: a partir de imagenes y fichas tecnicas se extraen atributos normalizados (material, dimensiones, compatibilidad) siguiendo un esquema comun para alimentar un buscador facetado.
- Extraccion de entidades en textos regulatorios o cientificos: el modelo puede devolver listas tipadas de entidades y relaciones con un esquema predefinido, integrable en un pipeline de ingestion documental.
- Despliegue en local para sectores con requisitos de privacidad: al ejecutarse con llama.cpp en hardware propio (RTX 3090, DGX Spark, Mac Studio), los documentos sensibles no salen de la infraestructura del cliente, algo critico en banca, seguros o sanidad.
- Prototipado rapido de APIs de extraccion: llama-server expone un endpoint compatible con OpenAI, lo que permite sustituir un servicio en la nube por este modelo sin reescribir el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo publica metricas de fidelidad de cuantizacion frente a la inferencia en f32:

| Quant | Tamano | KL media (texto mixto) | Top-1 |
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

- VRAM estimada: desde 11,1 GB (Q2_K) hasta 28,6 GB (Q8_0) solo para los pesos; hay que sumar el proyector visual de 931 MB y el espacio para la cache KV segun contexto.
- RTX 4090 o RTX 3090 (24 GB): Q4_K_M con 32K de contexto.
- RTX 5090 (32 GB): Q6_K con 64K de contexto.
- RTX 6000 Ada o dos GPU de 24 GB (48 GB): Q8_0 con 128K de contexto.
- H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), Mac Studio M5 Max (128 GB), B200 (192 GB), Mac Studio M5 Ultra (256 y 512 GB), B300 (288 GB): Q8_0 con 256K de contexto.
- Cabe en GPU de consumo: si, en RTX 3090, 4090 y 5090 con los quants Q4 y Q6.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli) con build e4b620af1 o posterior; requiere `--jinja`, `-ngl 99` y el fichero `--mmproj` para vision.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Clairic GGUF (este) | 26,9B | hasta 256K segun hardware | GGUF + mmproj | Apache 2.0 | Multimodal, extraccion estructurada con JSON schema |
| Cloudflare/clairic (original) | 26,9B | no disponible | safetensors (presumible) | Apache 2.0 | Incluye cabeza de extraccion tipada y bloque de prediccion multi-token |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | no disponible | no disponible | Modelo generalista del que deriva el fine-tune |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Al omitirse la cabeza de extraccion tipada de Cloudflare, la garantia de estructura depende del esquema JSON pasado en la peticion y del motor llama.cpp; no equivale al comportamiento del checkpoint original.
- El bloque de prediccion multi-token no esta incluido, por lo que no se puede aprovechar esa optimizacion de decodificacion.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en extraccion de campos ausentes en el documento; conviene validar la salida contra el esquema y aplicar reglas de negocio.
- Los quants por debajo de Q4_K_M degradan notablemente la fidelidad (Q3_K_M baja a 89,36% de top-1 y Q2_K a 84,86%), lo que puede afectar a la precision de la extraccion.
- No se especifican los idiomas soportados; el rendimiento en castellano no esta documentado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero LICENSE del repositorio y las condiciones del modelo base Qwen.
- Requiere una build concreta de llama.cpp (e4b620af1 o posterior); versiones anteriores pueden fallar con la plantilla de chat o el proyector visual.
- El repositorio ocupa 156,9 GB y contiene todos los quants; descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/clairic-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clairic
- Modelo del que deriva el fine-tune: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de Xylolabs (herramientas de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
- Graficas de KL: https://huggingface.co/Xylolabs/clairic-GGUF/resolve/main/kl-dark.png
- Graficas de top-1: https://huggingface.co/Xylolabs/clairic-GGUF/resolve/main/top1-dark.png
