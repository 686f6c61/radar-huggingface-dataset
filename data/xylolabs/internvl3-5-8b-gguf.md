# Xylolabs/InternVL3.5-8B-GGUF

## Resumen

InternVL3.5-8B-GGUF es la coleccion de cuantizaciones GGUF del modelo InternVL3.5-8B de OpenGVLab, preparada por Xylolabs para su uso con llama.cpp. El modelo base es un modelo multimodal de 8.190 millones de parametros que combina un codificador visual con un transformer de lenguaje, orientado a tareas de vision-lenguaje, razonamiento y generacion de texto. Esta version cuantizada resuelve el problema de llevar un modelo multimodal de 8B a hardware de consumo y estaciones de trabajo con VRAM limitada, manteniendo una fidelidad medible frente a la referencia BF16.

La relevancia de esta ficha radica en que ofrece una escalera completa de cuantizaciones (desde Q2_K hasta Q8_0) calibradas con imatrix y evaluadas con divergencia KL y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada. Esto permite elegir el compromiso tamano-calidad de forma informada, algo poco habitual en cuantizaciones GGUF de modelos multimodales.

El repositorio incluye ademas los proyectores multimodales (mmproj) en BF16 y Q8_0, necesarios para procesar imagenes en llama.cpp. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador visual + LLM), segun el modelo base InternVL3.5-8B |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; mmproj en BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); mmproj GGUF para el proyector visual |

## Arquitectura y entrenamiento

El modelo base InternVL3.5-8B es un modelo multimodal de la familia InternVL, que empareja un codificador visual con un modelo de lenguaje de 8B parametros para tareas de comprension de imagenes y texto. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden a la documentacion del modelo base y no se incluyen aqui.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: se generaron cuantizaciones GGUF calibradas con imatrix a partir del commit `9bb6a56a` del modelo base, y se evaluo cada nivel con divergencia KL media y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada. Se incluyen tambien dos variantes del proyector multimodal (mmproj) para que llama.cpp pueda procesar entradas de imagen.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation).
- Procesamiento de imagenes mediante el proyector multimodal mmproj incluido en el repositorio.
- Razonamiento y respuesta a preguntas sobre contenido visual, segun las capacidades del modelo base InternVL3.5-8B.
- Compatibilidad con llama.cpp, lo que permite ejecucion local en CPU y GPU.
- Etiquetas think: no se mencionan en la informacion disponible para esta cuantizacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente visual local en estacion de trabajo: con la cuantizacion Q4_K_M (5,03 GB) y el mmproj Q8_0 (0,365 GB) se puede desplegar un asistente que describe y responde preguntas sobre imagenes en una RTX 4090, sin depender de servicios en la nube.
- Analisis de documentos escaneados: el modelo puede procesar capturas o digitalizaciones y extraer informacion textual y visual, aprovechando la ventana de 32K tokens para documentos extensos.
- Prototipado rapido en llama.cpp: la escalera de cuantizaciones permite empezar con Q2_K (3,28 GB) en hardware modesto y subir a Q8_0 (8,71 GB) cuando se disponga de mas VRAM, sin cambiar de codigo.
- Despliegue en equipos Apple Silicon: la model card indica que un Mac Studio M5 Max con 128 GB puede ejecutar Q8_0 con contexto de 32K, lo que habilita inferencia local en portatiles y estaciones Mac.
- Evaluacion de calidad de cuantizacion: los datos de KL y top-1 permiten a un equipo de investigacion elegir el nivel de cuantizacion que cumple un umbral de fidelidad concreto antes de pasar a produccion.
- Generacion de descripciones de producto a partir de fotos: el modelo puede recibir una imagen y generar texto descriptivo, integrable en un pipeline de comercio electronico que corre en una unica GPU.
- Chat conversacional con contexto largo: con 32K tokens de contexto, adecuado para sesiones de atencion al cliente o analisis de conversaciones extensas en local.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Lo que si se publica es la fidelidad de cada cuantizacion frente a la referencia BF16, medida con divergencia KL media y acuerdo top-1:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,28 GB | 0,370268 | 76,19% | 0,563895 | 72,51% |
| Q3_K_M | 4,12 GB | 0,244798 | 83,60% | 0,273383 | 82,15% |
| IQ4_XS | 4,56 GB | 0,105761 | 90,08% | 0,059973 | 90,21% |
| Q4_K_S | 4,80 GB | 0,043666 | 91,81% | 0,052669 | 90,51% |
| Q4_K_M | 5,03 GB | 0,030895 | 92,77% | 0,066071 | 91,47% |
| Q5_K_M | 5,85 GB | 0,020468 | 94,66% | 0,013339 | 94,79% |
| Q6_K | 6,73 GB | 0,012574 | 96,12% | 0,013232 | 95,63% |
| Q8_0 | 8,71 GB | 0,001352 | 98,19% | 0,002113 | 97,68% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde unos 3,3 GB para Q2_K hasta unos 8,7 GB para Q8_0, mas el proyector multimodal (0,365 GB en Q8_0 o 0,679 GB en BF16) y el espacio para el contexto KV.
- La model card indica que RTX 4090, RTX 3090, RTX 5090, RTX 6000 Ada, H100 y RTX PRO 6000 pueden ejecutar Q8_0 con contexto de 32K.
- Cabe en GPU de consumo: Q4_K_M (5,03 GB) y Q5_K_M (5,85 GB) son adecuadas para tarjetas de 8-12 GB; Q8_0 requiere 12 GB o mas en la practica.
- Despliegue: llama.cpp (llama-cli, llama-server) es el runtime soportado; el repositorio esta etiquetado como compatible con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/InternVL3.5-8B-GGUF | 8,19B | 32K | GGUF | Apache 2.0 | Cuantizaciones imatrix con evaluacion KL/top-1 |
| OpenGVLab/InternVL3_5-8B | 8,19B | no disponible | safetensors | Apache 2.0 | Modelo base sin cuantizar |
| Otras cuantizaciones GGUF del mismo base | 8,19B | 32K | GGUF | Apache 2.0 | No disponible en la informacion proporcionada |

No se dispone de datos de rendimiento de tareas para comparar con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones bajas (Q2_K, Q3_K_M) presentan una fidelidad notablemente inferior: Q2_K baja a 76,19% de acuerdo top-1 en WikiText-2 y 72,51% en prosa reservada, lo que puede degradar tareas de razonamiento y vision.
- No se han publicado benchmarks de tareas para el modelo base en esta ficha, por lo que el rendimiento real en MMLU, codigo o matematicas no esta verificado aqui.
- Los idiomas soportados no estan documentados en la model card; el comportamiento multilingue no esta garantizado.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 8B, especialmente en tareas de razonamiento complejo o con contexto muy largo.
- El modelo base es multimodal, pero el uso de imagenes en llama.cpp requiere cargar el mmproj correspondiente; sin el, solo funciona como modelo de texto.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base OpenGVLab/InternVL3_5-8B por si anaden restricciones adicionales.
- La fecha de creacion del repositorio (2026-12-03) y la ausencia de likes sugieren una publicacion reciente con poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/InternVL3.5-8B-GGUF
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-8B
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
