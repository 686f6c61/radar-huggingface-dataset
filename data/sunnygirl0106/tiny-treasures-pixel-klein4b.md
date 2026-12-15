# sunnygirl0106/tiny-treasures-pixel-klein4b

## Resumen

Tiny Treasures Pixel es un LoRA de estilo para generación de texto a imagen, desarrollado por el usuario sunnygirl0106 y publicado bajo licencia Apache 2.0. Se trata de un adaptador de bajo rango (rank 16) entrenado sobre el modelo base black-forest-labs/FLUX.2-klein-base-4B, un modelo de difusión de 4.000 millones de parámetros. Su propósito es transformar objetos cotidianos en versiones de estilo pixel art, achaparradas y redondeadas, con una estética kawaii de coleccionable.

El adaptador se activa mediante la palabra clave `tinytreasure` y está pensado para generar sprites o stickers de objetos aislados sobre fondo blanco a resolución de 512 × 512 píxeles. El autor incluye además un script de postprocesado (`pixelize.py`) que ajusta la salida a una rejilla real de 64 × 64 píxeles con una paleta reducida de unos 40 colores, resolviendo la limitación de que un modelo de difusión no puede colocar cada píxel en una rejilla perfecta.

Es relevante porque demuestra un flujo de trabajo reproducible y ligero para crear activos de pixel art coherentes con un LoRA de apenas 46 MB, entrenado en una única GPU de consumo (RTX 4090) con 132 pares imagen-texto. La información disponible sobre el modelo base FLUX.2-klein-base-4B en esta ficha es limitada; los datos de arquitectura y entrenamiento del adaptador son los que el autor documenta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión FLUX.2-klein-base-4B; red transformer con rank 16 / alpha 16, codificador de texto y VAE congelados |
| Parámetros totales | No disponible (el adaptador pesa 46 MB en safetensors; el modelo base tiene 4B según su nombre) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de texto a imagen, no de lenguaje) |
| Tipos de cuantización | No disponible; pesos en bf16 durante el entrenamiento |
| Idiomas soportados | No disponible (las indicaciones son en inglés según los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`tiny-treasures-pixel-klein4b.safetensors`, 46 MB), claves con formato `diffusion_model.*` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rank 16 y alpha 16 aplicado únicamente a los bloques transformer del modelo base FLUX.2-klein-base-4B. El codificador de texto y el VAE permanecen congelados. El entrenamiento se realizó con la herramienta ostris/ai-toolkit (commit 5124595), usando el optimizador AdamW con tasa de aprendizaje constante de 1e-4, tamaño de lote 1 y precisión bf16. Se entrenaron 3000 pasos, aunque el checkpoint publicado es el 2750, seleccionado visualmente entre checkpoints cada 250 pasos.

El conjunto de datos consta de 132 pares imagen-texto de coleccionables generados por IA en 11 temáticas de color, limpiados a pixel art real de 64 × 64 píxeles. Las leyendas siguen el formato `tinytreasure, <contenido>, isolated on a white background`, sin palabras de estilo. El entrenamiento se ejecutó en una RTX 4090 con un pico de unos 17 GB de VRAM y un tiempo aproximado de 0,46 s por paso. No se documenta uso de RLHF ni DPO, al tratarse de un adaptador de difusión.

## Capacidades

- Generación de imágenes de estilo pixel art a partir de texto, con objetos aislados sobre fondo blanco.
- Activación de estilo mediante la palabra clave `tinytreasure` al inicio de la indicación.
- Producción de formas achaparradas y redondeadas ("cute chubby round") cuando se incluye esa descripción en la indicación.
- Generación de sprites de 64 × 64 píxeles reales mediante el script de postprocesado `pixelize.py` (rejilla 64, ~40 colores, escalado nearest-neighbor).
- Aplicación de detalles y decoraciones (lazos, colores pastel) sobre los objetos generados.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio; es un modelo de texto a imagen.

## Casos de uso

- Creación de hojas de stickers y sprites para videojuegos indie: el LoRA genera objetos aislados sobre fondo blanco que, tras pasar por `pixelize.py`, se convierten en sprites de 64 × 64 píxeles listos para motores 2D.
- Diseño de iconos y elementos de interfaz retro: objetos cotidianos (teléfono, hucha, cactus) en estilo pixel art coherente para menús o inventarios de juegos.
- Producción de activos para merchandising digital: el estilo kawaii y de coleccionable encaja en pegatinas, avatares y productos impresos a partir de las imágenes generadas.
- Prototipado rápido de conceptos visuales: generar variaciones de un mismo objeto cambiando color y detalle clave para explorar direcciones de arte antes de encargar ilustración manual.
- Generación de contenido para redes sociales o comunidades de pixel art: series temáticas de objetos con una estética consistente gracias a la palabra clave y al estilo aprendido.
- Automatización de catálogos de coleccionables: lotes de imágenes a 512 × 512 con indicaciones plantilla para poblar una galería o tienda con objetos estilizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador pesa 46 MB; el requisito real viene del modelo base FLUX.2-klein-base-4B (4B parámetros).
- El entrenamiento se realizó en una RTX 4090 con ~17 GB de VRAM de pico y ~0,46 s por paso; la inferencia del modelo base a 512 × 512 con 50 pasos y guidance 4.0 requiere una GPU con VRAM suficiente para un modelo de 4B en bf16 (no se especifica cifra exacta en la información disponible).
- No se documenta compatibilidad con GPU de consumo concretas para inferencia; el autor solo confirma el entrenamiento en RTX 4090.
- Opciones de despliegue: el autor indica que solo se probó con FLUX.2 [klein] base 4B dentro de ai-toolkit; diffusers y ComfyUI no fueron probados. Los pesos usan el formato de claves `diffusion_model.*`.
- Latencia y throughput de inferencia: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (LoRA de pixel art sobre FLUX.2-klein) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Los objetos con silueta muy fija (por ejemplo, un violín) apenas ganan la forma achaparrada; principalmente adquieren el estilo pixel y decoraciones.
- Solo se probó con FLUX.2 [klein] base 4B dentro de ai-toolkit a 50 pasos; el modelo destilado de 4 pasos, diffusers y ComfyUI no fueron probados.
- Entrenado únicamente a 512 px; resoluciones mayores pueden debilitar el estilo.
- La palabra clave `tinytreasure` es necesaria para activar el estilo; sin ella el modelo base se comporta con normalidad.
- Un modelo de difusión no coloca cada píxel en una rejilla perfecta; para pixel art real se recomienda el postprocesado con `pixelize.py`.
- El conjunto de entrenamiento es pequeño (132 pares) y generado por IA, lo que puede limitar la diversidad de objetos y detalles.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base FLUX.2-klein-base-4B, no detalladas en la información disponible.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas específicas; las indicaciones de ejemplo están en inglés.

## Enlaces

- Hugging Face: https://huggingface.co/sunnygirl0106/tiny-treasures-pixel-klein4b
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Herramienta de entrenamiento: https://github.com/ostris/ai-toolkit
