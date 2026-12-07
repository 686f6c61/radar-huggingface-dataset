# rhinoc/xpixel-flux2

## Resumen

XPixel FLUX.2 es un adaptador LoRA de image-to-image especializado en la conversión de imágenes arbitrarias a pixel art nativo 1x con soporte de sprites RGBA transparentes. Lo desarrolla el usuario rhinoc dentro del ecosistema Xprite y se monta sobre el backbone de difusión FLUX.2-klein-4B de Black Forest Labs, un modelo de 4 mil millones de parámetros con destilación de 4 pasos publicado bajo licencia Apache-2.0. El adaptador resuelve un problema concreto: los pipelines de pixel art convencionales generan imágenes que parecen pixeladas pero no lo son, con antialiasing residual, dithering no deseado o rejillas irregulares; este LoRA fuerza bloques de píxel enteros y paletas limitadas.

Técnicamente es un LoRA de rango 32 sobre 100 capas del transformer, con un peso de aproximadamente 92 MB, entrenado sobre el backbone base y aplicable en zero-shot al backbone destilado a 4 pasos con una escala de 1,15. El repositorio incluye además una caché de prompts pre-codificados de 128 tokens que permite prescindir del text encoder (ahorro de unos 8 GB de VRAM), un decodificador ligero congelado de 4,5 millones de parámetros para supervisión durante el entrenamiento y pesos MLX cuantizados a 4 bits para Apple Silicon.

Su relevancia actual radica en la eficiencia: con 4 pasos de inferencia y CFG 1.0, produce sprites de 32 o 64 píxeles en menos de dos segundos en una RTX 3090 y en torno a 20 segundos en un Mac mini M4 de 16 GB. Está orientado a pipelines de generación de assets para videojuegos, no a generación de texto ni a tareas de razonamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer de difusión (FLUX.2-klein-4B, DiT) |
| Parámetros totales | No disponible para el LoRA; backbone base de 4B (aproximado por el nombre del modelo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens de prompt (caché pre-codificada incluida) |
| Tipos de cuantización | bf16 (CUDA), 4-bit MLX con group_size=64 (Apple Silicon) |
| Idiomas soportados | No disponible (modelo de imagen; los prompts de la model card están en inglés) |
| Licencia | CC BY-SA 4.0 para los pesos entrenados; Apache-2.0 para el modelo base y el código |
| Formato de pesos | safetensors (LoRA estándar y MLX 4-bit), .pt (caché de prompts y decodificador) |
| Rango del LoRA | 32, sobre 100 capas del transformer |
| Escala recomendada del LoRA | 1,15 |
| Pasos de inferencia | 4 |
| CFG | 1,0 |
| Tamaño del repositorio | 2,5 GB |
| Pipeline | image-to-image |

## Arquitectura y entrenamiento

El adaptador se construye sobre FLUX.2-klein-4B, un transformer de difusión (DiT) de 4 mil millones de parámetros destilado para funcionar en 4 pasos de muestreo con CFG 1.0. El LoRA aplica actualizaciones de bajo rango (rank=32) sobre 100 capas del transformer, lo que da un fichero de unos 92 MB. Se entrenó sobre el backbone base (FLUX.2-klein-base-4B) y se monta en zero-shot sobre el backbone destilado, un detalle que la model card destaca explícitamente y que explica la escala de 1,15 en lugar de 1,0.

El repositorio incorpora tres componentes auxiliares. Primero, `prompt_cache_128.pt` (~56 MB), que contiene 128 tokens de prompts discretos pre-codificados cubriendo 30 combinaciones de control, lo que permite operar sin text encoder y ahorrar aproximadamente 8 GB de VRAM. Segundo, `pixel_decoder_v1_1.pt` (~18 MB), un decodificador congelado de tipo Flux2PixelDecoder con unos 4,5 millones de parámetros que sirve de supervisión ligera durante el entrenamiento con poca VRAM. Tercero, pesos MLX pre-fusionados y cuantizados a 4 bits (~2,0 GiB) para carga en menos de un segundo en equipos de 16 GB.

El flujo de inferencia impone una restricción geométrica clave: la resolución de salida debe ser múltiplo exacto de 8 respecto a la rejilla de píxeles objetivo (512×512 para un sprite de 64×64, 256×256 para uno de 32×32), y de 16 para iconos de 16 a 24 píxeles. La extracción de píxeles 1x estrictos se realiza mediante un método propio denominado Exact Lattice Medoid. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; el dataset interno de entrenamiento no se redistribuye.

## Capacidades

- Conversión image-to-image de ilustraciones, fotografías o renders a pixel art nativo 1x con bloques de píxel enteros.
- Generación de sprites con canal alfa (RGBA transparente) mediante lectura side-by-side y recorte centrado con Medoid.
- Control del grosor y estilo de contorno: sin contorno (lineless), contorno fino de 1 píxel o contorno oscuro continuo, mediante variantes de prompt.
- Preservación estricta de colores, brillo, contraste, iluminación y fondo de la imagen original.
- Producción de paletas limitadas y planas, sin dithering ni antialiasing, con bordes nítidos.
- Soporte de múltiples tamaños objetivo: 16, 24, 32 y 64 píxeles de rejilla.
- Integración con Diffusers, ComfyUI (nodo estándar Load LoRA) y la CLI propia `xpixel`.
- Backend MLX 4-bit para Apple Silicon y backend CUDA/CPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un modelo de imagen.

## Casos de uso

- Generación de assets para videojuegos indie: convertir concept art o bocetos en sprites de 32 o 64 píxeles listos para integrar en motores 2D, con resolución de salida fijada a múltiplos de 8 para garantizar la rejilla exacta.
- Creación de hojas de sprites con transparencia: el modo RGBA side-by-side produce sprites con canal alfa directamente utilizables en Unity, Godot o GameMaker sin recorte manual posterior.
- Prototipado rápido de estilos visuales: un equipo de arte puede iterar variantes de un personaje con contornos finos, gruesos o lineless en segundos sobre una RTX 3090, comparando opciones antes de producir el asset final.
- Conversión por lotes de iconografía de interfaz: con la caché de prompts de 128 tokens y sin text encoder, se pueden procesar lotes de iconos de 16 a 24 píxeles con un consumo de VRAM reducido en torno a 10 GB en CUDA.
- Desarrollo en portátiles Apple Silicon: el backend MLX 4-bit permite generar sprites de 32 píxeles en unos 3,4 segundos en un Mac mini M4 de 16 GB, lo que habilita flujos de trabajo locales sin GPU dedicada.
- Restauración y modernización de arte pixelado existente: al preservar colores y fondo originales, sirve para reescalar o reinterpretar sprites antiguos manteniendo la identidad cromática.
- Integración en pipelines de CI/CD de estudio: la CLI `xpixel` y la compatibilidad con Diffusers permiten automatizar la generación de variantes de assets en scripts de build.

## Benchmarks y rendimiento

La model card publica mediciones de rendimiento de inferencia, no de calidad subjetiva. Se reproducen a continuación.

| Hardware | Precisión | Memoria pico | 32px RGB | 64px RGB | 64px transparente (SBS) | Pureza de rejilla |
|---|---|---:|---:|---:|---:|---|
| RTX 3090 24 GB | CUDA bf16 | ~10,1 GB | 0,30 s | 1,00 s | 1,73 s | 99,0 %–100 % |
| Mac mini M4 16 GB | MLX 4-bit | ~3,3–3,8 GB | 3,43 s | 19,1 s (DiT 15,2 s) | DiT 26,7 s | 98,8 %–100 % |

No se han publicado resultados de benchmarks de calidad (FID, CLIP score, evaluaciones humanas) en la información disponible.

## Requisitos de hardware

- VRAM estimada en CUDA bf16: aproximadamente 10,1 GB de pico según la medición del autor en RTX 3090.
- VRAM estimada en MLX 4-bit: aproximadamente 3,3 a 3,8 GB de pico en Mac mini M4 de 16 GB.
- GPU recomendadas: RTX 3090 (medida oficialmente); cualquier GPU con al menos 12 GB de VRAM debería cubrir el modo bf16, aunque no se confirma en la información disponible.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más para bf16; en Apple Silicon de 16 GB con el backend MLX 4-bit.
- Opciones de despliegue: Diffusers (`Flux2KleinPipeline`), ComfyUI mediante Load LoRA, CLI `xpixel` con backends CUDA/CPU y MLX, y servidor CUDA incluido en el repositorio de GitHub.
- Latencia y throughput: 0,30 s para 32px y 1,00 s para 64px en RTX 3090; 3,43 s y 19,1 s respectivamente en Mac mini M4 con MLX 4-bit.
- Ahorro adicional: el uso de `prompt_cache_128.pt` elimina la necesidad de cargar el text encoder, con un ahorro aproximado de 8 GB de VRAM.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XPixel FLUX.2 (este) | LoRA image-to-image sobre FLUX.2-klein-4B | Backbone 4B; LoRA rank 32 | Prompt de 128 tokens; imagen de entrada | CC BY-SA 4.0 (pesos), Apache-2.0 (base) | Hugging Face y GitHub |
| FLUX.2-klein-4B (base) | Modelo de difusión image-to-image/text-to-image | 4B | No disponible | Apache-2.0 | Hugging Face |
| LoRA de pixel art genéricos para SDXL o FLUX.1 | LoRA sobre modelos de difusión | Variable según backbone | Variable | Variable según autor | Hugging Face y Civitai |

No se dispone en la información proporcionada de datos comparativos de calidad ni de benchmarks frente a otros LoRA de pixel art, por lo que la comparación se limita a aspectos de licencia, tamaño y disponibilidad.

## Limitaciones y advertencias

- Modelo exclusivamente de imagen: no genera texto, no razona y no soporta tool calling ni agentes.
- Restricción geométrica estricta: la resolución de salida debe ser múltiplo exacto de 8 (o de 16 para iconos pequeños) respecto a la rejilla objetivo; ignorarla degrada la pureza de la rejilla.
- La escala de LoRA recomendada es 1,15, no 1,0; usarla con el backbone destilado a otra escala puede alterar el resultado.
- El prompt está pensado en inglés y la model card no declara idiomas soportados; no hay evidencia de que funcione igual de bien con prompts en castellano.
- Riesgo de alucinación visual: al ser un modelo generativo, puede introducir detalles no presentes en la imagen de entrada pese a la instrucción de preservar colores y fondo.
- Sesgos: no se documentan sesgos específicos en la información disponible; al heredar el backbone FLUX.2, podría reproducir sesgos del dataset de entrenamiento original, no especificado.
- Licencia CC BY-SA 4.0 en los pesos: el uso comercial es posible bajo condiciones de share-alike; las imágenes generadas son del usuario según la model card.
- El dataset interno de entrenamiento no se redistribuye, lo que limita la reproducibilidad completa del entrenamiento.
- El repositorio tiene muy poca tracción (0 descargas, 1 like en el momento de la consulta) y fue creado en diciembre de 2026; no hay validación externa independiente.
- La pureza de rejilla medida es del 98,8 % al 100 %, no del 100 % garantizado, por lo que pueden aparecer artefactos puntuales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rhinoc/xpixel-flux2
- Repositorio GitHub (código, CLI, servidor CUDA, backend MLX y scripts de entrenamiento): https://github.com/rhinoc/xpixel-flux2
- Ecosistema Xprite: https://xprite.cc
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Modelo base alternativo: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
