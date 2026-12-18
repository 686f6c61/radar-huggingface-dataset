# Xylolabs/gemma-4-E2B-it-GGUF

## Resumen

Xylolabs/gemma-4-E2B-it-GGUF es una coleccion de pesos cuantizados en formato GGUF del modelo google/gemma-4-E2B-it, publicada por Xylolabs para su uso con llama.cpp y sus derivados (llama-server, llama-mtmd-cli). El objetivo es ofrecer una version ligera y ejecutable en hardware de consumo, manteniendo la fidelidad respecto al modelo original en BF16 medida en divergencia KL y acuerdo top-1. Los pesos completos del modelo base suman 4.647.450.147 parametros segun los metadatos del Hub, y el repositorio ocupa 50,7 GB en total (con todas las variantes de cuantizacion y ficheros auxiliares).

La ficha se centra en las variantes cuantizadas de texto; las torres de vision y audio se omiten en los pesos GGUF principales y se distribuyen como ficheros mmproj separados para uso multimodal con llama-mtmd-cli. El modelo esta etiquetado como text-generation, conversacional y compatible con endpoints, con licencia Apache 2.0 y soporte de ingles y coreano. La relevancia actual del repo radica en que permite desplegar un modelo de 4,6B parametros en GPU de 24 GB o en Mac con Apple Silicon con contextos de hasta 128K, usando cuantizaciones que van de 2,3 GB (Q2_K) a 4,4 GB (Q6_K).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/gemma-4-E2B-it; pesos GGUF para llama.cpp) |
| Parametros totales | 4.647.450.147 (metadatos Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 128K segun la model card (ejemplo de ejecucion con -c 8192) |
| Tipos de cuantizacion | Q2_K, IQ3_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K; mmproj en BF16 y Q8_0 |
| Idiomas soportados | ingles (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base google/gemma-4-E2B-it (tipo de transformer, atencion, datos de entrenamiento, numero de tokens, uso de RLHF/DPO o innovaciones como decodificacion especulativa). Lo que si se documenta es el proceso de cuantizacion: Xylolabs convirtio los pesos originales a GGUF y genero variantes cuantizadas con imatrix (fichero gemma-4-E2B-it.imatrix de 5,66 MB) para mejorar la fidelidad de las cuantizaciones bajas. Las torres de vision y audio del modelo base se omiten en los GGUF de texto y se ofrecen como ficheros mmproj independientes (BF16 y Q8_0) para su uso con llama-mtmd-cli.

La model card reporta metricas de fidelidad frente a BF16 en tres conjuntos: WikiText-2, conversaciones retenidas con la plantilla de chat del modelo y un conjunto held-out. Se advierte que en algunos ficheros (marcados con †) el texto de calibracion comparte fraseo con el texto de test de chat (aproximadamente el 2% de sus ventanas de 48 caracteres), por lo que su KL de chat resulta artificialmente baja y conviene compararlos en WikiText-2 y held-out.

## Capacidades

- Generacion de texto conversacional con plantilla de chat (soporte de --jinja en llama.cpp).
- Modo thinking opcional: la model card indica que se puede desactivar pasando --chat-template-kwargs '{"enable_thinking":false}' para responder directamente.
- Capacidades multimodales mediante ficheros mmproj separados (vision y audio) con llama-mtmd-cli.
- Compatible con endpoints (tag endpoints_compatible).
- Soporte multilingue limitado a ingles y coreano segun los metadatos.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes o razonamiento multi-paso.

## Casos de uso

- Asistente conversacional local en estacion de trabajo: con Q4_K_M (3,1 GB) o Q5_K_M (3,4 GB) el modelo cabe en GPU de 24 GB o en Mac con Apple Silicon y permite conversaciones multi-turno con contexto configurable (hasta 128K segun la model card), lo que resulta adecuado para entornos sin conexion o con requisitos de privacidad.
- Despliegue en servidor de inferencia ligero: llama-server acepta los mismos flags que llama-cli (--jinja, -c, -ngl, --chat-template-kwargs), por lo que puede exponerse como API compatible con endpoints para aplicaciones internas de generacion de texto.
- Procesamiento multimodal en local: combinando el GGUF de texto con mmproj-gemma-4-E2B-it-Q8_0.gguf en llama-mtmd-cli se pueden procesar entradas de imagen o audio junto con texto, util para transcripcion asistida o descripcion de imagenes en equipos de consumo.
- Prototipado rapido de aplicaciones de chat en coreano e ingles: al estar etiquetado para en y ko, sirve para validar flujos conversacionales en esos dos idiomas antes de escalar a modelos mayores.
- Evaluacion comparativa de cuantizaciones: el repo incluye graficas y tablas de KL y top-1 frente a BF16, lo que permite elegir la cuantizacion optima segun presupuesto de memoria y tolerancia a perdida de calidad (por ejemplo, Q4_K_M con top-1 del 94,147% en WikiText-2 frente a Q6_K con 96,76%).
- Integracion en pipelines de generacion de texto con llama.cpp: al ser formato GGUF estandar y requerir llama.cpp b12531 o posterior, se puede incrustar en herramientas CLI, scripts o servicios que ya usen la libreria llama.cpp sin dependencias adicionales de Python.
- Modo respuesta directa sin razonamiento visible: desactivando enable_thinking se obtienen respuestas inmediatas, adecuado para tareas de resumen o clasificacion donde no se necesita cadena de pensamiento.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de las cuantizaciones frente a BF16 (no benchmarks de tareas como MMLU o HumanEval). Se reproducen a continuacion:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL (held-out chat) | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q2_K | 2,325 GB | 0,110754 | 87,946% | 0,086295 † | 91,814% | 0,112531 | 89,471% |
| IQ3_M | 2,373 GB | 0,099355 | 88,196% | 0,076995 † | 92,255% | 0,099136 | 90,275% |
| IQ4_XS | 2,983 GB | 0,033687 | 93,103% | 0,024051 † | 95,608% | 0,029111 | 94,657% |
| Q4_K_S | 3,044 GB | 0,029542 | 93,706% | 0,019518 † | 96,284% | 0,024407 | 95,118% |
| Q4_K_M | 3,107 GB | 0,025646 | 94,147% | 0,016835 † | 96,225% | 0,020722 | 95,569% |
| Q5_K_M | 3,356 GB | 0,014401 | 95,515% | 0,011227 † | 97,118% | 0,013787 | 96,382% |
| Q6_K | 4,384 GB | 0,008152 | 96,76% | 0,005417 † | 98,049% | 0,00721 | 97,422% |

† El texto de calibracion de estos ficheros comparte fraseo con el texto de test de chat (aproximadamente el 2% de sus ventanas de 48 caracteres), por lo que su KL de chat resulta baja; la model card recomienda compararlos en WikiText-2 y held-out. El repositorio incluye ademas un fichero BENCHMARKS.md con todos los ficheros y rivales, y dos graficas (accuracy-mean-kl-dark.png y accuracy-top1-dark.png).

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,3 GB (Q2_K) y 4,4 GB (Q6_K) solo para pesos; hay que sumar la cache KV, que crece con el contexto (la model card indica que cabe en GPU de 24 GB o superior y en Mac con Apple Silicon hasta 128K de contexto usando Q6_K de 4,4 GB).
- GPU recomendadas: la model card menciona GPU de 24 GB o mas (por ejemplo, RTX 4090, A100, H100) y Apple Silicon Macs; no se detallan modelos concretos.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas segun la model card; para tarjetas de 8-16 GB no hay datos explicitos en la informacion disponible.
- Opciones de despliegue: llama.cpp (release b12531 o posterior), llama-cli, llama-server y llama-mtmd-cli para multimodal; el repo tambien esta etiquetado como endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Ejemplo de ejecucion de la model card: llama-cli -m gemma-4-E2B-it-Q4_K_M.gguf --jinja -c 8192 -ngl 99.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada; el repositorio menciona un fichero BENCHMARKS.md con "rivales", pero su contenido no se incluye. Como referencia estructural, la unica comparacion disponible es entre cuantizaciones del mismo modelo (ver tabla de benchmarks): Q4_K_M ofrece un equilibrio entre tamano (3,107 GB) y fidelidad (94,147% top-1 en WikiText-2, 95,569% en held-out), mientras que Q6_K maximiza fidelidad (96,76% y 97,422%) a costa de 4,384 GB.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al ser una cuantizacion de google/gemma-4-E2B-it, hereda los sesgos del modelo base, que no se detallan aqui.
- Riesgo de alucinacion: no se reporta una evaluacion especifica; como modelo generativo de 4,6B parametros es esperable que alucine en tareas abiertas, aunque no hay datos en la informacion proporcionada.
- Limitaciones de contexto o idioma: solo se declaran ingles y coreano; no hay soporte declarado de castellano. El contexto maximo reportado es 128K, pero el ejemplo de ejecucion usa 8192.
- Restricciones de licencia: Apache 2.0, con el fichero LICENSE incluido en el repo; permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- Caveat de cuantizacion: las metricas de chat KL marcadas con † estan sesgadas a la baja por solapamiento entre calibracion y test; la propia model card recomienda no usarlas como unica referencia.
- Dependencia de version: requiere llama.cpp b12531 o posterior; versiones anteriores pueden no soportar el modelo o los flags indicados.
- Multimodalidad separada: los GGUF principales omiten las torres de vision y audio; para entrada multimodal hay que descargar y pasar los ficheros mmproj (BF16 o Q8_0) con llama-mtmd-cli.
- Repositorio de gran tamano: 50,7 GB en total, lo que puede complicar la descarga completa; conviene descargar solo la cuantizacion y los ficheros auxiliares necesarios.
- No se documentan capacidades de tool calling ni de agentes; no asumirlas en produccion sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de benchmarks del repo: ./BENCHMARKS.md (relativo al repositorio de Hugging Face)
- Graficas de precision: ./accuracy-mean-kl-dark.png y ./accuracy-top1-dark.png (relativas al repositorio de Hugging Face)
- Fichero imatrix: gemma-4-E2B-it.imatrix (5,66 MB, en el repositorio)
