# wangyunf/AURORAL-Nostalgia

## Resumen

AURORAL Nostalgia (极光旧梦) es un LoRA de estilo para el modelo de generación de imágenes Krea 2, desarrollado por el usuario wangyunf. No es un modelo base autónomo, sino un adaptador de bajo rango que se carga sobre Krea 2 Turbo para modificar exclusivamente la iluminación y el tratamiento tonal de la imagen generada: añade luz direccional cálida, rim light dorado, bloom suave, medios tonos más ricos y un grano analógico fino. No altera el sujeto ni la composición.

El adaptador es de doble estilo: la etiqueta `cel shading` inclina el resultado hacia la estética anime y `photograph` hacia el fotorrealismo. Se distribuye en cuatro rangos (rank128, rank64, rank32 y rank16) para ajustar el equilibrio entre fidelidad y tamaño de fichero, y en dos versiones (v1.0 y v1.1). El repo ocupa 3,4 GB e incluye los ocho ficheros safetensors.

Es relevante para quienes trabajan con Krea 2 y necesitan un acabado cinematográfico consistente sin reentrenar el modelo base ni encadenar múltiples LoRAs. El autor publica documentación bilingüe en GitHub y una página en Civitai, con instrucciones de inferencia muy concretas (10 pasos, CFG 1.0, sampler euler/simple).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Krea 2 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantización | no disponible; se distribuye en ranks 16, 32, 64 y 128 (SVD para los reducidos) |
| Idiomas soportados | en (inglés) |
| Licencia | other, licencia personalizada `auroral-nostalgia` |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base Krea 2 mediante `LoraLoaderModelOnly`. El rank máximo publicado es 128 (872 MB); las variantes rank64, rank32 y rank16 se obtienen por descomposición SVD del adaptador completo y pesan 436 MB, 218 MB y 109 MB respectivamente. El autor no documenta el número de pasos de entrenamiento, el dataset utilizado ni si hubo regularización o data augmentation.

La cadena de inferencia recomendada es: modelo base Krea 2 Turbo `krea2_turbo_nvfp4`, codificador de texto `qwen3vl_4b_fp8_scaled` (con `type=krea2`) y VAE `qwen_image_vae`. El autor indica sampler euler con scheduler simple, 10 pasos, CFG 1.0, lado corto de 1024 píxeles y prompt negativo vacío. La fuerza del LoRA recomendada es 1.0, aunque para un efecto de luz más intenso sugiere 1.3–1.5 (las imágenes oficiales se generaron a 1.5). El prompt se estructura en seis bloques: sujeto, cámara, luz, fondo, tono y estilo, cerrando con una frase de relleno facial.

## Capacidades

- Generación de imágenes texto-a-imagen con estética cinematográfica y grano de película analógico.
- Doble perfil estilístico: `cel shading` (anime) y `photograph` (realista).
- Control de iluminación: luz direccional cálida, rim light dorado, bloom suave y medios tonos enriquecidos.
- Preservación del sujeto y la composición originales del prompt; el adaptador solo modifica el tratamiento de luz y color.
- Compatible con fusión de LoRAs y con ajuste de fuerza en inferencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de texto: es exclusivamente un adaptador de imagen.
- Capacidad multilingüe limitada al inglés en los prompts, según la model card.

## Casos de uso

- Ilustración editorial y portadas: aplicar el LoRA con fuerza 1.0–1.3 sobre Krea 2 para obtener una imagen con luz cálida y grano que encaje en maquetación de revista sin retoque posterior de color.
- Fotografía de producto estilizada: usar el perfil `photograph` para dotar a bodegones de rim light dorado y medios tonos ricos, útil en catálogos de moda o cosmética.
- Previsualización de iluminación en cine y animación: generar frames de referencia con luz direccional cálida para discutir el look con el equipo de fotografía antes del rodaje.
- Contenido para redes con estética retro: producir imágenes con grano analógico y bloom para publicaciones que buscan un acabado de película de los años 70-80.
- Ilustración anime con acabado cinematográfico: combinar el perfil `cel shading` con el LoRA para obtener personajes anime bañados en luz cálida y rim light, útil en fan art y webcomics.
- Prototipado de dirección de arte: generar variantes rápidas (10 pasos, CFG 1.0) con distintos niveles de fuerza del LoRA para comparar tratamientos de luz antes de fijar el estilo de una campaña.
- Fusión con otros LoRAs de personaje o composición: al ser un adaptador de bajo rango, puede combinarse con otros LoRAs de Krea 2 para añadir el grade de película sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; depende del modelo base Krea 2 Turbo en `nvfp4` y del codificador `qwen3vl_4b_fp8_scaled`, no solo del LoRA (109–872 MB).
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el uso de `nvfp4` sugiere orientación a GPUs con soporte de precisión reducida (serie RTX 40/50 o superior), pero el autor no lo especifica.
- Despliegue: el autor documenta el uso mediante `LoraLoaderModelOnly` en un entorno de nodos compatible con Krea 2 (ComfyUI u otro), con sampler euler/simple y 10 pasos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AURORAL Nostalgia | LoRA de estilo | Krea 2 | 109–872 MB según rank | other (auroral-nostalgia) | Hugging Face, GitHub, Civitai |
| LoRAs de estilo para Krea 2 (genéricos) | LoRA de estilo | Krea 2 | no disponible | variable | Civitai, Hugging Face |
| LoRAs de film grade para Flux/SDXL | LoRA de estilo | Flux / SDXL | no disponible | variable | Civitai, Hugging Face |

No se dispone de datos de benchmarks ni de comparativas cuantitativas con alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona con el modelo base Krea 2; no es utilizable con otras arquitecturas (Flux, SDXL, etc.).
- El idioma de los prompts está limitado al inglés según la model card.
- No se documentan sesgos del dataset de entrenamiento ni evaluación de sesgos.
- Riesgo de alucinación visual: como todo modelo generativo de imagen, puede producir detalles anatómicos o de texto incorrectos; el LoRA no corrige esto, solo el estilo.
- La licencia `auroral-nostalgia` permite uso comercial de las imágenes, remezcla, fusión y encargos, pero prohíbe la reventa o redistribución no autorizada de los ficheros del modelo. Conviene revisar el texto completo en el enlace del LICENSE.md antes de integrarlo en un producto.
- Los canales oficiales son únicamente Civitai, GitHub y el repo de Hugging Face; descargas desde otros sitios no están verificadas.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del rendimiento real.
- La fecha de creación (2026-12-05) y la versión v1.1 conviven con v1.0; hay que seleccionar explícitamente el fichero y el rank deseados y cargar solo uno.

## Enlaces

- Hugging Face: https://huggingface.co/wangyunf/AURORAL-Nostalgia
- GitHub (documentación, código y verificación): https://github.com/AURORAL793/AURORAL-Nostalgia
- Licencia: https://github.com/AURORAL793/AURORAL-Nostalgia/blob/main/LICENSE.md
- Civitai: https://civitai.com/models/3001800
- Espejo de descarga: https://hf-mirror.com/wangyunf/AURORAL-Nostalgia
