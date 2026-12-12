# Xylolabs/Qwen3.6-27B-GGUF

## Resumen

Qwen3.6-27B-GGUF es una distribucion cuantizada en formato GGUF del modelo de lenguaje Qwen3.6-27B, desarrollado originalmente por el equipo Qwen de Alibaba y convertido a llama.cpp por Xylolabs. El modelo base cuenta con 26.895.998.464 parametros (aproximadamente 26,9 mil millones) y esta disenado para generacion de texto conversacional, con soporte adicional de vision mediante proyectores multimodales opcionales. Esta publicacion resuelve el problema de desplegar un modelo de ~27B en hardware de consumo y estaciones de trabajo, ofreciendo cuantizaciones desde IQ1_S (7,15 GB) hasta Q8_0 (28,6 GB) con matrices de calibracion imatrix para preservar la fidelidad respecto a los pesos BF16 de referencia.

La relevancia de esta ficha radica en que el repositorio incluye una tabla de precision cuantitativa con divergencia KL y acuerdo top-1 frente a los pesos originales, algo poco habitual en publicaciones GGUF, lo que permite elegir el fichero en funcion del presupuesto de memoria y la perdida de calidad aceptable. Ademas, el autor documenta explicitamente el hardware compatible y la ventana de contexto alcanzable en cada caso, desde 32K en una RTX 4090 hasta 256K en GPUs de centro de datos con 80 GB o mas.

La licencia Apache 2.0 del modelo base se mantiene en esta redistribucion, lo que facilita su uso comercial. El modelo declara soporte de ingles y coreano como idiomas principales, y se distribuye unicamente en formato GGUF para llama.cpp, con soporte de plantilla Jinja y modo de razonamiento configurable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.6-27B); cuantizacion GGUF para llama.cpp |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 256K segun hardware; 32K en GPUs de 24 GB, 128K en 48 GB, 256K en 80 GB o mas |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, Q4_K_S, Q5_K_M, Q3_K_M, Q2_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, IQ4_NL; proyectores de vision en F16 y Q8_0 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos de referencia en BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-27B es un transformer de ~26,9 mil millones de parametros. Esta publicacion no entrena el modelo, sino que realiza la conversion de los pesos BF16 a GGUF y su cuantizacion con llama.cpp (build fijado en el commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior). La innovacion tecnica principal de este repositorio es el uso de matrices imatrix para la calibracion: el fichero Q4_K_M emplea `Qwen3.6-27B-Q4_K_M.imatrix` y los ficheros Q6_K y Q8_0 registran la matriz publicada como `Qwen3.6-27B.imatrix`. Segun las notas de actualizacion, el Q8_0 fue regenerado el 2026-12-07 con una tecnica descrita como Full-Hessian Block-OBS + Intra-Block GPTQ, alcanzando una KL media de 0,00208.

El repositorio incluye dos proyectores de vision opcionales (`mmproj-Qwen3.6-27B-F16.gguf` de 0,928 GB y `mmproj-Qwen3.6-27B-Q8_0.gguf` de 0,629 GB), lo que indica que el modelo base tiene capacidad multimodal que puede activarse en llama.cpp pasando el fichero con `--mmproj`. Se advierte que el fichero Q4_K_M no incluye capa MTP (multi-token prediction), lo que puede afectar a la decodificacion especulativa en esa cuantizacion concreta. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de plantilla Jinja (`--jinja`) para el formato de chat.
- Modo de razonamiento configurable: el ejemplo de ejecucion usa `--reasoning off`, lo que implica que el modelo base soporta etiquetas think y razonamiento explicito activable o desactivable.
- Capacidad de vision mediante proyectores multimodales opcionales (F16 o Q8_0), utilizable con las cuantizaciones Q8_0 y Q6_K segun las instrucciones del autor.
- Soporte multilingue limitado a ingles y coreano segun los metadatos declarados.
- Compatible con endpoints (`endpoints_compatible` en los tags), lo que sugiere integracion con infraestructura de inferencia tipo API.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni razonamiento agente multi-paso.

## Casos de uso

- Asistente conversacional en ingles o coreano sobre hardware de consumo: con el fichero Q4_K_M (16,8 GB) cabe en una RTX 4090 o RTX 3090 de 24 GB con 32K de contexto, suficiente para sesiones de chat largas con historial extenso.
- Analisis de documentos extensos: en una H100 de 80 GB o en una RTX PRO 6000 Blackwell, el Q8_0 permite 256K de contexto, adecuado para resumir o consultar contratos, informes tecnicos o bases de conocimiento completas en una sola pasada.
- Procesamiento de imagenes con descripcion textual: cargando el proyector `mmproj-Qwen3.6-27B-Q8_0.gguf` junto al modelo Q6_K o Q8_0, se pueden generar descripciones, extraer texto de capturas o responder preguntas sobre diagramas.
- Despliegue en estaciones de trabajo Apple Silicon: en un Mac Studio M5 Max o M5 Ultra con memoria unificada de 128 GB o mas, el Q8_0 corre con 256K de contexto sin GPU dedicada, util para prototipado local y desarrollo offline.
- Generacion de contenido asistida por razonamiento: activando el modo de razonamiento (sin `--reasoning off`), el modelo puede emplearse para tareas que requieren pasos intermedios explicitos, como explicaciones tecnicas o resolucion de problemas estructurados.
- Evaluacion comparativa de cuantizaciones en investigacion: las tablas de KL y top-1 publicadas permiten a investigadores medir el impacto real de la cuantizacion sobre un modelo de ~27B sin necesidad de reentrenar ni recalibrar.
- Servicio de inferencia en infraestructura con endpoints compatibles: los tags indican compatibilidad con endpoints, lo que permite exponer el modelo detras de una API para aplicaciones internas en ingles o coreano.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion frente a los pesos BF16 de referencia (WikiText-2 y conjunto held-out), no benchmarks de tareas como MMLU o HumanEval:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 (Xylolabs) | 28,596 GB | 0,002932 | 98,770% | 0,000940 | 98,873% |
| Q6_K (Xylolabs) | 22,431 GB | 0,005024 | 97,873% | 0,002893 | 97,833% |
| Q4_K_M (Xylolabs) | 16,817 GB | 0,015047 | 95,569% | 0,019468 | 95,510% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor remite a un fichero `BENCHMARKS.md` del repositorio para comparaciones con cuantizaciones rivales, pero su contenido no esta incluido en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: IQ1_S 7,15 GB; IQ1_M 7,63 GB; IQ2_XXS 8,43 GB; IQ2_S 9,36 GB; IQ2_M 10,0 GB; Q2_K 10,71 GB; IQ3_XXS 11,19 GB; IQ3_S 12,42 GB; Q3_K_M 13,30 GB; Q4_K_S 15,59 GB; IQ4_NL 15,80 GB; Q4_K_M 16,82 GB; Q5_K_M 19,22 GB; Q6_K 22,43 GB; Q8_0 28,60 GB. Anadir 0,63 GB (mmproj Q8_0) o 0,93 GB (mmproj F16) si se usa vision.
- GPU recomendadas por el autor: RTX 4090 o RTX 3090 (24 GB) con Q4_K_M y 32K de contexto; RTX 5090 (32 GB) con Q6_K y 32K; RTX 6000 Ada o 2 x 24 GB (48 GB) con Q8_0 y 128K; H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), Mac Studio M5 Max (128 GB unificada) y GPUs de 141 GB con Q8_0 y 256K; B200 (192 GB), Mac Studio M5 Ultra (256 GB y 512 GB) y B300 (288 GB) con Q8_0 y 256K.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o mas con cuantizaciones Q4_K_M o inferiores; las cuantizaciones IQ1 a Q3 permiten bajar hasta ~7 GB de VRAM para equipos con memoria limitada, a costa de mayor perdida de calidad.
- Opciones de despliegue: llama.cpp (build recomendado en el commit indicado o posterior), con `llama-cli` y `llama-server`; el formato GGUF es compatible con otros runners basados en llama.cpp como Ollama o LM Studio, aunque el autor solo documenta llama.cpp. No se documenta soporte de vLLM o TGI para estos ficheros.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Qwen3.6-27B-GGUF (este) | ~26,9B | hasta 256K segun hardware | GGUF | Apache 2.0 | Cuantizaciones con imatrix y metricas KL publicadas; vision opcional |
| Qwen/Qwen3.6-27B (base) | ~26,9B | no disponible en esta informacion | BF16 (safetensors) | Apache 2.0 | Pesos de referencia sin cuantizar; mayor requisito de memoria |
| Alternativas de ~27B en GGUF | no disponible | no disponible | GGUF | no disponible | No se dispone de datos verificables de otros modelos comparables en la informacion proporcionada |

No se dispone de datos de rendimiento de tareas para comparar con modelos de la misma categoria; la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Idiomas declarados limitados a ingles y coreano; el rendimiento en castellano no esta garantizado ni documentado.
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ1_S, IQ1_M, IQ2_XXS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, Q3_K_M) estan marcadas por el autor como "pending" y orientadas a entornos con memoria limitada, con perdida de calidad esperable; no se publican metricas KL para ellas.
- El fichero Q4_K_M no incluye capa MTP, lo que puede reducir el rendimiento de decodificacion especulativa en esa cuantizacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje de esta escala; no se documentan evaluaciones de veracidad en la informacion disponible.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion proporcionada.
- La ventana de contexto efectiva depende del hardware: 32K en GPUs de 24 GB, 128K en 48 GB y 256K solo en 80 GB o mas; no se garantiza la misma calidad en todo el rango de contexto.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen3.6-27B y las obligaciones de atribucion.
- El repositorio ocupa 210,3 GB y contiene ficheros marcados como "pending"; conviene verificar la integridad de cada fichero antes de desplegarlo en produccion.
- El soporte de tool calling y agentes no esta documentado; no asumir su disponibilidad sin validacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Licencia: https://huggingface.co/Xylolabs/Qwen3.6-27B-GGUF/blob/main/LICENSE
- Build de llama.cpp recomendado: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Benchmarks del autor: https://huggingface.co/Xylolabs/Qwen3.6-27B-GGUF/blob/main/BENCHMARKS.md
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
