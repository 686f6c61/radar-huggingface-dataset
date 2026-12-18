# WaveCut/Qwen4-35B-A3B-NVFP4-Abliterated-NInfer.all

## Resumen

Qwen4-35B-A3B NVFP4 Abliterated NInfer.all es un artefacto de inferencia publicado por WaveCut para su motor NInfer-all (un fork de NInfer), derivado de la cuantización NVFP4 realizada por Integral-Inference con ModelOpt sobre Qwen4-35B-A3B y posteriormente modificada por satellitedown para eliminar rechazos (modelo "abliterated"). El modelo base es un mixture of experts de 35B parámetros totales con unos 3B activos por token, orientado a tareas de imagen-texto-texto (pipeline image-text-to-text) y con soporte de decodificación especulativa mediante un bloque MTP.

La relevancia de este artefacto es doble: por un lado, empaqueta pesos NVFP4 (códigos y escalas por bloque, con multiplicador FP32 por matriz) listos para ejecutarse en GPUs consumer de la familia RTX 40 y 50 (etiquetado explícitamente para RTX 5090, RTX 4090 y RTX 3090); por otro, incorpora la torre de visión y el bloque MTP con cabeza de propuesta en cada fichero. El repositorio ocupa 92,8 GB y requiere exclusivamente NInfer-all, ya que el NInfer upstream no reconoce esta familia de modelos ni sus formatos.

Se trata, por tanto, de un artefacto de despliegue especializado, no de un modelo entrenado desde cero: la ficha debe leerse como documentación de un checkpoint cuantizado y modificado, con las advertencias propias de una variante "abliterated" y de un motor de inferencia no estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) con 40 capas: 30 Gated DeltaNet y 10 de atención dispersa; 256 expertos enrutados, 8 activos más un experto compartido por token; incluye torre de visión y bloque MTP |
| Parametros totales | 35B (según nombre del modelo y model card) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (ModelOpt), con códigos NVFP4 y escalas por bloque más multiplicador FP32 por matriz; el checkpoint base existe también en FP8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefactos NInfer v3 (librería `ninfer`), con expertos enrutados almacenados en NVFP4; no es safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer híbrido con mezcla de expertos: 40 capas en total, de las cuales 30 emplean Gated DeltaNet (una atención lineal recurrente) y 10 usan atención dispersa. Cada capa MoE dispone de 256 expertos enrutados, de los que se activan 8 por token junto a un experto compartido, lo que da unos 3B parámetros activos sobre 35B totales. Además, el modelo incorpora un embedding de n-gramas con hashing, una torre de visión para entrada de imágenes y un bloque MTP (multi-token prediction) que actúa como cabeza de propuesta para decodificación especulativa.

El checkpoint concreto de este repositorio es una cadena de transformaciones: Qwen4-35B-A3B original, cuantización NVFP4 de Integral-Inference con ModelOpt, edición "abliterated" de satellitedown sobre siete matrices de salida de atención en BF16 para reducir rechazos, y conversión final a artefactos NInfer v3 por WaveCut. Según la model card, el checkpoint editado reporta 21 rechazos sobre 340 prompts reservados frente a 285 en la cuantización sin editar, con una divergencia KL de 0,00816 en respuestas inocuas; estos datos son del autor del checkpoint y NInfer no los ha verificado. El bloque MTP se actualizó el 7 de diciembre de 2026 tomando los pesos de Qwen/Qwen4-35B-A3B-FP8 (revisión `aeea6b31`), sin cambios en el resto de pesos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multilingüe (idiomas concretos no disponibles en la información).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de visión integrada en cada fichero.
- Generación de código y matemáticas: capacidades esperables del modelo base Qwen4, aunque sin benchmarks publicados en la información disponible.
- Decodificación especulativa mediante bloque MTP con cabeza de propuesta, que permite generar varios tokens por paso de verificación.
- Ejecución optimizada en GPUs consumer RTX 5090, RTX 4090 y RTX 3090 gracias a la cuantización NVFP4.
- Comportamiento "abliterated": reducción deliberada de rechazos en siete matrices de salida de atención, según las métricas reportadas por el autor del checkpoint.
- Soporte de tool calling, function calling y agentes multi-paso: no confirmado en la información disponible.

## Casos de uso

- Despliegue local en RTX 5090 o RTX 4090: el artefacto está etiquetado para estas GPUs y usa NVFP4 con escalas por bloque, lo que permite ejecutar un MoE de 35B parámetros en memoria consumer con unos 3B activos por token y throughput alto.
- Asistente multimodal en estación de trabajo: la torre de visión incluida permite consultas sobre imágenes (capturas, diagramas, documentos escaneados) combinadas con texto en un único motor NInfer-all.
- Generación acelerada con decodificación especulativa: el bloque MTP con cabeza de propuesta permite reducir la latencia por token en tareas de generación larga, como resúmenes o redacción de documentación técnica.
- Investigación sobre alineación y rechazos: la variante abliterated, con métricas comparadas frente a la cuantización sin editar (21 frente a 285 rechazos en 340 prompts), sirve para estudiar el efecto de editar matrices de atención en el comportamiento de seguridad.
- Evaluación de cuantización NVFP4 en MoE: el artefacto conserva los códigos y escalas NVFP4 originales con multiplicador FP32, útil para medir degradación de calidad frente a FP8 o BF16 en un mismo modelo.
- Benchmarking de motores de inferencia: al requerir NInfer-all y no ser compatible con NInfer upstream, permite comparar el rendimiento de este fork frente a otras rutas de despliegue (llama.cpp con GGUF, vLLM) sobre el mismo modelo base.
- Prototipado de pipelines imagen-texto sin infraestructura cloud: la combinación de visión, MoE eficiente y cuantización de 4 bits facilita pruebas locales en máquinas con una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas del proceso de abliteration (21 rechazos de 340 prompts frente a 285, y divergencia KL de 0,00816 en respuestas inocuas), atribuidas al autor del checkpoint y no verificadas por NInfer. No hay datos de MMLU, HumanEval, GSM8K ni de velocidad de inferencia en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 92,8 GB en disco, pero al tratarse de pesos NVFP4 con expertos almacenados en 4 bits, la huella en VRAM durante la inferencia es sustancialmente menor; no se proporciona una cifra exacta en la información disponible.
- GPUs recomendadas: el artefacto está etiquetado explícitamente para RTX 5090, RTX 4090 y RTX 3090, lo que indica que cabe en GPUs consumer de gama alta.
- Compatibilidad con GPUs de datacenter (A100, H100): no disponible en la información.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut), desde sus releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. El NInfer upstream no soporta estos ficheros. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Versión mínima del motor: commit `0a557e2424` para cargar los ficheros y commit `114783843a` para los niveles de velocidad reportados el 7 de diciembre de 2026; la release más reciente incluye ambos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|
| WaveCut/Qwen4-35B-A3B-NVFP4-Abliterated-NInfer.all (este) | 35B totales, ~3B activos | No disponible | NVFP4 (ModelOpt) | Apache 2.0 | NInfer-all |
| WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-all | 35B totales, ~3B activos | No disponible | GGUF Q4_K_M (Unsloth) | Apache 2.0 | NInfer-all |
| WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-all | 35B totales, ~3B activos | No disponible | GGUF Q8_0 (Unsloth) | Apache 2.0 | NInfer-all |
| satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated | 35B totales, ~3B activos | No disponible | NVFP4 (ModelOpt), abliterated | Apache 2.0 | No especificado |

La diferencia principal frente a las conversiones GGUF del mismo autor es el formato de cuantización: este repositorio conserva los códigos y escalas NVFP4 originales con multiplicador FP32 por matriz, mientras que los otros seis artefactos de WaveCut son conversiones de GGUF de la release estándar (Unsloth UD-IQ1_S, UD-IQ4_XS, UD-Q4_K_M, Q8_0 e ISTA-DASLab GSQ-RCO IQ2_S e IQ3_S). Frente al checkpoint de satellitedown, este añade el empaquetado NInfer v3, la torre de visión y el bloque MTP actualizado del 7 de diciembre de 2026.

## Limitaciones y advertencias

- La variante "abliterated" elimina deliberadamente mecanismos de rechazo editando siete matrices de salida de atención; esto puede aumentar la probabilidad de respuestas no deseadas o inseguras y debe tenerse en cuenta en cualquier despliegue en producción.
- Las métricas de abliteration (21 rechazos de 340 prompts, KL de 0,00816) son del autor del checkpoint y no han sido verificadas por NInfer; no deben tomarse como garantía de comportamiento.
- El artefacto solo funciona con NInfer-all, un fork mantenido por un único desarrollador que solicita patrocinio para costear alquileres de GPU; el riesgo de discontinuidad del proyecto es relevante para producción.
- El NInfer upstream rechaza estos ficheros: la familia de modelos y los formatos `gguf_*` solo existen en el fork.
- Los ficheros descargados antes del 7 de diciembre de 2026 contienen el bloque MTP antiguo y deben descargarse de nuevo; además, el identificador de artefacto es nuevo, por lo que las cachés de contexto en disco y los perfiles de expertos previos se invalidan.
- No hay información sobre longitud de contexto máxima, idiomas soportados ni benchmarks de calidad, lo que dificulta evaluar su idoneidad frente a alternativas.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la cadena de licencias del modelo base Qwen4-35B-A3B y de la cuantización NVFP4 de Integral-Inference.
- El tamaño del repositorio (92,8 GB) implica requisitos de almacenamiento considerables y tiempos de descarga largos.
- Riesgo de alucinación y sesgos: no hay datos específicos en la información disponible; aplican los riesgos habituales de un modelo de lenguaje de 35B cuantizado a 4 bits.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-NVFP4-Abliterated-NInfer.all
- Modelo base (checkpoint abliterated): https://huggingface.co/satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated
- Cuantización NVFP4 original: https://huggingface.co/Integral-Inference/Qwen4-35B-A3B-NVFP4
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release FP8 con bloque MTP actualizado: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio del motor NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit de soporte de carga: https://github.com/iamwavecut/ninfer-all/commit/0a557e24249e7d0fc3141054edcaf1e69eb1bed3
- Commit de velocidades reportadas: https://github.com/iamwavecut/ninfer-all/commit/114783843a
- NInfer upstream: https://github.com/Neroued/ninfer
- Conversiones GGUF del mismo autor: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-all, https://huggingface.co/WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-all, https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-all, https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all, https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-all, https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer-all
