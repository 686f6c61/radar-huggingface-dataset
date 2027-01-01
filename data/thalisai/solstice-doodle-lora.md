# ThalisAI/solstice-doodle-lora

## Resumen

Solstice Doodle LoRA es un adaptador LoRA de rango 16 (2,5 millones de parámetros) desarrollado por ThalisAI para el modelo de difusión de imágenes Solstice 62M en su versión 1.0 (release d62-1224). Su función es convertir bocetos y dibujos toscos (pluma, rotulador, cera o recortes aproximados de fotografías) en sprites pixel art de 32×32 listos para su uso en videojuegos, manteniendo la forma, la pose y los colores principales del dibujo original.

El adaptador se integra en el pipeline image-to-image de Solstice 62M y no requiere palabra de activación: el prompt textual solo describe el sujeto representado. Es relevante para equipos de desarrollo de videojuegos indie y artistas que necesitan generar assets coherentes a partir de esquemas rápidos, con un coste de cómputo bajo (el modelo base tiene 62 millones de parámetros) y licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La versión publicada corresponde a d62-1224 (2026-12-27), y existen archivos heredados en `d62-1211/` para la versión beta del modelo base. El repositorio incluye pesos en dos precisiones: fp32 (`doodle.safetensors`) y bf16 (`doodle.bf16.safetensors`).

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusión de imágenes Solstice 62M |
| Parámetros totales | 2,5 millones (rango 16) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantización | fp32 y bf16 |
| Idiomas soportados | No disponible (la entrada es imagen y prompt textual; el modelo base no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con 2,5 millones de parámetros que se inyecta sobre Solstice 62M versión 1.0 (d62-1224), un modelo de difusión de imágenes de 62 millones de parámetros. El pipeline es image-to-image: parte de una imagen de inicialización (`--init-image`) y aplica un proceso de difusión parcial controlado por el parámetro `strength`, con atención guiada por prompt textual a través del codificador de texto Solstice Prism 60M (opcionalmente, `prism-60m`). El model card indica que `generate.py` adopta 21 de los 30 pasos Heun del modelo profesor con `strength 0.7`.

No se han publicado detalles sobre el dataset de entrenamiento, el número de pasos de optimización, la composición del corpus ni si se emplearon técnicas de RLHF o DPO (no aplican a un LoRA de difusión clásico). La información técnica disponible se limita a las recomendaciones de uso: fuerza de LoRA 0.6 en el pipeline estándar, `strength 0.7` de image-to-image, `guidance 4`, y `strength 0.85` junto con `--reference-image` y `--reference-until 0.2` para line art sin colorear. En modelos Turbo (estudiantes destilados con guía), el model card recomienda subir el `strength` de image-to-image en aproximadamente 0.15, es decir, hasta 0.85 manteniendo LoRA en 0.6.

Un dato publicado sobre regularización: sin imagen de entrada y a fuerza 1.0, el LoRA eleva la pérdida del modelo base en sprites ordinarios de retención generados por el propio base en un 7,0% (por debajo del umbral del 10% que se marca el autor). Por esa razón el model card recomienda cargarlo solo cuando la entrada sea un doodle.

## Capacidades

- Conversión de bocetos a sprites pixel art de 32×32 a partir de dibujos a mano alzada (bolígrafo, rotulador, cera) o recortes aproximados de fotografías.
- Preservación de forma, pose y colores principales del dibujo original, con fuerza de LoRA 0.6 y `strength 0.7`.
- Limpieza de trazos: elimina píxeles sueltos y ruido en dibujos sucios (según el model card, reduce el ruido y el desorden frente al base solo).
- Acepta recortes de imágenes reales, que se reducen a 28 celdas en su lado mayor si exceden 32×32, o se usan píxel a píxel si son de 32×32.
- Guiado por prompt textual corto que describe sujeto y colores; el prompt prevalece cuando discrepa del dibujo.
- Soporte de composición en bf16 para reducir a la mitad el tamaño de los pesos.
- Integración con ComfyUI mediante el nodo LoRA del paquete Pixel Art Nodes, que incluye un workflow de ejemplo "doodle to sprite".
- No requiere palabra de activación (trigger word).

## Casos de uso

- Generación rápida de sprites para prototipos de videojuegos: el equipo de arte o diseño dibuja un esquema de 32×32 (o menor) y lo pasa por image-to-image con `--strength 0.7` y LoRA 0.6 para obtener un sprite coloreado y limpio, sin salir del flujo de trabajo de pixel art. La ventana de contexto no aplica; el cuello de botella es el tamaño 32×32.
- Iteración de personajes y enemigos: a partir de un mismo boceto base se pueden variar colores y detalles editando el prompt ("tiger with black stripes", "red mushroom with white spots") y regenerando con el LoRA activo, manteniendo consistencia de silueta entre variantes.
- Conversión de assets externos a estilo pixel art: recortes de fotografías de animales, objetos o monedas se reducen a 28 celdas en su lado mayor y se convierten en sprites coherentes con la estética del juego.
- Integración en pipelines de arte automatizado para juegos web o prototipos: al ser un LoRA de 2,5 millones de parámetros sobre un modelo base de 62 millones, cabe en GPU de consumo (RTX 4090, RTX 3060 o superiores) y se puede ejecutar en lotes desde scripts de CI para generar variantes de sprites a partir de un banco de doodles.
- Limpieza y coloreado de line art: con `--strength 0.85` y `--reference-image`/`--reference-until 0.2`, el LoRA toma bocetos sin colorear y los rellena con los colores indicados en el prompt, útil para convertir bocetos en blanco y negro en sprites finales.
- Workflows en ComfyUI para artistas: con el paquete Pixel Art Nodes se puede montar un pipeline visual donde se arrastra un doodle y se obtiene el sprite, con control directo de fuerza de LoRA y de image-to-image.
- Generación de iconos y elementos de interfaz de 32×32 a partir de trazos rápidos en herramientas de dibujo o tablet, con menor coste que un pipeline basado en modelos de difusión de miles de millones de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El model card solo aporta métricas de regresión internas: con input vacío y fuerza 1.0, la pérdida del base sobre sprites ordinarios de retención sube un 7,0% (umbral interno del autor: 10%), y menos a fuerza 0.6.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base tiene 62 millones de parámetros y el LoRA 2,5 millones. Con pesos en fp32 el base ocupa del orden de 250 MB y con bf16 unos 125 MB, más el codificador de texto (Solstice Prism 60M, 60 millones de parámetros) y las activaciones de difusión a 32×32, que son mínimas.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM debería poder ejecutar el pipeline; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, por el tamaño reducido del modelo base (62M) y de la resolución de salida (32×32).
- Opciones de despliegue: `generate.py` del release de Solstice 62M, integración en ComfyUI mediante Pixel Art Nodes; no se mencionan vLLM, llama.cpp ni TGI (no son aplicables a un pipeline de difusión de imágenes de este tipo).
- Latencia y throughput estimados: no disponibles. El model card indica 21 pasos Heun de los 30 con `strength 0.7`, y `guidance 4`, pero no reporta tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| Solstice Doodle LoRA (este) | 2,5M (LoRA rango 16) sobre base de 62M | Salida 32×32; image-to-image | Apache 2.0 | Hugging Face (ThalisAI/solstice-doodle-lora) |
| Solstice 62M 1.0 (base) | 62M | Sin LoRA; image-to-image y texto a imagen | Apache 2.0 (según repo de base) | Hugging Face (ThalisAI/solstice-62m-pixel-art) |
| Otros LoRA para Solstice 62M | Variable (no disponible) | Mismo pipeline | Apache 2.0 (según LoRA Atlas) | Hugging Face y LoRA Atlas |
| Alternativas de difusión de propósito general | Miles de millones (p. ej. modelos SDXL/LDM) | Resolución mayor | Variable | No disponible en la información proporcionada |

No se dispone de datos comparativos de rendimiento (PSNR, FID, etc.) entre estas alternativas en la información disponible. La comparativa con alternativas de propósito general no es directa por diferencias de tamaño (dos a tres órdenes de magnitud) y de resolución objetivo.

## Limitaciones y advertencias

- El LoRA está entrenado específicamente para el release 1.0 (d62-1224) de Solstice 62M; los archivos de `d62-1211/` son para la versión beta y no son intercambiables.
- Fuerza de LoRA recomendada 0.6: a fuerza 1.0 oscurece y desatura dibujos planos y "lava" imágenes.
- Los palos (stick figures) salen como maniquíes marrones simples; hay que describir la ropa en el prompt para obtener resultados específicos.
- Los detalles pequeños y múltiples colores en un mismo objeto se simplifican a un color principal; las partes finas pueden desaparecer o encogerse (el model card cita como ejemplo un sol sonriente que pierde casi todos sus rayos).
- Puede añadir elementos no pedidos (por ejemplo, una flor en la cabeza de un cachorro de tigre).
- El dibujo de entrada debe tener fondo transparente: es necesario quitar el fondo blanco del papel o usar un eliminador de fondo; una imagen con fondo se convierte en un rectángulo relleno.
- No está indicado para sellos ni impresiones escaneadas; requieren otra receta.
- Deriva en prompts ajenos: sin imagen de entrada y con fuerza 1.0, puede reconfigurar sujetos (una torre puede convertirse en una aguja). Cargarlo solo cuando el input sea un doodle.
- En modelos Turbo (estudiantes destilados con guía), mantener LoRA 0.6 y subir el `strength` de image-to-image unos 0.15 (hasta 0.85).
- Para line art sin colorear, el resultado a 0.7 queda pálido; hay que usar `strength 0.85` con `--reference-image` y `--reference-until 0.2`.
- El repositorio figura con tamaño 0.0 GB y 0 descargas/0 likes en el momento de la consulta; el autor indica que los pesos existen (fp32 y bf16).
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con las obligaciones habituales (incluir aviso de licencia y cambios). No se han declarado restricciones adicionales.
- No se han declarado sesgos ni riesgos específicos de alucinación aparte de los derivados de la generación difusiva; no hay datos al respecto en la información disponible.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ThalisAI/solstice-doodle-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=doodle
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Autor en GitHub: https://github.com/thalismind
- Nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Todos los LoRA del base: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Licencia: https://huggingface.co/ThalisAI/solstice-doodle-lora/blob/main/LICENSE
