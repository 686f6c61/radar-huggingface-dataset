# WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-v3

## Resumen

DeepSeek-V4.1-Flash-1017 es un modelo de lenguaje de tipo mezcla de expertos (MoE) de 763.000 millones de parametros, desarrollado por DeepSeek y distribuido en formato GGUF cuantizado por el laboratorio ISTA-DASLab. Esta ficha concreta corresponde al artefacto IQ1_M preparado por WaveCut para el motor de inferencia NInfer-all (un fork de NInfer), con un peso medio de 1,75 bits por parametro sobre los 551.900 millones de parametros del backbone. El modelo combina 40 bloques de 384 expertos enrutados (6 activos por token), un experto compartido, hiper-conexiones de cuatro flujos, atencion latente con ventana de 128 posiciones mas latentes comprimidas seleccionadas por indexador, dos bloques Engram que anaden filas de una tabla de n-gramas de 196.600 millones de parametros, y una torre de vision que convierte cada imagen en un tramo de posiciones de prompt.

Su relevancia practica radica en que permite ejecutar un modelo de esta escala en una unica GPU de 24 GB, manteniendo los expertos enrutados en memoria de host fijada o transmitiendolos desde disco, con hasta ocho peticiones concurrentes, reutilizacion de prefijo de prompt, llamadas a herramientas en formato OpenAI, salida estructurada y borrador especulativo DSpark. Es, por tanto, un artefacto orientado a experimentacion y despliegue local de un MoE de frontera bajo una licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion latente, hiper-conexiones de cuatro flujos, bloques Engram y torre de vision |
| Parametros totales | 763.000 millones (551.900 millones en el backbone) |
| Parametros activos | No disponible (6 de 384 expertos enrutados activos por token, mas un experto compartido) |
| Longitud de contexto | No disponible (la atencion latente usa ventana de 128 posiciones mas latentes comprimidas seleccionadas por indexador) |
| Tipos de cuantizacion | IQ1_S (55 de 80 bancos), IQ1_M (12), IQ2_XXS (11), IQ2_S (2); expertos compartidos Q5_K; atencion latente Q8_0/Q5_K; router, compresores, indexadores y matrices de hiper-conexion FP32; normas y attention sinks FP32; proyecciones Engram Q5_K |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (artefacto NInfer v3, con bloques ggml por tensor y borrador DSpark en STQ) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE dispersa: 40 bloques con 384 expertos enrutados cada uno, de los que se activan 6 por token, acompanados de un experto compartido. La atencion es latente, con una ventana local de 128 posiciones combinada con latentes comprimidas seleccionadas mediante un indexador. Las hiper-conexiones de cuatro flujos sustituyen a las conexiones residuales convencionales. Los dos bloques Engram anaden filas de una tabla de n-gramas de 196.600 millones de parametros, que en este artefacto se descarga por separado en formato IQ4_NL (unico formato de fila que NInfer-all lee para este modelo) y se lee desde disco, por lo que ocupa espacio de almacenamiento y no de VRAM. La torre de vision transforma cada imagen en un tramo de posiciones de prompt.

La cuantizacion es mixta y por tensor: el GGUF asigna un tipo ggml a cada tensor y este artefacto conserva los bloques byte a byte, multiplicandolos el motor in situ. El peso medio resultante es de 1,75 bits por parametro sobre el backbone. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Como innovaciones tecnicas destacables, el artefacto incorpora decodificacion especulativa mediante el borrador DSpark en STQ (procedente del paquete Sushi de beamster) y context-lookup drafting, ademas de computo hibrido CPU-GPU de expertos ausentes durante la decodificacion.

## Capacidades

- Generacion de texto y razonamiento, con modo de razonamiento activable.
- Procesamiento de imagenes mediante torre de vision (pipeline image-text-to-text, flag `--vision`).
- Llamadas a herramientas en formato DSML devueltas como tool calls compatibles con OpenAI.
- Salida estructurada.
- Decodificacion especulativa con borradores DSpark (`--spec dspark`) y context-lookup drafting.
- Servicio concurrente de hasta ocho peticiones con reutilizacion de prefijo de prompt.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente multimodal local: el modelo acepta imagenes y texto en el mismo prompt gracias a la torre de vision, lo que permite construir un asistente de analisis documental o de capturas que corre en una unica GPU de 24 GB.
- Atencion al cliente automatizada: con hasta ocho peticiones concurrentes y reutilizacion de prefijo de prompt, se puede servir un chatbot multi-turno con system prompt largo cacheado, reduciendo el coste de prefill.
- Agentes con herramientas: las llamadas DSML se exponen como tool calls de OpenAI, de modo que el modelo se integra directamente en frameworks de agentes existentes sin adaptadores propios.
- Generacion de codigo asistida en pipelines: la salida estructurada y el soporte de tool calling permiten integrarlo en flujos de CI/CD que requieran respuestas en JSON o invocaciones a funciones.
- Extraccion estructurada de informacion: la combinacion de salida estructurada y modo de razonamiento es adecuada para convertir documentos o imagenes en registros JSON validados.
- Investigacion sobre cuantizacion extrema: el artefacto sirve para estudiar el comportamiento de un MoE de 763.000 millones de parametros a 1,75 bits por peso, comparando IQ1_S, IQ1_M, IQ2_XXS e IQ2_S dentro del mismo modelo.
- Despliegue en estaciones de trabajo con GPU consumer: con expertos en memoria de host fijada o transmitidos desde disco, es posible ejecutar el modelo en equipos con RTX 3090, RTX 4090, RTX 5090 o RTX Pro 6000.
- Evaluacion de decodificacion especulativa: el borrador DSpark en STQ permite medir aceleraciones de decodificacion frente a la generacion sin borrador en el mismo host.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una imagen comparativa de velocidad de decodificacion y prefill entre NInfer y Strata en el mismo host con RTX 4090, pero no se proporcionan cifras numericas en el texto.

## Requisitos de hardware

- VRAM: el artefacto esta disenado para ejecutarse en una unica GPU de 24 GB, con los expertos enrutados en memoria de host fijada o transmitidos desde el archivo GGUF. El repositorio ocupa 125,8 GB en disco.
- GPU recomendadas segun las etiquetas del autor: RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000.
- Cabe en GPU consumer: si, en las tarjetas de 24 GB citadas, siempre que se acepte el coste de transferencia de expertos desde host o disco.
- Opciones de despliegue: exclusivamente NInfer-all, el fork `iamwavecut/ninfer-all` (rama `master`, build compatible 2026-12-17.4 o posterior al commit `673e3e618`), disponible en releases de GitHub o como imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estandar de NInfer rechazan el archivo.
- Latencia y throughput: no disponible en cifras; la model card solo muestra una comparativa grafica de velocidad frente a Strata en RTX 4090.
- Almacenamiento adicional: la tabla Engram se descarga aparte desde `WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all` y se lee desde disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017 (original) | 763.000 M (MoE) | No disponible | No disponible | No disponible | Modelo base de DeepSeek |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF | 763.000 M (MoE) | No disponible | No disponible | GGUF | GGUF de referencia del que deriva este artefacto |
| Este artefacto (WaveCut IQ1_M, NInfer v3) | 763.000 M (MoE), 1,75 bits/peso en backbone | No disponible | MIT | GGUF + borrador DSpark STQ | Requiere NInfer-all |

No se dispone de datos de rendimiento de los modelos comparados en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Compatibilidad restringida: las builds estandar de NInfer rechazan este archivo; solo funciona con NInfer-all, la rama `master` de `iamwavecut/ninfer-all`, desde el commit `673e3e618` o con el build 2026-12-17.4.
- Cuantizacion extrema: 1,75 bits por parametro en el backbone implica una degradacion de calidad no cuantificada en la informacion disponible; los expertos enrutados usan mayoritariamente IQ1_S.
- Dependencia externa: la tabla Engram debe descargarse por separado en IQ4_NL; sin ella el modelo no opera completo.
- Rendimiento dependiente de E/S: con expertos en host o disco, la latencia de decodificacion depende del ancho de banda PCIe y del almacenamiento.
- Riesgo de alucinacion: no se documenta en la informacion disponible, pero es esperable en un modelo cuantizado a este nivel; conviene validar salidas en produccion.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no hay garantia documentada de cobertura multilingue.
- Licencia MIT: permite uso comercial, pero el modelo base y el GGUF de origen tienen condiciones no detalladas en la informacion proporcionada; conviene revisarlas antes de produccion.
- La model card del autor incluye una solicitud de patrocinio y avisos de mantenimiento del fork; el soporte a largo plazo del motor no esta garantizado.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-v3
- Modelo base GGUF: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Modelo original DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Tabla Engram: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Build compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit con soporte STQ: https://github.com/iamwavecut/ninfer-all/commit/673e3e6186e16d145d76ecbfd17d1097c5868a1c
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
- Papers referenciados en las etiquetas: arxiv:2604.18556 y arxiv:2605.00649
