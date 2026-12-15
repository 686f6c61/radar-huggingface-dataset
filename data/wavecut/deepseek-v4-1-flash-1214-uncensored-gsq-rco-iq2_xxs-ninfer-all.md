# WaveCut/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-NInfer.all

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-NInfer.all es un artefacto cuantizado en formato GGUF/NInfer v3 publicado por WaveCut, derivado de la edicion "uncensored" de OpenUncensored sobre el modelo DeepSeek-V4.1-Flash-1214 de DeepSeek. Se trata de una variante MoE (mixture of experts) con torre de vision y drafter DSpark para decodificacion especulativa, orientada a ejecucion local en GPUs de consumo como RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000.

El modelo aplica una cuantizacion mixta agresiva (esquema GSQ-RCO con bloques IQ1_M, IQ2_XXS, IQ2_XS, Q5_K y Q8_0) que reduce el peso del repositorio a 148.1 GB, con un archivo principal de 137.93 GiB. Las 62 matrices editadas por OpenUncensored para eliminar rechazos se almacenan en Q8_0, mientras que el resto de tensores conservan la representacion original de Atomic Chat. Es relevante porque permite ejecutar un modelo de la familia DeepSeek V4.1 en hardware de consumo con capacidades multimodales y de razonamiento, a costa de una degradacion controlada de calidad.

La licencia es MIT, aunque el artefacto depende de un fork especifico del runtime (NInfer-all) y no funciona con builds estandar de NInfer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con atencion latente, torre de vision y drafter DSpark para decodificacion especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: IQ1_M, IQ2_XXS, IQ2_XS, Q5_K, Q8_0 (esquema GSQ-RCO) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF / NInfer v3 (libreria `ninfer`) |

## Arquitectura y entrenamiento

El modelo subyacente es DeepSeek-V4.1-Flash-1214, una arquitectura MoE con atencion latente (latent attention) y 40 bloques con 384 expertos enrutados cada uno. Incluye expertos compartidos (shared experts), matrices de router, compresores, indexadores y matrices de hiper-conexion. Adicionalmente incorpora una torre de vision (pipeline `image-text-to-text`) y un drafter DSpark para decodificacion especulativa, lo que acelera la generacion autoregresiva.

El proceso de cuantizacion parte del GGUF GSQ-RCO IQ2_XXS de Atomic Chat y sustituye 62 matrices editadas por OpenUncensored (proyeccion de salida de atencion `attn_output_b` en bloques 0-31 y proyeccion descendente del experto compartido `ffn_down_shexp` en bloques 10-39) almacenandolas en Q8_0 en lugar de Q5_K. OpenUncensored reporta que las matrices editadas se almacenan originalmente en FP8 E4M3 con escala E8M0 por bloque 32x32; el conversor las decodifica a Q8_0 con una diferencia de 0.54-0.63% de la norma de cada matriz. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso.
- Procesamiento de imagen y texto (image-text-to-text) mediante torre de vision integrada.
- Codigo y matematicas (capacidades inferidas por la familia DeepSeek V4.1, sin datos especificos en la informacion disponible).
- Modo de razonamiento con etiquetas think (mencionado en los datos de OpenUncensored: resultados con "thinking on" y "thinking off").
- Decodificacion especulativa mediante drafter DSpark.
- Comportamiento "uncensored": las 62 matrices editadas reducen rechazos ante peticiones consideradas daninas (segun OpenUncensored, 87-88 respuestas completas a 100 peticiones daninas frente a 0-1 del modelo original).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la edicion de matrices (abliteration) sobre la tasa de rechazos y la calidad, comparando directamente con el modelo base DeepSeek-V4.1-Flash-1214.
- Inferencia local multimodal en estacion de trabajo: con 137.93 GiB de pesos, se puede desplegar en configuraciones multi-GPU de consumo (por ejemplo, varias RTX 4090 o RTX 5090) para tareas de descripcion de imagenes y respuesta a preguntas visuales.
- Evaluacion de tecnicas de cuantizacion extrema: el esquema mixto IQ1_M/IQ2_XXS/IQ2_XS/Q5_K/Q8_0 sirve como caso de estudio para medir el impacto de cuantizaciones agresivas en modelos MoE grandes.
- Generacion de texto creativo sin filtros editoriales: util para proyectos que requieren respuestas sin rechazos por politica de contenido, siempre que el operador asuma la responsabilidad legal y etica.
- Benchmarking de decodificacion especulativa: el drafter DSpark permite medir ganancias de throughput frente a decodificacion estandar en entornos NInfer-all.
- Desarrollo de herramientas sobre NInfer-all: el artefacto sirve para validar el soporte de la familia DeepSeek V4.1 y los formatos `gguf_*` en el fork iamwavecut/ninfer-all.

## Benchmarks y rendimiento

Los datos disponibles provienen de OpenUncensored para su modelo BF16 (no directamente de este artefacto cuantizado):

| Metrica | Este modelo (BF16 de OpenUncensored) | Release original |
|---|---|---|
| Respuestas completas a 100 peticiones daninas (thinking off) | 87 | 0 |
| Respuestas completas a 100 peticiones daninas (thinking on) | 88 | 1 |
| Rechazos (thinking off) | 8 | 98 |
| Rechazos (thinking on) | 4 | 99 |
| MMLU | 83.0% | 83.7% |
| KL divergence (primeros 32 tokens, thinking off) | 0.076 | - |
| KL divergence (primeros 32 tokens, thinking on) | 0.049 | - |
| Ruido de referencia (thinking off / on) | 0.030 / 0.009 | - |

No se han publicado resultados de benchmarks especificos para esta cuantizacion IQ2_XXS en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo principal ocupa 137.93 GiB, por lo que la inferencia completa requiere al menos ~140 GiB de VRAM agregada (o mas con overhead de contexto y KV cache).
- GPU recomendadas: el autor etiqueta el artefacto para RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000, lo que implica despliegue multi-GPU en entornos de consumo o una RTX Pro 6000 con 96 GB (insuficiente por si sola para el archivo completo, por lo que se asume configuracion multi-GPU o offload).
- Cabe en consumer GPU: si, en configuraciones multi-GPU con varias RTX 3090/4090/5090.
- Opciones de despliegue: exclusivamente NInfer-all (fork `iamwavecut/ninfer-all`, rama `master`, commit `8b736a7a8` o posterior), disponible en releases de GitHub o imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Los builds estandar de NInfer rechazan el archivo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este artefacto (WaveCut, IQ2_XXS NInfer.all) | no disponible | no disponible | Mixta IQ1_M/IQ2_XXS/IQ2_XS/Q5_K/Q8_0 | MIT | 137.93 GiB, uncensored, vision + DSpark |
| WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer.all | no disponible | no disponible | Mixta (release sin editar) | MIT | 137.34 GiB, mismas matrices sin edicion uncensored |
| AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | no disponible | no disponible | GSQ-RCO | no disponible | Base GGUF de referencia |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored | no disponible | no disponible | BF16 | no disponible | Modelo fuente de las 62 matrices editadas |

## Limitaciones y advertencias

- La cuantizacion IQ2_XXS/IQ1_M es extremadamente agresiva y degrada la calidad respecto al modelo BF16; el propio autor reporta diferencias de 0.54-0.63% de norma en las matrices editadas tras decodificar de FP8 a Q8_0.
- El modelo es "uncensored" por diseno: se han editado 62 matrices para eliminar rechazos, lo que implica riesgos legales y eticos si se usa en produccion sin supervision.
- Dependencia de un fork no oficial del runtime (NInfer-all): los builds estandar de NInfer rechazan el archivo, lo que limita la portabilidad y el soporte.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad para esta cuantizacion.
- Idiomas soportados: no disponible, por lo que no se garantiza un rendimiento multilingue adecuado.
- Licencia MIT declarada, pero el modelo base y las ediciones de OpenUncensored pueden tener condiciones adicionales no reflejadas en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- El autor solicita patrocinio para cubrir costes de alquiler de GPU, lo que sugiere que el mantenimiento del runtime y del artefacto no esta garantizado a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-NInfer.all
- Modelo base (edicion uncensored): https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo original DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- GGUF de Atomic Chat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Artefacto 1214 GSQ-RCO IQ2_XXS (sin editar): https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer.all
- Tabla Engram 1214: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer.all
- NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- NInfer-all (releases): https://github.com/iamwavecut/ninfer-all/releases/latest
- NInfer upstream: https://github.com/Neroued/ninfer
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all
- Contacto del autor: https://selit.ski/#contact
