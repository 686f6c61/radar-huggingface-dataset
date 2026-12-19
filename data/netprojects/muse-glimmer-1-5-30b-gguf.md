# netprojects/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse Glimmer 1.5 30B es un modelo denso de 30.000 millones de parametros desarrollado por Meta Superintelligence Labs, orientado a tareas de programacion y flujos de trabajo con agentes. Esta ficha describe la version GGUF publicada por NetProjects el 19 de diciembre de 2026, preparada para su ejecucion con llama.cpp e integrada con soporte de entrada de imagen y llamadas a herramientas.

El modelo destaca por una ventana de contexto de hasta 1.000.000 de tokens y por un modo de razonamiento ajustable, lo que lo hace adecuado para tareas de largo alcance como analisis de repositorios completos o conversaciones multi-turno extensas. La cuantizacion GGUF incluye un proyector multimodal independiente (mmproj) en BF16 que anade vision a todas las variantes.

La relevancia practica de esta publicacion radica en que permite ejecutar un modelo de 30B con vision y tool calling en hardware de consumo (Mac con 36-64 GB de RAM unificada) manteniendo, segun el autor, entre el 95,8 % y el 99,4 % de coincidencia en el siguiente token respecto al original en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Muse Glimmer) |
| Parametros totales | 27.854.794.240 (~30B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | Hasta 1.000.000 de tokens |
| Tipos de cuantizacion | Q5_K_M, Q6_K, Q8_0 (GGUF); proyector multimodal BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con Usage Policy de Meta) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Muse Glimmer 1.5 30B es un transformer denso de aproximadamente 27,85 mil millones de parametros con capacidad de razonamiento ajustable y un contexto maximo de 1M de tokens. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

La publicacion de NetProjects es una conversion a GGUF del checkpoint oficial de Meta (revision `4bc2b40`) realizada con el conversor de llama.cpp. El proceso incluye una matriz de importancia (imatrix) propia construida a partir de texto general, codigo y respuestas generadas por el propio modelo. El layout de tensores de Q5_K_M parte del trabajo de Unsloth para este mismo modelo, mientras que la conversion a BF16 y la imatrix son propias de NetProjects. Se proporciona ademas un proyector multimodal `mmproj` en BF16 de 3,9 GB que habilita la entrada de imagenes en todas las cuantizaciones.

## Capacidades

- Generacion de texto y razonamiento ajustable (modo de pensamiento configurable).
- Generacion y edicion de codigo, con enfasis declarado en tareas de programacion.
- Entrada de imagen (image-text-to-text) mediante el proyector mmproj en BF16.
- Soporte de tool calling / function calling, verificado en llama-server.
- Flujos de agentes y razonamiento multi-paso.
- Contexto largo de hasta 1M de tokens para documentos extensos y repositorios.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de programacion en IDE: el modelo puede analizar repositorios completos gracias a su contexto de hasta 1M de tokens y generar parches o explicaciones con tool calling para consultar archivos y ejecutar comandos.
- Agentes autonomos multi-paso: con soporte de function calling, puede orquestar llamadas a APIs externas y mantener el estado de la tarea en conversaciones largas.
- Analisis de documentos extensos: informes, contratos o bases de codigo que superan la ventana tipica de 128K se procesan en una sola pasada sin troceado agresivo.
- Atencion al cliente tecnica: conversaciones multi-turno con historial extenso y capacidad de invocar herramientas de consulta de pedidos o tickets.
- Revision de codigo en CI/CD: integrado via llama-server, puede ejecutarse como paso de pipeline para detectar errores y proponer correcciones antes del merge.
- Analisis de imagenes tecnicas: capturas de pantalla, diagramas de arquitectura o interfaces de usuario pueden enviarse junto a una pregunta de texto gracias al proyector multimodal.
- Despliegue local en estaciones de trabajo Apple Silicon: las variantes Q5_K_M y Q6_K caben en Mac de 36 y 48 GB respectivamente, permitiendo uso sin conexion a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo ofrece metricas de fidelidad de la cuantizacion frente al original en BF16:

| Variante | Tamano | RAM recomendada | Coincidencia siguiente token (respuestas propias) | Coincidencia siguiente token (documentos) | KL en documentos |
|---|---|---|---|---|---|
| Q5_K_M | 19,2 GB | 36 GB | 95,8 % | 96,7 % | 0,0070 |
| Q6_K | 22,9 GB | 48 GB | 98,0 % | 98,2 % | 0,0021 |
| Q8_0 | 29,6 GB | 64 GB o mas | 98,8 % | 99,4 % | 0,0003 |

Las metricas se calcularon en llama.cpp sobre texto no utilizado para construir los ficheros; un KL menor indica mayor cercania al modelo original.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 19,2 GB (Q5_K_M), 22,9 GB (Q6_K), 29,6 GB (Q8_0), mas 3,9 GB del proyector mmproj si se usa vision.
- GPU recomendadas: no disponibles de forma explicita; el autor documenta compatibilidad con Mac de 36, 48 y 64 GB o mas de RAM unificada.
- Cabe en GPU de consumo: no se confirma en la informacion; por tamano, Q5_K_M y Q6_K podrian caber en GPUs de 24-32 GB, pero no hay validacion publicada.
- Opciones de despliegue: llama.cpp (llama-server) con `--jinja -ngl 99 -c 32768`; requiere compilacion posterior al 18 de diciembre de 2026 (probado con el commit `f35cbcac`).
- Latencia y throughput: no disponibles.
- Parametros de muestreo recomendados por Meta: temperature 1.0, top-p 0.95, top-k 64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B (GGUF, NetProjects) | ~27,9B denso | Hasta 1M | Si (mmproj) | Apache 2.0 | GGUF en Hugging Face |
| Muse Glimmer 1.5 30B (original, Meta) | ~27,9B denso | Hasta 1M | Si | Apache 2.0 | Pesos oficiales en Hugging Face |
| Muse Glimmer 1.5 30B (Unsloth GGUF) | ~27,9B denso | Hasta 1M | no disponible | Apache 2.0 | GGUF en Hugging Face |
| Muse Glimmer 1.5 30B (MLX, NetProjects) | ~27,9B denso | Hasta 1M | no disponible | Apache 2.0 | Formatos MLX 3 y 4 bits |

No se dispone de comparativas frente a modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; el modo de razonamiento ajustable puede mitigarlo pero no eliminarlo.
- Limitaciones de contexto o idioma: no se documenta la cobertura linguistica; el contexto de 1M puede degradar la calidad en posiciones intermedias segun el uso.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se aplica tambien la Usage Policy de Meta, que puede imponer condiciones adicionales.
- Requiere llama.cpp posterior al 18 de diciembre de 2026; versiones anteriores no cargaran correctamente estos GGUF.
- La cuantizacion Q5_K_M pierde cerca del 4 % de coincidencia en el siguiente token respecto al BF16, lo que puede afectar tareas sensibles a la precision.
- Los ficheros son conversiones de terceros (NetProjects), no afiliados a Meta; el usuario debe verificar el NOTICE incluido.
- Vision requiere cargar el mmproj por separado; olvidar `--mmproj` desactiva la entrada de imagen.

## Enlaces

- Repositorio GGUF: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- MLX LayerFit 4-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- MLX LayerFit 3-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit
- MLX 4-bit (desde pesos INT4 de Meta): https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-4bit
- MLX 8-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Sitio del autor: https://netprojects.com
