# WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-v3

## Resumen

DeepSeek-V4.1-Flash-1017 es un modelo de mezcla de expertos (MoE) de 763B parámetros desarrollado por DeepSeek. La variante aquí descrita es un artefacto de cuantización extrema publicado por WaveCut bajo el identificador `WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-v3`, construido sobre el GGUF de ISTA-DASLab y empaquetado en formato NInfer v3. El objetivo es hacer viable la inferencia de un modelo de esta escala en una única GPU de 24 GB, manteniendo los expertos enrutados en memoria de host fijada o transmitiéndolos desde disco.

La arquitectura combina 40 bloques de 384 expertos enrutados (6 activos por token) con un experto compartido, hiperconexiones de cuatro flujos, atención latente sobre una ventana de 128 posiciones más latentes comprimidas seleccionadas por indexador, dos bloques Engram que añaden filas de una tabla de n-gramas de 196,6B parámetros, y una torre de visión que convierte cada imagen en un tramo de posiciones del prompt. El artefacto emplea cuantización mixta: los expertos enrutados usan IQ1_S, IQ1_M, IQ2_XXS e IQ2_S (1,75 bits por peso sobre los 551,9B parámetros del backbone), mientras que routers, compresores, indexadores y matrices de hiperconexión se mantienen en FP32.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de cuantización agresiva que permite ejecutar un modelo de 763B parámetros en hardware de consumo; por otro, incluye decodificación especulativa mediante el drafter DSpark en formato STQ, vision, tool calling compatible con OpenAI y salida estructurada. Es un artefacto experimental orientado a usuarios avanzados de NInfer, no un modelo de propósito general listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con hiperconexiones de cuatro flujos, atención latente (ventana de 128 posiciones + latentes comprimidas seleccionadas por indexador), dos bloques Engram con tabla de n-gramas, y torre de visión |
| Parametros totales | 763B (551,9B en el backbone, 196,6B en la tabla Engram) |
| Parametros activos | 6 de 384 expertos enrutados por token, más experto compartido |
| Longitud de contexto | no disponible (la atención latente opera sobre ventana de 128 posiciones más latentes comprimidas) |
| Tipos de cuantizacion | Expertos enrutados: IQ1_S (55 de 80 bancos), IQ1_M (12), IQ2_XXS (11), IQ2_S (2); expertos compartidos: Q5_K; atención latente: Q8_0 y Q5_K; router/compresores/indexadores/hiperconexión: FP32; proyecciones Engram: Q5_K; tabla de tokens y cabeza de salida: Q5_K; drafter DSpark: STQ (2-4 bits por peso) con vectores Hadamard FP16; torre de visión: BF16 con componentes FP32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (artefacto NInfer v3, librería `ninfer`) |
| Tamano del repo | 505,8 GB |
| Bits por peso | 1,75 bits sobre los 551,9B parámetros del backbone |
| Modelo base | ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF |
| Tabla Engram | Descarga separada: WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-v3 (formato de fila IQ4_NL) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 40 bloques, cada uno con 384 expertos enrutados de los que se activan 6 por token, más un experto compartido. Incorpora hiperconexiones de cuatro flujos, atención latente que combina una ventana local de 128 posiciones con latentes comprimidas seleccionadas por un indexador, y dos bloques Engram que añaden filas de una tabla de n-gramas de 196,6B parámetros. La torre de visión transforma cada imagen en un tramo de posiciones del prompt, con embeddings de parche, normas, sesgos y filas aprendidas de inicio, salto de línea y fin del tramo de imagen.

El artefacto de cuantización preserva los bloques ggml de cada tensor byte a byte; el motor NInfer multiplica los bloques in situ. Los expertos enrutados se almacenan como rangos contiguos de bytes por experto (filas gate seguidas de filas up), lo que facilita el streaming desde disco. El drafter DSpark se incluye en formato STQ con palabras trellis `uint16` (2 bits por peso en los 128 expertos enrutados de cada bloque, 4 bits en las demás matrices) y vectores de signo Hadamard FP16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con modo de razonamiento (reasoning) activable.
- Capacidades de visión: procesamiento de imágenes mediante `--vision`, con cada imagen convertida en un tramo de posiciones del prompt.
- Tool calling en formato DSML devuelto como tool calls compatibles con OpenAI.
- Salida estructurada (structured output).
- Decodificación especulativa mediante el drafter DSpark (`--spec dspark`) y context-lookup drafting.
- Reutilización de prefijo de prompt (prompt-prefix reuse).
- Hasta ocho peticiones concurrentes.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidad de agentes y razonamiento multi-paso: no documentada explícitamente, aunque el tool calling y la salida estructurada lo habilitan.

## Casos de uso

- Inferencia de un modelo de 763B parámetros en una única GPU de 24 GB: manteniendo los expertos enrutados en memoria de host fijada o transmitiéndolos desde el archivo, NInfer permite ejecutar el modelo en tarjetas como RTX 3090, RTX 4090, RTX 5090 o RTX Pro 6000, con los hilos de CPU calculando una parte de los expertos faltantes de cada llamada de decodificación mientras la GPU copia el resto.
- Asistentes con visión en hardware de consumo: la torre de visión integrada permite tareas de image-text-to-text (descripción de imágenes, respuesta a preguntas sobre capturas, extracción de información de documentos escaneados) sin necesidad de un segundo modelo multimodal.
- Automatización de flujos con herramientas: el tool calling compatible con OpenAI y la salida estructurada permiten integrar el modelo en pipelines que requieren llamadas a funciones externas, validación de esquemas JSON y encadenamiento de pasos.
- Servicio multiusuario de bajo coste: con hasta ocho peticiones concurrentes y reutilización de prefijo de prompt, es adecuado para prototipos de atención al cliente o asistentes internos donde el coste de GPU es el factor limitante.
- Investigación en cuantización extrema: el artefacto sirve como referencia reproducible para estudiar el impacto de IQ1_S/IQ1_M/IQ2_XXS/IQ2_S en un MoE de gran escala, comparando la calidad frente a cuantizaciones mayores del mismo modelo base.
- Decodificación especulativa en producción: el drafter DSpark en STQ permite acelerar la generación en entornos con latencia crítica, combinable con context-lookup drafting para cargas de trabajo con prompts repetitivos.
- Razonamiento con contexto largo sobre documentos: la atención latente con indexador y la reutilización de prefijo facilitan el análisis de documentos extensos en sesiones multi-turno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una imagen comparativa de velocidad de decodificación y prefill entre NInfer y Strata sobre el mismo host con RTX 4090, pero no se proporcionan cifras numéricas en el texto.

## Requisitos de hardware

- VRAM estimada: el modelo cabe en una GPU de 24 GB manteniendo los expertos enrutados en memoria de host fijada o transmitiéndolos desde el archivo. La tabla Engram ocupa espacio en disco, no en VRAM.
- GPU recomendadas según los tags del autor: RTX 3090, RTX 4090, RTX 5090, RTX Pro 6000.
- Cabe en GPU de consumo: sí, en las tarjetas anteriores con 24 GB o más.
- Almacenamiento: el repo ocupa 505,8 GB; la tabla Engram es una descarga separada adicional.
- Opciones de despliegue: NInfer-all (rama `master`, build desde el commit `673e3e618` o posterior). Las builds estándar de NInfer rechazan este archivo porque la familia de modelos y los formatos `gguf_*` solo existen en esa línea.
- Latencia y throughput: no disponibles en cifras numéricas; la model card menciona una comparativa gráfica frente a Strata sin valores explícitos.
- Requisito de CPU: con expertos en host, los hilos de CPU calculan una parte de los expertos faltantes de cada llamada de decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017 (este artefacto) | 763B (551,9B backbone + 196,6B Engram) | no disponible | IQ1_S/IQ1_M/IQ2_XXS/IQ2_S + Q5_K/Q8_0/FP32 mixta | MIT | Hugging Face (WaveCut) |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF | 763B | no disponible | GSQ-RCO (GGUF) | no disponible | Hugging Face (ISTA-DASLab) |
| beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-1.75bpw | 763B | no disponible | STQ 1,75 bpw | no disponible | Hugging Face (beamster) |

No se dispone de datos de benchmarks para comparar el rendimiento relativo entre estas variantes.

## Limitaciones y advertencias

- Artefacto experimental: las builds estándar de NInfer rechazan este archivo; requiere compilar la rama `master` desde el commit `673e3e618` o posterior.
- Cuantización extrema: 1,75 bits por peso en los expertos enrutados implica una pérdida de calidad significativa frente a cuantizaciones mayores; no se han publicado evaluaciones de degradación.
- Dependencia de memoria de host y disco: el rendimiento depende del ancho de banda de la memoria del sistema y del almacenamiento; la decodificación puede ser lenta comparada con despliegues en VRAM completa.
- Tabla Engram separada: debe descargarse aparte y solo se lee el formato IQ4_NL; no hay tabla mayor disponible para NInfer-all.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingüe sin evaluación.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Sesgos: no documentados en la información proporcionada.
- Plantilla de chat: NInfer transcribe la plantilla desde `encoding/encoding.py` del release original, que no incluye plantilla Jinja; posibles incompatibilidades con herramientas que esperan una plantilla estándar.
- Licencia MIT: permite uso comercial, pero el modelo base y las dependencias (NInfer, drafter de terceros) pueden tener condiciones adicionales no detalladas.
- Contexto máximo no especificado: la atención latente opera sobre ventana de 128 posiciones más latentes comprimidas, pero no se indica la longitud total soportada.

## Enlaces

- Hugging Face (este artefacto): https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-v3
- Modelo base GGUF: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Modelo original DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Tabla Engram: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-v3
- Drafter Sushi STQ: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-1.75bpw
- Repositorio NInfer: https://github.com/Neroued/ninfer
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit del build requerido: https://github.com/iamwavecut/ninfer-all/commit/673e3e6186e16d145d76ecbfd17d1097c5868a1c
- Contacto del autor: https://selit.ski/#contact
- Paper referenciado (arXiv 2604.18556): https://arxiv.org/abs/2604.18556
- Paper referenciado (arXiv 2605.00649): https://arxiv.org/abs/2605.00649
