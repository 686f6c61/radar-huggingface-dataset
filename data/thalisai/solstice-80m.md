# ThalisAI/solstice-80m

## Resumen

Solstice 62M 1.0 (edición Navidad) es un modelo de difusión texto-a-imagen desarrollado por ThalisAI, especializado en la generación de sprites de pixel art RGBA de 32×32 píxeles con transparencia binaria nativa. A diferencia de los modelos de difusión generalistas que generan imágenes grandes y luego requieren reescalado y eliminación de fondo, Solstice dibuja el sprite directamente a su tamaño final, lo que elimina artefactos de post-procesado en pipelines de videojuegos.

El modelo emplea una arquitectura transformer de flujo rectificado (rectified flow) con unos 61,8 millones de parámetros en sus variantes Turbo y Guidance (61,6M en el modelo profesor). Su ventana de contexto y sus capacidades multilingües no están documentadas en la información disponible. Se distribuye en safetensors y ONNX bajo licencia Apache 2.0, e incluye scripts de entrenamiento, destilación y exportación.

Su relevancia actual radica en la combinación de tamaño reducido (1,0-1,4 GB de VRAM junto al codificador de texto Solstice Prism 60M), velocidad (0,49 s por sprite con ONNX; hasta ~4.900 sprites/s con el motor Flare en GPU Blackwell) y ecosistema de despliegue (WebGPU en navegador, ComfyUI, Python). La ficha del repositorio figura como `ThalisAI/solstice-80m`, aunque la model card se refiere internamente a Solstice 62M 1.0; se documentan ambos datos tal como aparecen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión con rectified flow |
| Parámetros totales | 61,8M (Turbo y Guidance); 61,6M (profesor) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (se menciona una copia FP8 del codificador de texto T5Gemma, no del modelo) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y ONNX |

## Arquitectura y entrenamiento

Solstice 62M es un modelo de difusión basado en transformer con formulación de flujo rectificado (rectified flow), entrenado específicamente para generar sprites de pixel art de 32×32 píxeles en formato RGBA con canal alfa binario. El modelo se entrena a partir de un modelo profesor (61,6M parámetros) y se destila en variantes estudiante: Turbo 20 pasos, Turbo 2 pasos y Guidance. La arquitectura es deliberadamente compacta, lo que permite inferencia en navegador mediante WebGPU y en GPU de consumo.

Según la model card, el entrenamiento utiliza leyendas detalladas y también nombres cortos ("a red potion", "corgi"), de modo que ambos tipos de prompt funcionan, y las palabras de vista y orientación dirigen el sprite generado. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. Se mencionan scripts de entrenamiento, destilación y exportación incluidos en el repositorio, y la posibilidad de entrenar LoRAs propios en unos dos minutos con `--compile` en una GPU rápida o en una tarjeta de 4 GB.

## Capacidades

- Generación de texto a imagen: sprites de pixel art de 32×32 píxeles RGBA con transparencia binaria, sin reescalado ni eliminación de fondo.
- Acepta prompts cortos ("corgi", "a red potion") y prompts detallados con orientación y vista ("orange cat wearing black sunglasses, sitting, front view, facing the viewer").
- Control de orientación y vista mediante palabras clave en el prompt.
- Generación por lotes (`--batch`, `--prompts-file`) para múltiples semillas y prompts en una sola ejecución.
- Inicialización desde imagen (`--init-image`) para conversión de imagen/doodle a sprite.
- Bloqueo de paleta (`--palette pico8` como ejemplo documentado).
- Soporte de LoRAs: estilos, materiales, personajes, herramientas (Doodle, Portrait, Tileset) y sliders.
- Generación de tilesets y redibujados con Sieve.
- Modos rápidos: Turbo 20 pasos, Turbo 2 pasos y variante Guidance.
- Ejecución en navegador con WebGPU, en ComfyUI mediante Pixel Art Nodes, desde Python o como ONNX.
- No se documentan capacidades de visión, audio, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Generación de assets para videojuegos indie: el modelo dibuja sprites de 32×32 RGBA a su tamaño final con transparencia binaria, de modo que los assets se pueden importar directamente en un motor sin retoques manuales. Es adecuado por su velocidad (0,49 s por sprite) y por el bloqueo de paleta para mantener coherencia con la paleta del juego.
- Prototipado rápido de conceptos visuales: con un prompt corto y una ejecución por lotes se pueden generar decenas de variantes de un personaje u objeto en segundos, lo que acelera la iteración de diseño.
- Producción en masa de sprites en pipelines automatizados: la variante Turbo 2 pasos y el motor Flare (medido en beta con la misma arquitectura, ~4.900 sprites/s en Blackwell) permiten generar catálogos completos de sprites en lotes de 64.
- Creación de tilesets: la model card documenta capacidad de tilesets, útil para generar conjuntos de baldosas coherentes para mapas 2D.
- Generación de animaciones como bucles idle, ciclos de caminar y turnarounds: la model card indica que el recetario de técnicas cubre "sliders, idle loops, walk cycles, turnarounds", por lo que se pueden generar secuencias de animación por variación controlada.
- Integración en ComfyUI para artistas: los Pixel Art Nodes permiten usar el modelo dentro de un flujo de trabajo visual, con LoRAs y tilesets, y descargan los archivos en el primer uso.
- Conversión de bocetos a sprites: mediante `--init-image` se puede partir de una imagen o doodle y obtener un sprite de pixel art con transparencia binaria.
- Personalización de estilo con LoRAs: estilos y materiales específicos, personajes propios o herramientas de retrato, entrenables en minutos.
- Experimentación docente o de investigación en difusión: al ser Apache 2.0 e incluir scripts de entrenamiento, destilación y exportación, sirve para estudiar destilación de modelos pequeños de difusión y despliegue en navegador con WebGPU.

## Benchmarks y rendimiento

La model card no proporciona cifras de benchmarks estándar (MMLU, FID, CLIP score, etc.). Sí documenta una evaluación cualitativa: en una prueba ciega con 144 pares de sprites, tres de los cuatro modelos de visión frontera prefirieron la versión 1.0 frente a la beta, con un 58% de los veredictos no empatados. También indica mejoras de forma, sombreado e iluminación respecto a la beta.

Datos de velocidad documentados:

| Configuración | Rendimiento |
|---|---|
| Turbo 20 pasos, ONNX, 1 GPU | 0,49 s por sprite |
| PyTorch con `--cuda-graph`, lotes de 64 | ~49 sprites/s |
| Turbo 2 pasos (borrador) | 0,047 s por sprite |
| Motor Flare, GPU Blackwell de centro de datos | ~4.900 sprites/s (solo sampler, medido en beta de la misma arquitectura) |

No se han publicado resultados de benchmarks en la información disponible más allá de los datos de evaluación y velocidad anteriores.

## Requisitos de hardware

- VRAM estimada: 1,0-1,4 GB de GPU con el codificador de texto Solstice Prism 60M; unos 6 GB si se usa T5Gemma-2b (codificador de entrenamiento, gated) o 2,6 GB con la copia FP8 sin acceso restringido de T5Gemma.
- GPU recomendadas: no se documentan modelos concretos de GPU para inferencia general; sí se cita una GPU Blackwell de centro de datos para el rendimiento máximo con el motor Flare.
- Cabe en GPU de consumo: por debajo de 2 GB de VRAM, la configuración con Prism 60M es apta para tarjetas de consumo. El entrenamiento de LoRAs se ha documentado en una tarjeta de 4 GB.
- Opciones de despliegue: ONNX Runtime, PyTorch, WebGPU en navegador (Space oficial), ComfyUI con Pixel Art Nodes, Python (`generate.py`) y el motor Flare. También se soporta inferencia en CPU (`device="cpu"`).
- Latencia y throughput: 0,49 s por sprite (Turbo 20 pasos, ONNX, una GPU); 0,047 s por sprite (Turbo 2 pasos); ~49 sprites/s en lotes de 64 con PyTorch y `--cuda-graph`; ~4.900 sprites/s solo sampler con Flare en Blackwell (beta).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de generación de sprites de pixel art en la documentación proporcionada. No disponible.

## Limitaciones y advertencias

- La model card incluye una sección de "Known limitations", pero su contenido no se incluye en la información disponible; conviene consultarla antes de poner el modelo en producción.
- El modelo está especializado en sprites de 32×32 píxeles; no es un modelo de difusión generalista para imágenes de alta resolución.
- El repositorio se identifica como `ThalisAI/solstice-80m` (28,9 GB), mientras que la model card describe "Solstice 62M 1.0" con 61,8M parámetros. Hay una discrepancia nominal entre el ID del repositorio y el modelo documentado que debe verificarse antes de integrarlo.
- Los datos de velocidad máxima (~4.900 sprites/s con Flare) proceden de una versión beta de la misma arquitectura y miden solo el sampler, no el pipeline completo.
- No se documentan capacidades multilingües: los ejemplos de prompts están en inglés y no consta soporte para otros idiomas.
- Riesgo de sesgo y de alucinación: no se documenta ninguna evaluación específica en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificaciones y redistribución con atribución. El codificador T5Gemma-2b original requiere acceso (gated) en Hugging Face; se ofrece una copia FP8 sin esa restricción.
- Los LoRAs referenciados en la model card corresponden a otros repositorios del autor y pueden tener sus propias condiciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ThalisAI/solstice-80m
- Space WebGPU: https://huggingface.co/spaces/ThalisAI/solstice-62m-webgpu
- Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Todos los LoRAs de Solstice: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Solstice Prompt Library: https://thalismind.github.io/solstice-prompt-library/
- Motor Flare: https://github.com/thalismind/solstice-62m-flare
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Repositorio del modelo base (referencia en la model card): https://huggingface.co/ThalisAI/solstice-62m-pixel-art
