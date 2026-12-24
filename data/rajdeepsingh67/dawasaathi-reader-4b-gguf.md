# rajdeepsingh67/dawasaathi-reader-4b-GGUF

## Resumen

DawaSaathi Reader 4B es un modelo de 4.205.751.296 parametros derivado de Qwen3.5-4B y ajustado mediante Adaption AutoScientist para extraer informacion estructurada en JSON a partir de facturas de farmacia, prescripciones, recibos y notas de voz del contexto sanitario indio. El desarrollo corresponde al usuario de Hugging Face rajdeepsingh67. Su proposito es convertir documentos sanitarios no estructurados en hechos verificables que despues procesa un motor de reglas y comprobaciones.

La version publicada es una cuantizacion GGUF Q4_K_M de unos 2,6 GB generada con llama.cpp a partir del modelo base rajdeepsingh67/dawasaathi-reader-4b (run 6). Se distribuye bajo licencia Apache 2.0, con etiquetas de salud, India y extraccion de informacion, y esta pensada para ejecutarse en CPU, con un tiempo indicado de unos 40 segundos por factura en un procesador de 4 nucleos.

Su relevancia actual es de caracter practico: demuestra un flujo de cuantizacion reproducible (convert_hf_to_gguf.py y llama-quantize Q4_K_M) sobre un modelo especializado de 4B, manteniendo la misma salida que el modelo en bf16 en 118 de 120 mensajes de evaluacion reservados y resolviendo correctamente los 2 restantes en los que el modelo completo solicitaba aclaracion al usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens en el ejemplo de servidor llama-server; no se declara maximo oficial |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible en los metadatos (contexto de uso: India) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen3.5-4B y ha sido ajustado con Adaption AutoScientist, una herramienta de adaptacion/entrenamiento asistida, sobre datos de mensajes sanitarios indios (facturas de medicamentos, prescripciones, recibos y notas de voz). La tarea de entrenamiento es la lectura de esos mensajes para devolver hechos en JSON. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni el uso de RLHF o DPO.

La innovacion destacable esta en el proceso de publicacion y despliegue: la cuantizacion Q4_K_M se genero con los scripts oficiales de llama.cpp ejecutados en una GPU de Kaggle, y la inferencia se realiza con el chat template de Qwen/estilo im_start/im_end, pasando primero la instruccion de entrenamiento y despues el mensaje, con razonamiento desactivado (etiquetas think vacias) y temperatura 0. La model card insiste en un principio de diseno concreto: el modelo lee y el codigo decide, de modo que la salida debe pasar siempre por el motor de comprobaciones y reglas de dawasaathi/pipeline.py.

## Capacidades

- Extraccion de informacion estructurada: conversion de facturas de farmacia, prescripciones, recibos y notas de voz a hechos JSON.
- Documentos sanitarios del contexto indio, incluidas notas de voz transcritas o textos de mensajeria.
- Generacion de texto conversacional segun la etiqueta conversational.
- Inferencia con razonamiento desactivado mediante etiquetas think vacias, adecuada para salida determinista a temperatura 0.
- Ejecucion en CPU mediante llama.cpp.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- No se documentan capacidades de vision, audio nativo, tool calling ni uso de agentes en la informacion disponible.

## Casos de uso

- Digitalizacion de facturas de farmacia: se envia el texto del recibo con la instruccion de entrenamiento y el modelo devuelve los campos relevantes en JSON, que despues valida el motor de reglas para evitar errores de importe o de identificadores.
- Registro de prescripciones en un sistema clinico: la salida JSON permite poblar bases de datos de medicacion y dosis de forma semiautomatica, con revision humana posterior.
- Procesamiento de notas de voz en consultas rurales: al trabajar sobre el texto transcrito, el modelo puede extraer sintomas, medicamentos y pautas en entornos con conectividad limitada.
- Despliegue en equipos sin GPU: la cuantizacion Q4_K_M de 2,6 GB y los aproximadamente 40 segundos por factura en CPU de 4 nucleos lo hacen viable en puestos de trabajo modestos.
- Extraccion por lotes en backend de bajo coste: con llama-server y contexto de 4096 tokens se puede atender un flujo secuencial de mensajes a temperatura 0 para obtener salidas repetibles.
- Validacion cruzada frente al modelo en bf16: el alto acuerdo (118 de 120 mensajes) permite usar la version cuantizada como predeterminada y reservar el modelo completo para casos dudosos.
- Aplicaciones sanitarias multilingues en India: aunque los idiomas no estan catalogados en los metadatos, el modelo esta orientado a mensajes de usuarios indios, lo que encaja en paneles de farmacias y aseguradoras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion descrita es interna: sobre 120 mensajes reservados, la cuantizacion Q4_K_M coincidio con el modelo en bf16 en 118 casos; en los 2 restantes, el modelo completo solicitaba informacion al usuario y la cuantizacion respondio correctamente.

## Requisitos de hardware

- VRAM estimada: la version Q4_K_M ocupa 2,6 GB en disco y puede ejecutarse integramente en CPU, por lo que no requiere VRAM dedicada.
- GPU recomendadas: no se especifican; con una GPU consumer (por ejemplo, RTX 3060 o superiores de 8 GB) cabria la carga completa del archivo Q4_K_M, aunque no hay datos publicados de latencia en GPU.
- Cabe en GPU consumer: si, la cuantizacion de 2,6 GB se ajusta a cualquier GPU con 4 GB o mas de memoria; el uso principal documentado es CPU.
- Opciones de despliegue: llama.cpp mediante llama-server con --ctx-size 4096; otros runtimes compatibles con GGUF no se mencionan en la informacion disponible.
- Latencia y throughput: aproximadamente 40 segundos por factura en una CPU de 4 nucleos (entorno de Kaggle CPU notebook); no se informan metricas de tokens por segundo.

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos comparables de extraccion de informacion sanitaria en GGUF.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dawasaathi-reader-4b-GGUF (Q4_K_M) | 4.205.751.296 | 4096 en ejemplo de servidor | 118/120 de acuerdo con bf16 en evaluacion propia | Apache 2.0 | Hugging Face, GGUF |
| dawasaathi-reader-4b (bf16) | 4.205.751.296 | no disponible | referencia de la evaluacion anterior | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card exige pasar la salida por el motor de comprobaciones y reglas de dawasaathi/pipeline.py; el modelo no debe usarse como unica fuente de verdad en datos clinicos o economicos.
- Riesgo de alucinacion en campos no presentes en el documento de entrada; no se han publicado tasas de error detalladas.
- No se documentan los idiomas soportados en los metadatos; el contexto de entrenamiento es India, por lo que el rendimiento fuera de ese dominio no esta verificado.
- El contexto del ejemplo es de 4096 tokens; los documentos mas largos requieren troceado previo.
- Requiere seguir el formato de prompt exacto (plantilla de chat, instruccion de entrenamiento, etiquetas think vacias y temperatura 0) para reproducir el comportamiento evaluado.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; no se indican restricciones adicionales en la informacion disponible.
- El autor tiene pocas descargas (332) y ningun "me gusta" en el momento de la consulta, lo que reduce el respaldo comunitario y la evidencia de uso en produccion.
- Etiqueta "adaption"/"autoscientist": el entrenamiento asistido puede introducir sesgos heredados del modelo base Qwen3.5-4B, no evaluados en la informacion disponible.

## Enlaces

- Modelo GGUF: https://huggingface.co/rajdeepsingh67/dawasaathi-reader-4b-GGUF
- Modelo base: https://huggingface.co/rajdeepsingh67/dawasaathi-reader-4b
- Carpeta de codigo del modelo base: https://huggingface.co/rajdeepsingh67/dawasaathi-reader-4b/tree/main/code
