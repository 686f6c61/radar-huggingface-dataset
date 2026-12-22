# vanch007/WeMM-Video-35BA3B-mlx-8bit

## Resumen

WeMM-Video-35BA3B-mlx-8bit es una conversión a formato MLX en cuantización mixta de 8 bits del modelo multimodal WeMM-Video-35BA3B de Tencent, orientada a inferencia nativa en Apple Silicon. El modelo original es un sistema integral de comprensión de vídeo, audio e imagen que combina un backbone de lenguaje basado en Qwen3.5 MoE con torres de visión y audio dedicadas, lo que le permite procesar entradas multimedia heterogéneas y generar respuestas textuales conversacionales.

La versión publicada por vanch007 aplica cuantización afín de 8 bits (group_size=64) al backbone de lenguaje y a los 256 expertos MoE, mientras mantiene las torres de visión (ViT Qwen3-VL de 27 capas) y audio (Whisper de 32 capas más Q-Former BERT de 2 capas) en precisión sin cuantizar (bfloat16 y float16 respectivamente). El resultado ocupa 40,34 GB en disco y está pensado para ejecutarse mediante MLX y oMLX en equipos con Apple Silicon.

Su relevancia radica en que permite ejecutar localmente un modelo multimodal de gran tamaño con soporte de vídeo y audio en hardware de consumo de Apple, algo poco habitual en el ecosistema open source, manteniendo la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (backbone Qwen3.5 MoE + ViT Qwen3-VL + Whisper + Q-Former BERT) |
| Parametros totales | 35B (según nombre del modelo; no verificado) |
| Parametros activos | A3B (según nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine (group_size=64) en backbone y MoE; bfloat16 en visión; float16 en audio; float32 en Gated DeltaNet A_log |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base WeMM-Video-35BA3B emplea una arquitectura Mixture-of-Experts con un backbone de lenguaje Qwen3.5 MoE que cuenta con 256 expertos y un mecanismo de enrutamiento (MoE router) más un shared_expert_gate. La componente multimodal se compone de una torre de visión basada en un ViT Qwen3-VL de 27 capas y una torre de audio que integra un encoder Whisper de 32 capas seguido de un Q-Former BERT de 2 capas. También aparece una referencia a Gated DeltaNet, lo que sugiere la presencia de capas con atención lineal o estado recurrente dentro de la arquitectura.

La conversión de vanch007 no modifica la arquitectura, sino que aplica cuantización mixta: el backbone de lenguaje y los 256 expertos MoE se cuantizan a 8 bits afines con group_size=64, mientras que las torres de visión y audio permanecen en precisión nativa (bfloat16 y float16) para preservar la calidad de la percepción multimodal. El autor reporta una verificación de la torre de audio con coseno de similitud de 0,999826 frente a la referencia FP32. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con entradas de imagen, vídeo y audio.
- Comprensión de vídeo: descripción de escenas, resumen de contenido visual y de discurso.
- Comprensión de audio: transcripción y resumen de habla integrados en la respuesta.
- Procesamiento de imagen-texto a texto (pipeline image-text-to-text).
- Soporte multilingüe limitado a inglés y chino.
- Capacidad de razonamiento multimodal al combinar señales de visión, audio y lenguaje.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.
- No se documenta modo de razonamiento extendido (etiquetas think) ni otras capacidades especiales.

## Casos de uso

- Análisis de vídeo local en Mac: el modelo permite describir escenas y resumir el habla de un vídeo directamente en Apple Silicon mediante MLX, sin depender de servicios en la nube, gracias a la integración de torres de visión y audio.
- Accesibilidad y transcripción audiovisual: combinando Whisper y el backbone de lenguaje, se pueden generar transcripciones y resúmenes de contenido audiovisual para personas con discapacidad auditiva o para indexación de archivos.
- Archivado y búsqueda de contenido multimedia: el modelo puede generar descripciones textuales de vídeos y audios que luego se indexan para búsqueda semántica en repositorios locales.
- Moderación de contenido audiovisual: al comprender tanto imagen como audio, puede detectar y describir contenido inapropiado en flujos de vídeo, aunque con las cautelas de sesgo y alucinación habituales.
- Prototipado de asistentes multimodales en investigación: investigadores que necesiten evaluar modelos MoE multimodales en hardware de consumo Apple pueden usar esta conversión 8-bit para experimentos reproducibles sin infraestructura de datacenter.
- Educación y demostraciones: útil para talleres y demos sobre modelos multimodales locales, dado que la cuantización 8-bit mantiene calidad cercana al original con un tamaño manejable (40,34 GB).
- Análisis de reuniones o clases grabadas: el modelo puede resumir el contenido visual y auditivo de grabaciones, integrando la transcripción del habla con la descripción de lo mostrado en pantalla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo ocupa 40,34 GB en disco; la inferencia en MLX requiere cargar los pesos en memoria unificada, por lo que se recomienda al menos 48-64 GB de memoria unificada en Apple Silicon para 8-bit.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M2 Ultra, M3 Max, M4 Max con 64 GB o más). No está diseñado para GPU NVIDIA/AMD, ya que usa MLX.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon de gama alta con suficiente memoria unificada; no en GPUs consumer convencionales de 24 GB.
- Opciones de despliegue: MLX y oMLX mediante el repositorio mlx-wemm-video; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Variantes alternativas: 4-bit (23,27 GB) y 6-bit (31,81 GB), útiles para equipos con menos memoria.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Video-35BA3B-mlx-8bit | 35B (A3B, no verificado) | no disponible | texto, imagen, vídeo, audio | apache-2.0 | MLX (Apple Silicon) |
| tencent/WeMM-Video-35BA3B | 35B (A3B, no verificado) | no disponible | texto, imagen, vídeo, audio | apache-2.0 | Pesos originales |
| vanch007/WeMM-Video-35BA3B-mlx-4bit | 35B (A3B, no verificado) | no disponible | texto, imagen, vídeo, audio | apache-2.0 | MLX, 23,27 GB |
| vanch007/WeMM-Video-35BA3B-mlx-6bit | 35B (A3B, no verificado) | no disponible | texto, imagen, vídeo, audio | apache-2.0 | MLX, 31,81 GB |

No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no hay soporte documentado de español.
- Riesgo de alucinación inherente a modelos de lenguaje de gran tamaño, especialmente en descripciones de vídeo y audio.
- Sesgos conocidos no documentados en la información disponible.
- La cuantización 8-bit introduce una pérdida de precisión respecto al modelo original, aunque las torres de visión y audio se mantienen sin cuantizar.
- Restricción de hardware: solo ejecutable en Apple Silicon mediante MLX; no es portable a CUDA sin reconversión.
- El tamaño de 40,34 GB exige equipos con memoria unificada amplia; las variantes 4-bit y 6-bit mitigan este requisito a costa de calidad.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base de Tencent.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- Los parámetros totales y activos (35B/A3B) provienen del nombre del modelo y no están verificados.

## Enlaces

- Hugging Face: https://huggingface.co/vanch007/WeMM-Video-35BA3B-mlx-8bit
- Modelo base: https://huggingface.co/tencent/WeMM-Video-35BA3B
- Repositorio de inferencia: https://github.com/vanch007/mlx-wemm-video
- Variante 4-bit: https://huggingface.co/vanch007/WeMM-Video-35BA3B-mlx-4bit
- Variante 6-bit: https://huggingface.co/vanch007/WeMM-Video-35BA3B-mlx-6bit
- Perfil del autor en Hugging Face: https://huggingface.co/vanch007
- X (Twitter) del autor: https://x.com/vanchYe
