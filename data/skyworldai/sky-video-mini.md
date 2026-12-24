# SkyWorldAI/Sky-Video-Mini

## Resumen

Sky-Video-Mini es un modelo de generación de vídeo a partir de texto (text-to-video) publicado por SkyWorldAI el 16 de diciembre de 2026. No se trata de un modelo entrenado desde cero, sino de un LoRA de rango 32 entrenado sobre el transformer del modelo Wan 2.1 T2V-1.3B de Wan-AI (Alibaba), con el objetivo de aplicar un estilo visual propio denominado "skyvid style" (nubes luminosas, cielo estrellado azul marino y escenas oníricas). El repositorio incluye tanto el adaptador LoRA en formato ComfyUI como una versión fusionada (merged) en fp16.

Su relevancia es acotada y práctica: se distribuye bajo licencia Apache 2.0, ocupa 2,9 GB en el repositorio y está pensado para ejecutarse en GPU de gama consumer, ya que el modelo base de 1.300 millones de parámetros fue entrenado íntegramente en una T4 gratuita de Google Colab durante 400 pasos. Es un ejemplo de ajuste de estilo de bajo coste sobre un modelo de vídeo abierto, útil para desarrolladores que quieran reproducir la estética sin depender de servicios propietarios.

La información pública es escasa y la model card es explícita sobre sus límites: clips cortos, movimiento y detalle limitados, y ausencia de audio nativo (Wan genera vídeo mudo; el sonido se añade con el módulo MMAudio del repositorio Sky-Video-v1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32) sobre el transformer de Wan 2.1 T2V-1.3B (modelo base de difusión text-to-video) |
| Parametros totales | 1.300 millones en el modelo base; el LoRA es un adaptador de rango 32 (tamaño exacto de parámetros del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base es de difusión de vídeo; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en fp16. El modelo base Wan 2.1 T2V-1.3B soporta cuantizaciones de terceros (GGUF/FP8) en ComfyUI |
| Idiomas soportados | No disponible (el prompt de texto se interpreta en inglés en los ejemplos de la model card) |
| Licencia | Apache 2.0 (el LoRA y el merged); el módulo de audio MMAudio es CC-BY-NC-4.0 (no comercial) |
| Formato de pesos | safetensors (LoRA en formato ComfyUI y modelo fusionado fp16 para ComfyUI) |
| Resolución de salida (ejemplos) | 512x288, 25 fotogramas; versiones `_audio` en bucle hasta 4 s |
| Repositorio | 2,9 GB |

## Arquitectura y entrenamiento

El modelo no reentrena la red principal: es un adaptador LoRA de rango 32 aplicado al transformer de Wan 2.1 T2V-1.3B, un modelo de difusión text-to-video de aproximadamente 1.300 millones de parámetros. El entrenamiento consistió en 400 pasos sobre un conjunto privado y pequeño de clips con el estilo Sky, ejecutado en una única GPU NVIDIA T4 gratuita de Google Colab. La palabra clave de activación del estilo es `skyvid style`.

El repositorio ofrece dos artefactos: `sky_video_mini_lora.safetensors` (el LoRA sin fusionar, para cargar junto al modelo base en ComfyUI) y `sky_video_mini_merged_fp16.safetensors` (el LoRA fusionado en el transformer de Wan 2.1 T2V-1.3B en fp16, para usarse directamente como diffusion model en ComfyUI). No se documenta uso de RLHF, DPO ni datos sintéticos; tampoco composición detallada del conjunto de entrenamiento ni resolución y duración de los clips usados para entrenar.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con el estilo "skyvid style": nubes luminosas, cielo estrellado azul marino y escenas oníricas.
- Clips cortos: los ejemplos publicados son de 512x288 y 25 fotogramas (aproximadamente 1 segundo a 24-25 fps según el procesado de ComfyUI; duración exacta no especificada).
- Estilo transferido mediante prompt con la palabra clave `skyvid style`.
- Compatible con ComfyUI tanto en modo LoRA como en modo merged (diffusion model).
- Sin audio nativo: el vídeo generado es mudo; el sonido se añade externamente con el módulo MMAudio del repositorio Sky-Video-v1 (licencia CC-BY-NC-4.0, uso no comercial).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada ni modo de pensamiento; no aplican al pipeline text-to-video.

## Casos de uso

- Fondo de secciones web/anims en estilo celeste: generar clips cortos con `skyvid style` a 512x288 y ampliarlos como fondo decorativo de landings o páginas de producto, aprovechando que los 1.300 millones de parámetros permiten ejecutarlo en una GPU consumer sin infraestructura dedicada.
- Prototipado rápido de estética antes de producción: usar el modelo para validar el look "sky" en storyboards y pitches antes de invertir en el render de vídeo completo con modelos más grandes, dado que el entrenamiento costó 400 pasos en T4 y el ciclo de iteración es rápido.
- Generación de clips para vídeo corto (Reels, Shorts): loops de 2-4 s con nubes y cielos estrellados que se combinan con sonido mediante MMAudio (solo en proyectos no comerciales, si se usa el módulo de audio).
- Aprendizaje y experimentación con LoRA sobre modelos de difusión: el repositorio sirve como ejemplo reproducible de ajuste de estilo de un T2V de 1,3B en hardware gratuito, útil para investigadores que quieran adaptar Wan 2.1 a otros dominios.
- Pruebas en ComfyUI de pipelines text-to-video locales: escenario típico de un desarrollador que quiere insertar un nodo de generación de vídeo estilizado en un flujo de trabajo de contenido social.
- Generación offline en entornos sin API de vídeo: en entornos educativos o de investigación sin acceso a servicios propietarios de Veo/Sora, ofrece una alternativa Apache 2.0 razonable para demos de text-to-video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor no reporta métricas objetivas (métricas perceptuales como FVD, VBench, tiempo de inferencia o throughput); la model card solo incluye una valoración cualitativa ("not Veo/frontier level; motion and detail are limited, especially at low resolution/step counts").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia por el tamaño del modelo base (1,3B parámetros en fp16), el transformer ocupa aproximadamente 2,6 GB de pesos, más el resto de componentes del pipeline de Wan (VAE y text encoder) y las activaciones de vídeo, que en difusión son la parte dominante y dependen de resolución y número de fotogramas. Los ejemplos a 512x288 y 25 fotogramas son el escenario documentado por el autor.
- GPU recomendadas: el autor indica que el entrenamiento se hizo en una NVIDIA T4 gratuita de Colab, lo que sugiere que la inferencia debe funcionar en T4 (16 GB) y hardware equivalente o superior. No se mencionan A100, H100 ni RTX concretas.
- ¿Cabe en GPU consumer? El autor afirma explícitamente que "runs on smaller GPUs than Sky Video v1", lo que apunta a RTX consumer (clase xx60/xx70/xx80) como objetivo; no se especifica el mínimo exacto de VRAM.
- Opciones de despliegue: ComfyUI (flujo documentado en la model card, con nodos de Wan 2.1 y carga del LoRA o del diffusion model fusionado). No se menciona vLLM (no aplica), llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Base / tipo | Parametros | Licencia | Notas |
|---|---|---|---|---|
| Sky-Video-Mini (SkyWorldAI) | LoRA rango 32 sobre Wan 2.1 T2V-1.3B | 1.300 M (base) | Apache 2.0 | Estilo "skyvid" específico; repo 2,9 GB; clips de 512x288 a 25 fotogramas |
| Wan 2.1 T2V-1.3B (Wan-AI) | Modelo completo T2V | 1.300 M | Apache 2.0 | Modelo base sin estilización; rango de resolución/duración soportado por Wan 2.1 no verificado aquí |
| Sky-Video-v1 (SkyWorldAI) | Modelo completo de vídeo (versión mayor) | No disponible | No disponible | El autor indica que Mini usa GPUs más pequeñas; v1 incluye módulo MMAudio para audio (CC-BY-NC-4.0) |
| Otros T2V abiertos de ~1-2B (p. ej. variantes de CogVideoX / LTX) | Modelos T2V propietarios o abiertos | ~2B y variable | Variable | Comparación cuantitativa no disponible en la información proporcionada |

Nota: no se dispone de datos de benchmark que permitan comparar calidad frente a Veo, Sora u otros modelos cerrados; el propio autor lo descarta explícitamente.

## Limitaciones y advertencias

- El autor reconoce que es un modelo pequeño: "not Veo/frontier level"; movimiento y detalle están limitados, especialmente a bajas resoluciones o pocos pasos de muestreo.
- Entrenado con 400 pasos sobre un conjunto pequeño y privado: riesgo alto de sobreajuste al estilo y poca diversidad de contenidos fuera de la estética "skyvid style".
- No genera audio; añadir sonido requiere MMAudio (licencia CC-BY-NC-4.0, no comercial). Si el caso de uso es comercial, no se debe usar esa cadena de audio.
- Licencia Apache 2.0 para el LoRA y el merged: el uso comercial está permitido, pero conviene comprobar que el modelo base Wan 2.1 T2V-1.3B y las dependencias (ComfyUI, Wan, VAE, text encoder) cumplen con las políticas del proyecto.
- Idioma: solo se muestran prompts en inglés en la model card; el comportamiento en castellano u otros idiomas no está documentado.
- Calidad esperable para producción comercial: limitada a clips muy cortos (1-2 s) y resolución reducida (512x288); no es un sustituto de modelos de vídeo de mayor escala.
- Sesgos: no se reportan evaluaciones de sesgos ni filtros de contenido; no se documenta análisis sobre representación demográfica ni alucinación visual (artefactos de difusión).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta (fecha de creación 16-12-2026): no existe evidencia pública de uso, comunidad ni validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/SkyWorldAI/Sky-Video-Mini
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- Repositorio de Sky-Video-v1 (mencionado en la model card para el módulo MMAudio): no se ha proporcionado URL concreta en la información disponible.
- ComfyUI: https://github.com/comfyanonymous/ComfyUI (referencia general, no enlazada en la model card)
- MMAudio (proyecto de audio referenciado): no se ha proporcionado URL específica en la información disponible.
