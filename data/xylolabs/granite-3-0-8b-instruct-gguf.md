# Xylolabs/granite-3.0-8b-instruct-GGUF

## Resumen

Granite 3.0 8B Instruct es un modelo de lenguaje de 8.170 millones de parametros desarrollado por IBM Research, disenado para tareas de generacion de texto, razonamiento y uso empresarial. Esta ficha documenta la version cuantizada en formato GGUF publicada por Xylolabs, que permite ejecutar el modelo en `llama.cpp` con un rango de cuantizaciones que va desde `Q2_K` (3,10 GB) hasta `Q8_0` (8,68 GB), calibradas con imatrix para minimizar la perdida de precision respecto al modelo original en BF16.

El repositorio cuantizado resuelve el problema de desplegar un modelo de 8B en hardware de consumo o en entornos con VRAM limitada, ofreciendo una escalera de cuantizaciones con metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada. La licencia Apache 2.0 del modelo base facilita su uso comercial sin restricciones adicionales.

La relevancia actual de esta publicacion radica en que combina un modelo base de IBM con licencia permisiva, contexto de 32K y un conjunto de cuantizaciones evaluadas cuantitativamente, lo que permite a desarrolladores elegir el equilibrio entre tamano y fidelidad con datos objetivos en lugar de estimaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base IBM Granite 3.0) |
| Parametros totales | 8.170.848.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es IBM Granite 3.0 8B Instruct, un transformer denso de 8.170 millones de parametros. La model card de esta version cuantizada no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponde a la model card del modelo base de IBM, que no se incluye en la informacion proporcionada.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: las ocho variantes GGUF han sido calibradas con imatrix y evaluadas frente a una referencia BF16 mediante divergencia KL media y acuerdo top-1 sobre WikiText-2 y prosa reservada. Los resultados muestran una progresion monotona de fidelidad: desde 0,305592 de KL y 79,98% top-1 en `Q2_K` hasta 0,001120 de KL y 98,54% top-1 en `Q8_0` sobre WikiText-2, lo que permite elegir la cuantizacion con criterio cuantitativo.

## Capacidades

- Generacion de texto conversacional y de instrucciones, segun el pipeline `text-generation` y la etiqueta `conversational`.
- Razonamiento y respuesta a instrucciones (modelo `instruct`).
- Ejecucion local mediante `llama.cpp` y compatibilidad con endpoints (`endpoints_compatible`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de consumo: con la cuantizacion `Q4_K_M` (4,94 GB) el modelo cabe en GPUs de 8-12 GB de VRAM, permitiendo inferencia local de un modelo de 8B con contexto de 32K.
- Asistentes conversacionales autoalojados: la naturaleza instruct y la licencia Apache 2.0 permiten integrar el modelo en productos comerciales de atencion al cliente sin obligaciones de atribucion adicionales.
- Procesamiento de documentos largos: la ventana de 32K tokens admite resumen y extraccion sobre contratos, informes o articulos extensos en una sola pasada.
- Prototipado rapido en `llama.cpp`: el comando `llama-cli -hf Xylolabs/granite-3.0-8b-instruct-GGUF:Q4_K_M` permite probar el modelo sin descargar los 42,4 GB completos del repositorio.
- Evaluacion de cuantizaciones en pipelines de investigacion: las metricas KL y top-1 publicadas sirven para seleccionar la cuantizacion minima aceptable segun la tolerancia de fidelidad del caso de uso.
- Inferencia en Apple Silicon: la tabla de hardware indica que un Mac Studio M5 Max con 128 GB puede ejecutar `Q8_0` con contexto de 32K, lo que habilita desarrollo local sin GPU dedicada.
- Servicio de generacion de texto en entornos con VRAM de 24 GB: con `Q8_0` (8,68 GB) en una RTX 4090 o 3090 queda margen para el contexto de 32K y el resto del pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente proporciona metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,10 GB | 0,305592 | 79,98% | 0,365238 | 73,28% |
| Q3_K_M | 4,00 GB | 0,109187 | 87,59% | 0,112910 | 84,87% |
| IQ4_XS | 4,43 GB | 0,043943 | 92,06% | 0,040426 | 90,65% |
| Q4_K_S | 4,69 GB | 0,036546 | 92,34% | 0,036182 | 90,89% |
| Q4_K_M | 4,94 GB | 0,031078 | 93,16% | 0,030345 | 91,63% |
| Q5_K_M | 5,80 GB | 0,011178 | 95,78% | 0,011061 | 94,98% |
| Q6_K | 6,71 GB | 0,003906 | 97,45% | 0,004314 | 96,75% |
| Q8_0 | 8,68 GB | 0,001120 | 98,54% | 0,001423 | 98,40% |

## Requisitos de hardware

- VRAM estimada para inferencia: el peso del modelo ocupa entre 3,10 GB (`Q2_K`) y 8,68 GB (`Q8_0`); a ello hay que sumar la memoria para el contexto KV, que crece con la ventana utilizada hasta 32K.
- GPUs recomendadas segun la model card: RTX 4090 / 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB) y RTX PRO 6000 (96 GB), todas ejecutando `Q8_0` con contexto de 32K.
- Cabe en GPU de consumo: si, las cuantizaciones desde `Q2_K` hasta `Q4_K_M` (3,10-4,94 GB) caben en GPUs de 8 GB o mas; `Q5_K_M` y `Q6_K` requieren 8-12 GB; `Q8_0` requiere al menos 12-16 GB para dejar margen al contexto.
- Apple Silicon: un Mac Studio M5 Max con 128 GB puede ejecutar `Q8_0` con contexto de 32K segun la model card.
- Opciones de despliegue: `llama.cpp` (formato nativo GGUF), con compatibilidad declarada para endpoints; otras herramientas como Ollama, vLLM o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo en tareas estandar, por lo que la comparativa se limita a caracteristicas objetivas. Las alternativas de la misma categoria (8B con licencia permisiva) no se detallan en la informacion proporcionada.

| Modelo | Parametros | Contexto | Formato | Licencia |
|---|---|---:|---|---|
| Granite 3.0 8B Instruct (GGUF, Xylolabs) | 8,17B | 32K | GGUF | Apache 2.0 |
| Modelos comparables de 8B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: incluso `Q8_0` presenta un 1,46% de desacuerdo top-1 en WikiText-2 respecto a BF16, y `Q2_K` cae al 79,98% de acuerdo top-1, lo que lo hace inadecuado para tareas sensibles a la precision.
- No se han publicado evaluaciones de sesgo, toxicidad o alucinacion en la informacion disponible; deben realizarse pruebas propias antes de un despliegue en produccion.
- Los idiomas soportados no estan documentados en esta ficha; conviene verificar el comportamiento en castellano antes de usarlo en ese idioma.
- El contexto maximo documentado es de 32K; superar ese limite provocara truncamiento o degradacion.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo base de IBM para condiciones adicionales no recogidas aqui.
- El repositorio completo ocupa 42,4 GB; descargar solo el archivo de cuantizacion necesario evita consumo innecesario de disco y ancho de banda.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
