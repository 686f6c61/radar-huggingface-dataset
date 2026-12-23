# vanch007/WeMM-Video-35BA3B-mlx-4bit

## Resumen

WeMM-Video-35BA3B-mlx-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo multimodal tencent/WeMM-Video-35BA3B, orientada a inferencia nativa en Apple Silicon (MLX y oMLX). El modelo original, desarrollado por Tencent, procesa entradas de vídeo, audio e imagen junto con texto (pipeline image-text-to-text) y está construido sobre una arquitectura Qwen3.5 MoE con atención híbrida Gated DeltaNet, según se desprende de las etiquetas y de los componentes descritos en la model card.

La conversión, realizada por vanch007 mediante el repositorio mlx-wemm-video, aplica cuantización mixta: 4 bits afines (group_size=64) al backbone de lenguaje y a los 256 expertos MoE, 8 bits al router MoE y al shared_expert_gate, y mantiene en precisión completa la torre de visión (ViT Qwen3-VL de 27 capas en bfloat16) y la torre de audio (Whisper de 32 capas más un Q-Former BERT de 2 capas en float16). El resultado ocupa aproximadamente 23,3 GB en disco.

Es relevante porque permite ejecutar localmente en equipos Apple Silicon un modelo multimodal de vídeo y audio con licencia Apache 2.0, sin depender de GPUs NVIDIA ni de servicios en la nube, y con variantes de 4, 6 y 8 bits para ajustar el compromiso entre calidad y huella de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 MoE con atención Gated DeltaNet; torre de visión Qwen3-VL ViT (27 capas) y torre de audio Whisper (32 capas) + Q-Former BERT (2 capas) |
| Parametros totales | 35B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine (group_size=64) en backbone y expertos MoE; 8-bit affine en router y shared_expert_gate; bfloat16 en visión; float16 en audio; float32 en A_log de Gated DeltaNet |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Qwen3.5 con 256 expertos y un mecanismo de atención híbrido que incluye capas Gated DeltaNet (con parámetro A_log en float32). Incorpora además dos torres multimodales: una torre de visión basada en un ViT Qwen3-VL de 27 capas y una torre de audio compuesta por un encoder Whisper de 32 capas seguido de un Q-Former BERT de 2 capas que proyecta las representaciones de audio al espacio del modelo de lenguaje.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización de esta variante fue verificada por el autor de la conversión: la torre de audio en float16 presenta una similitud coseno de 0,999826 frente a la referencia FP32. No se dispone de más datos sobre el proceso de entrenamiento del modelo original.

## Capacidades

- Comprensión de vídeo: descripción de escenas, resumen de contenido visual y respuesta a preguntas sobre secuencias de vídeo.
- Comprensión de audio: transcripción y resumen del habla presente en el vídeo, gracias a la torre Whisper + Q-Former.
- Comprensión de imagen: pipeline image-text-to-text con torre de visión Qwen3-VL.
- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento conjunto de vídeo, audio e imagen con texto en una sola petición.
- Capacidades multilingües limitadas a inglés y chino.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Análisis de vídeo local en Mac: un desarrollador puede ejecutar el modelo en un Mac con Apple Silicon para describir escenas y resumir el habla de un vídeo sin enviar datos a la nube, usando el script `mlx_wemm_video.generate` con `--video` y `--prompt`.
- Accesibilidad y subtitulado: el modelo combina la torre de audio con la de visión para generar resúmenes hablados y descripciones de contenido visual de grabaciones, útil para transcripción asistida de material audiovisual.
- Moderación y catalogación de contenido audiovisual: clasificación y descripción automática de vídeos en flujos de revisión, aprovechando la entrada conjunta de vídeo y audio.
- Asistencia en investigación con material en chino e inglés: el soporte de ambos idiomas permite analizar vídeos y documentos en esos idiomas en entornos de investigación con hardware Apple.
- Prototipado de aplicaciones multimodales en oMLX: integración mediante el hook de compatibilidad de oMLX para probar interfaces conversacionales que acepten vídeo y audio.
- Análisis de grabaciones de reuniones o clases: resumen del contenido visual y del audio de sesiones grabadas en un equipo de escritorio, con la ventaja de que el modelo cabe en memoria unificada de un Mac de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa aproximadamente 23,3 GB en disco; se necesita memoria unificada suficiente para cargar los pesos más el estado de inferencia (no se especifica el pico exacto).
- GPU recomendadas: hardware Apple Silicon con MLX; no se indican modelos concretos de chip en la información disponible.
- Cabe en GPU de consumo: el modelo está diseñado para Apple Silicon, no para GPUs NVIDIA de consumo; no se proporcionan requisitos para estas.
- Opciones de despliegue: MLX nativo mediante el repositorio vanch007/mlx-wemm-video y la aplicación oMLX con su script de compatibilidad. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Variantes alternativas de cuantización: 6-bit (~31,4 GB) y 8-bit (~39,5 GB) para mayor fidelidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Video-35BA3B-mlx-4bit | 35B (según nombre) | no disponible | vídeo, audio, imagen, texto | apache-2.0 | Hugging Face (MLX) |
| tencent/WeMM-Video-35BA3B | 35B (según nombre) | no disponible | vídeo, audio, imagen, texto | no disponible en la información | Hugging Face (modelo base) |
| Qwen3-VL (torre de visión) | no disponible | no disponible | imagen, texto | no disponible en la información | usado como componente |

No se dispone de datos suficientes para una comparativa de rendimiento con modelos de la misma categoría; los datos de parámetros y contexto de alternativas no están en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- El recuento de parámetros (35B) procede del nombre del modelo y está marcado como sin verificar; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La cuantización a 4 bits introduce pérdida de precisión en el backbone y los expertos MoE, aunque router y gates se mantienen en 8 bits y las torres de visión y audio en precisión completa.
- Riesgo de alucinación en descripciones de vídeo y audio: no se han publicado evaluaciones que cuantifiquen este riesgo.
- Licencia Apache 2.0 en la variante cuantizada; las condiciones del modelo base tencent/WeMM-Video-35BA3B no se detallan en la información disponible y conviene verificarlas antes de uso comercial.
- Diseñado exclusivamente para Apple Silicon (MLX/oMLX); no hay soporte documentado para GPUs NVIDIA ni para servidores estándar.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento explícito, por lo que no deben asumirse en producción.
- El modelo tiene 160 descargas y 0 likes en el momento de la consulta; es una conversión de la comunidad, no oficial de Tencent.

## Enlaces

- Hugging Face (variante 4-bit): https://huggingface.co/vanch007/WeMM-Video-35BA3B-mlx-4bit
- Modelo base: https://huggingface.co/tencent/WeMM-Video-35BA3B
- Repositorio de inferencia MLX: https://github.com/vanch007/mlx-wemm-video
- Variante 6-bit: https://huggingface.co/vanch007/WeMM-Video-35BA3B-mlx-6bit
- Variante 8-bit: https://huggingface.co/vanch007/WeMM-Video-35BA3B-mlx-8bit
- Perfil del autor en Hugging Face: https://huggingface.co/vanch007
- Perfil del autor en X (Twitter): https://x.com/vanchYe
