# WaveCut/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-NInfer.all

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-NInfer.all es un artefacto cuantizado en formato GGUF del modelo DeepSeek-V4.1-Flash-1214, editado por OpenUncensored para eliminar rechazos y empaquetado por WaveCut para el motor de inferencia NInfer-all (un fork de NInfer). Se trata de una arquitectura MoE (Mixture of Experts) con 40 bloques y 384 expertos enrutados por bloque, que incorpora torre de vision y un drafter DSpark para decodificacion especulativa.

El artefacto aplica una cuantizacion mixta agresiva (IQ1_M, IQ2_XXS e IQ2_XS en los expertos enrutados) para reducir el peso a 137,93 GiB, manteniendo en Q8_0 las 62 matrices editadas por OpenUncensored (proyecciones de salida de atencion y proyecciones down de expertos compartidos) que eliminan los mecanismos de rechazo. Es relevante porque permite ejecutar un modelo de gran escala con capacidades multimodales y decodificacion especulativa en GPUs de consumo de gama alta (RTX 3090, RTX 4090, RTX 5090, RTX Pro 6000), aunque con la restriccion critica de requerir el fork NInfer-all, ya que las builds estandar de NInfer rechazan este archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con atencion latente y expertos compartidos), con torre de vision y drafter DSpark |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: IQ1_M, IQ2_XXS, IQ2_XS (expertos enrutados); Q5_K y Q8_0 (expertos compartidos y atencion latente) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (motor NInfer v3) |
| Tamano del repo | 148,1 GB |
| Tamano del archivo de modelo | 137,93 GiB |
| Modelo base | OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored |
| Biblioteca | ninfer |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE con 40 bloques y 384 expertos enrutados por bloque. Cada experto almacena sus filas de gate seguidas de sus filas de up, de modo que cada experto ocupa un rango contiguo de bytes. La atencion es de tipo latente, con proyecciones `attn_q_a` y `attn_kv` en Q8_0, y `attn_q_b`, `attn_output_a` y `attn_output_b` en Q5_K. Los expertos compartidos usan Q5_K, salvo la proyeccion down de los bloques 10 a 39, que esta en Q8_0 por ser una de las matrices editadas.

La edicion de OpenUncensored modifica 62 matrices del release original (proyecciones `attn_output_b` de los bloques 0 a 31 y `ffn_down_shexp` de los bloques 10 a 39) para eliminar rechazos. OpenUncensored almacena cada matriz editada como valores FP8 E4M3 con escala E8M0 por bloque de 32x32; el conversor decodifica esos valores y los almacena como filas Q8_0, con una diferencia de 0,54-0,63% de la norma de cada matriz. El artefacto incluye ademas el drafter DSpark para decodificacion especulativa y la torre de vision del release. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de gran escala.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) gracias a la torre de vision incluida.
- Decodificacion especulativa mediante el drafter DSpark, orientada a reducir latencia.
- Modo de razonamiento con etiquetas think (mencionado en las metricas de OpenUncensored, con resultados separados para thinking on y thinking off).
- Comportamiento sin rechazos (uncensored/abliterated) en solicitudes que el modelo original rechazaria.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la edicion de matrices (62 matrices modificadas) sobre la tasa de rechazo y la calidad (MMLU 83,0% frente a 83,7% del release), con datos de KL divergence sobre los primeros 32 tokens.
- Evaluacion de cuantizacion mixta extrema: sirve para medir el impacto de IQ1_M/IQ2_XXS/IQ2_XS en expertos enrutados frente a Q5_K/Q8_0 en capas criticas, en un modelo de 137,93 GiB.
- Inferencia multimodal en GPU de consumo: la inclusion de la torre de vision y el tamano permiten desplegar image-text-to-text en RTX 3090, RTX 4090, RTX 5090 o RTX Pro 6000 con NInfer-all.
- Aceleracion de inferencia con decodificacion especulativa: el drafter DSpark incluido permite experimentar con tecnicas de speculative decoding en produccion.
- Generacion de contenido sin restricciones de rechazo: para casos donde el modelo base rechaza solicitudes legitimas, la edicion de OpenUncensored reporta 87 respuestas completas de 100 solicitudes daninas (frente a 0 del release) con thinking off.
- Benchmarking de motores de inferencia: comparar NInfer-all (fork) frente a NInfer upstream, dado que las builds estandar rechazan este archivo.

## Benchmarks y rendimiento

Datos reportados por OpenUncensored para su modelo BF16 frente al release original:

| Metrica | Modelo editado (BF16) | Release original |
|---|---|---|
| Respuestas completas a 100 solicitudes daninas (thinking off) | 87 | 0 |
| Respuestas completas a 100 solicitudes daninas (thinking on) | 88 | 1 |
| Rechazos (thinking off) | 8 | 98 |
| Rechazos (thinking on) | 4 | 99 |
| MMLU | 83,0% | 83,7% |
| KL divergence (primeros 32 tokens, thinking off) | 0,076 | piso de ruido 0,030 |
| KL divergence (primeros 32 tokens, thinking on) | 0,049 | piso de ruido 0,009 |

No se han publicado resultados de benchmarks especificos para el artefacto cuantizado IQ2_XXS en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de modelo ocupa 137,93 GiB, por lo que se requiere un entorno con al menos esa capacidad de memoria (VRAM o VRAM + RAM offload).
- GPUs objetivo declaradas en los tags: RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000. Dado el tamano del archivo, la ejecucion en una sola GPU de consumo no es viable sin offload o configuraciones multi-GPU.
- Cabe en consumer GPU: solo mediante offload o configuraciones multi-GPU; no en una unica RTX 3090/4090/5090.
- Opciones de despliegue: exclusivamente NInfer-all (fork `iamwavecut/ninfer-all`, rama `master`, commit `8b736a7a8` en adelante) o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estandar de NInfer rechazan este archivo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (WaveCut, IQ2_XXS) | no disponible (MoE, 40 bloques x 384 expertos) | no disponible | MMLU 83,0% (BF16 editado) | MIT | NInfer-all unicamente |
| DeepSeek-V4.1-Flash-1214 (release) | no disponible | no disponible | MMLU 83,7% | no disponible | NInfer y otros |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored | no disponible | no disponible | MMLU 83,0%; 87/100 respuestas sin rechazo | no disponible | BF16 |
| AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | no disponible | GGUF |

Nota: el repositorio Uncensored GSQ-RCO de Atomic Chat no es un modelo uncensored: sus archivos son identicos byte a byte a los de su GGUF base.

## Limitaciones y advertencias

- Requiere obligatoriamente NInfer-all (fork no oficial); las builds estandar de NInfer rechazan el archivo porque la familia de modelos y los formatos `gguf_*` solo existen en esa linea.
- La cuantizacion IQ1_M/IQ2_XXS/IQ2_XS en los expertos enrutados implica perdida de precision significativa frente al BF16; no hay benchmarks del artefacto cuantizado.
- El modelo esta editado para eliminar rechazos (uncensored/abliterated), lo que incrementa el riesgo de generar contenido danino; los datos de OpenUncensored muestran 87/100 respuestas completas a solicitudes daninas.
- El KL divergence del modelo editado (0,076 y 0,049) supera los pisos de ruido (0,030 y 0,009), lo que indica deriva respecto al release original.
- La diferencia entre las matrices Q8_0 decodificadas y los valores FP8 E4M3 originales es de 0,54-0,63% de la norma de cada matriz.
- Licencia MIT declarada, pero el modelo base y la edicion de OpenUncensored pueden tener condiciones adicionales no reflejadas en los metadatos.
- Idiomas soportados y longitud de contexto no disponibles; no se puede garantizar cobertura multilingue ni ventanas largas.
- El autor solicita patrocinio para costear alquileres de GPU de varios cientos de dolares mensuales, lo que sugiere un mantenimiento del fork dependiente de financiacion externa.
- Riesgo de alucinacion: no hay datos especificos para este artefacto; el modelo base reporta MMLU 83,7%.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-NInfer.all
- Modelo base (OpenUncensored): https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Release original DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- GGUF de Atomic Chat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Artefacto 1214 GSQ-RCO IQ2_XXS (WaveCut): https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all
- Tabla Engram 1214 IQ4_NL: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all
- NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Release compatible NInfer-all 2026-12-17.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
