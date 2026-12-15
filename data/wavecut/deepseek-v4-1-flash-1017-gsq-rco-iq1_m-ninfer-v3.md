# WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-v3

## Resumen

DeepSeek-V4.1-Flash-1017 es un modelo de mezcla de expertos (MoE) de 763.000 millones de parámetros desarrollado por DeepSeek, con 551.900 millones de parámetros en el backbone y una tabla Engram de n-gramas de 196.600 millones de parámetros adicional. Esta ficha corresponde a un artefacto cuantizado de terceros: WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-v3, una conversión a formato GGUF con cuantización mixta (media de 1,75 bits por peso sobre el backbone) publicada por el usuario WaveCut sobre el GGUF de ISTA-DASLab.

El artefacto está diseñado exclusivamente para NInfer-all, un fork de NInfer mantenido por iamwavecut; la versión estándar de NInfer rechaza el archivo porque la familia del modelo y los formatos `gguf_*` solo existen en esa línea de desarrollo. El objetivo del paquete es ejecutar un modelo de 763B en una única GPU de 24 GB manteniendo los expertos enrutados en memoria del host o transmitiéndolos desde disco, con hasta ocho peticiones concurrentes, reutilización de prefijos, razonamiento, llamadas a herramientas, salida estructurada, visión y decodificación especulativa DSpark.

La relevancia actual del artefacto radica en que demuestra una vía práctica para servir modelos MoE de escala frontera en hardware de consumo (RTX 3090, 4090, 5090, RTX Pro 6000) mediante cuantización extrema IQ1 y offloading selectivo de expertos, a costa de depender de un motor de inferencia específico y no estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con attention latente, hyper-connections de cuatro flujos, bloques Engram y torre de visión |
| Parametros totales | 763B (551,9B en el backbone + 196,6B en la tabla Engram de n-gramas) |
| Parametros activos | No disponible (40 bloques de 384 expertos enrutados, 6 activos por token, más un experto compartido) |
| Longitud de contexto | No disponible (ventana de attention latente de 128 posiciones más latentes comprimidas seleccionadas por indexador) |
| Tipos de cuantizacion | Mixta: IQ1_S (55 de 80 bancos), IQ1_M (12), IQ2_XXS (11), IQ2_S (2) en expertos enrutados; Q5_K en expertos compartidos, proyecciones de attention y Engram; Q8_0 en query y down-projection latente; FP32 en router, compresores, indexadores, hyper-connections, normas y sinks; STQ para el drafter DSpark. Media de 1,75 bits por peso en el backbone |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (motor NInfer-all v3); tabla Engram separada en IQ4_NL |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1017 es un MoE de 763B parámetros con 40 bloques de 384 expertos enrutados (6 activos por token) más un experto compartido. Incorpora attention latente sobre una ventana de 128 posiciones combinada con latentes comprimidas seleccionadas por un indexador, hyper-connections de cuatro flujos y dos bloques Engram que añaden filas de una tabla de n-gramas de 196,6B parámetros. Dispone además de una torre de visión que convierte cada imagen en un tramo de posiciones del prompt.

El artefacto de WaveCut conserva byte a byte los bloques ggml de cada tensor del GGUF de ISTA-DASLab y el motor multiplica los bloques in situ. Los expertos enrutados mantienen la asignación de tipos por bloque y proyección (IQ1_S, IQ1_M, IQ2_XXS, IQ2_S), con las filas gate de cada experto seguidas de sus filas up para que cada experto ocupe un rango contiguo de bytes. El router, compresores, indexadores y matrices de hyper-connection se ensanchan de BF16/F16 a FP32. Desde el 27 de octubre el archivo incluye el drafter DSpark en STQ del paquete Sushi de beamster, que requiere la build `master` de NInfer-all desde el commit `673e3e618`. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento activable.
- Procesamiento de imágenes mediante la torre de visión (pipeline image-text-to-text, flag `--vision`).
- Llamadas a herramientas: las llamadas DSML se devuelven como tool calls en formato OpenAI.
- Salida estructurada.
- Decodificación especulativa con borradores DSpark (`--spec dspark`) y drafting por búsqueda en contexto.
- Servicio concurrente de hasta ocho peticiones con reutilización de prefijos de prompt.
- Ejecución híbrida GPU/CPU: con expertos en memoria del host, hilos de CPU calculan parte de los expertos ausentes de cada paso de decodificación mientras la GPU copia el resto.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local de un modelo frontera en una sola GPU de consumo: con los expertos enrutados en memoria del host o transmitidos desde disco, el modelo puede servirse en una RTX 3090, 4090 o 5090 de 24 GB, lo que permite experimentar con un MoE de 763B sin infraestructura de centro de datos.
- Asistente de código con tool calling: las llamadas DSML se exponen como tool calls de OpenAI, de modo que el modelo puede integrarse en flujos de edición de código, ejecución de comandos y consulta de APIs dentro de pipelines de desarrollo.
- Atención al cliente multi-turno: el servidor admite hasta ocho peticiones concurrentes y reutilización de prefijos de prompt, lo que reduce el coste de prompts de sistema largos en conversaciones repetidas.
- Análisis de documentos con imágenes: la torre de visión convierte cada imagen en posiciones del prompt, permitiendo preguntas sobre capturas, diagramas o documentos escaneados junto con texto.
- Extracción de datos estructurados: la salida estructurada facilita generar JSON validado para pipelines de ingestión, clasificación o rellenado de formularios.
- Aceleración de decodificación en producción: el drafter DSpark en STQ y el drafting por búsqueda en contexto reducen la latencia por token en cargas de generación larga, según la comparativa de velocidad incluida en la model card frente a Strata en un mismo host con RTX 4090.
- Investigación sobre cuantización extrema: el artefacto sirve como banco de pruebas para estudiar el impacto de IQ1/IQ2 en un MoE de gran escala y para comparar estrategias de offloading de expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una imagen comparativa de velocidad de decodificación y prefill entre NInfer y Strata en un mismo host con RTX 4090, pero sin cifras textuales en la información proporcionada.

## Requisitos de hardware

- VRAM: el artefacto está diseñado para ejecutarse en una única GPU de 24 GB con los expertos enrutados en memoria del host o transmitidos desde el archivo; la tabla Engram se lee desde disco y ocupa espacio de almacenamiento, no de VRAM.
- GPU objetivo declaradas en las etiquetas: RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000.
- Almacenamiento: el repositorio ocupa 505,8 GB; la tabla Engram IQ4_NL es una descarga separada.
- Memoria del host: necesaria para mantener los expertos enrutados en memoria fijada (pinned) si no se transmiten desde disco.
- Despliegue: exclusivamente NInfer-all (rama `master` de iamwavecut/ninfer-all, build desde el commit `673e3e618` o posterior), disponible en releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. La versión estándar de NInfer rechaza el archivo.
- Latencia y throughput: no disponibles en cifras; la model card remite a una comparativa gráfica frente a Strata en RTX 4090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización del artefacto | Licencia | Motor |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017 (base) | 763B (551,9B backbone + 196,6B Engram) | No disponible | BF16/F16 original | No disponible | No disponible |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF | 763B | No disponible | GGUF GSQ-RCO | No disponible | NInfer-all |
| WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-v3 (este) | 763B | No disponible | GGUF IQ1_M mixto, 1,75 bits/peso en backbone | MIT | NInfer-all v3 |
| WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all | Tabla Engram de 196,6B | No aplica | IQ4_NL | No disponible | NInfer-all |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de motor: el archivo solo funciona con NInfer-all; NInfer estándar lo rechaza. Esto limita la portabilidad y ata el despliegue a un fork mantenido por un único desarrollador.
- Cuantización extrema: 1,75 bits por peso en el backbone (IQ1_S/IQ1_M/IQ2_XXS/IQ2_S) implica una pérdida de calidad no cuantificada en la información disponible; no hay benchmarks que permitan estimar la degradación.
- Descarga adicional obligatoria: la tabla Engram IQ4_NL es un archivo separado y es el único formato de fila que NInfer-all lee para este modelo.
- Requisito de versión: el drafter DSpark en STQ exige una build concreta (commit `673e3e618` o posterior); versiones anteriores no lo soportan.
- Alucinación y sesgos: no hay información publicada sobre sesgos, tasas de alucinación ni evaluación de seguridad en la información disponible.
- Idiomas: no se especifican los idiomas soportados.
- Licencia: el artefacto declara MIT, pero la licencia del modelo base DeepSeek-V4.1-Flash-1017 no se detalla en la información proporcionada; conviene verificar las condiciones del modelo original antes de uso comercial.
- Rendimiento dependiente del host: con expertos en memoria del host o transmitidos desde disco, la latencia depende del ancho de banda PCIe, de la RAM disponible y del número de hilos de CPU.
- Contexto: no se especifica la longitud máxima de contexto efectiva del modelo ni del motor.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-v3
- Modelo base GGUF: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Tabla Engram separada: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit del drafter STQ: https://github.com/iamwavecut/ninfer-all/commit/673e3e6186e16d145d76ecbfd17d1097c5868a1c
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
- Artículos referenciados en las etiquetas: arxiv:2604.18556, arxiv:2605.00649
