# stdstu123/LynnReal-Omni-2-Flash-3-ComfyUI

## Resumen

LynnReal Omni 2 · Flash 3 es un modelo de generación de vídeo con audio estéreo integrado, distribuido como nodo y flujo de trabajo para ComfyUI. Lo publica el usuario stdstu123 bajo la familia LynnReal Omni 2 y se apoya en la arquitectura que el autor denomina H3 (etiquetada como "minimax-h3" en los tags del repositorio). El modelo resuelve la generación de vídeo a partir de imágenes de referencia (reference-to-video e image-to-video) con una particularidad destacada: produce vídeo con audio en tan solo 3 pasos de muestreo, lo que reduce drásticamente el coste de inferencia frente a los pipelines de difusión convencionales de decenas de pasos.

El repositorio tiene un tamaño de 0.0 GB, lo que indica que no aloja los pesos principales de forma directa más allá de los enlaces declarados: el autor remite a un archivo de pesos de difusión (`omni2_flash3_lite.safetensors`, 20.00 GiB) y a tres componentes compartidos (un codificador Qwen, un VAE ligero de 26 bloques y un VAE de audio) alojados en un repositorio externo. La model card está redactada en inglés y chino, y el modelo declara soporte para ambos idiomas.

La relevancia del modelo reside en su propuesta de eficiencia: inferencia en 3 pasos fijos con pesos cuantizados W8A8 y actualizaciones de bajo rango en BF16, además de tablas AdaLN de paso fijo. No obstante, el repositorio presenta señales de escasa madurez (0 descargas, 0 likes, licencia no declarada), por lo que debe evaluarse con cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión basada en arquitectura H3 (según tags "minimax-h3"); proyecciones W8A8, actualizaciones de bajo rango BF16 y tablas AdaLN de paso fijo |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A8 en proyecciones; BF16 en actualizaciones de bajo rango; pesos de difusión en safetensors (20.00 GiB) |
| Idiomas soportados | en, zh |
| Licencia | no disponible |
| Formato de pesos | safetensors (archivo `omni2_flash3_lite.safetensors`); integración vía ComfyUI |
| Pipeline | image-to-video (reference-to-video) |
| Pasos de muestreo | 3 pasos fijos (Euler, sampler simple) |
| Resolución de ejemplo | 1792 × 768 |
| Frame rate de ejemplo | 24 fps |
| Duración de ejemplo | 15 s |
| Audio | Estéreo integrado |
| Repositorio | 0.0 GB (pesos y componentes alojados externamente) |

## Arquitectura y entrenamiento

El modelo se presenta como un pipeline de difusión para vídeo con audio, construido sobre la arquitectura H3. La model card describe un esquema de inferencia con solo 3 pasos fijos usando el sampler Euler con programación simple, y con desplazamientos (shifts) de vídeo y audio fijados en 12 y 3 respectivamente. Para lograr esa reducción de pasos, el autor emplea proyecciones cuantizadas W8A8 combinadas con actualizaciones de bajo rango en BF16 y tablas AdaLN de paso fijo, lo que sugiere una destilación o un ajuste específico orientado a la inferencia de pocos pasos.

El cargador "Lite" implementa streaming por fragmentos (chunks) de las consultas de atención densa y de las activaciones de las capas feed-forward, una técnica que reduce el pico de memoria durante la inferencia. El modelo consume tres componentes compartidos: un codificador de texto Qwen, un VAE ligero de 26 bloques y un VAE de audio. La generación parte de dos imágenes de referencia (por ejemplo, una criatura y una plataforma, más un helicóptero) y un prompt de texto que controla la cámara.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla el proceso de destilación que permite los 3 pasos. El autor anuncia un "Refiner" de un solo paso para 1080p como próximo lanzamiento.

## Capacidades

- Generación de vídeo a partir de imágenes de referencia (reference-to-video) e image-to-video.
- Generación de audio estéreo sincronizado con el vídeo en el mismo pipeline.
- Control de cámara mediante prompt de texto.
- Composición multi-referencia: varias imágenes de entrada aportan distintos elementos de la escena (criatura, plataforma, helicóptero).
- Inferencia en 3 pasos fijos, lo que reduce el coste computacional frente a pipelines de difusión de muchos pasos.
- Soporte de idiomas inglés y chino en los prompts.
- Integración nativa con ComfyUI mediante nodos personalizados y flujos de trabajo JSON.
- Streaming por fragmentos de atención y activaciones para gestión de memoria.

## Casos de uso

- Previsualización rápida de conceptos audiovisuales: con solo 3 pasos de muestreo, el modelo permite iterar sobre ideas de escena (criatura, entorno, cámara) en tiempos reducidos, adecuado para equipos de preproducción que necesitan explorar variantes antes de un render final.
- Generación de clips con audio para redes sociales: el pipeline produce vídeo estéreo de 15 s a 24 fps y 1792 × 768, formato suficiente para piezas cortas de promoción con sonido integrado sin postproducción de audio separada.
- Composición de escenas multi-referencia: al aceptar dos imágenes de entrada que aportan elementos distintos, se puede usar para insertar un objeto o personaje concreto en un entorno de referencia, útil en publicidad y storyboards.
- Prototipado de animaciones en ComfyUI: al distribuirse como nodos y flujo JSON, se integra en pipelines de artistas técnicos que ya trabajan con ComfyUI y quieren añadir generación de vídeo con audio sin cambiar de herramienta.
- Creación de material para videojuegos y cinemáticas: la generación image-to-video con control de cámara por prompt sirve para producir cinemáticas preliminares o fondos animados a partir de arte conceptual.
- Demostraciones y contenido educativo: la posibilidad de generar clips cortos con audio a partir de imágenes de referencia facilita producir material ilustrativo en inglés o chino para cursos y presentaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Pesos de difusión: 20.00 GiB en `omni2_flash3_lite.safetensors`, más tres componentes compartidos (codificador Qwen, VAE ligero de 26 bloques y VAE de audio) cuyo tamaño no se detalla.
- VRAM estimada para inferencia: no disponible de forma explícita; el peso del archivo de difusión (20 GiB) sugiere que la inferencia completa no cabe en GPUs de consumo de 8-12 GB sin técnicas de offload o streaming.
- El cargador Lite implementa streaming por fragmentos de consultas de atención y activaciones feed-forward, lo que reduce el pico de memoria y puede permitir su ejecución en GPUs con menos VRAM de la que exigiría una carga completa.
- GPU recomendadas: no especificadas por el autor; por el tamaño de los pesos, se orienta a GPUs de gama alta tipo A100/H100 o equivalentes con suficiente VRAM.
- Cabe en GPU de consumo: no confirmado; el tamaño del archivo de difusión y los componentes adicionales hacen improbable su ejecución en GPUs de 8-12 GB sin cuantización adicional u offload.
- Opciones de despliegue: ComfyUI (nodos personalizados y flujo de trabajo JSON incluidos en el ZIP de instalación).
- Latencia y throughput: no disponibles; el autor destaca los 3 pasos fijos como principal ventaja de eficiencia, pero no publica cifras de tiempo por clip.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos de generación de vídeo con audio, por lo que no es posible establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Licencia no declarada: no se especifican los términos de uso, lo que impide confirmar si el uso comercial está permitido.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que dificulta validar su calidad y estabilidad en producción.
- Tamaño del repositorio de 0.0 GB: los pesos y componentes se alojan externamente, por lo que la reproducibilidad depende de la disponibilidad de esos enlaces.
- Idiomas limitados a inglés y chino; no se declara soporte de castellano.
- No se detallan sesgos conocidos, composición del dataset de entrenamiento ni evaluación de alucinación visual.
- El flujo de ejemplo está limitado a 15 s, 24 fps y 1792 × 768; no se documentan otras resoluciones o duraciones soportadas.
- Dependencia de parámetros de muestreo fijos (Euler, simple, 3 pasos, shifts 12/3); desviarse de ellos puede degradar la calidad.
- Requiere componentes adicionales (codificador Qwen, VAE ligero, VAE de audio) cuya obtención depende de una guía externa en GitHub.
- El "Refiner" de un solo paso para 1080p está anunciado pero no disponible, por lo que la calidad a 1080p no puede evaluarse.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stdstu123/LynnReal-Omni-2-Flash-3-ComfyUI
- Paquete de instalación ComfyUI (ZIP): https://huggingface.co/stdstu123/LynnReal-Omni-2-Flash-3-ComfyUI/resolve/main/Omni2_Flash_ComfyUI.zip
- Flujo de trabajo JSON de ejemplo: https://huggingface.co/stdstu123/LynnReal-Omni-2-Flash-3-ComfyUI/resolve/main/examples/omni2_flash3_lite_reference.json
- Pesos de difusión: https://huggingface.co/stdstu123/LynnReal-Omni-2-Flash-3-ComfyUI/resolve/main/diffusion_models/omni2_flash3_lite.safetensors
- Colección Omni 2: https://huggingface.co/collections/stdstu123/lynnreal-omni-20
- Guía de pesos compartidos (GitHub): https://github.com/LynnReal-AI/LynnReal/blob/main/lynnreal-omni/comfyui/WEIGHTS.md
- Vídeo de ejemplo (Deep-sea creature, Flash 3): https://huggingface.co/stdstu123/LynnReal-Omni-2-Flash-3-ComfyUI/resolve/main/examples/deepsea_flash3_15s.mp4
