# WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-all

## Resumen

DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-all es un artefacto cuantizado en formato GGUF de la familia DeepSeek-V4.1-Flash-1017, un modelo de mezcla de expertos (MoE) multimodal de 763.000 millones de parametros que acepta entradas de texto e imagen. El artefacto lo publica el usuario WaveCut como conversión para NInfer-all, un fork del motor de inferencia NInfer, y deriva del GGUF publicado por ISTA-DASLab.

El modelo base emplea 40 bloques de 384 expertos enrutados con 6 activos por token, ademas de un experto compartido, hyper-connections de cuatro flujos, atención latente sobre ventanas de 128 posiciones con latentes comprimidos seleccionados por indice, dos bloques Engram que incorporan filas de una tabla de n-gramas de 196.600 millones de parametros y una torre de visión que convierte cada imagen en un rango de posiciones del prompt.

La relevancia de esta conversión radica en que reduce el backbone de 551.900 millones de parametros a 1,75 bits por peso efectivos mediante cuantización mixta (IQ1_S, IQ1_M, IQ2_XXS e IQ2_S en los bancos de expertos, Q5_K en los expertos compartidos) y permite servir el modelo en una única GPU de 24 GB con los expertos enrutados en memoria fijada del host o transmitidos en streaming desde el fichero. Incluye además el drafter DSpark en STQ para decodificación especulativa y requiere específicamente NInfer-all, no la versión upstream de NInfer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con hyper-connections de 4 flujos, atención latente con ventana de 128 posiciones e indexer, 2 bloques Engram y torre de visión |
| Parametros totales | 763.000 millones (backbone de 551.900 millones cuantizado; tabla Engram de 196.600 millones descargada por separado) |
| Parametros activos | 6 de 384 expertos enrutados por token y por bloque (40 bloques) mas experto compartido; no se indica el total de parametros activos |
| Longitud de contexto | No disponible de forma explícita; la atención latente trabaja sobre una ventana de 128 posiciones con latentes comprimidos seleccionados por indice |
| Tipos de cuantizacion | Mixta GSQ-RCO: IQ1_S (55 de 80 bancos), IQ1_M (12), IQ2_XXS (11), IQ2_S (2) en expertos enrutados; Q5_K en expertos compartidos; 1,75 bits/peso sobre el backbone; tabla Engram en IQ4_NL; drafter DSpark en STQ |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (NInfer v3); tabla Engram en fichero GGUF aparte |

## Arquitectura y entrenamiento

El modelo base es un MoE de 763.000 millones de parametros organizado en 40 bloques, cada uno con 384 expertos enrutados (6 activos por token) y un experto compartido. Sobre esa estructura se añaden hyper-connections de cuatro flujos, un mecanismo de atención latente que consulta latentes comprimidos seleccionados por un indexer sobre una ventana de 128 posiciones y dos bloques Engram que amplían la representación con filas de una tabla de n-gramas de 196.600 millones de parametros. La componente visual es una torre de visión que proyecta cada imagen como un tramo de posiciones del prompt, de ahí que el pipeline se anuncie como image-text-to-text.

Esta conversión en concreto no altera los bloques ggml del GGUF de origen: mantiene byte a byte los bloques de cada tensor y el motor de inferencia multiplica los bloques en su lugar. El artefacto incluye además el drafter DSpark en STQ procedente del paquete Sushi de beamster, que habilita decodificación especulativa, y el motor soporta context-lookup drafting como alternativa. Los detalles de entrenamiento del modelo base (tokens, composición del dataset, RLHF o DPO) no aparecen en la información disponible.

## Capacidades

- Generación de texto y razonamiento con modo de razonamiento explícito ("reasoning", según la model card).
- Comprensión de imágenes mediante la torre de visión, activable con el flag `--vision`; cada imagen se convierte en un tramo de posiciones del prompt.
- Tool calling mediante DSML devuelto como tool calls en formato OpenAI.
- Salida estructurada (structured output).
- Decodificación especulativa con drafter DSpark (`--spec dspark`) y context-lookup drafting.
- Atención a peticiones concurrentes: el motor anuncia hasta 64 solicitudes concurrentes con reutilización de prefijos de prompt.
- Ejecución híbrida GPU/CPU: con expertos en memoria del host, hilos de CPU calculan una parte de los expertos no disponibles en cada llamada de decodificación mientras la GPU copia el resto.
- Idiomas soportados: no disponible.

## Casos de uso

- Servicio de conversación multiusuario en una sola GPU de 24 GB: con hasta 64 solicitudes concurrentes y reutilización de prefijos de prompt, el artefacto permite atender un chat con system prompt largo compartido sin recálculo del prefijo.
- Asistente multimodal con imágenes: la torre de visión convierte cada imagen en posiciones de prompt, de modo que un asistente puede describir capturas, diagramas o documentación escaneada junto a preguntas de texto en un mismo turno.
- Integración con agentes y APIs mediante tool calling: DSML se devuelve como tool calls de OpenAI, lo que facilita conectarlo a frameworks de agentes que esperan ese esquema sin capa de traducción.
- Generación de salidas estructuradas en pipelines de extracción: el soporte de structured output permite forzar JSON o esquemas equivalentes en tareas de extracción de entidades, clasificación o rellenado de formularios.
- Inferencia en estaciones de trabajo con RTX 3090, 4090, 5090 o RTX Pro 6000: el reparto entre expertos en memoria fijada del host y streaming desde el fichero permite servir el modelo en GPU de consumo con 24 GB, con hilos de CPU cooperando en cada decodificación.
- Evaluación de razonamiento con decodificación especulativa: activar `--spec dspark` o context-lookup drafting permite medir mejoras de throughput sobre el mismo hardware antes de desplegar en producción.
- Experimentación de investigación sobre cuantización extrema en MoE: el artefacto conserva los bloques ggml originales y permite reproducir el comportamiento de IQ1_S/IQ1_M/IQ2_XXS/IQ2_S sobre el backbone de 551.900 millones sin recomprimir.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una figura (`speed.png`) que compara decodificación y prefill de NInfer y Strata en el mismo host con RTX 4090, pero sin cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM: la model card indica que el modelo se sirve en una única GPU de 24 GB con los expertos enrutados en memoria fijada del host o en streaming desde el fichero. El tamaño total del repositorio es de 125,8 GB, repartido entre pesos cuantizados y drafter.
- GPU recomendadas (según los tags del artefacto): RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000. Con `ninfer-all` en Docker, la imagen `cuda13.4` es la ruta recomendada; `cuda12.9` para Pascal y Volta.
- Cabe en GPU de consumo: sí, en las RTX 3090/4090/5090 de 24 GB, delegando parte de los expertos a RAM del host o a disco.
- Opciones de despliegue: NInfer-all (rama `master`, commit `673e3e618` o posterior), instalable desde sus releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`. NInfer upstream rechaza el fichero porque los formatos `gguf_*` de la familia solo existen en el fork. No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en cifras. El soporte de hasta 64 solicitudes concurrentes, la reutilización de prefijos y la decodificación especulativa con DSpark son los mecanismos de rendimiento anunciados.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion/artefacto | Licencia | Notas |
|---|---|---|---|---|---|
| Este artefacto (WaveCut, IQ1_M NInfer-all) | 763.000 millones (backbone 551,9 M) | No disponible | GGUF, 1,75 bits/peso, drafter DSpark STQ | MIT | Solo NInfer-all, una GPU de 24 GB |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF | 763.000 millones | No disponible | GGUF GSQ-RCO de origen | No indicada en la información | GGUF de referencia del que deriva este artefacto |
| WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-NInfer-all | 763.000 millones | No disponible | GGUF IQ1_M, release del 14 de diciembre de 2026 | MIT | Versión actual tras la actualización del modelo por DeepSeek |
| WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all | Tabla Engram de 196.600 millones | No disponible | GGUF IQ4_NL | No indicada | Dependencia compartida por todas las conversiones; ocupa disco, no VRAM |

## Limitaciones y advertencias

- Compatibilidad restringida: el fichero solo funciona en NInfer-all (rama `master`, commit `673e3e618` o posterior); NInfer upstream lo rechaza. Para el drafter STQ se requiere ese commit o uno posterior.
- Dependencia externa obligatoria: la tabla Engram se descarga por separado y el modelo solo acepta la tabla cuyo digest coincide; está publicada únicamente en IQ4_NL.
- Versión desactualizada: DeepSeek actualizó el modelo el 14 de diciembre de 2026 y la release vigente es la 1214 IQ1_M, con su propia tabla Engram. Este repositorio corresponde al modelo anterior.
- Cuantización extrema: 1,75 bits/peso sobre un backbone de 551.900 millones puede degradar la calidad respecto a los pesos originales; la model card no ofrece comparativas de calidad frente al modelo sin cuantizar.
- Riesgo de alucinación: inherente a los modelos de lenguajes de gran escala; no hay datos de tasas de error publicados en la información disponible.
- Rendimiento condicionado por hardware: con expertos en memoria del host o en streaming, la latencia depende del ancho de banda de PCIe, de la RAM y de los hilos de CPU; no se publican cifras de throughput.
- Idiomas y sesgos: la información disponible no detalla el conjunto de idiomas soportados ni los sesgos del modelo base.
- Licencia MIT: permite uso comercial, aunque no se dispone de información sobre el entrenamiento del modelo base ni de restricciones adicionales de terceros.
- Contexto: la atención latente opera sobre ventanas de 128 posiciones con latentes comprimidos por indexer; la longitud máxima de contexto efectiva no está documentada en la información facilitada.
- Mantenimiento del proyecto: la model card solicita patrocinio para cubrir las rentas de GPU del autor, lo que supone un riesgo de continuidad del soporte al motor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-all
- Modelo base GGUF (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Modelo original DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Tabla Engram compartida: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all
- Release actualizada 1214 IQ1_M: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-NInfer-all
- Tabla Engram de la release 1214: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all
- NInfer upstream: https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit del drafter STQ: https://github.com/iamwavecut/ninfer-all/commit/673e3e6186e16d145d76ecbfd17d1097c5868a1c
- Contacto del autor (patrocinio): https://selit.ski/#contact
- Papers citados en los tags (no incluidos en el contenido facilitado): arXiv:2604.18556 y arXiv:2605.00649
