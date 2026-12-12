# stdstu123/LynnReal-Omni-2-Flash-30-ComfyUI

## Resumen

LynnReal Omni 2 Flash 30 es un modelo de generación de vídeo con audio estéreo sincronizado, distribuido como paquete para ComfyUI. Lo publica el usuario stdstu123 bajo la marca LynnReal y está etiquetado como reference-to-video e image-to-video: recibe dos imágenes de referencia (por ejemplo, una criatura y una plataforma, más un helicóptero) y un prompt de texto que controla la cámara, y produce un clip de vídeo con pista de audio estéreo asociada.

El modelo se presenta en su variante Flash 30, que mantiene un muestreo de 30 pasos con scheduler Euler y desplazamientos de vídeo/audio de 12/3. El ejemplo publicado genera 5 segundos a 1792 × 768 y 24 fps con audio estéreo, y el flujo de trabajo por defecto apunta a 15 segundos. La arquitectura se describe como un modelo de difusión con proyecciones W8A8, actualizaciones de bajo rango en BF16 y tablas AdaLN de pasos fijos, junto con un encoder Qwen compartido, un VAE ligero de 26 bloques y un VAE de audio.

Es relevante ahora porque cubre una categoría poco habitual: generación conjunta de vídeo y audio con referencias visuales múltiples dentro del ecosistema ComfyUI, con un instalador y un workflow JSON listos para usar. La información pública disponible es escasa: el repositorio de Hugging Face no contiene pesos (0.0 GB) y la licencia no está declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión (modelo de vídeo-audio) con proyecciones W8A8, actualizaciones de bajo rango BF16 y tablas AdaLN de pasos fijos; encoder Qwen, VAE ligero de 26 bloques y VAE de audio |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se describe como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos de difusión en safetensors de 23.78 GiB con proyecciones W8A8; no se detallan otras cuantizaciones |
| Idiomas soportados | en, zh |
| Licencia | no disponible |
| Formato de pesos | safetensors (omni2_flash30_lite.safetensors), más pesos compartidos del encoder Qwen y los VAE |
| Pasos de muestreo | 30 (Euler, simple, shifts vídeo/audio 12/3) |
| Resolución de ejemplo | 1792 × 768 a 24 fps |
| Duración | 5 s en el ejemplo; 15 s por defecto en el workflow |

## Arquitectura y entrenamiento

La model card describe un modelo de difusión para generación conjunta de vídeo y audio. El componente principal es un fichero de pesos de difusión de 23.78 GiB que ya incluye las proyecciones asociadas. El sistema emplea proyecciones W8A8 (activaciones y pesos en 8 bits) combinadas con actualizaciones de bajo rango en BF16, y tablas AdaLN de pasos fijos, lo que sugiere un esquema de acondicionamiento por paso de muestreo precalculado. El cargador Lite transmite en fragmentos las consultas de atención densa y las activaciones de la red feed-forward, una técnica de streaming pensada para reducir el pico de memoria.

El pipeline se completa con tres pesos compartidos: un encoder Qwen, un VAE ligero de 26 bloques y un VAE de audio. No se han publicado datos sobre el volumen de entrenamiento, la composición del dataset ni si hubo ajuste por RLHF o DPO. Tampoco se detalla la innovación de decodificación más allá del muestreo fijo de 30 pasos. El autor anuncia un refinador de un solo paso a 1080p como próximo lanzamiento.

## Capacidades

- Generación de vídeo a partir de dos imágenes de referencia y un prompt de texto (reference-to-video).
- Generación de audio estéreo sincronizado con el vídeo en la misma pasada.
- Control de cámara mediante prompt de texto.
- Generación image-to-video a partir de una imagen de entrada.
- Integración nativa con ComfyUI mediante nodos personalizados y workflow JSON.
- Soporte de idiomas inglés y chino en los prompts.
- Carga en streaming por fragmentos de atención y feed-forward para gestionar memoria.
- No se documentan tool calling, capacidades de agente ni modo de razonamiento.

## Casos de uso

- Prototipado de vídeo publicitario: usar dos imágenes de referencia (producto y entorno) más un prompt de cámara para generar clips cortos con audio, útil para iterar conceptos antes de una producción real.
- Creación de contenido para redes sociales: clips de 5 a 15 segundos a 1792 × 768 y 24 fps con audio estéreo, directamente desde ComfyUI.
- Previsualización de animación y storyboard: convertir ilustraciones de personajes y escenarios en planos animados con sonido para validar secuencias.
- Generación de vídeo con audio para videojuegos o demos interactivas: escenas cortas con efectos de sonido sincronizados a partir de arte conceptual.
- Investigación en generación multimodal: el modelo permite estudiar la sincronización audio-vídeo y el condicionamiento por múltiples referencias visuales en un pipeline reproducible con ComfyUI.
- Automatización de pipelines creativos: al ser un workflow JSON, se puede encadenar con otros nodos de ComfyUI para lotes de clips con parámetros fijos (Euler, 30 pasos, shifts 12/3).
- Docencia y demostraciones: instalación mediante ZIP y pesos compartidos, lo que facilita montar un entorno de prácticas de generación vídeo-audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El fichero de difusión pesa 23.78 GiB, por lo que en BF16 requiere al menos unos 24 GB de VRAM solo para los pesos, más el encoder Qwen y los dos VAE.
- Las proyecciones W8A8 reducen el coste de cómputo, pero el autor no publica cifras de VRAM total ni de throughput.
- GPU recomendadas: no disponible. Por el tamaño del fichero, una RTX 4090 (24 GB) queda al límite y probablemente requiera el cargador Lite con streaming; tarjetas de 40-80 GB (A100, H100) ofrecen margen.
- Despliegue: ComfyUI con los nodos personalizados incluidos en el ZIP; no se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El repositorio de Hugging Face no contiene los pesos (tamaño 0.0 GB); hay que descargarlos desde los enlaces de la model card.
- La licencia no está declarada, por lo que no se puede confirmar el uso comercial.
- Solo se documentan prompts en inglés y chino.
- No hay información sobre sesgos, tasa de alucinación visual ni fidelidad de la sincronización audio-vídeo más allá del ejemplo publicado.
- El modelo depende de tres pesos compartidos externos (encoder Qwen, VAE ligero y VAE de audio) cuya disponibilidad y versión deben coincidir con el snapshot indicado.
- Los parámetros de muestreo son fijos (Euler, simple, 30 pasos, shifts 12/3); desviarse de ellos puede degradar la calidad.
- El ejemplo de 5 segundos requiere ajustar la duración, ya que el workflow por defecto genera 15 segundos.
- No hay datos de benchmarks ni de rendimiento en producción; conviene validar calidad y estabilidad antes de usarlo en un flujo real.

## Enlaces

- Hugging Face: https://huggingface.co/stdstu123/LynnReal-Omni-2-Flash-30-ComfyUI
- Instalador ComfyUI (ZIP): https://huggingface.co/stdstu123/LynnReal-Omni-2-Flash-30-ComfyUI/resolve/main/Omni2_Flash_ComfyUI.zip
- Workflow JSON: https://huggingface.co/stdstu123/LynnReal-Omni-2-Flash-30-ComfyUI/resolve/main/examples/omni2_flash30_lite_reference.json
- Pesos de difusión: https://huggingface.co/stdstu123/LynnReal-Omni-2-Flash-30-ComfyUI/resolve/main/diffusion_models/omni2_flash30_lite.safetensors
- Colección Omni 2: https://huggingface.co/collections/stdstu123/lynnreal-omni-20
- Guía de pesos compartidos: https://github.com/LynnReal-AI/LynnReal/blob/main/lynnreal-omni/comfyui/WEIGHTS.md
- Vídeo de ejemplo: https://huggingface.co/stdstu123/LynnReal-Omni-2-Flash-30-ComfyUI/resolve/main/examples/deepsea_flash30_5s.mp4
