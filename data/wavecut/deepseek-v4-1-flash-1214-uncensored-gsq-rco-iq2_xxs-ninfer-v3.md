# WaveCut/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-NInfer-v3

## Resumen

Este repositorio contiene un artefacto cuantizado en formato NInfer v3 del modelo DeepSeek-V4.1-Flash-1214 en su variante "Uncensored", una edicion realizada por OpenUncensored sobre el modelo base de DeepSeek que modifica 62 matrices para eliminar los mecanismos de rechazo (abliterated). El artefacto ha sido generado por WaveCut a partir del GGUF GSQ-RCO IQ2_XXS de Atomic Chat, aplicando cuantizacion mixta de precision (Q8_0 para las matrices editadas, IQ1_M/IQ2_XXS/IQ2_XS para los expertos enrutados, Q5_K para proyecciones compartidas) y conservando el drafter DSpark de decodificacion especulativa y la torre de vision del lanzamiento original.

El modelo es de arquitectura MoE (Mixture of Experts) con atencion latente, tablas Engram y capacidad multimodal image-text-to-text. El archivo unico ocupa 137,93 GiB, lo que lo hace inviable en GPUs de consumo individuales y lo orienta a estaciones de trabajo con multiples aceleradores o GPUs profesionales. Su relevancia radica en ser un ejemplo de cuantizacion extrema (IQ2) combinada con preservacion de componentes criticos en mayor precision, ademas de documentar el proceso de "abliteration" sobre un modelo de razonamiento avanzado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con atencion latente, tablas Engram y torre de vision |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_M, IQ2_XXS, IQ2_XS (expertos enrutados); Q5_K (expertos compartidos, proyecciones); Q8_0 (matrices editadas, atencion latente); FP32 (router, compresores, normas); BF16 (torre de vision); MXFP4 (drafter) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | NInfer v3 (archivo unico `.ninfer` de 148.100.252.928 bytes) |

## Arquitectura y entrenamiento

El modelo subyacente es DeepSeek-V4.1-Flash-1214, una arquitectura MoE con 40 bloques y 384 expertos enrutados por bloque, atencion latente (latent attention) con proyecciones `attn_q_a`, `attn_kv`, `attn_q_b`, `attn_output_a` y `attn_output_b`, expertos compartidos (`ffn_down_shexp`) y tablas Engram referenciadas por SHA-256. Incluye un drafter DSpark de tres bloques para decodificacion especulativa y una torre de vision con aligner en BF16 para tareas image-text-to-text.

El proceso de "abliteration" realizado por OpenUncensored modifico 62 matrices: las proyecciones de salida de atencion (`attn_output_b`) de los bloques 0 a 31 y las proyecciones descendentes del experto compartido (`ffn_down_shexp`) de los bloques 10 a 39. Estas matrices se almacenan en FP8 E4M3 con escala E8M0 por bloque de 32x32 en el modelo original, y el conversor de NInfer las decodifica a filas Q8_0, con una diferencia del 0,54-0,63 % de la norma de cada matriz. El resto de tensores, el drafter DSpark y la torre de vision se conservan byte a byte respecto al lanzamiento de Atomic Chat.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text) gracias a la torre de vision incluida.
- Modo de razonamiento con etiquetas think, con y sin activacion (thinking on/off).
- Decodificacion especulativa mediante el drafter DSpark para reducir latencia.
- Capacidad de "uncensored": el modelo ha sido editado para reducir rechazos ante peticiones consideradas daninas (se reportan 87-88 respuestas completas frente a 0-1 del lanzamiento original en una evaluacion de 100 peticiones daninas).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- **Investigacion sobre seguridad y alineacion**: el modelo permite estudiar el efecto de la abliteracion comparando sus respuestas con el modelo original DeepSeek-V4.1-Flash-1214, gracias a la documentacion detallada de las 62 matrices editadas y a las metricas de KL divergence reportadas (0,076 y 0,049 frente a ruidos de 0,030 y 0,009).
- **Evaluacion de tecnicas de cuantizacion extrema**: sirve como caso de estudio de cuantizacion mixta IQ2 con preservacion selectiva de matrices en Q8_0 y FP32, util para investigar el impacto de la precision en componentes criticos (router, normas, compresores).
- **Despliegue en estaciones de trabajo con multiples GPUs**: el archivo unico de 137,93 GiB puede cargarse en configuraciones con varias RTX 4090, RTX 5090 o RTX Pro 6000, segun los tags del repositorio, para experimentar con inferencia local de un MoE de gran escala.
- **Procesamiento de imagenes y texto**: la torre de vision en BF16 permite tareas de descripcion de imagenes, VQA o extraccion de informacion de documentos, siempre que el hardware soporte el modelo completo.
- **Generacion de codigo y matematicas**: el modelo base DeepSeek-V4.1-Flash-1214 reporta MMLU del 83,0 % en la variante BF16 editada, lo que sugiere capacidad competitiva en tareas de conocimiento general y razonamiento.
- **Prototipado de pipelines con decodificacion especulativa**: el drafter DSpark incluido permite medir ganancias de throughput en entornos NInfer, aunque requiere compilar la rama `master` de NInfer desde el commit `8b736a7a8` o posterior.

## Benchmarks y rendimiento

Datos reportados por OpenUncensored para su modelo BF16 frente al lanzamiento original de DeepSeek-V4.1-Flash-1214:

| Metrica | Uncensored (BF16) | Original |
|---|---|---|
| Respuestas completas a 100 peticiones daninas (thinking off) | 87 | 0 |
| Respuestas completas a 100 peticiones daninas (thinking on) | 88 | 1 |
| Rechazos (thinking off) | 8 | 98 |
| Rechazos (thinking on) | 4 | 99 |
| MMLU | 83,0 % | 83,7 % |
| KL divergence (primeros 32 tokens, thinking off) | 0,076 | ruido: 0,030 |
| KL divergence (primeros 32 tokens, thinking on) | 0,049 | ruido: 0,009 |

No se han publicado resultados de benchmarks especificos para este artefacto cuantizado IQ2_XXS en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 137,93 GiB solo para los pesos del archivo `.ninfer`, mas la tabla Engram externa (IQ4_NL, alojada en otro repositorio) y overhead de inferencia. Se requiere un minimo de ~140-150 GiB de VRAM agregada, o descarga a RAM/SSD con penalizacion de latencia.
- GPUs recomendadas (segun tags del repositorio): RTX 3090, RTX 4090, RTX 5090, RTX Pro 6000. En la practica, requiere configuraciones multi-GPU (por ejemplo, 4x RTX 4090 de 24 GB o 2x RTX Pro 6000 de 96 GB).
- No cabe en una GPU de consumo individual.
- Opciones de despliegue: NInfer (rama `master` desde el commit `8b736a7a8` o posterior, o su release nativa). Las builds estandar de NInfer rechazan este archivo porque la familia de modelos y los formatos `gguf_*` solo existen en esa rama.
- Latencia y throughput: no disponible en la informacion proporcionada. La decodificacion especulativa con el drafter DSpark deberia mejorar el throughput respecto a decodificacion autoregresiva estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WaveCut/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-NInfer-v3 (este) | no disponible (MoE, 40 bloques x 384 expertos) | no disponible | MIT | Hugging Face, 137,93 GiB |
| WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-v3 | mismo modelo base sin edicion uncensored | no disponible | MIT | Hugging Face, 137,34 GiB |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored | mismo modelo base, BF16 sin cuantizar | no disponible | no disponible | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | modelo original de DeepSeek | no disponible | no disponible | Hugging Face |

La diferencia principal entre este artefacto y el 1214 GSQ-RCO IQ2_XXS de WaveCut es la sustitucion de las 62 matrices editadas (Q8_0 en lugar de Q5_K) y un incremento de 0,59 GiB en el tamano del archivo.

## Limitaciones y advertencias

- El modelo ha sido "abliterated": se han eliminado los mecanismos de rechazo, por lo que puede generar contenido danino, ilegal o eticamente problematico. No es adecuado para despliegues en produccion orientados al publico sin filtros adicionales.
- La cuantizacion IQ2_XXS en los expertos enrutados introduce perdida de precision significativa; los benchmarks reportados corresponden al modelo BF16, no a este artefacto cuantizado.
- Requiere la rama `master` de NInfer desde el commit `8b736a7a8`; las builds estandar rechazan el archivo.
- La tabla Engram no esta incluida en este archivo: debe descargarse del repositorio `WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-v3` y verificarse por SHA-256.
- La licencia MIT del artefacto no exime de responsabilidad sobre el uso del modelo subyacente ni sobre las implicaciones legales del contenido generado.
- El proceso de abliteracion puede degradar ligeramente capacidades (MMLU 83,0 % frente a 83,7 % del original) y aumentar la divergencia respecto al modelo base (KL de 0,076 y 0,049).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion comunitaria.
- El autor del artefacto solicita patrocinio para financiar alquiler de GPUs; no es una limitacion tecnica pero conviene tenerlo en cuenta al evaluar el soporte a largo plazo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-NInfer-v3
- Modelo base editado: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo original DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- GGUF de Atomic Chat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Artefacto 1214 GSQ-RCO IQ2_XXS de WaveCut: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-v3
- Tabla Engram: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-v3
- Repositorio NInfer: https://github.com/Neroued/ninfer
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Contacto del autor: https://selit.ski/#contact
