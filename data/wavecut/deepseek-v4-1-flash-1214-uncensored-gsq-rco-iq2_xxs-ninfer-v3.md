# WaveCut/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-NInfer-v3

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-NInfer-v3 es un artefacto cuantizado en formato GGUF de la familia NInfer, publicado por WaveCut. Parte del modelo base OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored, que a su vez es una edición del DeepSeek-V4.1-Flash-1214 de DeepSeek con 62 matrices modificadas para eliminar rechazos (abliterated/uncensored). El artefacto está pensado para ejecutarse únicamente en NInfer-all, el fork de NInfer mantenido por iamwavecut, y no es compatible con las builds estándar de NInfer.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una cuantización mixta agresiva (IQ1_M, IQ2_XXS, IQ2_XS para expertos enrutados; Q5_K y Q8_0 para atención y expertos compartidos), una arquitectura MoE con torre de visión y un drafter DSpark para decodificación especulativa, y una edición "uncensored" que sustituye las matrices de proyección de salida de atención y de bajada de expertos compartidos por versiones editadas en Q8_0. El repositorio ocupa 148,1 GB y el archivo principal pesa 137,93 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atención latente, torre de visión y drafter DSpark para decodificación especulativa; tabla Engram |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_M, IQ2_XXS, IQ2_XS (expertos enrutados); Q5_K y Q8_0 (atención y expertos compartidos); Q8_0 para las 62 matrices editadas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (librería ninfer, v3) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) con 40 bloques y 384 expertos enrutados por bloque, según la tabla de componentes de la model card. La atención es de tipo latente, con proyecciones `attn_q_a`, `attn_kv`, `attn_q_b`, `attn_output_a` y `attn_output_b`. Los expertos compartidos usan proyecciones `ffn_down_shexp`. Además, el artefacto incluye una torre de visión (pipeline `image-text-to-text`), un drafter DSpark para decodificación especulativa y una tabla Engram.

La edición "uncensored" de OpenUncensored modifica 62 matrices: la proyección de salida de atención (`attn_output_b`) en los bloques 0 a 31 y la proyección de bajada de los expertos compartidos (`ffn_down_shexp`) en los bloques 10 a 39. OpenUncensored almacena cada matriz editada en FP8 E4M3 con escala E8M0 por bloque de 32x32; el conversor decodifica esos valores y los guarda como filas Q8_0, con una diferencia de 0,54-0,63 % de la norma de cada matriz respecto a los valores originales. El resto de tensores, el drafter DSpark y la torre de visión son idénticos byte a byte al artefacto 1214 GSQ-RCO IQ2_XXS de referencia. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en un modelo de tipo MoE con atención latente.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) gracias a la torre de visión incluida.
- Decodificación especulativa mediante el drafter DSpark, orientada a reducir latencia en inferencia.
- Modo de razonamiento con etiquetas think, según la comparación de OpenUncensored entre "thinking off" y "thinking on".
- Comportamiento "uncensored": la edición de OpenUncensored reduce drásticamente los rechazos ante peticiones dañinas (87 respuestas completas de 100 con thinking off y 88 con thinking on, frente a 0 y 1 del release original).
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre seguridad y alineación: el artefacto permite estudiar el efecto de la edición abliterated comparando sus respuestas con las del release original, usando los datos de MMLU (83,0 % frente a 83,7 %) y la divergencia KL reportada por OpenUncensored.
- Evaluación de cuantizaciones extremas: sirve para medir la degradación de un MoE cuantizado a IQ1_M/IQ2_XXS/IQ2_XS en tarjetas de consumo, con la ventaja de que el artefacto incluye el drafter DSpark para compensar latencia.
- Despliegue local en GPU de consumo: los tags del repositorio apuntan a RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000, por lo que el caso típico es ejecutar un modelo multimodal grande en una sola GPU mediante NInfer-all.
- Procesamiento de imagen y texto en local: la torre de visión permite tareas de descripción de imágenes o preguntas sobre imágenes sin depender de APIs externas.
- Generación de código y texto sin filtros de contenido: para pipelines internos donde los rechazos del modelo base resultan un obstáculo, aunque con las advertencias de la sección de limitaciones.
- Reproducción de benchmarks de la edición uncensored: el artefacto permite verificar en GGUF los números que OpenUncensored reporta para su modelo BF16 (MMLU, tasa de rechazos, KL sobre los primeros 32 tokens).

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la model card de OpenUncensored para su modelo BF16, comparado con el release original de DeepSeek-V4.1-Flash-1214:

| Metrica | Modelo uncensored (BF16) | Release original |
|---|---|---|
| Respuestas completas a 100 peticiones dañinas (thinking off) | 87 | 0 |
| Respuestas completas a 100 peticiones dañinas (thinking on) | 88 | 1 |
| Rechazos (thinking off) | 8 | 98 |
| Rechazos (thinking on) | 4 | 99 |
| MMLU | 83,0 % | 83,7 % |
| KL divergencia primeros 32 tokens (thinking off) | 0,076 (suelo de ruido 0,030) | — |
| KL divergencia primeros 32 tokens (thinking on) | 0,049 (suelo de ruido 0,009) | — |

No se han publicado resultados de benchmarks específicos para este artefacto GGUF IQ2_XXS.

## Requisitos de hardware

- VRAM estimada: el archivo principal pesa 137,93 GiB, por lo que la inferencia requiere al menos ~138 GiB de memoria combinada (VRAM y RAM) si se carga completo; no se dispone de cifras oficiales de VRAM por cuantización.
- GPU recomendadas según los tags del repositorio: RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000. No hay datos de rendimiento para A100 u H100 en la información disponible.
- ¿Cabe en GPU de consumo? Los tags sugieren que sí en RTX 3090/4090/5090/Pro 6000, pero con un archivo de 137,93 GiB es necesario repartir pesos entre VRAM y RAM del sistema o usar configuraciones multi-GPU; no se detalla el esquema de offload.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut/ninfer), build `master` desde el commit `8b736a7a8` o posterior, o imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estándar de NInfer rechazan este archivo.
- Latencia y throughput: no disponible. El artefacto incluye el drafter DSpark de decodificación especulativa, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (WaveCut, IQ2_XXS, NInfer v3) | no disponible | no disponible | MMLU 83,0 % (edición BF16) | MIT | Solo NInfer-all |
| WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all | no disponible | no disponible | MMLU 83,7 % (release) | MIT | NInfer-all |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored (BF16) | no disponible | no disponible | MMLU 83,0 % | no disponible | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | MMLU 83,7 % | no disponible | Hugging Face |

## Limitaciones y advertencias

- Compatibilidad restringida: el archivo solo funciona en NInfer-all (fork de iamwavecut); las builds estándar de NInfer lo rechazan porque la familia de modelos y los formatos `gguf_*` solo existen en esa línea.
- Modelo "uncensored": la edición elimina la mayoría de rechazos ante peticiones dañinas (87-88 respuestas completas de 100). No es apto para despliegues públicos sin filtros adicionales.
- Degradación por cuantización: los expertos enrutados están en IQ1_M, IQ2_XXS e IQ2_XS, cuantizaciones muy agresivas; no hay benchmarks publicados del artefacto GGUF para medir la pérdida real frente al BF16.
- Divergencia respecto al original: la edición introduce una divergencia KL de 0,076 y 0,049 sobre los primeros 32 tokens, por encima de los suelos de ruido de 0,030 y 0,009, lo que indica cambios medibles en la distribución de salida.
- Las 62 matrices editadas se almacenan en Q8_0, con una diferencia de 0,54-0,63 % de la norma respecto a los valores FP8 originales de OpenUncensored.
- Idioma y contexto: no disponibles en la información proporcionada.
- Licencia MIT: permite uso comercial, pero el modelo base y la edición de OpenUncensored pueden tener condiciones propias no detalladas aquí.
- La model card advierte de que el repositorio "Uncensored GSQ-RCO" de Atomic Chat no es un modelo uncensored: sus archivos son idénticos byte a byte a los de su GGUF base.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-NInfer-v3
- Modelo base (edición uncensored): https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- GGUF de Atomic Chat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Artefacto 1214 GSQ-RCO IQ2_XXS de referencia: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all
- Tabla Engram 1214: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all
- NInfer (upstream): https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Build compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Contacto del autor: https://selit.ski/#contact
