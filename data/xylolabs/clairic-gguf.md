# Xylolabs/clairic-GGUF

## Resumen

Clairic GGUF es la distribucion cuantizada en formato GGUF de Cloudflare/clairic, un modelo multimodal de 26.900 millones de parametros (27B) afinado a partir de Qwen/Qwen3.8-27B y especializado en extraccion estructurada de informacion a partir de texto e imagenes. Lo publica Xylolabs, que ha convertido los pesos originales a GGUF y los ha cuantizado en nueve variantes (de Q2_K a Q8_0) para su uso con llama.cpp, incluyendo el codificador de vision en un fichero mmproj separado.

El modelo resuelve el problema de convertir entradas no estructuradas (documentos, formularios, imagenes con texto) en salidas JSON que cumplen un esquema predefinido, con soporte de `response_format` con `json_schema` en llama-server y `--json-schema` en llama-cli. Es relevante porque permite desplegar un modelo de 27B con vision y salida estructurada en hardware de consumo o en una unica GPU de 24-48 GB, algo que las alternativas propietarias de extraccion documental no ofrecen con licencia Apache 2.0.

La cuantizacion Q4_K_M ocupa 16,78 GB y mantiene un 93,93% de acuerdo top-1 con la inferencia en f32 sobre los pesos BF16, lo que la convierte en la opcion de referencia para GPUs de 24 GB con 32K de contexto. El repositorio completo ocupa 156,9 GB y acumula 15.776 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen/Qwen3.8-27B), con codificador de vision en mmproj separado |
| Parametros totales | 26.895.998.464 (27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K con Q4_K_M en 24 GB; 64K con Q6_K en 32 GB; 128K con Q8_0 en 48 GB |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M, Q2_K; mmproj en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); mmproj-clairic-BF16.gguf para vision; sidecar clairic.imatrix.gguf (23,38 MB) |

## Arquitectura y entrenamiento

El modelo base es Cloudflare/clairic, un fine-tune de Qwen/Qwen3.8-27B orientado a extraccion estructurada. La arquitectura subyacente es un transformer denso de 27B con capacidad multimodal (image-text-to-text), donde el codificador de vision se distribuye como fichero mmproj independiente en el ecosistema GGUF. Los pesos originales de Cloudflare incluian una cabeza de extraccion tipada y un bloque de prediccion multi-token que no estan presentes en estos ficheros GGUF: la conversion conserva el modelo de lenguaje y el codificador de vision, pero no esos componentes adicionales.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el fine-tune de Cloudflare. La model card de esta distribucion no documenta innovaciones tecnicas adicionales mas alla de la propia cuantizacion: se ha generado un fichero imatrix (clairic.imatrix.gguf) para guiar la cuantizacion, y se recomienda llama.cpp e4b620af1 o posterior. El modelo soporta modo thinking mediante el parametro `enable_thinking` en la plantilla de chat, que la model card ejemplifica desactivado.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Extraccion estructurada de informacion: salida JSON conforme a un esquema pasado en la peticion (`response_format` con `json_schema` en llama-server, `--json-schema` en llama-cli).
- Entrada multimodal image-text-to-text: procesamiento de imagenes mediante el fichero mmproj (BF16) para tareas de extraccion sobre documentos escaneados, formularios o capturas.
- Modo thinking configurable a traves de la plantilla de chat (`enable_thinking`), con etiquetas think.
- Soporte de plantilla Jinja (`--jinja`) para chat templates.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling y soporte de agentes: no documentados explicitamente en la model card; el soporte de salida estructurada con JSON schema es la via principal de integracion con pipelines.

## Casos de uso

- Extraccion de campos de facturas y recibos: el modelo recibe la imagen del documento y un JSON schema con los campos a poblar (fecha, emisor, base imponible, IVA, total) y devuelve JSON valido via `response_format`, eliminando el parseo posterior.
- Digitalizacion de formularios en papel: con el mmproj de vision y 32K de contexto en Q4_K_M, se pueden procesar formularios escaneados de varias paginas en una sola pasada y mapear cada campo a un esquema fijo.
- Procesamiento de contratos y documentos legales: la ventana de 128K con Q8_0 en 48 GB permite extraer clausulas, partes y fechas de documentos largos manteniendo coherencia entre secciones.
- Enriquecimiento de datos tabulares desde texto libre: pasar descripciones de producto o resenas a un esquema JSON con atributos normalizados (categoria, precio, marca, valoracion) para alimentar una base de datos.
- Clasificacion y routing con salida tipada: usar JSON schema con un campo enum para clasificar tickets de soporte o correos por departamento y prioridad, con salida directamente consumible por un orquestador.
- Extraccion de entidades en pipelines de informacion financiera: convertir informes o extractos en registros estructurados con importes, fechas y contrapartes, aprovechando la cuantizacion Q6_K en 32 GB para volumen alto con 64K de contexto.
- Integracion en flujos de agentes con llama-server: exponer el modelo como endpoint compatible y forzar respuestas JSON en cada paso de un pipeline multi-etapa de extraccion y validacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de fidelidad de la cuantizacion: KL medio y acuerdo top-1 frente a inferencia en f32 sobre pesos BF16, medidos en texto mixto.

| Cuantizacion | Tamano | KL medio (texto mixto) | Top-1 |
|---|---:|---:|---:|
| Xylolabs Q8_0 | 28,62 GB | 0,0100 | 98,25% |
| Xylolabs Q6_K | 22,11 GB | 0,0161 | 97,35% |
| Xylolabs Q5_K_M | 19,36 GB | 0,0237 | 95,97% |
| Xylolabs Q4_K_M | 16,78 GB | 0,0518 | 93,93% |
| Xylolabs Q4_K_S | 15,63 GB | 0,0566 | 93,55% |
| Xylolabs IQ4_XS | 15,35 GB | 0,0611 | 92,42% |
| Xylolabs Q3_K_M | 13,55 GB | 0,1333 | 89,36% |
| Xylolabs IQ3_M | 12,82 GB | 0,1393 | 88,59% |
| Xylolabs Q2_K | 11,10 GB | 0,2348 | 84,86% |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 11,10 GB (Q2_K) y 28,62 GB (Q8_0) solo para pesos; hay que anadir el KV cache segun contexto y el mmproj de vision en BF16.
- Recomendaciones de la model card por memoria: 24 GB con Q4_K_M (16,8 GB) y 32K de contexto; 32 GB con Q6_K (22,1 GB) y 64K; 48 GB con Q8_0 (28,6 GB) y 128K.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para las variantes Q8_0 y contextos largos; RTX 4090 (24 GB) o RTX 3090 para Q4_K_M con 32K.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M o inferiores; las variantes Q2_K e IQ3_M (11-13 GB) pueden caber en GPUs de 16 GB.
- Opciones de despliegue: llama.cpp (llama-server y llama-cli), con `--jinja` y `-ngl 99`; requiere llama.cpp e4b620af1 o posterior. No se mencionan otras opciones (vLLM, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. La unica referencia directa es el modelo base Cloudflare/clairic (27B, licencia Apache 2.0), del que esta distribucion es una conversion cuantizada; el modelo original incluye la cabeza de extraccion tipada y el bloque de prediccion multi-token que no aparecen en los GGUF.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/clairic-GGUF | 27B | 32K-128K segun cuantizacion | Apache 2.0 | GGUF | Cuantizaciones Q2_K a Q8_0 con mmproj BF16 |
| Cloudflare/clairic | 27B | no disponible | Apache 2.0 | no disponible | Modelo base; incluye cabeza de extraccion tipada y bloque MTP |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- La cabeza de extraccion tipada de Cloudflare y el bloque de prediccion multi-token no estan en estos ficheros: la extraccion estructurada depende del JSON schema pasado en la peticion, no de componentes internos del checkpoint original.
- Las cuantizaciones bajas degradan notablemente la fidelidad: Q2_K cae al 84,86% de acuerdo top-1 y Q3_K_M/IQ3_M al 88-89%, frente al 98,25% de Q8_0; no se recomiendan para extraccion sensible a errores.
- Riesgo de alucinacion en campos extraidos: al ser un modelo generativo con salida JSON, puede inventar valores ausentes en el documento si el esquema no lo impide; conviene validar con reglas o campos opcionales.
- Idiomas soportados no documentados: no hay garantia de rendimiento multilingue mas alla de lo que herede de Qwen/Qwen3.8-27B.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el fine-tune de Cloudflare pueden tener condiciones adicionales no detalladas en esta model card.
- Requiere llama.cpp e4b620af1 o posterior; versiones anteriores pueden no soportar correctamente la plantilla o el mmproj.
- El repo completo ocupa 156,9 GB; descargar solo la cuantizacion necesaria y el mmproj.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clairic-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clairic
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
