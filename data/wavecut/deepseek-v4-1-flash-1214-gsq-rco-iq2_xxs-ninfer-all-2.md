# WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all

## Resumen

DeepSeek-V4.1-Flash-1214 es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por DeepSeek, publicado el 14 de diciembre de 2026 como actualización de la familia DeepSeek-V4.1-Flash. La ficha que nos ocupa no es el modelo original, sino una cuantización de muy baja precisión (IQ2_XXS) del mismo, elaborada por el usuario WaveCut y empaquetada en el formato NInfer v3, un formato propietario derivado de GGUF que solo funciona con el fork NInfer-all.

El artefacto emplea cuantización mixta con asignaciones GSQ-RCO (adaptación de las asignaciones RCO de ISTA-DASLab a la revisión 1214), una matriz de importancia medida sobre el propio modelo 1214 y una cabeza de salida seleccionada por GSQ. Incluye además un borrador de decodificación especulativa (DSpark) en Q8_0 con expertos enrutados MXFP4, y una torre de visión procedente de la release oficial.

Su relevancia radica en que permite ejecutar un modelo MoE de gran tamaño en GPUs de consumo (RTX 3090, RTX 4090, RTX 5090, RTX PRO 6000) gracias a una compresión extrema que reduce el peso a 137,34 GiB, a costa de una pérdida medible de calidad (perplejidad 2,854 frente a 2,515 del modelo original en texto neutro) y de una dependencia total de un runtime no estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención latente (latent attention), torre de visión y borrador especulativo DSpark |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_M, IQ2_XXS, IQ2_XS (expertos enrutados); Q5_K (expertos compartidos); Q8_0 (atención latente y borrador DSpark); MXFP4 (expertos del borrador); Q3_K e IQ4_NL (tabla Engram) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | NInfer v3 (derivado de GGUF), 137,34 GiB en seis shards de texto |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con atención latente, 40 bloques y 384 bancos de expertos enrutados. La cuantización distribuye esos bancos en tres precisiones: 60 bancos en IQ1_M, 42 en IQ2_XXS y 18 en IQ2_XS, sumando 123,0 GiB. Los expertos compartidos se almacenan en Q5_K y la atención latente en Q8_0. Cada experto se dispone como un rango contiguo de bytes (filas de gate seguidas de filas de up) para facilitar la carga en memoria.

El artefacto incorpora tres componentes adicionales: un borrador DSpark de decodificación especulativa en Q8_0 con expertos MXFP4, una torre de visión procedente de la release oficial y una tabla Engram en IQ4_NL específica de la revisión 1214 (con sus propias filas y digest). La matriz de importancia se midió sobre el modelo 1214, y la cabeza de salida se seleccionó mediante GSQ. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

Una innovación destacable del encoder de la revisión 1214 es que conserva los tokens de control solo donde la plantilla los escribe; el frontend de DeepSeek en NInfer todavía renderiza los prompts del encoder 1017 y no aplica esa distinción.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto, salida de texto).
- Procesamiento de imágenes mediante torre de visión integrada.
- Decodificación especulativa mediante el borrador DSpark, orientada a reducir latencia en GPUs de consumo.
- Soporte de cuantización mixta por bloques con expertos enrutados de precisión variable.
- Ejecución en GPUs de consumo (RTX 3090, RTX 4090, RTX 5090, RTX PRO 6000) según los tags del repositorio.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de un MoE grande en GPU de consumo: el artefacto está diseñado para ejecutarse en RTX 3090, RTX 4090, RTX 5090 o RTX PRO 6000 mediante NInfer-all, lo que permite probar un modelo de escala frontera sin infraestructura de centro de datos.
- Experimentación con decodificación especulativa: el borrador DSpark incluido permite medir el impacto del speculative decoding sobre latencia y throughput en un MoE cuantizado.
- Evaluación de cuantizaciones extremas: investigadores que estudian el compromiso entre compresión (IQ1_M/IQ2_XXS) y calidad pueden usar este artefacto junto con las métricas publicadas por Atomic Chat (perplejidad y acuerdo top-1) como punto de referencia.
- Prototipado de aplicaciones imagen-texto: la torre de visión permite construir demos de descripción de imágenes o respuesta a preguntas visuales en local, siempre que el entorno use NInfer-all.
- Reproducción de benchmarks de cuantización: las métricas de perplejidad (2,854 en texto neutro, 2,093 en código) y el acuerdo top-1 (85,2 % y 90,3 %) permiten reproducir y comparar el efecto de la cuantización frente al modelo original.
- Investigación sobre tablas Engram: el artefacto incluye una tabla Engram IQ4_NL específica de la revisión 1214, útil para estudiar el comportamiento de mecanismos de memoria externa en modelos MoE.

## Benchmarks y rendimiento

Atomic Chat midió este GGUF con llama.cpp frente al modelo original (expertos MXFP4 nativos, pesos densos en BF16), sobre 12 ventanas de 4.096 tokens cada una:

| Metrica | Este GGUF | Modelo original |
|---|---|---|
| Perplejidad (texto neutro) | 2,854 | 2,515 |
| Acuerdo top-1 (texto neutro) | 85,2 % | — |
| Perplejidad (código) | 2,093 | 1,896 |
| Acuerdo top-1 (código) | 90,3 % | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo ocupa 137,34 GiB, por lo que la inferencia requiere al menos ~140 GiB de memoria combinada (VRAM más RAM del sistema, según el backend).
- GPUs recomendadas: RTX 3090, RTX 4090, RTX 5090 y RTX PRO 6000, según los tags del repositorio; en configuraciones de una sola GPU de consumo es previsible que parte de los expertos se descargue a RAM del sistema.
- Cabe en GPU de consumo: sí, según el autor, en las GPUs listadas, aunque con offloading parcial probable dado el tamaño del archivo.
- Opciones de despliegue: exclusivamente NInfer-all (rama master de iamwavecut/ninfer-all, desde el commit 8b736a7a8) o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estándar de NInfer rechazan este archivo.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Revision | Cuantizacion | Tamano | Licencia |
|---|---|---|---|---|
| Este artefacto | DeepSeek-V4.1-Flash-1214 | GSQ-RCO IQ2_XXS (mixta) | 137,34 GiB | MIT |
| WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-all | DeepSeek-V4.1-Flash-1017 | GSQ-RCO IQ1_M | 117,18 GiB | MIT |
| AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | DeepSeek-V4.1-Flash-1214 | GSQ-RCO GGUF | no disponible | no disponible |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | original | MXFP4/BF16 | no disponible | no disponible |

La diferencia principal frente al artefacto 1017 es la revisión del modelo base (1214 frente a 1017), la asignación de expertos (IQ1_M/IQ2_XXS/IQ2_XS frente a IQ1_S–IQ2_S), el borrador (DSpark Q8_0 con MXFP4 frente al STQ de beamster) y la tabla Engram (1214 frente a 1017). Frente al GGUF de Atomic Chat, este artefacto reempaqueta los mismos shards de texto en formato NInfer v3 y añade el borrador y la torre de visión de la release.

## Limitaciones y advertencias

- Dependencia total de NInfer-all: las builds estándar de NInfer rechazan el archivo; sin ese fork el modelo no es utilizable.
- Pérdida de calidad medible: perplejidad 2,854 frente a 2,515 en texto neutro y 2,093 frente a 1,896 en código; el acuerdo top-1 con el original es del 85,2 % y 90,3 % respectivamente.
- Cuantización extrema (IQ1_M en 60 de los 120 bancos de expertos): es previsible mayor degradación en tareas sensibles a precisión numérica, como matemáticas o razonamiento largo.
- Incompatibilidad de encoder: el frontend de DeepSeek en NInfer renderiza los prompts del encoder 1017 y no distingue los tokens de control solo donde la plantilla los escribe, como hace el encoder 1214.
- La tabla Engram es específica de la revisión 1214: el modelo solo lee su propia tabla y no las de otras revisiones.
- Licencia MIT del artefacto, pero el modelo base y los componentes de terceros pueden tener condiciones adicionales no detalladas en la información disponible.
- Sin datos de benchmarks estándar ni de idiomas soportados; no se recomienda su uso en producción sin evaluación propia.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- GGUF de Atomic Chat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Métricas de Atomic Chat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF/blob/main/metrics.json
- Artefacto 1017 comparable: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-all
- Tabla Engram 1214: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all
- Tabla Engram 1017: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- NInfer upstream: https://github.com/Neroued/ninfer
