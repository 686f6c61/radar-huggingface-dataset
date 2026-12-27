# skyline624/Seren-SM8550

## Resumen

Seren SM8550 es un repositorio de dos variantes experimentales derivadas de LiquidAI/LFM3-VL-2B, un modelo vision-lenguaje de 2 000 millones de parametros de Liquid AI, a partir de la conversion comunitaria litert-community/LFM3-VL-2B-LiteRT (revision f100a8b9ad22625ed5d15c8ca3c521802827e231). El autor, skyline624, ha recompilado y requantizado los grafos para el SoC Qualcomm SM8550 (Snapdragon 8 Gen 2) con QAIRT 2.53.0.261127, con el objetivo de habilitar ejecucion en NPU/GPU de dispositivos moviles mediante el formato LiteRT-LM (archivos .litertlm).

El problema que aborda es el despliegue on-device de un modelo multimodal de 2B en hardware Android con aceleracion Qualcomm: el decodificador de texto se mantiene en INT4 (por bloques en una variante, por canal en la otra) con contexto de 4 096 tokens, y el codificador de vision se sustituye por una version precompilada para SM8550. Resulta relevante porque documenta el proceso de delegacion de operaciones en NPU (694/694 operaciones delegadas en la variante vision-SM8550) y los recuentos de grafos, aunque el propio autor advierte que no garantiza la ejecucion real en NPU ni la calidad numerica de las respuestas.

El repositorio tiene 3,7 GB, 0 descargas y 0 likes en el momento de la consulta, y se distribuye bajo LFM Open License v1.0. No se aportan datos de evaluacion de calidad, idiomas ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de LFM3-VL-2B (modelo vision-lenguaje con decodificador de texto y codificador de vision); arquitectura exacta del backbone no disponible |
| Parametros totales | 2B (segun nombre del modelo base LFM3-VL-2B) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | 4 096 tokens (ctx4096 en ambos archivos) |
| Tipos de cuantizacion | INT4 por bloques (variante vision-SM8550); INT4 por canal (variante text-vision-SM8550) |
| Idiomas soportados | No disponibles |
| Licencia | LFM Open License v1.0 (license: other) |
| Formato de pesos | LiteRT-LM (.litertlm), precompilado para Qualcomm SM8550 con QAIRT 2.53.0.261127 |

Tabla de artefactos del repositorio:

| Archivo | Tamano (bytes) | SHA-256 |
|---|---:|---|
| LFM3-VL-2B_INT4_ctx4096_vision-SM8550.litertlm | 1 766 457 344 | 045f3135134cc5e2dde61ca33fbad2ab54bbf5233cabeff26c89164c0b00f705 |
| LFM3-VL-2B_INT4-channel_ctx4096_text-vision-SM8550.litertlm | 1 953 988 608 | c12cbdadb89f3dd53261a4a127c7ec5348c1445f839fc6e40d03faa3e9d4ae9e |

## Arquitectura y entrenamiento

Ambas variantes parten de LFM3-VL-2B de Liquid AI y de su conversion a LiteRT-LM. La variante vision-SM8550 conserva el decodificador de texto cuantizado en INT4 por bloques, con contexto de 4 096 tokens y ejecucion prevista en GPU o CPU, y sustituye el codificador de vision por una version compilada para Qualcomm SM8550 con QAIRT 2.53.0.261127; la compilacion reporto 694 operaciones delegadas sobre 694, y el adaptador de vision permanece en CPU.

La variante text-vision-SM8550 requantiza el texto a INT4 por canal a partir de la version por bloques y precompila tambien el decodificador para SM8550 v73 con QAIRT 2.53.0. Se confirman 67 grafos: los grafos decode y prefill_1 contienen cada uno un DISPATCH_OP; las firmas de prefill de 4 a 1024 contienen cada una 13 DISPATCH_OP y 22 DYNAMIC_UPDATE_SLICE fuera de particion. El codificador de vision tambien se compila para SM8550 y su adaptador permanece en CPU. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) en la documentacion proporcionada.

## Capacidades

- Generacion de texto y procesamiento de imagenes, heredadas de LFM3-VL-2B (modelo vision-lenguaje): el repositorio incluye codificador de vision y decodificador de texto.
- Contexto de hasta 4 096 tokens para conversaciones o documentos de tamano moderado.
- Ejecucion on-device precompilada para el SoC Qualcomm SM8550 (GPU/NPU/CPU via LiteRT-LM), con delegacion de operaciones registrada en compilacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, audio, etc.): no disponibles.

## Casos de uso

- Asistente multimodal en movil Qualcomm SM8550: ejecutar un modelo vision-lenguaje de 2B directamente en el dispositivo para describir imagenes o responder preguntas sobre capturas y fotos, aprovechando el formato .litertlm precompilado para el SoC.
- Clasificacion y etiquetado de imagenes en campo sin conexion: el modelo puede procesar imagenes capturadas por la camara del telefono y generar descripciones o etiquetas, con un contexto de 4 096 tokens suficiente para lotes pequenos de prompts.
- Accesibilidad en dispositivos moviles: lectura de documentos o carteles mediante el codificador de vision y respuestas en texto para usuarios con discapacidad visual, con latencia local y sin enviar datos a la nube.
- Prototipado de pipelines LiteRT-LM para Qualcomm: sirve como referencia tecnica para ingenieros que quieran reproducir la compilacion con QAIRT y analizar los recuentos de grafos DISPATCH_OP y DYNAMIC_UPDATE_SLICE.
- Evaluacion de cuantizacion INT4 por bloques frente a INT4 por canal en el dispositivo: comparar las dos variantes en tareas de texto y vision para medir impacto de la requantizacion en calidad y consumo.
- Investigacion sobre delegacion de operaciones en NPU: los datos de compilacion (694/694 operaciones delegadas, 67 grafos) permiten estudiar cobertura de particionado en SM8550 con QAIRT 2.53.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el exito de la compilacion y los recuentos de grafos no demuestran ni la ejecucion efectiva en el NPU ni la calidad numerica de las respuestas.

## Requisitos de hardware

- VRAM/tamano en memoria: los archivos .litertlm ocupan aproximadamente 1,77 GB (vision-SM8550) y 1,95 GB (text-vision-SM8550); el repositorio completo es de 3,7 GB.
- Hardware objetivo: Qualcomm SM8550 (Snapdragon 8 Gen 2), con ejecucion prevista en GPU o CPU y grafos compilados para NPU/GPU del SoC (SM8550 v73 en la variante text-vision-SM8550).
- Cabe en consumer GPU de escritorio: no es el objetivo del formato; no disponible.
- Entorno de despliegue: LiteRT-LM con bibliotecas Qualcomm compatibles con el dispositivo (no incluidas en el repositorio).
- GPUs de servidor recomendadas (A100, H100, RTX 4090): no aplicable a este formato; no disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Alternativas de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles para el formato .litertlm; el modelo base LiquidAI/LFM3-VL-2B puede consultarse en su propio repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| skyline624/Seren-SM8550 | 2B | 4 096 | LiteRT-LM precompilado para SM8550 (QAIRT 2.53.0) | LFM Open License v1.0 | Repo HF con 2 archivos .litertlm, 0 descargas |
| LiquidAI/LFM3-VL-2B | 2B | no disponible | Pesos originales del modelo vision-lenguaje | LFM Open License v1.0 | Modelo base de Liquid AI en Hugging Face |
| litert-community/LFM3-VL-2B-LiteRT | 2B | no disponible | Conversion LiteRT-LM comunitaria (revision f100a8b9...) | LFM Open License v1.0 | Repo comunitario en Hugging Face |

No se dispone de datos de rendimiento comparativo ni de otros modelos de la misma categoria y formato en la informacion proporcionada.

## Limitaciones y advertencias

- Experimental: el autor advierte que los archivos no garantizan compatibilidad con LiteRT-LM ni con el dispositivo, y que la compilacion exitosa no demuestra ejecucion efectiva en NPU ni calidad numerica.
- Requiere un entorno LiteRT-LM con bibliotecas Qualcomm compatibles con el dispositivo; no se incluyen en el repositorio.
- Licencia: LFM Open License v1.0 (license: other); hay que consultar sus condiciones antes de cualquier uso o redistribucion, incluido el comercial.
- Contexto limitado a 4 096 tokens, lo que restringe conversaciones largas y documentos extensos.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion inherente a modelos de 2B cuantizados en INT4; sin evaluacion publicada en este repositorio.
- La requantizacion por canal (text-vision-SM8550) frente a por bloques (vision-SM8550) puede alterar la calidad numerica; no se aportan metricas al respecto.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni reportes de uso.
- Atribucion: el modelo original y su licencia pertenecen a Liquid AI; la conversion base a los autores de litert-community.

## Enlaces

- Repositorio del modelo: https://huggingface.co/skyline624/Seren-SM8550
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/LICENSE
- Conversion LiteRT-LM base: https://huggingface.co/litert-community/LFM3-VL-2B-LiteRT
- Revision exacta de la conversion: https://huggingface.co/litert-community/LFM3-VL-2B-LiteRT/tree/f100a8b9ad22625ed5d15c8ca3c521802827e231
