# WaveCut/Qwen4-35B-A3B-NVFP4-Abliterated-NInfer-v3

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales del que se activan aproximadamente 3.000 millones por token. Este repositorio, publicado por WaveCut, contiene dos artefactos NInfer v3 derivados del checkpoint Qwen4-35B-A3B-NVFP4-Abliterated de satellitedown, que a su vez parte de la cuantización NVFP4 de Integral-Inference sobre el Qwen4-35B-A3B original de Qwen. La variante "abliterated" elimina los mecanismos de rechazo editando siete matrices de salida de atención en BF16.

La relevancia de este artefacto es de nicho pero muy concreta: está diseñado exclusivamente para NInfer-all, el fork de iamwavecut del motor NInfer, porque el NInfer estándar rechaza estos ficheros. Mantiene los expertos enrutados tal como los almacena el checkpoint (códigos NVFP4 con escalas de bloque y multiplicador FP32 por matriz) y el motor los multiplica en sitio. Incluye la torre de visión y el bloque MTP con su cabeza de propuesta, lo que permite decodificación especulativa con borradores generados por el propio modelo.

El modelo está orientado a inferencia multimodal (image-text-to-text) en GPUs de consumo de gama alta, con etiquetas explícitas para RTX 5090, RTX 4090 y RTX 3090, y licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas (30 Gated DeltaNet, 10 de atención dispersa), 256 expertos enrutados, 8 activos más un experto compartido por token, con embedding de n-gramas con hash, torre de visión y bloque MTP |
| Parámetros totales | 35.000 millones (35B) |
| Parámetros activos | Aproximadamente 3.000 millones (3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NVFP4 (códigos NVFP4 con escalas de bloque y multiplicador FP32 por matriz); checkpoint base cuantizado con ModelOpt NVFP4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefactos NInfer v3 propietarios del formato `gguf_*` de NInfer-all; el checkpoint base es ModelOpt NVFP4 |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos de 40 capas que combina 30 capas Gated DeltaNet (un mecanismo de atención lineal recurrente) con 10 capas de atención dispersa. Cada capa MoE dispone de 256 expertos enrutados, de los cuales se activan 8 más un experto compartido por token, lo que da unos 3.000 millones de parámetros activos sobre 35.000 millones totales. El modelo incorpora además un embedding de n-gramas con hash, una torre de visión para entrada multimodal y un bloque MTP (multi-token prediction) con cabeza de propuesta.

El checkpoint del que parte este artefacto es la cuantización NVFP4 de Integral-Inference, sobre la que satellitedown aplicó una edición de "abliteration": siete matrices de salida de atención en BF16 fueron modificadas para eliminar rechazos. Según la model card del checkpoint, esta edición reduce los rechazos de 285 a 21 sobre 340 prompts retenidos, con una divergencia KL de 0,00816 en respuestas inocuas; son cifras del autor del checkpoint y NInfer no las ha vuelto a medir. El bloque MTP se actualizó el 7 de diciembre de 2026 con los pesos publicados ese día por Qwen (tomados de Qwen4-35B-A3B-FP8, revisión `aeea6b31`); el resto de pesos permanece idéntico byte a byte. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modo multimodal (image-text-to-text), con torre de visión integrada.
- Decodificación especulativa mediante el bloque MTP y su cabeza de propuesta, incluido en cada fichero.
- Capacidades de codificación y matemáticas heredadas del modelo base Qwen4-35B-A3B (no se detallan métricas en la información disponible).
- Comportamiento "abliterated": reducción de rechazos en las respuestas, con la edición aplicada sobre siete matrices de atención.
- Cuantización NVFP4 con multiplicación en sitio de los expertos enrutados por parte del motor.
- Soporte de tool calling, function calling y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: el formato NVFP4 y los aproximadamente 3B parámetros activos permiten ejecutar el modelo en RTX 5090, RTX 4090 o RTX 3090 usando NInfer-all, con el bloque MTP acelerando la generación mediante decodificación especulativa.
- Investigación sobre alineación y rechazos: la variante abliterated permite estudiar cómo se comporta un modelo Qwen4 tras editar siete matrices de atención, comparando la tasa de rechazos (21 de 340 según el autor del checkpoint) frente a la versión sin editar (285 de 340).
- Evaluación de cuantización NVFP4: sirve para medir el impacto de la cuantización NVFP4 de ModelOpt sobre un MoE de 35B, incluyendo la divergencia KL reportada de 0,00816 en respuestas inocuas.
- Despliegue multimodal en entornos con VRAM limitada: la torre de visión incluida en cada fichero permite tareas image-text-to-text sin cargar un modelo de visión separado.
- Benchmarking de motores de inferencia: al requerir NInfer-all (commit `0a557e2424` o superior, y `114783843a` para las velocidades del 7 de diciembre de 2026), es útil para validar el soporte de MoE NVFP4 y MTP en dicho fork.
- Prototipado de agentes con decodificación especulativa: el bloque MTP con cabeza de propuesta permite generar borradores multi-token y validarlos, reduciendo la latencia en flujos de razonamiento multi-paso.
- Pruebas de compatibilidad de formatos: como artefacto que el NInfer estándar rechaza, sirve para verificar la detección de familia de modelo y formatos `gguf_*` en NInfer-all.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta, atribuidos al autor del checkpoint, 21 rechazos de 340 prompts retenidos frente a 285 de la cuantización sin editar, y una divergencia KL de 0,00816 en respuestas inocuas. NInfer no ha vuelto a medir estas cifras.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 92,8 GB y el modelo tiene 35B parámetros en NVFP4 con escalas de bloque y multiplicador FP32 por matriz, más torre de visión y bloque MTP.
- GPUs recomendadas: RTX 5090, RTX 4090 y RTX 3090, según las etiquetas del repositorio.
- Cabe en GPU de consumo: sí, en las tres GPUs citadas, siempre que se use NInfer-all.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut), instalable desde sus releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. El NInfer estándar rechaza estos ficheros porque la familia de modelo y los formatos `gguf_*` solo existen en NInfer-all.
- Latencia y throughput: no disponible; la model card menciona velocidades medidas el 7 de diciembre de 2026 que requieren el commit `114783843a`, pero no incluye los valores en la información proporcionada.
- Versiones mínimas: commit `0a557e2424` para ejecutar los ficheros; commit `114783843a` para las velocidades citadas; la última release incluye ambos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (Qwen4-35B-A3B-NVFP4-Abliterated-NInfer-v3) | 35B totales, ~3B activos | No disponible | 21 rechazos de 340 prompts (autor del checkpoint) | Apache 2.0 | Solo NInfer-all |
| Qwen4-35B-A3B-NVFP4-Abliterated (satellitedown) | 35B totales, ~3B activos | No disponible | 21 rechazos de 340 prompts; KL 0,00816 | Apache 2.0 | Checkpoint ModelOpt NVFP4 |
| Qwen4-35B-A3B-NVFP4 (Integral-Inference) | 35B totales, ~3B activos | No disponible | 285 rechazos de 340 prompts (sin editar) | Apache 2.0 | Checkpoint ModelOpt NVFP4 |
| Qwen4-35B-A3B (Qwen) | 35B totales, ~3B activos | No disponible | No disponible | Apache 2.0 | Modelo base |
| Qwen4-35B-A3B-UD-IQ1_S / UD-IQ4_XS / UD-Q4_K_M / Q8_0 (WaveCut, NInfer-all) | 35B totales, ~3B activos | No disponible | No disponible | Apache 2.0 | Conversiones de GGUF de Unsloth para NInfer-all |
| Qwen4-35B-A3B-GSQ-RCO-IQ2_S / IQ3_S (WaveCut, NInfer-all) | 35B totales, ~3B activos | No disponible | No disponible | Apache 2.0 | Conversiones de GGUF de ISTA-DASLab para NInfer-all |

## Limitaciones y advertencias

- Dependencia estricta de NInfer-all: el NInfer estándar rechaza estos ficheros; sin el fork de iamwavecut (commit `0a557e2424` o superior) no se pueden cargar.
- La edición "abliterated" elimina rechazos modificando siete matrices de atención en BF16, lo que puede degradar la seguridad y la calidad de las respuestas; la divergencia KL de 0,00816 es una métrica del autor del checkpoint, no verificada por NInfer.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de benchmarks en la información disponible.
- Idiomas soportados no disponibles: no se puede confirmar cobertura multilingüe.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin verificar la configuración del motor.
- Los ficheros descargados antes del 7 de diciembre de 2026 contienen el bloque MTP antiguo y deben volver a descargarse; el identificador de artefacto es nuevo, por lo que las cachés de contexto en disco y los perfiles de expertos registrados con los ficheros anteriores se reinician.
- Las velocidades citadas en la model card requieren el commit `114783843a`; con versiones anteriores el rendimiento puede diferir.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad sobre el comportamiento del modelo abliterated recae en el usuario.
- El repositorio ocupa 92,8 GB, lo que exige espacio en disco considerable además de la VRAM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-NVFP4-Abliterated-NInfer-v3
- Modelo base (satellitedown): https://huggingface.co/satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated
- Cuantización NVFP4 de Integral-Inference: https://huggingface.co/Integral-Inference/Qwen4-35B-A3B-NVFP4
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Qwen4-35B-A3B-FP8 (origen del bloque MTP actualizado): https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Commit de Qwen con los pesos MTP del 7 de diciembre de 2026: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- NInfer (motor original): https://github.com/Neroued/ninfer
- NInfer-all (fork requerido): https://github.com/iamwavecut/ninfer-all
- Commit mínimo para ejecutar los ficheros: https://github.com/iamwavecut/ninfer-all/commit/0a557e24249e7d0fc3141054edcaf1e69eb1bed3
- Commit para las velocidades del 7 de diciembre de 2026: https://github.com/iamwavecut/ninfer-all/commit/114783843a
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Otros artefactos NInfer-all del modelo: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-all, https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all, https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-all, https://huggingface.co/WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-all, https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-all, https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer-all
- Contacto para patrocinio de NInfer-all: https://selit.ski/#contact
