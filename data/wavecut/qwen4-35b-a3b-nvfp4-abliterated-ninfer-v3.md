# WaveCut/Qwen4-35B-A3B-NVFP4-Abliterated-NInfer-v3

## Resumen

Este repositorio contiene artefactos de inferencia en formato NInfer v3 para el modelo Qwen4-35B-A3B en cuantización NVFP4, en su variante "abliterated" (editada para reducir rechazos). El modelo original es un mixto de expertos (MoE) de 35.000 millones de parámetros totales con unos 3.000 millones activos por token, desarrollado por Qwen e integrado en la familia de modelos Qwen4. La cuantización NVFP4 proviene de ModelOpt (Integral-Inference) y el proceso de abliteration fue aplicado por satellitedown; WaveCut publica los artefactos específicos para su motor NInfer-all.

La relevancia de esta ficha radica en que el modelo combina una arquitectura híbrida (Gated DeltaNet más atención dispersa), una torre de visión y un bloque MTP (Multi-Token Prediction) para decodificación especulativa, todo empaquetado en cuantización de 4 bits de punto flotante (NVFP4) con escalas por bloque. Esto permite ejecutar un MoE de 35B en GPU de consumo como la RTX 5090, RTX 4090 o RTX 3090, algo impracticable con pesos en BF16. El artefacto está pensado exclusivamente para el fork NInfer-all (rama master de iamwavecut/ninfer-all); el NInfer upstream no lo soporta.

La versión aquí descrita (v3, actualizada el 7 de diciembre de 2026) incorpora el bloque MTP publicado por Qwen ese mismo día, tomado de Qwen/Qwen4-35B-A3B-FP8. El resto de pesos permanece idéntico byte a byte respecto a versiones anteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido: 40 capas (30 Gated DeltaNet, 10 atención dispersa), 256 expertos enrutados, 8 activos + 1 compartido por token, embedding de n-gramas con hash, torre de visión, bloque MTP |
| Parametros totales | 35B (aproximado; el nombre del modelo indica 35B-A3B) |
| Parametros activos | ~3B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (ModelOpt), con códigos NVFP4 y escalas por bloque, más multiplicador FP32 por matriz |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Artefactos NInfer v3 (no GGUF; el motor NInfer-all aplica la multiplicación de escalas en sitio) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas, de las cuales 30 usan Gated DeltaNet (un mecanismo de atención lineal/estado espacio recurrente) y 10 usan atención dispersa. Cada capa MoE contiene 256 expertos enrutados, de los que se activan 8 por token más un experto compartido, lo que da unos 3.000 millones de parámetros activos sobre 35.000 millones totales. Incluye además un embedding de n-gramas con hash, una torre de visión (el pipeline es image-text-to-text) y un bloque MTP (Multi-Token Prediction) con cabeza de propuesta para decodificación especulativa.

El checkpoint original fue cuantizado a NVFP4 por Integral-Inference mediante ModelOpt. Sobre esa cuantización, satellitedown editó siete matrices de salida de atención en BF16 para eliminar rechazos (abliteration). Según la model card del checkpoint base, el resultado reporta 21 rechazos sobre 340 prompts de validación frente a 285 del modelo sin editar, con una divergencia KL de 0,00816 en respuestas inocuas; estas cifras son del autor del checkpoint y NInfer no las ha verificado. Los artefactos de este repositorio conservan los expertos enrutados tal como los almacena el checkpoint (códigos NVFP4, escalas por bloque y multiplicador FP32 por matriz), y el motor NInfer-all realiza la multiplicación en sitio. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) heredado de la familia Qwen4.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de visión incluida en cada archivo.
- Decodificación especulativa mediante el bloque MTP con cabeza de propuesta, que acelera la generación al predecir varios tokens por paso.
- Capacidades de código y matemáticas propias de un modelo de 35B con 3B activos, aunque no se han publicado benchmarks específicos en la información disponible.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información proporcionada, pero esperable en la familia Qwen4.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Ejecución en GPU de consumo (RTX 5090, RTX 4090, RTX 3090) gracias a la cuantización NVFP4 y al bajo número de parámetros activos.

## Casos de uso

- Asistente multimodal en estación de trabajo: el modelo procesa imágenes y texto en un único pipeline image-text-to-text, por lo que puede usarse para describir capturas, extraer información de documentos escaneados o responder preguntas sobre diagramas técnicos en local, sin depender de API externas.
- Generación de código asistida en IDE local: con ~3B parámetros activos y cuantización NVFP4, la latencia por token es baja en una RTX 4090 o 5090, lo que permite autocompletado y refactorización interactiva sin salir de la máquina del desarrollador.
- Agentes autónomos con tool calling: el bloque MTP acelera la generación de planes y llamadas a herramientas, reduciendo el coste por paso en bucles de razonamiento multi-paso; adecuado para agentes que consultan APIs o ejecutan comandos.
- Atención al cliente con contexto largo: aunque la longitud de contexto no está documentada, la arquitectura híbrida (Gated DeltaNet más atención dispersa) está diseñada para manejar secuencias largas con coste subcuadrático, lo que favorece conversaciones multi-turno extensas.
- Procesamiento de documentos con visión: extracción de campos de facturas, formularios o informes en PDF convertidos a imagen, combinando la torre de visión con el razonamiento textual del MoE.
- Investigación sobre abliteration y seguridad: el modelo editado permite estudiar el efecto de eliminar rechazos en siete matrices de atención, comparando su comportamiento con el checkpoint sin editar (285 rechazos frente a 21 en la validación del autor).
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en GPU de consumo con pesos locales en NVFP4, es apto para datos sensibles que no pueden salir de la organización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas del proceso de abliteration (21 rechazos de 340 prompts frente a 285 del modelo sin editar, y divergencia KL de 0,00816 en respuestas inocuas), que son cifras del autor del checkpoint base y no han sido verificadas por NInfer. Tampoco se publican velocidades de inferencia en la información proporcionada, aunque la model card menciona que las velocidades del 7 de diciembre de 2026 requieren el commit 114783843a de NInfer-all.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 92,8 GB en disco, pero al ser NVFP4 con escalas por bloque y multiplicadores FP32, la huella en VRAM es sustancialmente menor que el tamaño del repo; no se proporciona una cifra exacta de VRAM en la información disponible.
- GPU recomendadas: RTX 5090, RTX 4090 y RTX 3090 (etiquetas explícitas del repositorio). No se mencionan A100, H100 ni otras GPU de datacenter.
- Cabe en GPU de consumo: sí, según las etiquetas del autor (RTX 5090, 4090 y 3090).
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut/ninfer-all, rama master), desde sus releases de GitHub o mediante la imagen Docker ghcr.io/iamwavecut/ninfer-all. El NInfer upstream no soporta estos archivos, y no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (WaveCut/Qwen4-35B-A3B-NVFP4-Abliterated-NInfer-v3) | 35B totales, ~3B activos | No disponible | NVFP4 (ModelOpt) | Apache-2.0 | Solo NInfer-all |
| WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-all | 35B totales, ~3B activos | No disponible | GGUF Q4_K_M (Unsloth) | Apache-2.0 | NInfer-all |
| WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-all | 35B totales, ~3B activos | No disponible | GGUF Q8_0 | Apache-2.0 | NInfer-all |
| satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated | 35B totales, ~3B activos | No disponible | NVFP4 (ModelOpt) | Apache-2.0 | Checkpoint base (formato original) |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos | No disponible | BF16 (original) | Apache-2.0 | Hugging Face |

La diferencia principal frente a las conversiones GGUF del mismo autor es el formato: este repositorio mantiene los códigos NVFP4 y escalas por bloque del checkpoint ModelOpt, mientras que las seis conversiones GGUF (UD-IQ1_S, UD-IQ4_XS, UD-Q4_K_M, Q8_0, GSQ-RCO IQ2_S e IQ3_S) parten de GGUFs del release estándar. Frente al checkpoint base de satellitedown, este artefacto añade el bloque MTP actualizado del 7 de diciembre de 2026 y el empaquetado específico para NInfer-all.

## Limitaciones y advertencias

- El artefacto solo funciona en NInfer-all (fork de iamwavecut/ninfer-all); el NInfer upstream rechaza estos archivos porque la familia del modelo y los formatos gguf_* solo existen en el fork.
- La abliteration elimina rechazos editando siete matrices de atención, lo que puede degradar la seguridad del modelo y aumentar la probabilidad de respuestas dañinas o sesgadas; no es apto para producción sin filtros adicionales.
- La divergencia KL de 0,00816 reportada por el autor sugiere cambios menores en respuestas inocuas, pero no se han verificado de forma independiente.
- Riesgo de alucinación: no se han publicado benchmarks de fidelidad factual ni de tasas de alucinación en la información disponible.
- Longitud de contexto e idiomas soportados no están documentados; no se puede garantizar el rendimiento en contextos largos ni en idiomas distintos del inglés.
- Los archivos descargados antes del 7 de diciembre de 2026 contienen el bloque MTP antiguo y deben descargarse de nuevo; además, el identificador del artefacto es nuevo, por lo que las cachés de contexto en disco y los perfiles de expertos previos deben regenerarse.
- La licencia Apache-2.0 permite uso comercial, pero la naturaleza "abliterated" del modelo puede entrar en conflicto con políticas de uso aceptable en entornos regulados.
- El repositorio ocupa 92,8 GB, lo que exige espacio en disco considerable aunque la VRAM necesaria sea menor.
- No se proporcionan datos de latencia ni throughput, por lo que no se puede estimar el rendimiento en producción sin pruebas propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-NVFP4-Abliterated-NInfer-v3
- Checkpoint base (satellitedown): https://huggingface.co/satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated
- Cuantización NVFP4 original (Integral-Inference): https://huggingface.co/Integral-Inference/Qwen4-35B-A3B-NVFP4
- Modelo Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release FP8 de Qwen (origen del bloque MTP actualizado): https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Commit del bloque MTP: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- NInfer upstream: https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Release compatible 2026-12-17.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit 0a557e2424 (soporte de la familia del modelo): https://github.com/iamwavecut/ninfer-all/commit/0a557e24249e7d0fc3141054edcaf1e69eb1bed3
- Commit 114783843a (velocidades del 7 de diciembre de 2026): https://github.com/iamwavecut/ninfer-all/commit/114783843a
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all
- Contacto del autor para patrocinio: https://selit.ski/#contact
- Conversiones GGUF del mismo autor: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-all, https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all, https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-all, https://huggingface.co/WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-all, https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-all, https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer-all
