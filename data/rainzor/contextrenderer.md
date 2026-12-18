# Rainzor/ContextRenderer

## Resumen

ContextRenderer es un adaptador LoRA para el modelo de generación de vídeo MiniMax-H3 (variante Ref2VA) que convierte una secuencia de vídeo de referencia —profundidad, máscaras semánticas, animación en gris o captura de gameplay— en un vídeo fotorrealista con un estilo y una dirección de acción definidos por un primer fotograma y un prompt. Lo desarrolla el usuario Rainzor y se publica bajo la licencia comunitaria de MiniMax-H3. El repositorio ocupa 8,4 GB e incluye dos LoRA de rango 384, proyecciones de historial visual y la capa de salida compartida del modelo base.

Técnicamente propone una generación autorregresiva por bloques: cada fragmento se renderiza en cuatro pasos de denoising y el modelo arrastra un historial visual comprimido al bloque siguiente, lo que permite mantener coherencia de mundo y de personajes a lo largo del plano. Además, admite contexto dinámico, es decir, programar prompts y referencias de personaje en una línea temporal para cambiar la acción o introducir un personaje a mitad de plano.

Su relevancia radica en que separa el control de movimiento (proxy) del aspecto visual (primer fotograma y prompt), lo que abre la puerta a prototipado rápido de escenas de videojuego, previsualización de planos y control interactivo de vídeo generado, con una salida de 1344 × 768 a 24 fps y sin audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (dos LoRA de rango 384) sobre MiniMax-H3 Ref2VA; generación de vídeo autorregresiva por bloques |
| Parametros totales | No disponible (adaptador; los parámetros del backbone MiniMax-H3 no se detallan en la información proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el contexto se gestiona como historial visual comprimido entre bloques, sin cifra publicada) |
| Tipos de cuantizacion | BF16 (pesos del adaptador publicados en BF16) |
| Idiomas soportados | No disponible |
| Licencia | minimax-h3-community-license (categoría "other" en Hugging Face) |
| Formato de pesos | safetensors (`contextrenderer_h3_4step.safetensors`) + `config.json` |

## Arquitectura y entrenamiento

ContextRenderer no es un modelo completo, sino un adaptador que se carga junto al backbone MiniMax-H3 Ref2VA. El adaptador está formado por dos LoRA de rango 384: uno para el control por proxy y otro para el muestreo en cuatro pasos. Se añaden proyecciones de historial visual y se reutiliza la capa de salida compartida de H3. El pipeline de inferencia (`ContextRendererPipeline`) carga los cuatro componentes de forma conjunta; un cargador LoRA genérico solo carga los pesos LoRA y no es suficiente.

El entrenamiento y la metodología se describen en el artículo arXiv 2611.25838, referenciado en la model card, pero los detalles concretos (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La innovación destacada es el esquema de renderizado autorregresivo en cuatro pasos por bloque con arrastre de historial visual comprimido, más el mecanismo de contexto dinámico que permite activar referencias de personaje y prompts en instantes concretos de la línea temporal (por ejemplo, en el ejemplo "Palm Street" se activa una segunda referencia en el fotograma 68).

## Capacidades

- Generación de vídeo a partir de vídeo (video-to-video) con salida de 1344 × 768 a 24 fps y sin audio.
- Control de movimiento y cámara mediante proxies: profundidad, máscaras semánticas, animación en gris (graybox) o captura de gameplay.
- Restilizado de mundo ("Any Proxy, Any World"): un mismo clip de profundidad puede generar escenas visualmente distintas según el primer fotograma y el prompt.
- Contexto dinámico: programación de prompts y referencias de personaje en una línea temporal para cambiar la acción o introducir personajes a mitad de plano.
- Generación autorregresiva por bloques con historial visual comprimido para mantener coherencia entre fragmentos.
- Muestreo en cuatro pasos de denoising por bloque.
- No se documentan capacidades de tool calling, agentes, razonamiento textual, visión de imágenes fijas ni audio.

## Casos de uso

- Previsualización de escenas de videojuego: a partir de una captura de gameplay o de un graybox animado, el adaptador genera un vídeo con el aspecto final del juego, útil para validar arte y cámara antes de producción.
- Prototipado de estilo visual: con un único fotograma de referencia y un prompt se puede restilizar un mismo clip de profundidad en varios mundos (por ejemplo, bosque de papel frente a valle de caramelo), lo que acelera la exploración de dirección artística.
- Dirección de acción con línea temporal: programando referencias de personaje y prompts en fotogramas concretos se pueden introducir personajes o cambios de acción a mitad de plano sin volver a renderizar todo el clip.
- Generación de vídeo publicitario o de concepto a partir de animáticas: el control por proxy permite partir de una animática en gris y obtener un plano con acabado fotorrealista en cuatro pasos por bloque.
- Investigación en generación de vídeo autorregresiva: el adaptador sirve como referencia reproducible para estudiar el arrastre de historial visual comprimido entre bloques y el muestreo de pocos pasos.
- Integración en pipelines de previsualización de cine o animación: los scripts `render.py` y el pipeline de Python permiten renderizar ejemplos de forma reproducible con una semilla fija (seed 0 en los ejemplos publicados).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que las métricas del artículo reflejan los resultados del adaptador, pero no incluye cifras concretas.

## Requisitos de hardware

- El repositorio del adaptador ocupa 8,4 GB en BF16; el backbone MiniMax-H3 Ref2VA se descarga por separado y su tamaño no se detalla en la información proporcionada.
- No se especifica VRAM mínima ni recomendada para inferencia.
- No se indica compatibilidad con GPU de consumo (RTX 4090 u otras); el tamaño del backbone y la resolución de salida (1344 × 768 a 24 fps) sugieren hardware de gama alta, pero no hay datos confirmados.
- Opciones de despliegue documentadas: el repositorio oficial de GitHub con `scripts/render.py` y la clase `ContextRendererPipeline` en Python. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- No se publican datos de latencia ni throughput.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de video-to-video con control por proxy ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- La salida es vídeo sin audio.
- La licencia es la licencia comunitaria de MiniMax-H3 (`minimax-h3-community-license`), no una licencia permisiva estándar; es necesario revisar sus términos antes de cualquier uso comercial.
- El adaptador requiere el backbone MiniMax-H3 Ref2VA, que puede exigir solicitud de acceso en Hugging Face.
- Un cargador LoRA genérico no es suficiente: hay que usar `ContextRendererPipeline` para cargar los cuatro componentes (LoRA de proxy, LoRA de cuatro pasos, proyecciones de historial visual y capa de salida).
- Los pesos y el `config.json` deben mantenerse juntos en el mismo directorio (`weights/H3-FAR-4step/`).
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de idioma en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Rainzor/ContextRenderer
- Página del proyecto: https://rainzor.github.io/contextrenderer/
- Artículo arXiv: https://arxiv.org/abs/2611.25838
- Repositorio GitHub: https://github.com/Rainzor/ContextRenderer
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Pesos del adaptador: https://huggingface.co/Rainzor/ContextRenderer/tree/main/H3-FAR-4step
- Licencia: https://huggingface.co/Rainzor/ContextRenderer/blob/main/H3-FAR-4step/LICENSE
- Documentación de contexto dinámico: https://github.com/Rainzor/ContextRenderer/blob/master/docs/dynamic-context.md
- Documentación de inferencia: https://github.com/Rainzor/ContextRenderer/blob/master/docs/inference.md
