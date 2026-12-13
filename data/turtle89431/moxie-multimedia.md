# turtle89431/Moxie-Multimedia

## Resumen

Moxie Multimedia Suite es un paquete de nodos personalizados para ComfyUI que implementa generación de vídeo guiada por línea de tiempo (timeline-driven), junto con un conjunto de modelos propios empaquetados dentro del repositorio. Lo desarrolla el usuario turtle89431 y se distribuye a través de Hugging Face con un tamaño de repositorio de 70,7 GB, lo que incluye los pesos del modelo de difusión, el codificador de texto, los VAE de vídeo y audio, un LoRA turbo y un VAE de previsualización.

El problema que aborda es la orquestación de tareas multimodales (generación de vídeo, audio, subtítulos y referencias visuales) sobre una línea de tiempo con múltiples pistas, algo que ComfyUI no cubre de forma nativa. El paquete incluye nodos para cargar el modelo, editar la línea de tiempo, renderizar el proyecto y combinar los segmentos finales, además de utilidades para cargar imágenes múltiples y extraer información de las pistas.

La relevancia actual es limitada: el repositorio no declara arquitectura, número de parámetros ni longitud de contexto, y no se han publicado resultados de benchmarks. Está orientado exclusivamente a GPU NVIDIA RTX 3060 o superiores, con dependencias obligatorias que incluyen FFmpeg, `voxcpm`, `openai-whisper`, `qwen-asr` y `nvidia-vfx`. La licencia es "other", sin términos comerciales explícitos en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusión para vídeo, con codificador de texto y VAE de vídeo y audio) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se menciona un LoRA turbo de 3 pasos) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (modelo de difusión, codificador de texto, LoRA, VAE de previsualización) y VAE de vídeo/audio empaquetados |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo de difusión. El paquete incluye un archivo `Moxie-Multimedia.safetensors` como modelo de difusión, un codificador de texto `MM-VL.safetensors` en `models/clip/`, un VAE de vídeo y un VAE de audio, un LoRA turbo `MM3step.safetensors` que se aplica por defecto (sugiriendo muestreo en 3 pasos) y un VAE de previsualización `MM-preview.safetensors` para vista previa en vivo.

No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Tampoco se documentan innovaciones técnicas como atención lineal o decodificación especulativa. El pipeline de nodos sí revela un diseño orientado a la continuidad entre segmentos: el nodo "Moxie MultiTrack Project" expande las tareas en secuencia automáticamente y gestiona la continuidad entre segmentos, guardando cada segmento a medida que se completa.

## Capacidades

- Generación de vídeo a partir de texto, con control de dimensiones de salida y tasa de fotogramas.
- Generación de audio y voz (el pipeline declarado es text-to-speech; se menciona `voxcpm` para generación de habla).
- Reconocimiento de subtítulos mediante `openai-whisper` y `qwen-asr`.
- Edición multimodal sobre línea de tiempo con múltiples pistas: tareas, vídeo, audio y subtítulos.
- Adjuntar imágenes, vídeo o audio de referencia por segmento.
- Carga ordenada de hasta 25 imágenes con resolución compartida.
- Previsualización animada en vivo (movimiento y sonido) durante el muestreo.
- Escalado de vídeo con RTX Video Super Resolution mediante `nvidia-vfx`.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Producción de vídeo corto con audio sincronizado: la línea de tiempo multi-pista permite colocar segmentos de vídeo, pistas de audio y subtítulos, y renderizarlos en una sola ejecución del flujo de ComfyUI.
- Doblaje y locución automatizada: el nodo de audio y la dependencia `voxcpm` permiten generar voz por segmento y combinarla con el vídeo final mediante "Moxie Project Video Combine".
- Subtitulado automático de material existente: la integración con `openai-whisper` y `qwen-asr` permite transcribir audio y colocar los subtítulos como pista en la línea de tiempo.
- Reels y contenido para redes sociales: el control de dimensiones y tasa de fotogramas por proyecto facilita exportar en formatos verticales u horizontales según la plataforma.
- Iteración creativa con revisión por segmentos: cada segmento se guarda al completarse y el nodo de combinación permite elegir una versión por segmento, lo que encaja en flujos de trabajo con revisión humana.
- Restauración o mejora de material de referencia: el escalado con `nvidia-vfx` y el uso de imágenes o vídeo de referencia por segmento permiten reutilizar material existente como base.
- Prototipado rápido de storyboards animados: la previsualización en vivo con movimiento y sonido permite validar la composición antes del render final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- GPU: exclusivamente NVIDIA RTX 3060 o superiores, según la model card.
- VRAM estimada: no disponible; el repositorio completo ocupa 70,7 GB, por lo que el espacio en disco es un requisito relevante independientemente de la VRAM.
- Cabe en GPU de consumo: sí, según el requisito mínimo declarado (RTX 3060), aunque no se detalla la VRAM necesaria por configuración.
- Despliegue: integración como nodo personalizado de ComfyUI (instalación vía ComfyUI Manager o clonado en `custom_nodes`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Dependencias de sistema: FFmpeg en el PATH; en Windows se sugiere `winget install Gyan.FFmpeg`.
- Dependencias Python: `voxcpm`, `openai-whisper`, `qwen-asr` (fija `transformers==4.57.6`), `nvidia-vfx`, y `torch>=2.5.0`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La licencia es "other" y no se detallan los términos; es imprescindible revisar las condiciones antes de un uso comercial.
- No se declaran idiomas soportados, lo que impide garantizar calidad multilingüe.
- No hay información sobre sesgos, riesgo de alucinación ni evaluación de seguridad.
- Dependencia obligatoria de GPU NVIDIA RTX 3060 o superior; no hay soporte documentado para AMD, Intel o CPU.
- La instalación es pesada: el repositorio ocupa 70,7 GB y las dependencias pueden modificar versiones del entorno de ComfyUI (por ejemplo, `transformers` fijado por `qwen-asr`).
- El paquete requiere FFmpeg instalado y disponible en el PATH; sin él, la instalación falla.
- No se documentan límites de longitud de contexto ni de duración máxima de vídeo.
- El proyecto tiene 0 descargas y 1 like en el momento de la consulta, lo que sugiere escasa validación por parte de la comunidad.
- No se publican benchmarks ni métricas de calidad, por lo que la evaluación en producción debe hacerse de forma empírica.

## Enlaces

- Hugging Face: https://huggingface.co/turtle89431/Moxie-Multimedia
- DOI: 10.57967/hf/10479
- Repositorio de nodos: clonable desde la URL de Hugging Face indicada arriba (se instala en `ComfyUI/custom_nodes`).
