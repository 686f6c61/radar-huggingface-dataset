# ThalisAI/solstice-62m-head16-experimental

## Resumen

Solstice 62M 16 px Head (Experimental) es una cabeza auxiliar de 2,48 millones de parámetros desarrollada por ThalisAI que se acopla al modelo base Solstice 62M (un modelo de difusión de 62 millones de parámetros centrado en pixel art de 32 px) para generar sprites nativos de 16×16 píxeles directamente a partir de texto. El problema que resuelve es la generación de arte pixelado a resolución nativa de 16 px, evitando el reescalado mecánico de sprites de 32 px, que suele perder detalle o producir bordes ambiguos.

La cabeza no redibuja el sprite de 32 px del modelo base: a partir del mismo prompt produce un sprite relacionado (habitualmente el mismo sujeto, colores y vista, pero con diseño propio, y a veces espejado horizontalmente porque se entrenó con mirroring). Se distribuye en formato safetensors (fp32 y bf16) y ONNX, con licencia Apache 2.0, y está etiquetada como experimental (versión experimental-1, 17 de diciembre de 2026). Es relevante ahora porque permite flujos de generación de sprites 16×16 en pipelines de pixel art sin depender de reducción posterior, y porque su arquitectura de "lift to 32 px" reutiliza el modelo congelado de 32 px como maestro de composición.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cabeza auxiliar de difusión (stem 16 px + 4 bloques convolucionales) acoplada al modelo base Solstice 62M de 32 px; predicción de velocidad con muestreo Heun |
| Parámetros totales | 2,48 M (cabeza); modelo base Solstice 62M: 62 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image; el texto se codifica con T5Gemma o PRISM-60M) |
| Tipos de cuantización | fp32 y bf16 para la cabeza; ONNX exportado; no se documentan cuantizaciones int8/int4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32 y bf16), ONNX |

## Arquitectura y entrenamiento

La cabeza opera en cuatro etapas. Primero, "lift to 32 px": la imagen ruidosa de 16 px se convierte en una imagen ruidosa de 32 px compatible con el nivel de ruido del modelo congelado, mediante la fórmula x32 = (nearest-2×(x16) / 2 + t · z) · 2 / (1 + t), con t′ = 2t / (1 + t), donde z es ruido por bloques (ruido iid menos su media 2×2, fijo por sprite). Así el modelo de 32 px ve el ruido con el que fue entrenado en cada paso y aporta composición y seguimiento de prompt. Segundo, un stem de 16 px y cuatro bloques convolucionales alimentan el stem de 32 px del modelo base. Tercero, las últimas características de 32 px vuelven a 16 px, se fusionan con las características propias de la cabeza y pasan por otros cuatro bloques convolucionales. Cuarto, la cabeza predice la media 2×2 de la estimación del modelo de 32 px más su propia corrección y devuelve una velocidad como el modelo base, muestreando desde ruido con el sampler del modelo Regular (Heun, guidance para t ≤ 0,75, self-conditioning).

El entrenamiento se realizó con mirroring (de ahí que algunos sprites salgan espejados) y con el prefijo de prompt `pixel art, 32px, ` añadido automáticamente, igual que en `generate.py`. La salida cruda tiene unos 110 colores por sprite, muchos casi duplicados; la fusión de color por defecto (radio 8 en niveles RGB) los reduce aproximadamente a la mitad sin perder detalle, y se conservan los píxeles individuales. No se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación text-to-image de sprites pixel art nativos de 16×16 píxeles a partir de prompts de texto.
- Salida con transparencia totalmente activada o desactivada por píxel y contorno oscuro cerrado de 1 px.
- Generación de sprites relacionados con el modelo base de 32 px desde el mismo prompt (mismo sujeto, colores y vista habituales, diseño propio).
- Fusión de color configurable (`merge` con radio 8 por defecto, o `none` para colores crudos) y opción de guardar la salida antes de la fusión (`--raw`).
- Opción de generar también el sprite de 32 px desde el mismo ruido inicial (`--save-32`) para comparación.
- Control de semilla, guidance (4,0 por defecto) y pasos Heun (30 por defecto).
- No soporta tool calling, agentes, multi-step reasoning, visión, audio ni modo thinking; es un modelo puramente text-to-image.
- Capacidades multilingües: no disponibles (no se documentan).

## Casos de uso

- Generación de assets para videojuegos indie en resolución nativa 16×16: el modelo produce sprites limpios de objetos, comida, edificios y criaturas (pociones, espadas, cofres, manzanas, donuts, ramen, botellas, autobuses, faros, conejos, slimes, castillos, puestos de mercado) directamente desde un prompt, sin reescalado posterior.
- Creación de iconos y objetos de inventario en pipelines de pixel art: con la fusión de color por defecto (radio 8) se obtienen paletas reducidas de forma automática, adecuadas para hojas de sprites con paleta limitada.
- Prototipado rápido de conceptos visuales: un sprite tarda unos segundos en GPU CUDA una vez cargados los modelos, lo que permite iterar sobre prompts y semillas para explorar diseños antes de encargar arte final.
- Integración en ComfyUI: existe un nodo 16 px Head Sampler en revisión para Pixel Art Nodes; hasta su publicación se usa `sample16.py` como comando único prompt → sprite.
- Comparación de diseños 16 px frente a reducciones mecánicas de 32 px: la opción `--save-32` dibuja el sprite de 32 px desde el mismo ruido inicial, útil para evaluar si conviene generar a 16 px o reducir desde 32 px.
- Generación por lotes de sprites para datasets de entrenamiento o aumentación de datos: el control de semilla y la reproducibilidad del ruido por bloques permiten generar variantes sistemáticas de un mismo sujeto.
- Despliegue en entornos con recursos limitados: al ser una cabeza de 2,48 M de parámetros sobre un modelo base de 62 M, el conjunto cabe en GPUs de consumo y puede exportarse a ONNX para inferencia en otros runtimes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 0,5 GB y el modelo base es de 62 M de parámetros, por lo que el conjunto es ligero y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no se especifican modelos concretos; la model card indica que un sprite tarda unos segundos en una GPU CUDA después de cargar los modelos.
- Cabe en GPU de consumo: sí, por el tamaño reducido del modelo base (62 M) y de la cabeza (2,48 M), aunque no se detallan modelos concretos.
- Opciones de despliegue: script `sample16.py` (PyTorch, transformers, safetensors, numpy, pillow), exportación ONNX (`onnx/d62-1211/head16/`), nodo de ComfyUI en revisión (Pixel Art Nodes) y `head16.py` como definición de la cabeza.
- Latencia y throughput estimados: unos pocos segundos por sprite en GPU CUDA tras la carga; no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución nativa | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice 62M 16 px Head (Experimental) | 2,48 M (cabeza) + 62 M (base) | 16×16 | no disponible | Apache 2.0 | Hugging Face (ThalisAI) |
| Solstice 62M (base pixel art) | 62 M | 32×32 | no disponible | Apache 2.0 (según repo base) | Hugging Face (ThalisAI) |
| Solstice 62M 64 px Head (Experimental) | no disponible | 64×64 (detalle sobre 32 px) | no disponible | Apache 2.0 | Hugging Face (ThalisAI) |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental (versión experimental-1): el comportamiento puede cambiar y no hay garantías de estabilidad para producción.
- No redibuja el sprite de 32 px: desde el mismo prompt genera un sprite relacionado con diseño propio, y algunos salen espejados horizontalmente por el entrenamiento con mirroring.
- Para reducir un sprite ya existente, la reducción mecánica es mejor herramienta; esta cabeza está pensada para dibujar directamente a 16 px.
- En personas no hay caras reales a 16 px y la ropa oscura se fusiona en una masa oscura; los conjuntos claros y de color se leen bien.
- La salida cruda tiene unos 110 colores por sprite con muchos casi duplicados; sin la fusión de color por defecto la paleta es innecesariamente grande.
- El uso de `--text-encoder prism-60m` evita la descarga con gating de T5Gemma, pero no está probado con la cabeza.
- El nodo de ComfyUI está en revisión y no disponible en la release actual; hasta entonces hay que usar `sample16.py`.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación específicos; al ser text-to-image, el riesgo principal es la fidelidad del prompt al sprite generado.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de las condiciones de la licencia; el modelo base debe descargarse por separado desde su repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-62m-head16-experimental
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Cabeza de 64 px: https://huggingface.co/ThalisAI/solstice-62m-head64-experimental
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Pull request del nodo 16 px Head Sampler: https://github.com/thalismind/comfyui-pixel-art-nodes/pull/2
- Autor: https://github.com/thalismind
