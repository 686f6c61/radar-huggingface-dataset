# nuvoid/radiance-moss-image-iq8r

## Resumen

`nuvoid/radiance-moss-image-iq8r` es una conversión al formato contenedor Radiance (RAD2) del modelo de generación de imágenes texto-a-imagen `OpenMOSS-Team/MOSS-Image-Base`, publicada por el usuario `nuvoid`. El modelo original emplea una arquitectura híbrida compuesta por un DiT (Diffusion Transformer) de 42 bloques, un tronco Qwen3.5 para la codificación de texto y un VAE de tipo Flux2 para la decodificación latente a píxel. La conversión aplica una cuantización int8 rotada (rtn i8, round-to-nearest con búsqueda de escala y sin datos de calibración) a las capas lineales del DiT y del tronco Qwen3.5, manteniendo en bf16 las embeddings, el vision tower, el refinador de texto del DiT, el MLP de timestep, las tablas de modulación y el VAE.

El artefacto resultante ocupa 15,96 GiB (17.140.260.864 bytes) y está pensado para servirse con el motor Radiance 2.9.0 o superior, no con los runtimes habituales de difusión (diffusers, ComfyUI, etc.). Su relevancia es acotada: se trata de una conversión de conveniencia para usuarios del ecosistema Radiance que necesitaban un contenedor `.rad` de MOSS-Image-Base, ya que no existía ninguno de la comunidad. No aporta mejoras de calidad respecto al modelo base; su interés es puramente operativo (formato, cuantización y despliegue).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT de 42 bloques + tronco Qwen3.5 + VAE Flux2 (arquitectura Radiance `mossimage`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (valor `max-model-len` en la configuración de ejemplo del autor) |
| Tipos de cuantizacion | rtn i8 (int8 rotado, round-to-nearest con búsqueda de escala, sin calibración) en lineales del DiT y del tronco Qwen3.5; bf16 en embeddings, vision tower, refinador de texto del DiT, MLP de timestep, tablas de modulación y VAE |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Radiance RAD2 (`.rad`), 15,96 GiB |

## Arquitectura y entrenamiento

El modelo base `OpenMOSS-Team/MOSS-Image-Base` es un modelo de difusión texto-a-imagen con un Diffusion Transformer de 42 bloques como columna vertebral generativa, un tronco de lenguaje Qwen3.5 que actúa como codificador de texto y un VAE de arquitectura Flux2 que traduce entre espacio latente y píxel. La conversión de `nuvoid` conserva esa topología y solo modifica la precisión de los pesos: aplica la receta `moss-image-iq8r.recipe` incluida en la imagen `stilldeadcode/radiance:2.9.0`, que cuantiza a int8 rotado todas las capas lineales de los 42 bloques del DiT y las proyecciones de atención completa y MLPs del tronco Qwen3.5, dejando en bf16 los componentes sensibles a la precisión (embeddings, vision tower, refinador de texto, MLP de timestep, tablas de modulación y VAE).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. La conversión se realizó con la herramienta `rad-convert` el 15 de diciembre de 2026 a partir del commit `85975793d8b3d432f1b6e27f352abaa4c2a4c0d3` del repositorio fuente (37 archivos, 27.229.072.545 bytes). El tokenizador y la plantilla de chat del repositorio original están embebidos en el contenedor.

## Capacidades

- Generación de imágenes a partir de texto (pipeline `text-to-image`).
- Codificación de prompts en lenguaje natural mediante el tronco Qwen3.5, con ventana de hasta 8192 tokens según la configuración de ejemplo.
- Generación verificada a 1024x1024 píxeles en el entorno de prueba del autor.
- Soporte de tokenizador y plantilla de chat embebidos, lo que permite usar prompts conversacionales si el motor Radiance los procesa.
- No se documentan capacidades de edición de imagen, inpainting, control por imagen de referencia ni tool calling.
- Capacidades multilingües: no disponibles (el campo de idiomas del repositorio está vacío).

## Casos de uso

- Generación de ilustraciones y assets visuales en pipelines internos que ya operan sobre el motor Radiance: el contenedor `.rad` se carga directamente con `tp: 2` y genera a 1024x1024, evitando tener que convertir el modelo base por cuenta propia.
- Despliegue en flotas multi-GPU AMD: el autor verificó la carga en 2x AMD R9700 con tensor parallelism 2, cargando en 11,7 s a 13,78 GiB por tarjeta, lo que lo hace adecuado para entornos con GPUs AMD RDNA/CDNA y no solo NVIDIA.
- Servicios de generación de imágenes con requisitos de latencia moderados y concurrencia baja: la configuración de ejemplo fija `max-num-seqs: 2` y `ttl: 10m`, orientada a un servicio con pocas peticiones simultáneas.
- Prototipado de aplicaciones texto-a-imagen en investigación: al estar bajo Apache-2.0 y ser un contenedor autocontenido con tokenizador y plantilla de chat, facilita reproducir experimentos sin depender de la pila de diffusers.
- Evaluación comparativa de cuantización int8 rotada frente a bf16: al mantener en bf16 los componentes sensibles y cuantizar solo las lineales del DiT y del tronco, sirve para medir el impacto de la cuantización en calidad de imagen.
- Integración en infraestructura de servido con el motor Radiance 2.9.0 o superior: el formato RAD2 y la arquitectura `mossimage` permiten declarar el modelo en la configuración de flota (`model`, `priority`, `tp`, `tp-wire`, `max-model-len`, `max-num-seqs`, `vision-tower-placement`).
- Generación de imágenes con prompts largos: la ventana de 8192 tokens del tronco Qwen3.5 permite descripciones extensas y detalladas, útil en casos de prompts con muchas restricciones de composición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 13,78 GiB por tarjeta en configuración tensor parallelism 2 (verificado por el autor en 2x AMD R9700), lo que implica un total de aproximadamente 27,6 GiB repartidos entre dos GPUs. El archivo pesa 15,96 GiB, por lo que en una sola GPU se necesitaría al menos esa cantidad más overhead de activaciones y KV cache.
- GPUs recomendadas: el autor solo documenta 2x AMD R9700 (tp2). No hay datos de rendimiento en NVIDIA A100, H100 ni RTX 4090.
- GPU de consumo: no hay confirmación de que quepa en una RTX 4090 (24 GB) en una sola tarjeta; el tamaño del contenedor (15,96 GiB) deja margen teórico, pero no está verificado ni documentado.
- Opciones de despliegue: exclusivamente el motor Radiance 2.9.0 o superior (formato RAD2, arquitectura `mossimage`). No es compatible con vLLM, llama.cpp, Ollama, TGI ni diffusers sin reconversión.
- Latencia y throughput: no disponibles. El único dato es el tiempo de carga (11,7 s) en 2x AMD R9700.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nuvoid/radiance-moss-image-iq8r | no disponible | 8192 tokens | Radiance RAD2 (int8 rotado) | Apache-2.0 | Hugging Face, 0 descargas |
| OpenMOSS-Team/MOSS-Image-Base | no disponible | no disponible | safetensors (formato original) | Apache-2.0 | Hugging Face (modelo base) |
| Otros modelos texto-a-imagen de la familia MOSS | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es con el propio modelo base: misma arquitectura y licencia, pero distinto formato de pesos y cuantización. No se dispone de datos de benchmarks ni de parámetros para comparar con alternativas como FLUX, SDXL o modelos DiT similares.

## Limitaciones y advertencias

- Es una conversión de terceros, no un modelo oficial: el autor (`nuvoid`) no es el desarrollador de MOSS-Image-Base y no hay validación de calidad más allá de una generación coherente a 1024x1024.
- La cuantización int8 rotada sin calibración puede degradar la fidelidad de la imagen frente al modelo en bf16; no se han publicado métricas comparativas.
- Dependencia estricta del motor Radiance 2.9.0 o superior: no se puede cargar en diffusers, ComfyUI, vLLM ni llama.cpp sin reconversión.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso en producción ni de mantenimiento continuado.
- No se documentan sesgos conocidos, riesgo de alucinación visual ni limitaciones idiomáticas; el campo de idiomas está vacío.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base puede tener términos adicionales no reflejados en esta conversión; conviene revisar el repositorio de `OpenMOSS-Team/MOSS-Image-Base`.
- El campo `vision-tower-placement: ram` en la configuración de ejemplo indica que el vision tower se ubica en RAM, lo que puede afectar a la latencia en entornos con poca memoria del sistema.
- No hay información sobre el número de parámetros, por lo que no se puede estimar con precisión el coste de inferencia en otras GPUs.

## Enlaces

- Repositorio de la conversión: https://huggingface.co/nuvoid/radiance-moss-image-iq8r
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Imagen del motor Radiance (referenciada en la model card): `stilldeadcode/radiance:2.9.0`
- Commit fuente: `85975793d8b3d432f1b6e27f352abaa4c2a4c0d3`
