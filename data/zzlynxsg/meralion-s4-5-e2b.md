# zzlynxSG/MERaLiON-S4.5-E2B

## Resumen

MERaLiON-S4.5-E2B es un modelo multimodal any-to-any (imagen + audio + vídeo → texto) orientado al sudeste asiático, desarrollado por el usuario zzlynxSG. Se obtiene mediante post-entrenamiento del checkpoint `aisingapore/Gemma-SEA-LION-v4.5-E2B-IT` (a su vez construido sobre Gemma 4 E2B), aplicando primero un ajuste supervisado (SFT) y después un alineamiento cultural basado en GRPO. Los pesos publicados son pesos completos, sin necesidad de cargar adaptadores.

El modelo acepta texto acompañado opcionalmente de una imagen, un clip de audio de hasta 30 segundos o un vídeo muestreado a 1 FPS con un máximo de 30 fotogramas (incluyendo su propia pista de audio), y genera texto. Está pensado para tareas de comprensión visual, transcripción de voz (ASR) y razonamiento multimodal en idiomas del sudeste asiático como indonesio, malayo, tailandés y tamil, además de inglés y chino.

Es relevante por su enfoque en alineamiento cultural regional y por combinar visión, audio y vídeo en un único modelo de 5.104.297.539 parámetros totales (2.3B efectivos, 5.1B contando embeddings). No obstante, se distribuye como una release alpha bajo licencia de solo investigación, sin alineamiento de seguridad adicional y explícitamente no apta para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Gemma 4 E2B, vía Gemma-SEA-LION-v4.5-E2B-IT) |
| Parametros totales | 5.104.297.539 |
| Parametros activos | 2.3B efectivos (5.1B incluyendo embeddings) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh, id, ms, th, ta |
| Licencia | research-only (otros; uso comercial no permitido) |
| Formato de pesos | safetensors |
| Pipeline | any-to-any |
| Modalidades de entrada | texto, imagen, audio (≤ 30 s), vídeo (1 FPS, ≤ 30 fotogramas) |
| Modalidad de salida | texto |
| Modelo base | aisingapore/Gemma-SEA-LION-v4.5-E2B-IT |
| Librería | transformers (≥ 5.5, `AutoModelForMultimodalLM`) |
| Tamaño del repositorio | 10.2 GB |

## Arquitectura y entrenamiento

El modelo parte de Gemma-SEA-LION-v4.5-E2B-IT, un checkpoint basado en la generación Gemma 4 con 2.3B parámetros efectivos y 5.1B contando embeddings. Sobre esa base se aplica un post-entrenamiento en dos fases: primero un ajuste supervisado (SFT) y después un alineamiento cultural mediante GRPO (Group Relative Policy Optimization), un método de aprendizaje por refuerzo. El resultado es un modelo que acepta entradas multimodales (imagen, audio o vídeo) junto con texto y produce salidas de texto.

El preprocesamiento de entrenamiento limita las imágenes a 512×512 píxeles, el audio a clips de hasta 30 segundos muestreados a 16 kHz mono, y el vídeo a 1 FPS con un máximo de 30 fotogramas más su pista de audio. El modelo sigue el método de dos papers citados (arXiv:2609.19991 y arXiv:2602.23730), aunque entrenado sobre una versión ampliada de los datos de esos trabajos; los resultados de evaluación publicados son propios de esta release y no los reportados en los papers. Existe un modelo hermano, MERaLiON-G4-E4B, construido de la misma forma sobre una base distinta (Gemma 4, 4.5B efectivos, 8B con embeddings).

## Capacidades

- Generación de texto y razonamiento multimodal a partir de imagen, audio o vídeo.
- Comprensión de imágenes: descripción detallada, respuesta a preguntas visuales.
- Transcripción de voz (ASR) para clips de audio de hasta 30 segundos.
- Comprensión y resumen de vídeo con muestreo a 1 FPS y hasta 30 fotogramas, incluyendo la pista de audio.
- Capacidades multilingües en inglés, chino, indonesio, malayo, tailandés y tamil.
- Alineamiento cultural específico para el sudeste asiático, entrenado con GRPO.
- Entrada de audio sin instrucción de texto (turno solo de audio), útil para transcripción directa.
- Soporte de chat multi-turno mediante plantilla de chat propia del procesador.
- Decodificación configurable (muestreo con temperatura, top-k, top-p, penalización de repetición y bloqueo de n-gramas, o decodificación greedy).

## Casos de uso

- Transcripción de audio en idiomas del sudeste asiático: el modelo acepta clips de hasta 30 segundos a 16 kHz mono y genera la transcripción, lo que resulta adecuado para notas de voz, entrevistas cortas o fragmentos de llamadas en indonesio, malayo, tailandés o tamil.
- Descripción y análisis de imágenes para accesibilidad: dado que procesa imágenes de hasta 512×512 píxeles, puede generar descripciones detalladas de fotografías para lectores de pantalla o sistemas de alt-text en inglés y lenguas regionales.
- Resumen de vídeo corto: con el muestreo a 1 FPS y hasta 30 fotogramas, es útil para resumir clips de hasta 30 segundos, por ejemplo material de vigilancia breve, demos de producto o fragmentos de redes sociales.
- Investigación en alineamiento cultural: al haber sido entrenado con GRPO sobre datos culturales del sudeste asiático, sirve como objeto de estudio para evaluar cómo el post-entrenamiento por refuerzo afecta a la fidelidad cultural en tareas multimodales.
- Evaluación comparativa de modelos multimodales pequeños: con 2.3B parámetros efectivos, es un candidato para estudiar el equilibrio entre tamaño y capacidades any-to-any en entornos de investigación con recursos limitados.
- Procesamiento de vídeo con audio integrado: al aceptar la pista de audio del vídeo, puede emplearse para tareas que requieran combinar información visual y sonora, como describir escenas con diálogo en un clip corto.
- Prototipado de asistentes multimodales en investigación: la API de chat con soporte de imagen, audio y vídeo permite construir prototipos de asistente conversacional para experimentación académica, siempre sin uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que las cifras de evaluación provienen de su propio pipeline sobre datos held-out con decodificación greedy, pero el texto proporcionado se interrumpe antes de incluir la tabla de resultados, por lo que no se reproducen números.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 10.2 GB en safetensors; en precisión completa se requiere aproximadamente esa cantidad más overhead, y en cuantizaciones de 8 o 4 bits el requisito se reduce de forma proporcional (no se especifican cuantizaciones oficiales).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría esperar GPUs de 16-24 GB en cuantización, pero el autor no lo confirma.
- ¿Cabe en GPU de consumo? No confirmado por el autor; con 5.1B parámetros totales es plausible en GPUs de 24 GB en cuantización, pero no hay dato oficial.
- Opciones de despliegue: transformers ≥ 5.5 con `AutoModelForMultimodalLM` y `trust_remote_code=True`, más `accelerate`, `librosa`, `decord`, `pillow` y `ffmpeg`/`ffprobe` en el PATH. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MERaLiON-S4.5-E2B | 5.1B totales (2.3B efectivos) | no disponible | imagen, audio, vídeo → texto | research-only | Hugging Face |
| MERaLiON-G4-E4B | 8B totales (4.5B efectivos) | no disponible | imagen, audio, vídeo → texto | research-only | Hugging Face |
| Gemma-SEA-LION-v4.5-E2B-IT (base) | 5.1B totales (2.3B efectivos) | no disponible | texto (base) | MIT (según la model card) | Hugging Face |

El modelo hermano MERaLiON-G4-E4B se construye con el mismo método sobre una base mayor (Gemma 4, 4.5B efectivos), por lo que ofrece más capacidad a costa de mayor tamaño. El checkpoint base Gemma-SEA-LION-v4.5-E2B-IT es la referencia upstream, sin las capacidades multimodales añadidas por el post-entrenamiento.

## Limitaciones y advertencias

- Licencia research-only: el uso comercial no está permitido; la restricción aplica a los pesos post-entrenados, aunque el modelo upstream tenga licencia MIT.
- Release alpha explícitamente no apta para producción: el autor indica que no es la versión final ni comercial.
- Sin alineamiento de seguridad adicional ni red-teaming más allá del que recibió el modelo upstream.
- Riesgo de alucinación, incluyendo detalles culturales, visuales y de entidades nombradas inventados o incorrectos.
- Puede rechazar peticiones válidas y producir texto sesgado o dañino.
- Puede transcribir mal el habla (errores de ASR).
- No debe usarse para decisiones médicas, legales, financieras o de seguridad crítica.
- Límites de entrada: audio de hasta 30 segundos, vídeo a 1 FPS con máximo 30 fotogramas, imágenes de hasta 512×512 píxeles en el entrenamiento.
- Cobertura idiomática limitada a en, zh, id, ms, th y ta; no se documentan otros idiomas.
- Longitud de contexto no especificada en la información disponible.
- En la generación hay que usar la lista de EOS propia del modelo y no añadir el token 107, según advierte la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zzlynxSG/MERaLiON-S4.5-E2B
- Licencia: https://huggingface.co/zzlynxSG/MERaLiON-S4.5-E2B/blob/main/LICENSE
- Modelo base: https://huggingface.co/aisingapore/Gemma-SEA-LION-v4.5-E2B-IT
- Modelo hermano MERaLiON-G4-E4B: https://huggingface.co/zzlynxSG/MERaLiON-G4-E4B
- Paper citado 1: https://arxiv.org/abs/2609.19991
- Paper citado 2: https://arxiv.org/abs/2602.23730
