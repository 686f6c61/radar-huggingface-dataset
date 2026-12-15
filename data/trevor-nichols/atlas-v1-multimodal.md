# trevor-nichols/atlas-v1-multimodal

## Resumen

Atlas v1 Multimodal es un modelo generativo de sprites en pixel art de 16×16 píxeles con canal alfa nativo, desarrollado por trevor-nichols. Se trata de un diffusion transformer de flujo rectificado (rectified-flow) de 316 millones de parámetros que genera sprites transparentes a partir de una imagen de referencia, un prompt corto en inglés o ambos. El modelo aprende directamente el canal de transparencia, lo que evita post-procesado de segmentación y permite obtener RGBA nativo en la salida.

El modelo se entrenó desde cero sobre el dataset público Pixel Art Atlas de Angais (1,4 millones de sprites), con un currículo de 225.000 pasos que incluye una fase de especialización textual y una fase multimodal con pares sintéticos generados mediante modelos de imagen de terceros. Está pensado para flujos de trabajo de creación de videojuegos y assets 2D, donde la generación de sprites coherentes y con transparencia es un cuello de botella habitual.

Su relevancia actual radica en que cubre una tarea muy específica (sprite 16×16 RGBA) con un modelo pequeño (316M) y licencia Apache 2.0, lo que permite ejecución local en hardware modesto y uso comercial sin restricciones de licencia del generador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer de flujo rectificado (single-stream), 24 bloques, ancho 768, 12 cabezas |
| Parametros totales | 316.339.696 (generador; metadatos del Hub: 316.340.080) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; no hay ventana de contexto textual) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32 Safetensors) |
| Idiomas soportados | Inglés (prompts) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (FP32), con configuración y checksums SHA-256 |

## Arquitectura y entrenamiento

El generador es un diffusion transformer de flujo rectificado de una sola corriente con 24 bloques, dimensión 768 y 12 cabezas de atención. Aprende el campo de velocidad de flujo rectificado sobre parches de 2×2 píxeles de imágenes RGBA de 16×16, prediciendo el canal alfa directamente. El codificador de texto es Voyage 4 Nano (MongoDB), que se mantiene congelado durante todo el entrenamiento. Los pesos publicados son únicamente del generador en inferencia, en FP32 Safetensors.

El entrenamiento se realizó desde cero en dos fases. La primera fase cubrió 200.000 pasos con batch de 64 y un 10% de caption dropout, con 1.127.509 sprites elegibles vistos con sus captions a lo largo de 12,8 millones de muestras. La segunda fase, de continuación multimodal, añadió 25.000 pasos con una mezcla de 40% texto, 35% imagen, 20% combinado y 5% incondicional, sobre 1.600.000 ejemplos y 960.026 sprites distintos. Para los pares imagen-texto se curaron 1.050.109 pares sintéticos elegibles, de los que 709.415 pares distintos alimentaron las 880.000 muestras con imagen; las referencias provinieron de FLUX 3.1 Image (707.468 distintas) y GPT Image 2.6 Sunburst (1.947 distintas), manteniendo siempre el sprite original como objetivo.

## Capacidades

- Generación de sprites 16×16 RGBA con transparencia nativa (canal alfa predicho directamente).
- Generación texto-a-imagen: a partir de un prompt corto en inglés.
- Generación imagen-a-imagen: a partir de una imagen de referencia.
- Generación combinada: prompt + imagen de referencia, donde el texto puede aportar color o detalle ausente.
- Acepta imágenes de entrada de distintos estilos (foto, cartoon, render, ilustración) y las convierte en sprite.
- Control de guiado (CFG) configurable: guiado 2 para imagen de referencia, guiado 3 para prompt solo.
- Muestreo con 30 pasos Euler por defecto; variaciones incrementando la semilla.
- Opción `fit=True` para encuadrar un recorte (cutout).
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades de audio o visión general.

## Casos de uso

- Generación de assets para videojuegos 2D: el modelo produce sprites 16×16 con transparencia lista para importar en motores como Godot o Unity, eliminando el paso de recorte manual de fondo.
- Conversión de ilustraciones o fotos a sprite: a partir de una imagen de referencia (foto, render, cartoon), el modelo la reencuadra y simplifica a un sprite RGBA coherente con el estilo pixel art.
- Prototipado rápido de personajes y objetos: con un prompt corto en inglés se obtienen variantes de un sprite (por ejemplo, cambiar el color de una poción) incrementando la semilla.
- Creación de packs de iconos e inventario: generación por lotes de ítems (pociones, armas, cofres) con transparencia nativa y consistencia de tamaño 16×16.
- Edición dirigida por texto sobre una referencia: combinar imagen de referencia y prompt permite añadir detalles ausentes (una hoja, un color concreto) manteniendo la silueta del sprite original.
- Integración en pipelines de CI/CD de contenido: al ser un modelo de 316M en FP32 y con inferencia local vía el paquete `atlas_sprites`, se puede automatizar la generación de sprites en un pipeline de build de un juego.
- Generación de sprites para prototipos de interfaz o documentación: assets pequeños y transparentes para mockups, iconos de HUD o guías de estilo.

## Benchmarks y rendimiento

Evaluación protegida publicada en la model card (una muestra por caso, 30 pasos, guiado 3 para texto y 2 con referencia):

| Entrada | Casos | Closest of 20 | Mask IoU | Reconocible en revisión enmascarada |
|---|---:|---:|---:|---:|
| Texto | 4.604 | 76,2% | 0,796 | 82/100 |
| Imagen | 504 | 88,3% | 0,801 | 54/58 |
| Imagen y texto | 504 | 91,7% | 0,816 | 56/58 |

El score "closest of 20" ordena el sprite original entre 20 sprites de la misma categoría usando color y forma. El Mask IoU mide el solapamiento de silueta con alfa 128. La fracción de reconocimiento proviene de una muestra estratificada más pequeña revisada por un evaluador de IA con etiquetas ocultas, por lo que aplica solo a esa muestra.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 316M parámetros en FP32 los pesos ocupan aproximadamente 1,3 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no se especifican modelos concretos; la guía de instalación del repositorio cubre CPU, Apple Silicon MPS, CUDA y uso offline.
- Cabe en GPU de consumo: sí, dado el tamaño del modelo (316M parámetros, repo de 1,3 GB).
- Opciones de despliegue: paquete Python `atlas_sprites` del repositorio oficial; también hay un Space de Hugging Face (Sprite Studio). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión).
- Latencia y throughput estimados: no disponibles.
- Nota: los píxeles pueden diferir entre dispositivos.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. El modelo está especializado en sprites 16×16 RGBA y no se ofrecen alternativas comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La evaluación de imagen usó vistas sintéticas derivadas de los objetivos y captions coincidentes; los resultados no garantizan generalización a fotos con fondo desordenado ni a peticiones de edición contradictorias.
- En una prueba solo con imagen, el resultado rellenó todo el lienzo (sin transparencia).
- Los sujetos compuestos pueden fusionarse; los puntos de vista, los detalles pequeños y el texto pueden ser poco fiables.
- Las imágenes de entrada opacas requieren eliminar el fondo antes o usar la herramienta de recorte del Studio.
- Los ejemplos de la model card están curados; los prompts, semillas, referencias y PNG nativos están disponibles para reproducción.
- Revisar el arte generado antes de usarlo, incluida la posible semejanza con diseños existentes.
- La dedicación CC0 del dataset de origen cubre los derechos que Angais puede ceder; el codificador Voyage 4 Nano y otras dependencias mantienen sus propios términos.
- Los prompts deben estar en inglés; el modelo solo declara soporte de inglés.
- La licencia Apache 2.0 cubre los pesos y la configuración del generador original; revisar los términos de terceros en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trevor-nichols/atlas-v1-multimodal
- Space Sprite Studio: https://huggingface.co/spaces/trevor-nichols/atlas-sprite-studio
- Repositorio de inferencia: https://github.com/trevor-nichols/atlas-sprites
- Galería: https://github.com/trevor-nichols/atlas-sprites/tree/main/showcase
- Evaluación: https://github.com/trevor-nichols/atlas-sprites/blob/main/docs/benchmarks.md
- Guía de instalación: https://github.com/trevor-nichols/atlas-sprites/blob/main/docs/installation.md
- Arquitectura: https://github.com/trevor-nichols/atlas-sprites/blob/main/docs/architecture.md
- Entrenamiento y preparación de datos: https://github.com/trevor-nichols/atlas-sprites/blob/main/docs/training.md
- Créditos y términos de terceros: https://github.com/trevor-nichols/atlas-sprites/blob/main/THIRD_PARTY.md
- Dataset Pixel Art Atlas: https://huggingface.co/datasets/Angais/pixel-art-atlas-1.4m
- Codificador Voyage 4 Nano: https://huggingface.co/MongoDB/voyage-4-nano
- Especialista textual de 200k: https://huggingface.co/trevor-nichols/atlas-v1-text
