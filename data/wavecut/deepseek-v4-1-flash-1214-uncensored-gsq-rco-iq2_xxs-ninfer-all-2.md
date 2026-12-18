# WaveCut/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-NInfer-all

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-NInfer-all es un artefacto cuantizado en formato GGUF del modelo DeepSeek-V4.1-Flash-1214 en su variante "uncensored" (editada por OpenUncensored para eliminar rechazos), empaquetado por WaveCut para su motor de inferencia NInfer-all, un fork de NInfer. Se trata de una cuantizacion mixta de precision (GSQ-RCO, IQ2_XXS) de un modelo de arquitectura MoE con capacidad de vision (pipeline image-text-to-text), pensada para ejecutarse en GPUs de consumo y estaciones de trabajo como RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000.

El artefacto ocupa 137,93 GiB en disco (148,1 GB de repositorio) e incluye el drafter DSpark para decodificacion especulativa, la torre de vision y una tabla Engram. La edicion de OpenUncensored sustituye 62 matrices del modelo original (proyecciones de salida de atencion en bloques 0-31 y proyecciones down del experto compartido en bloques 10-39) por versiones editadas en Q8_0. Su relevancia actual radica en que permite ejecutar un modelo MoE de gran tamano con vision y decodificacion especulativa en hardware de consumo, a costa de una cuantizacion muy agresiva (IQ2_XXS en expertos enrutados) y de un motor de inferencia especifico (NInfer-all) que no es compatible con builds estandar de NInfer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con atencion latente, torre de vision y drafter DSpark para decodificacion especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GSQ-RCO IQ2_XXS (mixta: IQ1_M, IQ2_XXS, IQ2_XS en expertos enrutados; Q5_K y Q8_0 en expertos compartidos y atencion latente) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (NInfer v3, libreria ninfer) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, una arquitectura MoE con atencion latente (latent attention) y 40 bloques con 384 expertos enrutados por bloque. La cuantizacion GSQ-RCO de Atomic Chat almacena los expertos enrutados en IQ1_M, IQ2_XXS e IQ2_XS, con las filas de gate seguidas de las de up para que cada experto ocupe un rango contiguo de bytes. Los expertos compartidos usan Q5_K (con la proyeccion down en Q8_0 en los bloques 10-39 tras la edicion de OpenUncensored) y la atencion latente usa Q8_0 para `attn_q_a` y `attn_kv`, y Q5_K para `attn_q_b`, `attn_output_a` y `attn_output_b` (con `attn_output_b` en Q8_0 en los bloques 0-31 tras la edicion).

La edicion "uncensored" de OpenUncensored modifica 62 matrices del modelo original para eliminar rechazos, almacenadas originalmente en FP8 E4M3 con escala E8M0 por bloque de 32x32 y convertidas a Q8_0 con una diferencia de 0,54-0,63% de la norma de cada matriz. Segun la model card, OpenUncensored reporta para su modelo BF16 frente al release: 87 respuestas completas a 100 peticiones daninas con thinking off y 88 con thinking on (el release: 0 y 1), rechazos 8 y 4 (98 y 99), MMLU 83,0% (83,7%) y divergencia KL sobre los primeros 32 tokens de 0,076 y 0,049 frente a suelos de ruido de 0,030 y 0,009. El artefacto incluye el drafter DSpark para decodificacion especulativa y la torre de vision del release.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de gran escala.
- Capacidad de vision: pipeline image-text-to-text, con torre de vision incluida en el artefacto.
- Decodificacion especulativa mediante el drafter DSpark incluido.
- Modo "thinking" (etiquetas think) segun la evaluacion reportada por OpenUncensored con thinking on y thinking off.
- Modelo "uncensored"/"abliterated": editado para reducir rechazos en peticiones daninas (87-88 respuestas completas de 100 frente a 0-1 del release).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no disponibles).

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de editar 62 matrices (proyecciones de atencion y expertos compartidos) sobre la tasa de rechazos y la calidad (MMLU 83,0% frente a 83,7%), con datos de divergencia KL sobre los primeros 32 tokens.
- Evaluacion de cuantizacion agresiva en MoE: sirve para medir el impacto de cuantizar expertos enrutados a IQ1_M/IQ2_XXS mientras se mantienen Q8_0 en las matrices editadas, comparando con el artefacto base de Atomic Chat.
- Inferencia local de un MoE con vision en GPUs de consumo: el artefacto esta etiquetado para RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000, permitiendo ejecutar un modelo image-text-to-text de gran tamano en hardware de escritorio.
- Decodificacion especulativa en produccion: el drafter DSpark incluido permite acelerar la generacion en el motor NInfer-all, util en cargas de trabajo interactivas con requisitos de latencia.
- Procesamiento de imagenes y texto combinados: la torre de vision permite tareas de image-text-to-text como descripcion de imagenes o preguntas visuales, aunque sin benchmarks publicados en la informacion disponible.
- Desarrollo y pruebas de motores de inferencia: al requerir NInfer-all (fork de NInfer) y no funcionar en builds estandar de NInfer, es util para validar la compatibilidad de formatos `gguf_*` y la familia de modelos en esa linea de desarrollo.

## Benchmarks y rendimiento

Los unicos datos reportados en la informacion disponible son los de OpenUncensored para su modelo BF16 (no para este artefacto cuantizado) frente al release:

| Metrica | OpenUncensored (BF16) | Release DeepSeek-V4.1-Flash-1214 |
|---|---|---|
| Respuestas completas a 100 peticiones daninas (thinking off) | 87 | 0 |
| Respuestas completas a 100 peticiones daninas (thinking on) | 88 | 1 |
| Rechazos (thinking off) | 8 | 98 |
| Rechazos (thinking on) | 4 | 99 |
| MMLU | 83,0% | 83,7% |
| Divergencia KL (primeros 32 tokens, thinking off) | 0,076 | suelo de ruido 0,030 |
| Divergencia KL (primeros 32 tokens, thinking on) | 0,049 | suelo de ruido 0,009 |

No se han publicado resultados de benchmarks del artefacto cuantizado IQ2_XXS en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el artefacto ocupa 137,93 GiB en disco; la VRAM necesaria para inferencia no esta indicada en la informacion disponible, pero por el tamano del archivo requiere GPUs con al menos ~140 GB de memoria o descarga parcial/offload.
- GPUs recomendadas segun etiquetas del autor: RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000.
- Cabe en consumer GPU: si, segun las etiquetas del autor (RTX 3090/4090/5090), aunque el tamano del archivo (137,93 GiB) sugiere que requiere offload o configuraciones multi-GPU no detalladas.
- Opciones de despliegue: exclusivamente NInfer-all (fork de NInfer, rama `master` desde el commit `8b736a7a8` o release nativa), disponible en GitHub releases o en la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Los builds estandar de NInfer rechazan este archivo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (WaveCut, IQ2_XXS-NInfer-all) | no disponible (MoE, 40 bloques x 384 expertos) | no disponible | GSQ-RCO IQ2_XXS mixta, 137,93 GiB | MIT | Solo NInfer-all |
| WaveCut DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all | no disponible | no disponible | GSQ-RCO IQ2_XXS, 137,34 GiB | MIT | Solo NInfer-all |
| AtomicChat DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | no disponible | no disponible | GSQ-RCO GGUF | no disponible | GGUF estandar |
| OpenUncensored DeepSeek-V4.1-Flash-1214-Uncensored | no disponible | no disponible | BF16 | no disponible | Hugging Face |

La diferencia principal frente al artefacto base de WaveCut es la sustitucion de 62 matrices por las editadas de OpenUncensored en Q8_0 (frente a Q5_K en el release), con un incremento de 0,59 GiB en el archivo. Frente al GGUF de Atomic Chat, este artefacto incorpora la edicion uncensored y el formato NInfer v3.

## Limitaciones y advertencias

- El artefacto solo funciona en NInfer-all (fork de NInfer); los builds estandar de NInfer lo rechazan, lo que limita su portabilidad y despliegue en produccion.
- La cuantizacion IQ2_XXS/IQ1_M en expertos enrutados es muy agresiva y puede degradar la calidad respecto al modelo BF16; no hay benchmarks del artefacto cuantizado en la informacion disponible.
- El modelo esta editado para eliminar rechazos ("uncensored"/"abliterated"), lo que implica riesgos de generar contenido danino o inapropiado; la model card reporta 87-88 respuestas completas a 100 peticiones daninas.
- La edicion de OpenUncensored introduce una divergencia KL de 0,076/0,049 sobre los primeros 32 tokens frente a suelos de ruido de 0,030/0,009, lo que indica deriva respecto al modelo original.
- La model card advierte que el repositorio "Uncensored GSQ-RCO" de Atomic Chat no es un modelo uncensored: sus archivos son los de su GGUF base byte a byte.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- Requiere hardware de gran capacidad de memoria (archivo de 137,93 GiB) y un motor especifico, lo que complica el despliegue en infraestructura estandar.
- Licencia MIT declarada, pero el modelo base y las ediciones de terceros pueden tener condiciones adicionales no detalladas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-NInfer-all
- Modelo base (edicion uncensored): https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- GGUF de Atomic Chat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Artefacto base de WaveCut: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all
- Tabla Engram: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all
- NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Release compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
