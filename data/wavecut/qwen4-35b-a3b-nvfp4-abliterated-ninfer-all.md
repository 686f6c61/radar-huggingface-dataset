# WaveCut/Qwen4-35B-A3B-NVFP4-Abliterated-NInfer.all

## Resumen

Qwen4-35B-A3B-NVFP4-Abliterated-NInfer.all es un artefacto de inferencia publicado por WaveCut para NInfer-all, un fork del motor NInfer. Se trata de una conversión al formato propietario de NInfer v3 de un checkpoint ya cuantizado en NVFP4 por Integral-Inference y posteriormente modificado (abliterated) por satellitedown. El modelo subyacente es Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con unos 3.000 millones activos por token, desarrollado por Qwen.

La relevancia de este artefacto es muy específica: solo funciona con NInfer-all (no con NInfer upstream), está optimizado para GPU de consumo de la gama RTX 3090, RTX 4090 y RTX 5090, e incluye la torre de visión y el bloque MTP (multi-token prediction) para decodificación especulativa. La cuantización NVFP4 reduce el peso en disco a unos 92,8 GB en el repositorio, pero permite ejecutar un MoE de 35B en GPUs consumer con cuantización de 4 bits.

El checkpoint ha sido editado para eliminar rechazos (abliteration): según la model card del autor, siete matrices de salida de atención en BF16 fueron modificadas, reduciendo los rechazos de 285 a 21 sobre 340 prompts de validación, con una divergencia KL de 0,00816 en respuestas inocuas. Estas cifras son del autor del checkpoint y no han sido verificadas por NInfer.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas híbridas: 30 capas Gated DeltaNet y 10 capas de atención dispersa (sparse attention) |
| Parámetros totales | 35B (aproximado, según nombre del modelo) |
| Parámetros activos | ~3B por token (8 expertos enrutados + 1 experto compartido de 256) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NVFP4 (códigos NVFP4 con escalas por bloque y multiplicador FP32 por matriz) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefacto NInfer v3 (formato propio, no GGUF ni safetensors estándar) |
| Pipeline | image-text-to-text (multimodal) |
| Tamaño del repositorio | 92,8 GB |
| Librería | ninfer |
| Modelo base | satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated |
| Descargas | 20.861 |
| Likes | 0 |

## Arquitectura y entrenamiento

Qwen4-35B-A3B es un modelo de mezcla de expertos con 40 capas: 30 capas basadas en Gated DeltaNet (un mecanismo de atención lineal/SSM híbrido) y 10 capas de atención dispersa. Cada capa MoE contiene 256 expertos enrutados, de los cuales 8 más un experto compartido se activan por token, resultando en unos 3B de parámetros activos. Incluye además un embedding de n-gramas con hashing, una torre de visión para entrada de imágenes y un bloque MTP (multi-token prediction) con cabeza de propuesta para decodificación especulativa.

El checkpoint original fue cuantizado a NVFP4 por Integral-Inference mediante ModelOpt (NVIDIA). Posteriormente, satellitedown aplicó abliteration editando siete matrices de salida de atención en BF16 para eliminar comportamientos de rechazo. Este artefacto de WaveCut conserva los expertos enrutados tal como los almacena el checkpoint (códigos NVFP4, escalas por bloque y multiplicador FP32 por matriz), que el motor NInfer-all multiplica en el lugar. El bloque MTP fue actualizado el 7 de diciembre de 2026 con los pesos publicados por Qwen ese día, tomados de Qwen/Qwen4-35B-A3B-FP8 (revisión aeea6b31).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text): el artefacto incluye la torre de visión.
- Decodificación especulativa mediante el bloque MTP incluido, que acelera la generación al proponer tokens candidatos.
- Procesamiento de imágenes junto con texto, gracias a la torre de visión integrada.
- Razonamiento multi-paso y agentes: no confirmado explícitamente en la información disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Modo de pensamiento (thinking): no disponible en la información proporcionada.
- Ejecución en GPU consumer de la gama RTX 3090, RTX 4090 y RTX 5090 (según tags del autor).

## Casos de uso

- Inferencia local en GPU consumer: el modelo está diseñado para ejecutarse en RTX 3090, RTX 4090 y RTX 5090 con cuantización NVFP4 de 4 bits, lo que permite desplegar un MoE de 35B en hardware de escritorio sin servidor dedicado.
- Asistentes multimodales de escritorio: la inclusión de la torre de visión permite procesar imágenes junto con texto en aplicaciones locales de análisis de capturas, documentos escaneados o interfaces gráficas.
- Generación acelerada con decodificación especulativa: el bloque MTP incluido permite usar propuestas de tokens para reducir la latencia en tareas de generación de texto largo, siempre que el motor NInfer-all esté configurado para aprovecharlo.
- Investigación sobre abliteration y seguridad: el checkpoint permite estudiar el efecto de editar matrices de atención sobre la tasa de rechazos (285 a 21 sobre 340 prompts según el autor) y la divergencia KL resultante (0,00816).
- Experimentación con cuantización NVFP4: útil para evaluar el rendimiento de NVFP4 en arquitecturas MoE híbridas (Gated DeltaNet + atención dispersa) frente a cuantizaciones GGUF tradicionales.
- Desarrollo y pruebas de motores de inferencia: el artefacto sirve como caso de prueba para NInfer-all, ya que NInfer upstream rechaza estos archivos y solo el fork los soporta.
- Evaluación de modelos base cuantizados: permite comparar el comportamiento del modelo abliterated frente a las conversiones GGUF del mismo modelo publicadas por el mismo autor (UD-IQ1_S, UD-IQ4_XS, UD-Q4_K_M, Q8_0, GSQ-RCO IQ2_S e IQ3_S).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card menciona únicamente métricas de abliteration reportadas por el autor del checkpoint: 21 rechazos de 340 prompts de validación frente a 285 del checkpoint sin editar, y una divergencia KL de 0,00816 en respuestas inocuas. NInfer no ha medido estas cifras de nuevo.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 92,8 GB en disco en formato NVFP4; la VRAM necesaria para inferencia no está especificada en la información disponible, pero por el tamaño del artefacto y la cuantización de 4 bits se sitúa en el rango de GPU de 24-48 GB según el contexto y el offloading.
- GPU recomendadas: RTX 3090, RTX 4090 y RTX 5090 (según los tags del autor). No se mencionan A100, H100 ni otras GPU de centro de datos.
- GPU consumer: sí, el artefacto está explícitamente orientado a RTX 3090, RTX 4090 y RTX 5090.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut/ninfer, rama master). Stock NInfer rechaza estos archivos. Se puede instalar desde los releases de GitHub o usar la imagen Docker ghcr.io/iamwavecut/ninfer-all. No es compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Latencia y throughput: la model card menciona "velocidades de 2026-12-07" que requieren el commit 114783843a, pero no se proporcionan cifras concretas en la información disponible.

## Comparativa con modelos similares

El propio autor publica seis artefactos adicionales del mismo modelo base en formato NInfer-all, todos conversiones de GGUF del release stock:

| Modelo | Formato | Comportamiento | Licencia |
|---|---|---|---|
| Este repositorio (NVFP4 Abliterated) | NInfer v3 NVFP4 | Abliterated (7 matrices de atención editadas) | Apache 2.0 |
| Qwen4-35B-A3B-UD-IQ1_S-NInfer.all | NInfer v3 (desde GGUF Unsloth) | Stock | Apache 2.0 |
| Qwen4-35B-A3B-UD-IQ4_XS-NInfer.all | NInfer v3 (desde GGUF Unsloth) | Stock | Apache 2.0 |
| Qwen4-35B-A3B-UD-Q4_K_M-NInfer.all | NInfer v3 (desde GGUF Unsloth) | Stock | Apache 2.0 |
| Qwen4-35B-A3B-Q8_0-NInfer.all | NInfer v3 (desde GGUF Unsloth) | Stock | Apache 2.0 |
| Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer.all | NInfer v3 (desde GGUF ISTA-DASLab) | Stock | Apache 2.0 |
| Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer.all | NInfer v3 (desde GGUF ISTA-DASLab) | Stock | Apache 2.0 |

La diferencia clave de este repositorio frente a los seis anteriores es el comportamiento abliterated y el origen NVFP4 (cuantización ModelOpt de Integral-Inference) en lugar de conversiones de GGUF. No se dispone de datos comparativos de rendimiento entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: solo funciona con NInfer-all (fork de iamwavecut/ninfer). NInfer upstream rechaza estos archivos porque la familia de modelos y los formatos gguf_* solo existen en el fork.
- Requiere commits específicos: el soporte de la familia de modelos requiere el commit 0a557e2424 o posterior, y las velocidades anunciadas para el 7 de diciembre de 2026 requieren el commit 114783843a. El release más reciente incluye ambos.
- Abliteration: la edición de siete matrices de atención elimina rechazos, lo que puede aumentar la probabilidad de generar contenido que el modelo original rechazaría. La divergencia KL de 0,00816 en respuestas inocuas sugiere cambios limitados en el comportamiento general, pero no garantiza ausencia de efectos secundarios.
- Bloque MTP actualizado: los archivos descargados antes del 7 de diciembre de 2026 contienen el bloque MTP antiguo y deben descargarse de nuevo. El ID del artefacto es nuevo, por lo que las cachés de contexto en disco y los perfiles de expertos grabados con los archivos anteriores se reinician.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y las modificaciones de terceros pueden tener condiciones adicionales no detalladas en la información disponible.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingüe.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o alucinación en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Tamaño del repositorio: 92,8 GB, lo que requiere espacio en disco considerable y tiempos de descarga largos.
- Sin datos de benchmarks: no hay resultados publicados de MMLU, HumanEval, GSM8K ni similares, lo que impide evaluar su rendimiento frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-NVFP4-Abliterated-NInfer.all
- Modelo base (checkpoint abliterated): https://huggingface.co/satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated
- Cuantización NVFP4 original: https://huggingface.co/Integral-Inference/Qwen4-35B-A3B-NVFP4
- Modelo Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Qwen4-35B-A3B-FP8 (origen del bloque MTP actualizado): https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- NInfer (motor upstream): https://github.com/Neroued/ninfer
- NInfer-all (fork requerido): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit de soporte de familia: https://github.com/iamwavecut/ninfer-all/commit/0a557e24249e7d0fc3141054edcaf1e69eb1bed3
- Commit de velocidades: https://github.com/iamwavecut/ninfer-all/commit/114783843a
- Commit del bloque MTP actualizado: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all
- Contacto del autor para patrocinio: https://selit.ski/#contact
- Artefactos GGUF convertidos del mismo modelo:
  - https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer.all
  - https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer.all
  - https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer.all
  - https://huggingface.co/WaveCut/Qwen4-35B-A3B-Q8_0-NInfer.all
  - https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer.all
  - https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer.all
