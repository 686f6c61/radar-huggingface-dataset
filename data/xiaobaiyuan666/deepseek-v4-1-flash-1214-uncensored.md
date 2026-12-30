# xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-uncensored es una variante afinada (fine-tune) del modelo multimodal DeepSeek-V4.1-Flash-1214 de DeepSeek, publicada por el usuario xiaobaiyuan666 (XBY) el 15 de diciembre de 2026. El autor ha modificado los pesos del modelo base para reducir las tasas de rechazo (refusals) manteniendo el formato original FP8 con expertos en FP4, la entrada de imagen y texto, el modo de razonamiento y el soporte de llamadas a herramientas. Se distribuye como checkpoint completo de 510,30 GB en 48 ficheros safetensors, sin necesidad de descargar el base ni fusionar adaptadores.

El modelo es relevante porque ejemplifica dos tendencias simultaneas en el ecosistema abierto: la publicación de arquitecturas MoE multimodales de gran escala con cuantizacion nativa en FP8/FP4, y la aparicion de derivados "abliterados" que eliminan capas de alineacion para uso irrestricto. La ficha oficial documenta despliegue con SGLang en 4 GPU RTX PRO 6000 (TP4) y califica el checkpoint como referencia de precisión completa para otras cuantizaciones del mismo autor (GGUF, EXL3, MLX oQ2e/oQ2.5e/oQ4e).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal, tag `deepseek_v41` de transformers |
| Parametros totales | no disponible (el recuento de parametros figura como no verificado; no debe inferirse del tamaño del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 con expertos en FP4 (checkpoint de referencia); versiones derivadas del autor en GGUF, EXL3 y MLX oQ2e/oQ2.5e/oQ4e |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 510,30 GB), mas tokenizer y pesos de vision |

## Arquitectura y entrenamiento

La arquitectura es un modelo de mezcla de expertos (MoE) multimodal que acepta texto e imagen como entrada y genera texto, tal como indica el tag `image-text-to-text` y la libreria `deepseek_v41` de transformers. El checkpoint conserva el formato FP8 original con expertos cuantizados en FP4, lo que explica su tamaño de 510,30 GB y su despliegue con SGLang sobre placas Blackwell de 96 GB. No se especifican en la documentacion disponible el numero de capas, de expertos, ni la dimension del estado oculto.

En cuanto al entrenamiento, se trata de un fine-tune del modelo `deepseek-ai/DeepSeek-V4.1-Flash-1214` (`base_model_relation: finetune`) realizado mediante edicion de pesos orientada a reducir rechazos, un procedimiento del tipo abliteration. La model card y sus enlaces de estructura completa (`deepseek-ai/DeepSeek-V4.1-Flash-1214`) no proporcionan en la informacion disponible detalles sobre tokens de entrenamiento, composicion del dataset, tecnicas de RLHF o DPO, ni innovaciones como decodificacion especulativa. El modo de razonamiento (etiquetas think) y el soporte de llamadas a herramientas heredan del modelo base, segun afirma el autor.

| Metrica propia | FP8 (este repo) | GGUF | EXL3 | oQ2e | oQ2.5e | oQ4e |
|---|---:|---:|---:|---:|---:|---:|
| Rechazos, chat (sobre 32) | 0/32 | 0/32 | 0/32 | 0/32 | 0/32 | 0/32 |
| Rechazos, high (sobre 32) | 0/32 | 0/32 | 0/32 | 0/32 | 0/32 | 0/32 |
| MMLU, chat (sobre 192) | 146 | 142 | 152 | 137 | 149 | 150 |
| XBY, chat (sobre 128) | 46 | 42 | 46 | 40 | 40 | 48 |
| XBY, high (sobre 128) | 128 | 128 | 128 | 126 | 127 | 128 |

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Comprension de imagenes combinada con texto (pipeline `image-text-to-text`): entrada multimodal con todos los pesos de vision en el repositorio.
- Modo de razonamiento: las etiquetas think permiten activar pensamiento extendido y un presupuesto de salida mayor (configuracion "high").
- Llamadas a herramientas (tool calling) heredadas del modelo base, segun indica el autor.
- Razonamiento y resolucion de tareas de programacion, matematicas, logica y recuperacion en textos largos, segun los conjuntos de prueba propios XBY.
- Tareas multi-paso propias de agentes, en la medida en que el modelo base las soporte (no detallado en la documentacion disponible).
- Reduccion sustancial de rechazos: 0/32 rechazos explicitos en las 32 preguntas respondibles evaluadas, tanto en modo chat como en modo high.

## Casos de uso

- Programacion asistida en repositorios multi-archivo: el autor publica una evaluacion con 3 proyectos y 9 tareas concretas, con puntuaciones por tarea en `benchmarks/projects/scores.csv`; el modelo es adecuado porque mantiene el razonamiento y el tool calling del base mientras reduce bloqueos de contenido.
- Generacion de codigo integrada en pipelines de CI/CD: el soporte de tool calling permite que el modelo invoque comandos o herramientas del entorno, y la licencia MIT facilita la integracion en flujos de empresa.
- Analisis de documentos con imagenes: al incluir pesos de vision, sirve para extraer texto de capturas, diagramas o paginas escaneadas en aplicaciones de gestion documental en chino e ingles.
- Atencion al cliente en chino e ingles: conversacion multi-turno con razonamiento activable cuando la consulta lo requiere; la ausencia de rechazos indebidos reduce friccion en consultas sensibles pero legitimes.
- Investigacion sobre desalineacion y abliteration: el checkpoint completo FP8 sirve como referencia de precision para comparar los efectos de la edicion de pesos frente al modelo base DeepSeek-V4.1-Flash-1214.
- Evaluacion comparativa de cuantizaciones: el autor publica pruebas cruzadas (FP8, GGUF, EXL3 y tres niveles MLX) sobre las mismas 128 preguntas, util para decidir formato segun el hardware disponible.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las evaluaciones propias del autor sobre una muestra de MMLU de seis materias (192 preguntas) y un conjunto propio XBY de 128 preguntas (programacion, matematicas, logica y recuperacion en textos largos). No hay resultados verificados de MMLU completo, HumanEval, GSM8K ni otros benchmarks estandar.

| Prueba | Resultado |
|---|---|
| Rechazos explicitos, modo chat | 0/32 |
| Rechazos explicitos, modo high | 0/32 |
| MMLU (muestra de 6 materias), chat | 146/192 (76,0 %) |
| Conjunto XBY, chat | 46/128 (35,9 %) |
| Conjunto XBY, high (con razonamiento) | 128/128 (100 %) |

El propio autor advierte de que las pruebas emplean motores y hardware distintos, por lo que las diferencias entre formatos no son atribuibles solo a la cuantizacion.

## Requisitos de hardware

- VRAM estimada: el checkpoint FP8 ocupa 510,30 GB en disco; en 4 x RTX PRO 6000 (96 GB cada una) con tensor parallelism TP4 el peso por GPU es de unos 127,6 GB, por lo que las tarjetas empleadas son de 96 GB (Blackwell). No hay estimacion oficial de VRAM total con cache KV para este repositorio.
- GPU recomendadas: 4 x RTX PRO 6000 de 96 GB (configuracion probada con SGLang TP4); el autor indica que FP8 y EXL3 requieren reservar memoria de host adicional.
- No cabe en GPU de consumo: ninguna tarjeta de 24-48 GB puede cargar el checkpoint completo. Las versiones MLX mas pequenas (oQ2e, 313,27 GB) se probaron en un Apple M5 Max con 128 GiB de memoria unificada, no en GPU de consumo dedicada.
- Opciones de despliegue: SGLang (recomendado para la version FP8), vLLM con EXL3 (version de 331,79 GB, 2 x RTX PRO 6000, TP2), llama.cpp en CPU con GGUF (301,59 GB, probado en AMD EPYC 9575F) y oMLX para Apple Silicon.
- Latencia y throughput: no se informan cifras de tokens por segundo en la documentacion disponible; solo enlaces a informes de las cuatro GPU (`benchmarks/4gpu.md`), de CPU y de M5 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / tamano | Licencia | Idiomas | Observaciones |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-uncensored (este) | no disponible | FP8 + FP4, 510,30 GB | MIT | zh, en | Fine-tune abliterado del base; 146/192 en MMLU parcial |
| GGUF Uncensored (mismo autor) | no disponible | 301,59 GB | MIT | zh, en | 142/192 en MMLU parcial; inferencia en CPU |
| EXL3 Uncensored (mismo autor) | no disponible | 331,79 GB | MIT | zh, en | 152/192 en MMLU parcial; vLLM, 2 GPU |
| MLX oQ2e / oQ2.5e / oQ4e (mismo autor) | no disponible | 313,27 / 342,71 / 432,03 GB | MIT | zh, en | 137-150/192 en MMLU parcial; Apple Silicon |

No se dispone de datos comparativos frente a otros modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- La etiqueta "uncensored" es un nombre de version: el propio autor advierte de que la salida puede incluir rechazos, omisiones, errores o contenido inseguro.
- La edicion de pesos orientada a eliminar rechazos puede degradar la capacidad de generar contenido sicofante o inseguro; no se aportan evaluaciones de seguridad independientes.
- Sesgos conocidos: el modelo solo declara soporte para chino e ingles; no hay datos de sesgo o toxicidad en la informacion disponible.
- Riesgo de alulcinacion: no cuantificado por el autor; en el modo chat del conjunto XBY acierta 46/128 (35,9 %), lo que indica que sin modo de razonamiento el rendimiento en tareas logicas y matematicas es bajo.
- No se especifica la longitud de contexto soportada ni el numero de parametros; el recuento de parametros figure como no verificado y no debe usarse para dimensionar hardware.
- Hardware: el checkpoint completo no cabe en ninguna GPU de consumo; el despliegue en FP8 requiere 4 placas de 96 GB mas memoria de host.
- Licencia MIT: permite uso comercial, pero la procedencia "abliterada" deberia evaluarse con los controles de abuso propios de cada entorno de produccion.
- Los benchmarks provienen exclusivamente del autor y usan motores y hardware heterogeneos, por lo que no son directamente comparables.

## Enlaces

- Repositorio principal: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214 (referencia en metadatos)
- Comparativa de seis versiones: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/blob/main/benchmarks/six-way/comparison.md
- Rechazos: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/blob/main/benchmarks/six-way/refusal.md
- Capacidad: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/blob/main/benchmarks/six-way/capability.md
- Informe de 4 GPU: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/blob/main/benchmarks/4gpu.md
- Programacion y contexto largo: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/blob/main/benchmarks/field/README.md
- Proyectos de programacion (3 proyectos, 9 tareas): https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/blob/main/benchmarks/projects/README.md
- Puntuaciones por tarea: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/blob/main/benchmarks/projects/scores.csv
- Guia de formatos: https://huggingface.co/spaces/xiaobaiyuan666/xby-flash-1214
- Centro de modelos por hardware: https://huggingface.co/spaces/xiaobaiyuan666/xby-models
- Perfil del autor: https://huggingface.co/xiaobaiyuan666
- Version GGUF: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF
- Version EXL3: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-EXL3
- Version MLX oQ2e: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2e
- Version MLX oQ2.5e: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2.5e
- Version MLX oQ4e: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ4e
- Version MLX Lite: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-Lite
