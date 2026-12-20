# Xylolabs/Surogate3.7-35B-A3B-GGUF

## Resumen

Surogate3.7-35B-A3B-GGUF es la distribucion cuantizada en formato GGUF del modelo Surogate3.7-35B-A3B, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.505.251.456 parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun indica la nomenclatura A3B del identificador. Incluye capacidad multimodal de entrada (pipeline image-text-to-text), con un proyector visual separado (mmproj) distribuido como sidecar.

La relevancia de esta publicacion reside en que ofrece cuantizaciones calibradas con imatrix y con tablas de degradacion frente a BF16 (KL divergence y top-1 agreement en WikiText-2, chat y held-out), lo que permite elegir el compromiso entre tamano en disco, memoria y fidelidad numerica. El repositorio ocupa 168,0 GB e incluye multiples niveles de cuantizacion, desde Q8_0 (37,74 GB) hasta IQ3_M (15,81 GB), lo que facilita el despliegue en GPU de consumo y en estaciones de trabajo con 24-48 GB de VRAM.

El modelo esta orientado a casos de uso de agentes y tool-use, con modo de razonamiento activado por defecto (etiquetas think) y soporte de plantillas de chat mediante `--jinja`. La licencia es Apache 2.0 y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), multimodal image-text-to-text |
| Parametros totales | 35.505.251.456 |
| Parametros activos | ~3B (segun nomenclatura A3B; no se publica cifra exacta) |
| Longitud de contexto | Hasta 128K (segun tabla de hardware con Q8_0); 64K con Q3_K_M y Q5_K_M |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_M (calibradas con imatrix) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); sidecars mmproj Q8_0 y fichero imatrix |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts de 35.505 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional por token respecto a un modelo denso del mismo tamano. La publicacion incluye capacidad multimodal de tipo image-text-to-text, gestionada mediante un proyector visual independiente (`mmproj-Surogate3.7-35B-A3B-Q8_0.gguf`, 610,66 MB) que se carga junto al modelo principal en llama-server.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. La cuantizacion se ha realizado con calibracion imatrix (`Surogate3.7-35B-A3B.imatrix.gguf`, 384,36 MB), una tecnica que ajusta los factores de cuantizacion por capa usando estadisticas de activacion, lo que reduce la degradacion numerica frente a cuantizaciones sin calibrar. El modelo piensa por defecto: genera etiquetas think antes de la respuesta, y este comportamiento puede desactivarse pasando `--chat-template-kwargs '{"enable_thinking":false}'`.

## Capacidades

- Generacion de texto conversacional en ingles, con modo de razonamiento activado por defecto (etiquetas think) y posibilidad de desactivarlo.
- Capacidad multimodal de entrada: procesamiento de imagenes junto con texto mediante el proyector mmproj.
- Soporte de tool calling y function calling, segun los tags `tool-use` y `agent` del repositorio.
- Orientado a flujos de agentes y razonamiento multi-paso.
- Capacidades de codigo y matematicas: no se detallan en la informacion disponible.
- Contexto de hasta 128K tokens en las cuantizaciones de mayor tamano (Q8_0 en 48 GB de memoria).
- Compatible con endpoints (tag `endpoints_compatible`) y con llama-server mediante plantilla de chat `--jinja`.
- Multilingue: solo ingles declarado.

## Casos de uso

- Agentes autonomos con tool calling: el modelo puede orquestar llamadas a funciones y APIs en bucles multi-paso, aprovechando el modo think para planificar y los tags `agent` y `tool-use` que declara el autor. Adecuado para automatizacion de tareas con herramientas externas.
- Atencion al cliente automatizada en ingles: con contexto de hasta 128K tokens en Q8_0, puede mantener conversaciones multi-turno extensas con historial completo y documentos de referencia largos.
- Procesamiento de documentos con imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, formularios o diagramas combinados con texto, integrandolo en flujos de extraccion de datos.
- Asistente de codigo en local: desplegado con llama.cpp en una GPU de 24-32 GB, sirve como copiloto de programacion en entornos con requisitos de privacidad, sin enviar codigo a servicios externos.
- Razonamiento con cadena de pensamiento en tareas complejas: el modo think por defecto mejora la calidad en problemas de varios pasos; puede desactivarse para respuestas directas de baja latencia en produccion.
- Despliegue en estaciones de trabajo sin GPU dedicada de datacenter: las cuantizaciones Q3_K_M (17,15 GB) y IQ3_M (15,81 GB) permiten ejecutar el modelo en CPU o en GPU de consumo, manteniendo un 86-89% de top-1 agreement frente a BF16.
- Evaluacion comparativa de cuantizaciones: las tablas de KL divergence y top-1 agreement publicadas permiten seleccionar el nivel de cuantizacion optimo segun el presupuesto de memoria y la tolerancia a perdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica unicamente metricas de fidelidad de cuantizacion frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 37,74 GB | 0,008751 | 96,27% | 0,004981 | 98,01% | 0,009760 | 96,43% |
| Q6_K | 29,21 GB | 0,012814 | 95,147% | 0,007485 | 97,519% | 0,014325 | 95,627% |
| Q5_K_M | 25,35 GB | 0,017372 | 94,181% | 0,010720 | 97,009% | 0,020506 | 94,775% |
| Q4_K_M | 21,71 GB | 0,036291 | 91,868% | 0,021849 | 95,066% | 0,044122 | 91,941% |
| IQ4_XS | 19,18 GB | 0,042241 | 91,049% | 0,025082 | 94,966% | 0,051119 | 91,667% |
| Q3_K_M | 17,15 GB | 0,061865 | 89,37% | 0,036577 | 93,92% | 0,078382 | 89,64% |
| IQ3_M | 15,81 GB | 0,101532 | 86,010% | 0,058655 | 92,038% | 0,123596 | 86,961% |

## Requisitos de hardware

- VRAM estimada para inferencia segun la tabla del autor: 24 GB para Q3_K_M con contexto de 64K; 32 GB para Q5_K_M con contexto de 64K; 48 GB para Q8_0 con contexto de 128K.
- Tamano de fichero por cuantizacion: de 15,81 GB (IQ3_M) a 37,74 GB (Q8_0), mas el sidecar mmproj de 610,66 MB si se usa la entrada multimodal.
- GPU recomendadas: A100 40/80 GB y H100 para Q8_0 con contexto largo; RTX 4090 (24 GB) o A6000 (48 GB) para cuantizaciones intermedias; RTX 3090/4090 con Q3_K_M o IQ3_M para contexto de 64K.
- Cabe en GPU de consumo: si, con cuantizaciones Q3_K_M, IQ3_M o IQ4_XS en tarjetas de 24 GB; Q4_K_M (21,71 GB) es ajustado en 24 GB y deja poco margen para el contexto.
- Opciones de despliegue: llama.cpp (llama-server en CUDA, Metal o CPU), Ollama y cualquier runtime compatible con GGUF. Se requiere llama.cpp en el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior.
- Parametros de inferencia sugeridos por el autor: `--temp 1.0 --top-p 0.95 --top-k 20`, con `--jinja` y `-ngl 99` para descargar todas las capas en GPU.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de benchmarks del modelo base, por lo que no es posible una comparativa cuantitativa fiable. A continuacion se comparan caracteristicas estructurales con alternativas MoE de tamano similar:

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Surogate3.7-35B-A3B-GGUF | 35,5B | ~3B | hasta 128K | Apache 2.0 | GGUF |
| Alternativas MoE de ~30-40B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada modelos comparables concretos de la misma categoria y tamano; la comparativa queda pendiente de datos de benchmarks publicados.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados de factualidad o veracidad.
- El modo think esta activado por defecto, lo que incrementa la latencia y el consumo de tokens; en produccion conviene desactivarlo cuando no se requiera razonamiento explicito.
- Las cuantizaciones bajas (IQ3_M, Q3_K_M) degradan la fidelidad: IQ3_M cae al 86,010% de top-1 agreement en WikiText-2 frente a BF16, con KL de 0,101532. No se recomiendan para tareas sensibles a precision numerica.
- Con Q3_K_M y Q5_K_M el contexto maximo practico es de 64K; solo Q8_0 en 48 GB alcanza 128K.
- El repositorio ocupa 168,0 GB, por lo que la descarga completa requiere espacio en disco considerable; conviene descargar solo la cuantizacion necesaria.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento no estan documentados en la informacion disponible, lo que limita la evaluacion de riesgos de sesgo y procedencia.
- No se han publicado datos de sesgos conocidos ni evaluaciones de seguridad.
- El uso de la entrada multimodal requiere cargar el sidecar mmproj; sin el, el modelo funciona solo como text-to-text.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-GGUF
- Modelo base: https://huggingface.co/surogate/Surogate3.7-35B-A3B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/surogate3.7-35b-a3b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
