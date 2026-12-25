# Xylolabs/Qwen3-VL-4B-Instruct-GGUF

## Resumen

Qwen3-VL-4B-Instruct-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal Qwen/Qwen3-VL-4B-Instruct, publicada por Xylolabs para su ejecucion con llama.cpp. El modelo original lo desarrolla el equipo Qwen de Alibaba y combina comprension de texto e imagen con generacion conversacional en un modelo de aproximadamente 4.022 millones de parametros. Esta version traslada ese modelo a pesos cuantizados calibrados con imatrix, desde IQ1_S hasta Q8_0, para reducir de forma sustancial los requisitos de memoria.

El modelo resuelve la necesidad de desplegar un asistente multimodal de un tamano manejable en hardware local o de gama media. El paquete incluye cuantizaciones de solo texto y ficheros `mmproj` separados que permiten procesar imagenes con `llama-mtmd-cli`, de modo que un mismo repositorio cubre tanto el uso solo texto como la entrada multimodal. Con la cuantizacion Q8_0 (4,28 GB) y el proyector Q8_0 (0,45 GB), el modelo cabe en GPU de 8 GB o superiores y en Mac con Apple Silicon, segun la propia documentacion del autor.

El repositorio tiene 27.658 descargas registradas, estado actualizado el 24 de diciembre de 2026 y una licencia Apache-2.0 heredada del modelo base. La calibracion imatrix proporciona tablas de divergencia KL y coincidencia top-1 frente a la referencia BF16, lo que permite elegir el nivel de cuantizacion en funcion del compromiso entre tamano y fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal de la familia Qwen3-VL (vision-lenguaje); detalles internos de la arquitectura no disponibles en la informacion proporcionada |
| Parametros totales | 4.022.468.096 (4,02 mil millones, segun metadatos del Hub) |
| Parametros activos | No disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | Hasta 32K de contexto segun la seccion de hardware del autor (con Q8_0) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con ficheros `mmproj` en Q8_0 y BF16 para entrada multimodal |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-VL-4B-Instruct, un modelo de vision-lenguaje de 4.022 millones de parametros orientado a generacion de texto e interaccion conversacional con soporte de entrada visual. La informacion proporcionada no detalla la arquitectura interna (configuracion de capas, atencion, encoder visual) ni los datos de entrenamiento empleados para entrenar el modelo base; unicamente queda constancia de su identificador Qwen/Qwen3-VL-4B-Instruct y de su caracterizacion como modelo multimodal con pipeline de text-generation.

La aportacion tecnica de esta version es el proceso de cuantizacion. Xylolabs ha generado cuantizaciones GGUF calibradas con imatrix y evaluadas frente a la referencia BF16 GGUF sobre WikiText-2 y prosa reservada. Las tablas de divergencia KL y coincidencia top-1 muestran una degradacion progresiva y controlada: Q2_K mantiene un 76,05 % de coincidencia top-1 en WikiText-2 con 1,67 GB, Q4_K_M alcanza un 92,48 % con 2,50 GB y Q8_0 llega al 98,22 % con 4,28 GB. La cuantizacion minima IQ1_S ocupa 1,06 GB con un 30,01 % de coincidencia top-1. Tambien se publican proyectores multimodales `mmproj` en Q8_0 y BF16 para decodificacion de imagenes.

## Capacidades

- Generacion de texto conversacional en ingles, segun el modelo base Qwen3-VL-4B-Instruct (la informacion sobre idiomas especificos no esta disponible).
- Comprension de imagenes y entrada multimodal mediante los ficheros `mmproj` y el binario `llama-mtmd-cli`.
- Muestreo de contexto hasta 32K segun la documentacion del autor.
- Integracion con llama.cpp como backend de inferencia.
- Compatibilidad con endpoints de inferencia (etiqueta endpoints_compatible en el Hub).
- Ejecucion en agentes de codificacion mediante un flujo de inicio rapido documentado en la model card (prompt de "slowstart").
- No se confirma en la informacion disponible soporte de tool calling, function calling ni capacidades de audio.

## Casos de uso

- Despliegue local de un asistente multimodal en GPU de 8 GB: con `llama-cli -hf Xylolabs/Qwen3-VL-4B-Instruct-GGUF:Q4_K_M` o Q8_0 y `mmproj` en Q8_0 se obtiene un asistente que puede recibir imagenes y texto en equipos con Apple Silicon o GPUs de gama media, sin depender de servicios en la nube.
- Aplicaciones de escritorio con requisitos de privacidad: la inferencia local con llama.cpp permite ejecutar el modelo sobre datos sensibles (imagenes de documentos, capturas de pantalla) sin enviar informacion fuera del dispositivo.
- Procesamiento de documentos con imagenes en pipelines ligeros: combinando el modelo con `llama-mtmd-cli` se puede extraer informacion de capturas o imagenes en un servidor con una sola GPU de 8-10 GB.
- Integracion en un agente de codificacion: la model card propone un prompt de arranque para que un agente de programacion configure y ejecute el modelo en llama.cpp, lo que facilita entornos de desarrollo reproducibles.
- Prototipos de investigacion en cuantizacion: las tablas de divergencia KL y coincidencia top-1 permiten estudiar el efecto de distintas cuantizaciones GGUF sobre un modelo multimodal pequeno, usando WikiText-2 como referencia.
- Evaluacion comparativa de hardware: al publicar 18 niveles de cuantizacion entre 1,06 GB y 4,28 GB, el repositorio sirve para medir el rendimiento y la calidad obtenibles en distintos niveles de VRAM antes de decidir un despliegue de produccion.
- Demos educativas y experimentales de vision-lenguaje: el modelo cabe en un portatil con 8 GB de VRAM, por lo que se puede usar para ensenar conceptos de modelos multimodales y cuantizacion sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay datos de MMLU, HumanEval, GSM8K ni similares). El autor si publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 GGUF:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Prosa reservada KL | Prosa reservada top-1 |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 1,06 GB | 2,790621 | 30,01 % | 3,201127 | 21,18 % |
| IQ1_M | 1,13 GB | 1,837741 | 42,93 % | 2,014792 | 38,32 % |
| IQ2_XXS | 1,25 GB | 0,991356 | 59,08 % | 1,138719 | 55,83 % |
| IQ2_XS | 1,35 GB | 0,581805 | 68,42 % | 0,639814 | 66,99 % |
| IQ2_S | 1,42 GB | 0,491058 | 70,79 % | 0,539476 | 69,16 % |
| IQ2_M | 1,51 GB | 0,362293 | 74,77 % | 0,414050 | 72,99 % |
| Q2_K | 1,67 GB | 0,336552 | 76,05 % | 0,353277 | 75,66 % |
| IQ3_XXS | 1,67 GB | 0,223205 | 79,95 % | 0,230852 | 80,12 % |
| IQ3_S | 1,90 GB | 0,116309 | 85,41 % | 0,115448 | 85,91 % |
| IQ3_M | 1,96 GB | 0,113538 | 85,72 % | 0,107317 | 85,93 % |
| Q3_K_M | 2,08 GB | 0,109679 | 86,50 % | 0,107540 | 86,75 % |
| IQ4_XS | 2,27 GB | 0,040277 | 91,82 % | 0,036905 | 91,78 % |
| IQ4_NL | 2,38 GB | 0,037630 | 91,76 % | 0,036000 | 91,61 % |
| Q4_K_S | 2,38 GB | 0,037197 | 91,94 % | 0,037601 | 91,64 % |
| Q4_K_M | 2,50 GB | 0,034793 | 92,48 % | 0,031710 | 92,32 % |
| Q5_K_M | 2,89 GB | 0,014166 | 95,50 % | 0,012058 | 95,50 % |
| Q6_K | 3,31 GB | 0,005376 | 96,76 % | 0,005425 | 96,53 % |
| Q8_0 | 4,28 GB | 0,001742 | 98,22 % | 0,001975 | 98,19 % |

## Requisitos de hardware

- VRAM estimada para inferencia: entre aproximadamente 1,1 GB (IQ1_S) y 4,3 GB (Q8_0) solo para el modelo de texto; anadir unos 0,45 GB si se usa el proyector multimodal Q8_0. El contexto adicional consume memoria extra (hasta 32K de contexto en runtime).
- GPU recomendadas: modelos de 8 GB o superiores, segun la documentacion del autor; las cuantizaciones Q4_K_M y superiores son las mas equilibradas para calidad y tamano.
- Cabe en GPU de consumo: si, en GPU de 8 GB VRAM en adelante, y en Mac con Apple Silicon.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`) y, por compatibilidad GGUF, servidores basados en llama.cpp; el repositorio indica compatibilidad con endpoints. Otros frameworks como vLLM, TGI u Ollama no se mencionan en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables dentro de la misma informacion. A modo de referencia estructural, se relaciona el modelo base y el propio paquete cuantizado:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-4B-Instruct (base) | 4.022.468.096 | No disponible | Pesos originales de Qwen | Apache-2.0 | Hugging Face (Qwen/Qwen3-VL-4B-Instruct) |
| Xylolabs/Qwen3-VL-4B-Instruct-GGUF | 4.022.468.096 | Hasta 32K segun el autor | GGUF (18 cuantizaciones) + mmproj | Apache-2.0 | Hugging Face (este repositorio) |

No se dispone de datos de benchmarks ni de otros modelos de la misma categoria en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada.
- Riesgo de alucinacion: no se cuantifica ni se describe en la informacion proporcionada; como todo modelo de lenguaje, debe verificarse la salida antes de usarla en produccion.
- La informacion sobre idiomas es no disponible; no se puede confirmar el soporte de castellano.
- Contexto limitado a 32K segun la documentacion del autor; el rendimiento con contextos prolongados puede degradarse.
- Las cuantizaciones bajas (IQ1_S, IQ1_M, IQ2_XXS) muestran una caida notable de fidelidad (30,01 %, 42,93 % y 59,08 % de coincidencia top-1 en WikiText-2) y no son recomendables para tareas que requieran precision.
- El modelo es de 4.022 millones de parametros; es probable que su capacidad de razonamiento y conocimiento sea inferior a la de modelos mayores, aunque no se dispone de datos de benchmarks que lo confirmen.
- Licencia Apache-2.0: permite uso comercial con atribucion, pero conviene revisar las condiciones del modelo base Qwen3-VL-4B-Instruct.
- El soporte multimodal requiere cargar un fichero `mmproj` adicional; sin el, el modelo funciona solo con texto.
- El repositorio ocupa 38,3 GB por incluir las 18 cuantizaciones y los proyectores; es necesario descargar solo la variante deseada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Guia de ejecucion, Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-4b-instruct-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
