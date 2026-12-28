# Xylolabs/Qwen3-VL-4B-Instruct-GGUF

## Resumen

Xylolabs/Qwen3-VL-4B-Instruct-GGUF es una coleccion de cuantizaciones GGUF calibradas con imatrix del modelo multimodal Qwen/Qwen3-VL-4B-Instruct, publicada por Xylolabs para su uso con llama.cpp. El modelo subyacente es un modelo de vision-lenguaje de aproximadamente 4.022 millones de parametros (segun los metadatos del Hub) que procesa entradas de imagen y texto y genera texto, con licencia Apache 2.0.

La relevancia de esta publicacion radica en que ofrece 18 variantes de cuantizacion, desde IQ1_S (1.06 GB) hasta Q8_0 (4.28 GB), con metricas de fidelidad publicadas frente a la referencia BF16 en WikiText-2 y en prosa no vista (divergencia KL y acuerdo top-1). Esto permite desplegar un modelo multimodal de 4B en hardware de consumo, incluidos equipos con 12 GB de VRAM para la variante Q8_0 con contexto de 32K.

El repositorio incluye tambien ficheros de proyeccion multimodal (mmproj) en Q8_0 y BF16, necesarios para el procesamiento de imagenes con llama-mtmd-cli. Con 34.776 descargas registradas, es una de las distribuciones GGUF mas utilizadas de la familia Qwen3-VL-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-VL-4B-Instruct; cuantizacion GGUF para llama.cpp) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (la model card indica que Q8_0 cabe en una GPU de 12 GB con contexto de 32K) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyeccion multimodal mmproj en Q8_0 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con ficheros mmproj separados para entrada multimodal |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base en la documentacion proporcionada. Los metadatos indican que Qwen/Qwen3-VL-4B-Instruct es un modelo de pipeline image-text-to-text, es decir, un modelo de vision-lenguaje que acepta imagenes y texto como entrada. La cuantizacion se ha realizado sobre el checkpoint `ebb281ec` del modelo base, con calibracion mediante imatrix, una tecnica que usa estadisticas de activacion por capa para minimizar el error de cuantizacion en formatos de baja precision (especialmente en la familia IQ).

No consta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas del modelo base en la informacion disponible. La model card si documenta el proceso de cuantizacion y publica metricas de fidelidad (divergencia KL media y acuerdo top-1 frente a la referencia BF16 GGUF) sobre WikiText-2 y prosa no vista para cada variante, lo que permite elegir el compromiso tamano-fidelidad de forma cuantitativa.

## Capacidades

- Generacion de texto e interaccion conversacional (etiqueta conversational en los metadatos).
- Procesamiento de entradas de imagen y texto (pipeline image-text-to-text), mediante los ficheros mmproj con llama-mtmd-cli.
- Cuantizacion apta para CPU y GPU via llama.cpp, con 18 variantes de precision.
- Compatibilidad con endpoints (etiqueta endpoints_compatible en el Hub).
- No se documentan en la informacion proporcionada capacidades de tool calling, agentes, razonamiento multi-paso, modo thinking ni soporte de audio.
- Cobertura multilingue: no disponible.

## Casos de uso

- Descripcion y etiquetado automatico de imagenes en local: con la variante Q4_K_M (2.50 GB) y su mmproj correspondiente, un equipo de escritorio puede clasificar y describir lotes de imagenes sin conexion a servicios externos, manteniendo el 92,32% de acuerdo top-1 frente a la referencia BF16 en prosa no vista.
- Prototipado multimodal en portatiles: las variantes IQ3_XXS (1.67 GB) o IQ3_S (1.90 GB) permiten ejecutar un modelo de vision-lenguaje en CPU o GPU integrada para pruebas de concepto y demos, con un acuerdo top-1 de 80,12% y 85,91% respectivamente en prosa no vista.
- Asistentes de accesibilidad: transcripcion y descripcion de contenido visual para usuarios con discapacidad visual en aplicaciones de escritorio que ya integren llama.cpp, sin depender de APIs en la nube.
- Analisis de capturas de pantalla y documentos escaneados: extraccion de informacion textual de imagenes con un modelo de 4B ejecutable en una GPU de consumo, util en pipelines de digitalizacion de bajo coste.
- Despliegue en entornos con requisitos de privacidad: ejecucion completamente local de un modelo multimodal con licencia Apache 2.0, adecuado para sectores que no pueden enviar imagenes a servicios externos.
- Evaluacion de cuantizaciones en investigacion: el propio repositorio funciona como banco de pruebas para medir el impacto de la cuantizacion GGUF en tareas de vision-lenguaje, gracias a las tablas de KL y top-1 publicadas por variante.
- Servicio de chat multimodal embebido: la variante Q8_0 (4.28 GB) cabe en una GPU de 12 GB con contexto de 32K, lo que permite servir conversaciones con imagenes en entornos de produccion pequeños con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si publica metricas de fidelidad de cuantizacion frente a la referencia BF16 GGUF:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 1.06 GB | 2.790621 | 30.01% | 3.201127 | 21.18% |
| IQ1_M | 1.13 GB | 1.837741 | 42.93% | 2.014792 | 38.32% |
| IQ2_XXS | 1.25 GB | 0.991356 | 59.08% | 1.138719 | 55.83% |
| IQ2_XS | 1.35 GB | 0.581805 | 68.42% | 0.639814 | 66.99% |
| IQ2_S | 1.42 GB | 0.491058 | 70.79% | 0.539476 | 69.16% |
| IQ2_M | 1.51 GB | 0.362293 | 74.77% | 0.414050 | 72.99% |
| Q2_K | 1.67 GB | 0.336552 | 76.05% | 0.353277 | 75.66% |
| IQ3_XXS | 1.67 GB | 0.223205 | 79.95% | 0.230852 | 80.12% |
| IQ3_S | 1.90 GB | 0.116309 | 85.41% | 0.115448 | 85.91% |
| IQ3_M | 1.96 GB | 0.113538 | 85.72% | 0.107317 | 85.93% |
| Q3_K_M | 2.08 GB | 0.109679 | 86.50% | 0.107540 | 86.75% |
| IQ4_XS | 2.27 GB | 0.040277 | 91.82% | 0.036905 | 91.78% |
| IQ4_NL | 2.38 GB | 0.037630 | 91.76% | 0.036000 | 91.61% |
| Q4_K_S | 2.38 GB | 0.037197 | 91.94% | 0.037601 | 91.64% |
| Q4_K_M | 2.50 GB | 0.034793 | 92.48% | 0.031710 | 92.32% |
| Q5_K_M | 2.89 GB | 0.014166 | 95.50% | 0.012058 | 95.50% |
| Q6_K | 3.31 GB | 0.005376 | 96.76% | 0.005425 | 96.53% |
| Q8_0 | 4.28 GB | 0.001742 | 98.22% | 0.001975 | 98.19% |

La model card recomienda IQ3_XXS (1.67 GB) frente a Q2_K (mismo tamano, KL de 0,223 frente a 0,337 y top-1 de 80,12% frente a 75,66% en held-out).

## Requisitos de hardware

- VRAM estimada: de aproximadamente 1,1 GB (IQ1_M) a 4,3 GB (Q8_0) solo para los pesos; la proyeccion multimodal (mmproj) anade un coste adicional no cuantificado en la informacion disponible.
- La model card indica que Q8_0 cabe en una GPU de 12 GB con contexto de 32K.
- Con Q4_K_M (2.50 GB) el modelo cabe en GPUs de consumo de gama media con 6-8 GB de VRAM; las variantes Q2/IQ2-IQ3 pueden ejecutarse en GPU integrada o incluso en CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-mtmd-cli para multimodal), con carga directa desde el Hub mediante `llama-cli -hf Xylolabs/Qwen3-VL-4B-Instruct-GGUF:Q4_K_M`.
- Otros runtimes GGUF (Ollama, LM Studio, etc.) no se mencionan en la model card; la compatibilidad con endpoints esta indicada en los metadatos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Notas |
|---|---|---|---|---|
| Xylolabs/Qwen3-VL-4B-Instruct-GGUF | 4.022 millones | GGUF, 18 cuantizaciones | Apache 2.0 | Distribucion cuantizada del modelo base |
| Qwen/Qwen3-VL-4B-Instruct | 4.022 millones (mismo modelo base) | safetensors (upstream) | Apache 2.0 | Modelo original, requerira cuantizacion propia para llama.cpp |
| Otras distribuciones GGUF de Qwen3-VL-4B | 4.022 millones | GGUF | Apache 2.0 | No disponibles en la informacion proporcionada; esta publicacion aporta metricas de fidelidad por variante |

No se dispone en la informacion proporcionada de datos sobre modelos alternativos de otros fabricantes con los que comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no disponible; al ser un modelo multimodal de 4B, conviene validar las respuestas en tareas criticas.
- Las cuantizaciones agresivas (IQ1_S, IQ1_M) presentan una fidelidad muy baja frente a la referencia: 21,18% y 38,32% de acuerdo top-1 en prosa no vista, y no son recomendables para uso en produccion.
- La model card no documenta el proceso de cuantizacion de mmproj ni metricas especificas de tareas de vision; el impacto de la cuantizacion en el rendimiento multimodal debe verificarse por el usuario.
- No se especifican los idiomas soportados; el comportamiento multilingue no esta garantizado por la documentacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero debe revisarse el fichero LICENSE y NOTICE del repositorio, que la model card menciona expresamente.
- El contexto de 32K esta indicado para Q8_0 en una GPU de 12 GB; para otras cuantizaciones o hardware no se documenta la longitud maxima de contexto.
- No consta soporte verificado de tool calling ni agentes en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Guia de ejecucion en el Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3-vl-4b-instruct-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-GGUF/blob/main/LICENSE
- Aviso legal: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-GGUF/blob/main/NOTICE
