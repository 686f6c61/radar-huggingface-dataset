# rezuca/kinesis-1.0-anime

## Resumen
Kinesis 1.0 — Anime es un adaptador LoRA de estilo anime para generación de vídeo texto-a-vídeo, construido sobre Wan-AI/Wan2.1-T2V-1.3B-Diffusers y publicado por Rishad Alam (rezuca). Su función es desplazar el estilo del modelo base hacia estética 2D de anime (cel shading e ink lineart nítido) sin necesidad de reentrenar el modelo completo, mediante una palabra de activación (`rezuca_anime`). El entrenamiento documentado es extremadamente ligero: 150 pasos en 15,3 minutos sobre una única Tesla T4 gratuita, con 11.796.480 parámetros entrenables.

Tiene relevancia práctica porque demuestra un pipeline de ajuste de estilo muy accesible: dataset pequeño (20 clips), LoRA de rango 16 y resolución 384x672 con 17 fotogramas, más un flujo de reescalado a 1920x1080 con RealESRGAN x4plus anime 6B. El adaptador se distribuye en formato safetensors compatible con PEFT/diffusers y con licencia Apache 2.0. El repositorio aparece sin descargas ni likes en el momento de la consulta, por lo que se debe tratar como una publicación reciente y poco validada por la comunidad.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión vídeo texto-a-vídeo (Wan2.1-T2V-1.3B-Diffusers) con adaptador LoRA PEFT |
| Parámetros totales | Modelo base Wan2.1-T2V-1.3B (aproximadamente 1,3 mil millones); LoRA: 11.796.480 parámetros entrenables |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusión; ventana temporal de generación: 17 fotogramas) |
| Tipos de cuantización | No disponible (entrenado y documentado en float16) |
| Idiomas soportados | No disponible (la generación se guía con prompts de texto, documentados en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, librería diffusers) |

## Arquitectura y entrenamiento
El adaptador se aplica sobre Wan-AI/Wan2.1-T2V-1.3B-Diffusers, un modelo de difusión texto-a-vídeo, y se implementa como LoRA PEFT con rango r=16 y lora_alpha=16, lo que arroja 11.796.480 parámetros entrenables. El entrenamiento se realizó en precisión float16 con gradient checkpointing, tasa de aprendizaje 2e-4 y 150 pasos, completados en 15,3 minutos (aproximadamente 6,1 s por paso) sobre una Tesla T4 gratuita. El dataset consta de 20 clips de anime procedentes de linoyts/animeshooter-multishot-iclora, procesados a resolución 384x672 y 17 fotogramas.

La pérdida pasó de 0,1195 a 0,1156 durante el ajuste. La model card recomienda un flujo de inferencia con el planificador UniPCMultistepScheduler(flow_shift=3.0), STEPS=25 y CFG=5.5, seguido de reescalado con RealESRGAN_x4plus_anime_6B.pth hasta 1920x1080 y un filtro hqdn3d=0.4:0.4:2:2 con codificación -crf 16. No se documenta RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades
- Generación de vídeo a partir de texto (flow/6text-to-video) con estética 2D anime.
- Control de estilo mediante la palabra de activación `rezuca_anime`, acompañada de descriptores como "crisp cel shading" y "clean ink lineart".
- Prompts negativos documentados para rechazar render 3D, CGI, fotorrealismo, líneas borrosas, marcas de agua y parpadeo (flicker).
- Generación de clips cortos de 17 fotogramas a 384x672, con reescalado posterior recomendado a 1920x1080.
- Movimiento de cámara descrito en el prompt (por ejemplo, "slow camera pan") y dinámicas de sujeto (viento, cabello, nubes en movimiento), según el ejemplo publicado.
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso
- Prototipado de escenas de anime para cortometrajes: generar clips de 17 fotogramas con prompts descriptivos y reescalarlos a 1920x1080 mediante RealESRGAN x4plus anime 6B para usarlos como previsualizaciones o animatics.
- Exploración de estilo para estudios independientes: el LoRA desplaza la estética del modelo base sin reentrenar, lo que permite iterar sobre estilos 2D con un coste de hardware mínimo (una T4).
- Generación de fondos animados y planos de transición: usar vientos, nubes y paneos de cámara descritos en el prompt como recursos de relleno entre escenas principales.
- Educación y demostraciones de ajuste fino: el entrenamiento documentado (150 pasos, 20 clips, 15,3 minutos, T4) sirve como plantilla reproducible para enseñar LoRA sobre modelos de vídeo.
- Creación de contenido para redes sociales en formato vertical: la resolución nativa 384x672 (proporción 9:16 aproximadamente) encaja en vídeo vertical a bajo coste antes del reescalado.
- Estudio de datasets reducidos: evaluar cuánto estilo se puede capturar con 20 clips y 150 pasos, como referencia metodológica para otros adaptadores de vídeo.
- Integración en pipelines de generación por lotes con diffusers y PEFT, cargando el adaptador sobre el modelo base para producir conjuntos de clips con el mismo aspecto visual.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- El modelo base es Wan2.1-T2V-1.3B, por lo que la inferencia debe dimensionarse para el modelo completo más el LoRA, no solo para el adaptador.
- El adaptador LoRA en sí ocupa muy poco: 11.796.480 parámetros entrenables en float16, del orden de decenas de megabytes, y el tamaño del repositorio se reporta como 0,0 GB.
- Para el entrenamiento documentado basta una Tesla T4 (16 GB de VRAM) en float16 con gradient checkpointing, en 15,3 minutos.
- Para inferencia a 384x672 y 17 fotogramas se recomienda una GPU con al menos 16 GB, aunque no se publica una medición explícita de VRAM en la información disponible.
- No se documentan pruebas con A100, H100 ni RTX 4090; tampoco con GPU de consumo inferior a la T4.
- Opciones de despliegue: el modelo usa la librería diffusers con PEFT; no se documentan soportes de llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de vídeo).
- Latencia y throughput de inferencia: no disponible. Solo se conoce la velocidad de entrenamiento, aproximadamente 6,1 segundos por paso.
- El reescalado a 1920x1080 añade la carga de RealESRGAN x4plus anime 6B, no cuantificada en la model card.

## Comparativa con modelos similares
| Modelo | Base / tipo | Parámetros | Resolución y fotogramas documentados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kinesis 1.0 — Anime | LoRA sobre Wan2.1-T2V-1.3B (texto-a-vídeo) | 11.796.480 entrenables; base ~1,3B | 384x672, 17 fotogramas; reescalado a 1080p | Apache 2.0 | Hugging Face (rezuca/kinesis-1.0-anime) |
| Wan-AI/Wan2.1-T2V-1.3B-Diffusers | Modelo base de difusión texto-a-vídeo | ~1,3B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| rezuca/kinesis-1.0 | LoRA base del mismo autor (sin especialización anime) | No disponible | No disponible | No disponible | Hugging Face (rezuca/kinesis-1.0) |
| linoyts/animeshooter-multishot-iclora | Origen del dataset, LoRA de anime (iCLoRA) | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias
- Dataset de entrenamiento muy pequeño (20 clips) y solo 150 pasos: la cobertura de estilos de anime, personajes, poses y movimientos es limitada, con riesgo alto de sobreajuste a los motivos del dataset.
- Resolución de entrenamiento baja (384x672) y solo 17 fotogramas: la calidad final depende en gran medida del reescalado posterior con RealESRGAN; no se documenta coherencia temporal más allá de esa ventana.
- No hay benchmarks, evaluación humana ni resultados de usuarios publicados; el repositorio no registra descargas ni likes en el momento de la consulta.
- La generación es guiada por prompts y la model card solo documenta prompts en inglés; no está acreditado el comportamiento con otros idiomas.
- Riesgo de artefactos típicos de vídeo generado: parpadeo, deformación de rostros y líneas inestables, tal como refleja la lista de prompts negativos recomendada.
- Licencia Apache 2.0 declarada, pero el uso comercial debe revisarse también frente a las condiciones del modelo base Wan2.1 y de las dependencias (RealESRGAN y el dataset de origen), cuyas licencias no se detallan en la información disponible.
- El adaptador solo funciona cargado sobre la versión concreta Wan2.1-T2V-1.3B-Diffusers; no es un modelo autónomo ni compatible con otras arquitecturas.
- Aluses no disponibles: no se indica compatibilidad con parámetros de control como LoRA de movimiento, control de cámara o condicionamiento de imagen.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/rezuca/kinesis-1.0-anime
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
- Publicación base del autor: https://huggingface.co/rezuca/kinesis-1.0
- Repositorio GitHub: https://github.com/rezuca/kinesis
- Dataset de entrenamiento: https://huggingface.co/linoyts/animeshooter-multishot-iclora
- Upscaler recomendado (Real-ESRGAN): https://github.com/xinntao/Real-ESRGAN
- Muestras incluidas en el repositorio: samples/anime_rooftop_1080p.mp4 y samples/anime_rooftop_preview.png
