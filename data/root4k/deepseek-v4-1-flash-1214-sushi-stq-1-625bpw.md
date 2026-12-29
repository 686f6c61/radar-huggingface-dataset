# root4k/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.625bpw

## Resumen

DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.625bpw es una cuantización independiente del checkpoint DeepSeek-V4.1-Flash-1214 (publicado por DeepSeek el 14 de diciembre), realizada por el usuario root4k directamente a partir de los pesos originales FP8/FP4 mediante la herramienta Bento. El paquete emplea el formato STQ de Sushi, un runtime específico para Apple Silicon con Metal, y está diseñado como perfil de memoria para un Mac Studio de 128 GiB que mantiene en memoria todos los 15.360 expertos enrutados, con visión habilitada y una ventana de 1.048.576 tokens.

La cuantización asignporta 1,625 bits de media a los expertos enrutados (no a todos los tensores) y reduce el peso en disco de 510,30 GB a 325,33 GB, de los cuales 203,07 GB corresponden a dos tablas Engram que permanecen idénticas al original y se sirven desde SSD con caché de filas. El modelo no se puede cargar con Transformers, MLX ni llama.cpp genéricos: requiere Sushi Cooler.

Su relevancia radica en que demuestra ejecución de inferencia MoE de gran escala en hardware de sobremesa con memoria unificada, con una fidelidad medida del 98,05% de coincidencia de siguiente token en el subconjunto de código (502 de 512 posiciones) y del 92,68% en todas las 4.096 posiciones evaluadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), etiqueta deepseek_v41; multimodal imagen-texto |
| Parametros totales | No disponible (recuento de parametros sin verificar; tamano del repo: 325,3 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | STQ a 1,625 bpw (allocacion media de bits en los expertos enrutados); pesos base originales FP8/FP4 |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (89 shards, con indice, configuracion, tokenizer y plantilla de chat) |

Otros datos: expertos enrutados totales: 15.360; concurrencia de slots probada: 4 (con build parcheada de Sushi 2.0.0-preview3); tabla Engram: dos shards de mas de 100 GB cada uno.

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un transformer multimodal de tipo Mixture-of-Experts con 15.360 expertos enrutados, capaz de procesar imagen y texto (pipeline image-text-to-text) con una ventana de contexto de 1.048.576 tokens. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO.

La contribucion de esta ficha es el procedimiento de cuantizacion: a partir de los pesos FP8/FP4 originales se aplico la cuantizacion STQ del runtime Sushi (orientada a Apple Silicon y Metal), con una asignacion media de 1,625 bits por parametro en los expertos enrutados. El autor distingue explicitamente que caben todos los expertos enrutados, pero no el checkpoint completo: las dos tablas Engram (203,07 GB) son byte-identicas al original y se mantienen en SSD detras de una cache de filas, siendo necesarias incluso para inferencia solo de texto. Los tensores restantes ocupan 122,26 GB frente a 307,22 GB del original. El autor declara que la cuantizacion se hizo directamente sobre los pesos originales y no como recuantizacion de otro paquete STQ.

## Capacidades

- Generacion de texto conversacional y multimodal (imagen y texto como entrada; pipeline image-text-to-text).
- Vision: procesamiento de imagenes integrado en el modelo base.
- Razonamiento y generacion de codigo en un contexto de hasta 1.048.576 tokens.
- Soporte de conversacion multiturno mediante plantilla de chat incluida en el repositorio.
- Capacidades de herramientas y agentes: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada; el modelo base no especifica idiomas en esta ficha.
- Ejecucion en Apple Silicon con Metal mediante el runtime Sushi, con planificacion de memoria por ventana y cache de prefijos.

## Casos de uso

- Procesamiento de documentos extensos: con una ventana de 1.048.576 tokens, el modelo puede analizar libros tecnicos, expedientes legales o bases de codigo completas en una sola pasada sin fragmentacion, algo especialmente util en estaciones de trabajo Mac con 128 GiB.
- Asistente de desarrollo local en Mac Studio: la coincidencia del 98,05% de siguiente token en codigo respecto al original permite usar el modelo para autocompletado y revision de codigo en local, sin enviar codigo a servicios externos.
- Analisis de imagenes tecnicas: al soportar entrada imagen-texto, puede extraer informacion de capturas de pantalla, diagramas o documentos escaneados combinados con texto largo en el mismo prompt.
- Investigacion de modelos MoE a gran escala: el paquete sirve como referencia reproducible para estudiar cuantizacion a 1,625 bpw en MoE de 15.360 expertos, con verificacion de integridad mediante SHA256SUMS y metricas de acuerdo de prediccion por prefijo.
- Evaluacion comparativa de cuantizaciones: la tabla de tamanos en disco (original, Sushi 1.75 v2 y este pack) y las metricas de coincidencia permiten medir el impacto de la cuantizacion sobre un checkpoint multimodal concreto.
- Inferencia privada en entornos de escritorio: el despliegue completo sobre SSD local y memoria unificada permite ejecutar un modelo de contexto masivo sin dependencia de la nube, adecuado para datos sensibles.
- Demostracion de concurrencia moderada: con cuatro slots en un build parcheado y planificacion de una ventana completa, puede atender varias peticiones cortas en paralelo cuando caben en memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas aportadas por el autor son de fidelidad de la cuantizacion frente al original, con prefijos emparejados:

| Metrica | Resultado | Ambito |
|---|---|---|
| Coincidencia de siguiente token | 98,05% (502 de 512 posiciones) | Subconjunto de codigo |
| Coincidencia de siguiente token | 92,68% | Todas las 4.096 posiciones evaluadas |

El autor advierte que estas cifras no implican que las respuestas en ejecucion libre ni las tasas de exito en tareas sean identicas.

| En disco (GB decimales) | Original | Sushi 1.75 v2 | Este pack |
|---|---:|---:|---:|
| Archivos de pesos | 510,30 | 332,12 | 325,33 |
| Tablas Engram | 203,07 | 203,07 | 203,07 |
| Todo excepto esos dos shards | 307,22 | 129,04 | 122,26 |

## Requisitos de hardware

- VRAM estimada: el perfil esta disenado para un Mac Studio M4 Max con 128 GiB de memoria unificada; el autor fija 125.000 MiB para Metal y 131.072.000.000 bytes para cada limite VM wire. No hay datos de VRAM para GPU discretas.
- GPU recomendadas: Apple Silicon con Metal (Mac Studio M4 Max, 128 GiB); no se documenta soporte en A100, H100 ni RTX 4090 con este formato.
- Consumer GPU: no disponible; el runtime Sushi es especifico de Apple Silicon y el checkpoint completo requiere almacenamiento externo de al menos 400 GB libres y SSD rapido.
- Opciones de despliegue: exclusivamente Sushi Cooler (no usar Transformers, MLX ni GGUF genericos). El autor recomienda empezar con un slot; el perfil de cuatro slots usa una build parcheada de 2.0.0-preview3 con cambios de scheduling de PR #1626 y reversiones de kernels Metal de PR #1617, compilada con Xcode (SDK macOS 26.2+), Metal Toolchain y Zig 0.17.1. La verificacion se realiza con `SHA256SUMS` sobre los 89 shards.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Este pack (STQ 1.625bpw) | No disponible (repo 325,33 GB) | 1.048.576 | MIT | STQ / Sushi, solo Apple Silicon |
| Original DeepSeek-V4.1-Flash-1214 | No disponible (510,30 GB de pesos) | 1.048.576 | MIT (no confirmado en la informacion) | FP8/FP4, checkpoint completo |
| Sushi 1.75 v2 | No disponible (332,12 GB de pesos) | No disponible | No disponible | STQ 1.75 bpw, Sushi |

La diferencia principal entre el pack y las otras dos variantes es el tamano en disco (325,33 GB frente a 332,12 y 510,30 GB) y la fidelidad medida por coincidencia de siguiente token. El original conserva los pesos sin cuantizar; no hay datos de rendimiento en tareas para ninguna de las tres variantes.

## Limitaciones y advertencias

- No es cargable con cargadores genericos: solo funciona con Sushi Cooler; Transformers, MLX y llama.cpp no son compatibles.
- Las dos tablas Engram (203,07 GB) permanecen en SSD: se necesita un SSD local rapido con al menos 400 GB libres y un sistema de archivos sin limite pequeno por fichero, y son necesarias incluso para texto.
- Perfil agresivo para maquina dedicada: hay que cerrar otros modelos y aplicaciones; el build de cuatro slots es parcheado y la version stock puede rechazar la carga o hacer streaming de expertos.
- La planificacion de memoria del runtime stock podria reservar cuatro ventanas completas, impidiendo el arranque con 128 GiB.
- Las metricas de coincidencia del 98,05% y 92,68% son predicciones con prefijos emparejados, no garantizan calidad equivalente en generacion libre ni en tareas.
- Riesgo de alucinacion: no hay datos especificos de alucinacion para esta cuantizacion; el modelo base de 2026 no tiene benchmarks publicados en la ficha.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; puede haber degradacion en idiomas distintos de los del modelo base.
- Licencia MIT en el paquete de cuantizacion; debe comprobarse la licencia del modelo base antes de uso comercial.
- No hay informacion verificada de parametros totales ni activos; el recuento de parametros del repositorio esta sin verificar.

## Enlaces

- [Hugging Face: root4k/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.625bpw](https://huggingface.co/root4k/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.625bpw)
- [Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214 (checkpoint del 14 de diciembre)](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/1589ebaad349c28fa53ee02584ff0b48c1728522)
- [Sushi Cooler (runtime)](https://github.com/beamivalice/sushi)
- [Pack Sushi 1.75 v2](https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw)
- [Commit base de Sushi](https://github.com/beamivalice/sushi/commit/0ccccec613dc36d8e93364b462fa00006af6b158)
- [Sushi PR #1626](https://github.com/beamivalice/sushi/pull/1626)
- [Sushi PR #1617](https://github.com/beamivalice/sushi/pull/1617)
- [Guia de compilacion upstream para 64 GB Mac](https://github.com/beamivalice/sushi/blob/0ccccec613dc36d8e93364b462fa00006af6b158/docs/dsv41-64gb-mac.md)
- [Guia de instalacion de Sushi](https://github.com/beamivalice/sushi/blob/main/docs/usage.md)
- [Hugging Face CLI](https://huggingface.co/docs/huggingface_hub/en/guides/cli)
