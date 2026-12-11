# wangyunf/AURORAL-Nostalgia

## Resumen

AURORAL Nostalgia (极光旧梦) es un LoRA de estilo para el modelo de generación de imágenes Krea 2, desarrollado por el usuario wangyunf y distribuido a través de Hugging Face y Civitai. No es un modelo de lenguaje ni un transformer de texto: es un adaptador de bajo rango (Low-Rank Adaptation) que se aplica sobre la base Krea 2 Turbo para modificar exclusivamente la iluminación y el grado de color de la imagen generada, sin alterar el sujeto ni la composición. Su propuesta estética es concreta: luz direccional cálida, contraluz dorado, bloom suave, medios tonos más ricos y un grano analógico fino, con un doble perfil que inclina el resultado hacia el anime (cel shading) o hacia el fotorrealismo (photograph).

El modelo es relevante en el ecosistema de generación de imágenes por su especialización y por su empaquetado técnico: ofrece cuatro rangos (rank128, rank64, rank32 y rank16) derivados por descomposición SVD, lo que permite elegir entre la fidelidad del peso completo (872 MB) y variantes mucho más ligeras (109 MB) para entornos con VRAM limitada. La versión 1.1 es la actual y gratuita; la 1.2 es de pago.

La ficha se centra en los datos disponibles en la model card. Cabe advertir que el autor etiqueta el repositorio con `library_name: diffusers` únicamente para que Hugging Face contabilice las descargas de los archivos `.safetensors`; no es un pipeline de diffusers y no puede cargarse con `DiffusionPipeline`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusión Krea 2 |
| Parámetros totales | no disponible (depende del rango: rank128, rank64, rank32, rank16) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image) |
| Tipos de cuantización | no disponible; se distribuyen pesos en safetensors a rank completo y reducidos por SVD |
| Idiomas soportados | en (inglés) |
| Licencia | auroral-nostalgia (licencia propia, `license: other`) |
| Formato de pesos | safetensors |
| Modelo base | krea2 (Krea 2 Turbo, `krea2_turbo_nvfp4`) |
| Text encoder | qwen3vl_4b_fp8_scaled (type=krea2) |
| VAE | qwen_image_vae |
| Tamaño del repo | 3,4 GB |
| Pipeline | text-to-image |
| Descargas | 12.541 |
| Likes | 1 |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado sobre Krea 2 Turbo. La model card no detalla la composición del dataset de entrenamiento, el número de pasos, la tasa de aprendizaje ni si se emplearon técnicas de regularización o captions estructurados. Lo que sí se documenta es el proceso de reducción de rango: las variantes rank64, rank32 y rank16 se obtienen mediante descomposición en valores singulares (SVD) a partir del peso completo rank128, con lo que se preserva la dirección dominante del adaptador a costa de capacidad expresiva. Cada versión (1.0 y 1.1) publica los cuatro rangos con sus hashes SHA-256 correspondientes.

La innovación técnica destacable no está en el entrenamiento sino en la integración de inferencia: el LoRA se carga con `LoraLoaderModelOnly` en ComfyUI, con `strength_model` ajustable (1.0 por defecto, 1.3–1.5 para un efecto de luz más intenso, 1.5 en las imágenes oficiales). La configuración recomendada es euler/simple, 10 pasos, CFG 1.0 y lado corto de 1024 píxeles, con el prompt negativo vacío. El autor propone una estructura de prompt en seis segmentos: sujeto, cámara, luz, fondo, tono y estilo, cerrando con una frase de relleno de luz facial.

## Capacidades

- Modificación de iluminación y grado de color sobre imágenes generadas con Krea 2, sin cambiar sujeto ni composición.
- Doble perfil estilístico: `cel shading` (orientado a anime) y `photograph` (orientado a fotorrealismo).
- Efectos concretos: luz direccional cálida, contraluz dorado, bloom suave, medios tonos enriquecidos y grano analógico fino.
- Compatible con flujos de trabajo de ComfyUI mediante `LoraLoaderModelOnly`.
- Ajuste de intensidad del efecto mediante `strength_model`.
- Cuatro rangos de peso para equilibrar fidelidad y consumo de memoria.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües más allá del inglés en los prompts.
- No es un modelo de texto ni un pipeline de diffusers autónomo.

## Casos de uso

- Producción de ilustración cinematográfica: aplicar el LoRA sobre Krea 2 Turbo con perfil `photograph` para obtener keyframes con contraluz dorado y grano de película, útil en storyboards y previsualización de anuncios.
- Estilizado de arte para anime: con el perfil `cel shading` y `strength_model` en 1.3–1.5, se obtienen ilustraciones con bloom y tonos medios ricos para portadas de cómics o ilustración editorial.
- Post-procesado estético en pipelines de generación masiva: integrar el LoRA en un grafo de ComfyUI que genere lotes de imágenes con una identidad visual coherente (misma luz y grado) para catálogos o redes sociales.
- Prototipado rápido de dirección de arte: comparar el mismo prompt con y sin el adaptador para decidir la paleta lumínica de una campaña antes de invertir en render final.
- Entrenamiento y docencia: usar las variantes rank16/rank32 como ejemplo didáctico de cómo la reducción por SVD afecta a un LoRA de estilo, con diferencias medibles en tamaño y fidelidad.
- Flujos con VRAM limitada: desplegar la variante rank16 (109 MB) en GPUs de consumo junto a Krea 2 Turbo cuantizado para generar imágenes con el estilo sin agotar memoria.
- Fusionado y remezcla de modelos: el autor permite fusionar y modificar el adaptador, lo que facilita incorporar el grado Nostalgia a LoRAs de personaje o de composición propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas objetivas (FID, CLIP score, comparativas A/B cuantificadas) ni tablas de rendimiento frente a otros LoRA de estilo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el adaptador en sí ocupa entre 109 MB (rank16) y 872 MB (rank128), a lo que se suma el modelo base Krea 2 Turbo y el text encoder Qwen3-VL 4B en fp8.
- GPU recomendadas: no especificadas por el autor; por el tamaño del base y del encoder, se requiere una GPU con memoria suficiente para Krea 2 Turbo más el encoder de texto.
- GPU de consumo: las variantes rank16 y rank32 reducen la huella del adaptador, pero el cuello de botella es el modelo base, no el LoRA.
- Opciones de despliegue: ComfyUI (flujo recomendado por el autor, con `LoraLoaderModelOnly`); no es compatible con `DiffusionPipeline` de diffusers pese a la etiqueta del repositorio.
- Latencia y throughput: no disponibles. La configuración recomendada es de 10 pasos con euler/simple y CFG 1.0, lo que sitúa la inferencia en el régimen rápido de un modelo turbo.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AURORAL Nostalgia v1.1 | LoRA de estilo (luz y grado fílmico) | Krea 2 Turbo | 109–872 MB según rango | auroral-nostalgia (uso comercial permitido, reventa no) | Hugging Face, Civitai, GitHub |
| AURORAL Nostalgia v1.2 | LoRA de estilo (versión de pago) | Krea 2 Turbo | no disponible | de pago | Civitai (1000 Buzz), tienda propia, Xiaohongshu |
| Otros LoRA de estilo para Krea 2 | no disponible | Krea 2 | no disponible | no disponible | no disponible |

No se dispone de información sobre LoRA comparables de otros autores para Krea 2 en la documentación proporcionada, por lo que la comparativa cuantitativa con alternativas no está disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un pipeline de diffusers: la etiqueta `library_name: diffusers` es un artefacto para contabilizar descargas y no implica compatibilidad con `DiffusionPipeline`.
- Depende estrictamente del modelo base Krea 2 Turbo y del text encoder qwen3vl_4b_fp8_scaled; no funciona sobre otras bases.
- Solo soporta prompts en inglés según la model card.
- El efecto se limita a luz y grado de color; no añade control de composición, pose ni identidad.
- Riesgo de sobreestilización con `strength_model` alto (1.3–1.5): puede saturar luces y perder detalle en sombras.
- La licencia permite uso comercial, obra derivada, fusiones y encargos, pero prohíbe la reventa y la redistribución no autorizada de los archivos del modelo.
- La versión 1.2 es de pago y se distribuye por canales externos (Civitai, tienda propia, Xiaohongshu, contacto directo); los precios dependen de cada listado.
- No se documentan sesgos, tasas de alucinación visual ni evaluaciones de seguridad; al ser un adaptador de estilo, los sesgos heredados provienen del modelo base y del dataset de entrenamiento, no detallado.
- El repositorio incluye archivos con nombres en chino y paréntesis; los nombres ASCII del GitHub Release son equivalentes y comparten SHA-256.

## Enlaces

- Hugging Face: https://huggingface.co/wangyunf/AURORAL-Nostalgia
- GitHub (documentación, código y verificación): https://github.com/AURORAL793/AURORAL-Nostalgia
- Licencia: https://github.com/AURORAL793/AURORAL-Nostalgia/blob/main/LICENSE.md
- Civitai: https://civitai.com/models/3001800
- Tienda del autor (v1.2 de pago): https://auroral.wsells.com/
- Xiaohongshu (v1.2): https://xhslink.com/o/4DNdcv0H70L
- Tutorial en Bilibili: https://www.bilibili.com/video/BV15zk9zeEpU/
- Espejo de descarga: https://hf-mirror.com/wangyunf/AURORAL-Nostalgia
