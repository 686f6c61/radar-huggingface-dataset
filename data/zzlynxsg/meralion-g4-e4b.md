# zzlynxSG/MERaLiON-G4-E4B

## Resumen

MERaLiON-G4-E4B es un modelo multimodal any-to-any (imagen, audio y vídeo hacia texto) orientado al sudeste asiático, desarrollado por el usuario zzlynxSG. Se obtiene mediante post-entrenamiento de google/gemma-4-E4B-it: primero un ajuste fino supervisado y después una alineación cultural basada en GRPO, siguiendo el método de los dos papers citados en la model card. Los pesos publicados son pesos completos, sin necesidad de cargar adaptadores.

El modelo acepta texto acompañado opcionalmente de una imagen, un clip de audio de hasta 30 segundos o un vídeo a 1 FPS con un máximo de 30 fotogramas y su propia pista de audio, y genera texto. Con 7.941.100.874 parámetros totales en safetensors (4,5B efectivos y 8B contando embeddings, según la nomenclatura del autor), se posiciona como una alternativa de investigación para tareas de visión-lenguaje, reconocimiento automático del habla y comprensión audiovisual en idiomas del sudeste asiático.

Es relevante ahora porque cubre una combinación poco frecuente: un modelo any-to-any de tamaño medio, con cobertura declarada de inglés, chino, indonesio, malayo, tailandés y tamil, y un enfoque explícito de alineación cultural mediante aprendizaje por refuerzo. La contrapartida es su licencia estrictamente de investigación y su estado alpha, sin despliegue en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Gemma 4 E4B-IT), pipeline any-to-any |
| Parámetros totales | 7.941.100.874 |
| Parámetros activos | 4,5B efectivos (8B incluyendo embeddings) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos safetensors en precisión completa; no se documentan GGUF ni otras) |
| Idiomas soportados | en, zh, id, ms, th, ta |
| Licencia | research-only (uso exclusivamente de investigación, no comercial) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un transformer multimodal de la familia Gemma 4 con 4,5B de parámetros efectivos y 8B contando embeddings. Sobre esa base se aplica un ajuste fino supervisado seguido de una alineación cultural mediante GRPO (Group Relative Policy Optimization), un método de aprendizaje por refuerzo. Los pesos liberados son completos, de modo que no hace falta cargar adaptadores LoRA ni similares. El repositorio ocupa 15,9 GB.

El entrenamiento se realizó sobre una versión ampliada de los datos empleados en los dos papers citados (arXiv:2609.19991 y arXiv:2602.23730), y el autor advierte explícitamente que las cifras de evaluación publicadas corresponden a su propia evaluación de esta release y no a los resultados reportados en esos papers. El preprocesado de entrenamiento y evaluación limita las imágenes a 512×512 píxeles, el audio a 16 kHz mono con una duración máxima de 30 segundos y el vídeo a 1 FPS con un máximo de 30 fotogramas más su pista de audio. No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto a partir de entradas multimodales: imagen, audio o vídeo, además de texto puro.
- Descripción y comprensión de imágenes (image-text-to-text), con preprocesado hasta 512×512 píxeles.
- Reconocimiento automático del habla (ASR) y transcripción de clips de audio de hasta 30 segundos en formato 16 kHz mono.
- Comprensión de vídeo a 1 FPS con hasta 30 fotogramas, incluyendo la pista de audio del propio vídeo.
- Alineación cultural orientada al sudeste asiático, fruto del entrenamiento con GRPO.
- Capacidades multilingües declaradas en inglés, chino, indonesio, malayo, tailandés y tamil.
- Soporte de tool calling mediante las etiquetas propias del vocabulario Gemma 4 (el token de parada incluye el identificador de respuesta de herramienta).
- Decodificación con parámetros recomendados: temperatura 1.0, top_k 64, top_p 0.95, repetition penalty 1.1 y bloqueo de 3-gramas.
- No se documentan capacidades de audio generativo ni de salida multimodal: el modelo solo produce texto.

## Casos de uso

- Transcripción de audio en idiomas del sudeste asiático: el modelo acepta clips de hasta 30 segundos a 16 kHz mono y puede transcribir directamente discursos, notas de voz o fragmentos de reuniones en indonesio, malayo, tailandés o tamil, lo que resulta útil para pipelines de subtitulado en esos mercados.
- Descripción y etiquetado de imágenes para investigación cultural: con imágenes de hasta 512×512 píxeles, sirve para generar descripciones y metadatos en estudios académicos sobre patrimonio o contenido visual regional, aprovechando la alineación cultural del post-entrenamiento.
- Análisis de vídeo de corta duración: al procesar 30 fotogramas a 1 FPS junto con la pista de audio, permite resumir clips breves (por ejemplo, anuncios o fragmentos de redes sociales) combinando información visual y sonora en una sola pasada.
- Extracción de información de documentos escaneados: la entrada de imagen más texto permite formular preguntas sobre capturas o digitalizaciones y obtener respuestas textuales, útil en prototipos de investigación sobre accesibilidad documental.
- Evaluación comparativa de modelos multimodales: al ser una release de investigación con pesos completos y un script de inferencia reproducible (inference.py), es adecuado como referencia en estudios que comparen arquitecturas any-to-any sobre las mismas tareas.
- Prototipado de asistentes de accesibilidad: combinando transcripción de audio y descripción de imagen en un mismo modelo, se pueden construir demos que conviertan contenido audiovisual en texto para personas con discapacidad visual o auditiva, siempre en un contexto de laboratorio y no de producción.
- Investigación en alineación cultural con RL: el modelo sirve como caso de estudio de cómo el GRPO sobre una base Gemma 4 afecta al comportamiento cultural, comparándolo con su modelo hermano MERaLiON-S4.5-E2B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una sección de evaluación con decodificación greedy y datos held-out, pero el contenido proporcionado se interrumpe antes de mostrar las cifras, por lo que no se reproducen números.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors suman 7.941.100.874 parámetros y el repositorio ocupa 15,9 GB, por lo que en precisión completa (bf16/fp16) se necesita del orden de 16 GB solo para los pesos, más memoria para el procesador multimodal, el caché KV y los tensores de activación; en la práctica, se recomienda una GPU con 24 GB o más.
- GPU recomendadas: A100 (40/80 GB) o H100 para inferencia cómoda en precisión completa; una RTX 4090 (24 GB) puede ser suficiente para cargas cortas con device_map="auto", aunque el margen es ajustado.
- ¿Cabe en GPU de consumo? Sí, potencialmente en RTX 4090 o GPUs de 24 GB, siempre que se gestione bien la memoria; en tarjetas de 16 GB o menos no se garantiza sin cuantización, y no se documentan pesos cuantizados oficiales.
- Opciones de despliegue: transformers (versión 5.5.4 probada, con AutoModelForMultimodalLM y AutoProcessor), accelerate para device_map, y el script inference.py incluido. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Dependencias de entorno: Python 3.11, torch 2.6.0, transformers 5.5.4, librosa, decord, pillow, accelerate y ffmpeg/ffprobe en el PATH para extraer el audio de los vídeos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MERaLiON-G4-E4B | 7,94B totales (4,5B efectivos) | No disponible | Imagen, audio, vídeo, texto | research-only | Hugging Face (zzlynxSG) |
| MERaLiON-S4.5-E2B | 5,1B totales (2,3B efectivos) | No disponible | Imagen, audio, vídeo, texto | research-only | Hugging Face (zzlynxSG) |
| google/gemma-4-E4B-it | 4,5B efectivos (8B con embeddings) | No disponible | Multimodal (modelo base) | Según licencia de Gemma (la model card cita Apache-2.0 para el upstream) | Hugging Face (google) |

La comparativa se limita a los modelos mencionados en la información disponible; no se dispone de datos de benchmarks que permitan contrastar rendimiento entre ellos.

## Limitaciones y advertencias

- Licencia research-only: el uso comercial está prohibido; la restricción se aplica a los pesos post-entrenados, aunque el modelo upstream conserve su propia licencia.
- Estado alpha y no apto para producción: es una release de investigación, no la versión final ni comercial, y no recibió alineación de seguridad ni red-teaming adicional más allá de lo que aportó el modelo base.
- Riesgo de alucinación: puede inventar detalles culturales, visuales o de entidades nombradas, rechazar peticiones válidas y generar texto sesgado o dañino.
- Errores de transcripción: el ASR puede transcribir mal el habla, especialmente en condiciones de audio limitadas (máximo 30 segundos, 16 kHz mono).
- Uso prohibido en decisiones que afecten a personas y en ámbitos médico, legal, financiero o de seguridad crítica.
- Limitaciones de entrada: imágenes restringidas a 512×512 píxeles, audio a 30 segundos y vídeo a 1 FPS con 30 fotogramas como máximo; no se documenta la longitud de contexto textual.
- Cobertura idiomática limitada a seis idiomas (en, zh, id, ms, th, ta); el rendimiento fuera de ellos no está documentado.
- Detalle de decodificación: no debe añadirse el token 107 ("\n" en el vocabulario Gemma 4) a la lista de tokens de parada; hay que usar [1, 106, 50].
- Ecosistema limitado: no se documentan pesos cuantizados ni integración con servidores de inferencia de alto rendimiento, lo que complica su despliegue a escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zzlynxSG/MERaLiON-G4-E4B
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Modelo hermano MERaLiON-S4.5-E2B: https://huggingface.co/zzlynxSG/MERaLiON-S4.5-E2B
- Licencia: https://huggingface.co/zzlynxSG/MERaLiON-G4-E4B/blob/main/LICENSE
- Paper 1: https://arxiv.org/abs/2609.19991
- Paper 2: https://arxiv.org/abs/2602.23730
