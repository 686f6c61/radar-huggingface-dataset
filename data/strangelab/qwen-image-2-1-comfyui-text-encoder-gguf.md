# strangelab/Qwen-Image-2.1-ComfyUI-Text-Encoder-GGUF

## Resumen

Qwen-Image-2.1-ComfyUI-Text-Encoder-GGUF es una cuantización en formato GGUF del encoder de texto y visión Qwen3-VL-8B-Instruct, publicada por el usuario strangelab para su uso como codificador de condicionamiento en flujos de edición de imagen de Qwen-Image 2.1 dentro de ComfyUI. Sustituye únicamente al archivo `qwen3vl_8b_int8_convrot.safetensors` del flujo estándar y se integra mediante el nodo `CLIPLoaderGGUF` del plugin ComfyUI-GGUF (city96), sin necesidad de un `mmproj` separado ni de otro plugin de encoder de texto.

El modelo empaqueta 8.144.793.840 parámetros (unos 8,14 mil millones) en un único archivo de 6,01 GB, frente a los 9,35 GB del encoder INT8 de plantilla de Comfy-Org, lo que supone un ahorro de 3,35 GB. Es relevante porque la cuantización Q4 con atención en Q8 mantiene una similitud coseno media de 0,967 frente a la referencia INT8 en condicionamiento positivo, mientras que la alternativa W4A8 de ComfyUI cae a 0,861; y lo hace en un solo archivo compatible con el loader estándar GGUF de ComfyUI.

La ficha se centra en su función real: es un componente de encoder de condicionamiento, no un generador de imágenes por sí mismo. Los pesos del modelo de difusión, el VAE y el posible enhancer de prompts (Qwen3.5 9B) se descargan aparte.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-VL-8B-Instruct, encoder de texto y visión multimodal, cuantizado en GGUF) |
| Parámetros totales | 8.144.793.840 (8B) |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4 para los pesos con atención en Q8; el repo también incluye una variante con visión en Q8 ("compact GGUF"); el repo de Comfy-Org ofrece W4A8 e INT8 como referencia |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con el nodo `CLIPLoaderGGUF` de ComfyUI-GGUF) |

## Arquitectura y entrenamiento

El archivo es una cuantización en GGUF del modelo base Qwen/Qwen3-VL-8B-Instruct, un transformer multimodal de 8,14 mil millones de parámetros que actúa aquí exclusivamente como encoder de texto y visión para producir el condicionamiento positivo que consume el modelo de difusión de Qwen-Image 2.1. La cuantización aplicada es Q4 para los pesos del cuerpo del encoder y Q8 para las capas de atención, configuración elegida para conservar la fidelidad numérica de la atención sin incrementar demasiado el tamaño del archivo.

No se ha publicado información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de alineación (RLHF/DPO) específicos de esta cuantización; se trata de un trabajo de cuantización de un modelo preexistente, no de un entrenamiento nuevo. La innovación técnica principal es el propio esquema de cuantización: un único archivo GGUF de 6,01 GB que el plugin ComfyUI-GGUF carga nativamente sin `mmproj` separado, con la atención en Q8 para preservar la calidad del condicionamiento. El autor documenta además una variante "compact GGUF" con visión en Q8, de 8.948,35 MB reportados.

## Capacidades

- Codificación de condicionamiento de texto y de imagen para el modelo de difusión Qwen-Image 2.1 en ComfyUI, incluyendo edición de imagen con imagen de referencia.
- Producción de embeddings de condicionamiento para los nodos de diffusión (sin muestreo de difusión por sí mismo).
- Procesamiento de prompts de texto y de pares imagen-texto en un único encoder (text encoder y vision encoder combinados).
- Compatibilidad con el nodo `CLIPLoaderGGUF` de ComfyUI-GGUF (city96) y con el loader del fork de leejet usado en el flujo de edición de照片.
- Soporte para edición image-to-image con VAE y casos de prompt puramente textuales (validado con 8 fotos, 5 prompts de texto y 3 casos con VAE).
- Capacidades multilingües de la instrucción base (inglés y chino); no se han validado otras lenguas en este paquete.
- No soporta tool calling, function calling, agentes ni modo de razonamiento explicitado en la documentación disponible.

## Casos de uso

- Edición de fotografías con imagen de referencia en ComfyUI: el encoder genera el condicionamiento multimodal necesario para que el modelo de difusión realice ediciones guiadas por una foto. El flujo de nueve nodos publicado por el autor lo selecciona automáticamente y se ha probado con una imagen de 512 px y semilla fija.
- Flujos de trabajo en equipos con VRAM limitada: al reducir el encoder de 9,35 GB a 6,01 GB, libera 3,35 GB de memoria o de disco, lo que facilita ejecutar edición de imagen en máquinas con GPU de 24 GB o en Apple Silicon M4 (el autor lo probó en un M4 de 24 GB con ComfyUI 0.49.0/0.50.0).
- Pipelines automatizados de generación de anuncios o variantes de producto: como el encoder acepta prompts de texto e imágenes, puede alimentar un pipeline que aplique ediciones consistentes partiendo de una foto de referencia.
- Integración en nodos y utilidades personalizadas de ComfyUI que esperan un `CLIPLoaderGGUF`: permite sustituir el encoder INT8 sin cambiar el grafo, manteniendo el nombre `qwen_image` al seleccionar el nodo.
- Prototipado rápido en CPU (Apple M4): el autor validó la fidelidad del condicionamiento en CPU a 256 px, lo que permite iterar diseños de flujo antes de mover a GPU.
- Sustitución incremental en instalaciones existentes con ComfyUI-GGUF ya desplegado: si el equipo ya usa city96 ComfyUI-GGUF, este archivo se integra sin añadir nuevas dependencias; se recomienda la revisión leejet pinneada solo si se usa el flujo de nueve nodos.
- Servicios de edición de imagen a pequeña escala donde no se justifica el INT8 de 9,35 GB: la fidelidad media frente a la referencia (0,967) permite usar la cuantización Q4 como opción por defecto en producción interna.

## Benchmarks y rendimiento

Los datos siguientes provienen del `model-index` declarado por el autor; ninguno está verificado (`verified: false`). Las comparaciones son de similitud coseno del condicionamiento positivo frente al encoder INT8 de plantilla, sin muestreo de difusión, en ComfyUI 0.49.0 sobre Apple M4 (CPU) a resolución 256 con 8 fotos Kodak reservadas, 5 prompts de texto y 3 casos con VAE.

| Métrica | Q4 + atención Q8 (este archivo) | ComfyUI W4A8 (referencia del autor) |
|---|---:|---:|
| Tamaño del encoder (bytes) | 6.005.080.064 | 6.312.105.364 |
| Tamaño INT8 de plantilla (bytes) | 9.350.798.360 | — |
| Media coseno (8 fotos) | 0.96705 | 0.861278 |
| Mínimo coseno (8 fotos) | 0.954965 | 0.829585 |
| Casos ≥ 0.95 (de 8) | 8 | 0 |
| Media coseno (5 prompts de texto) | 0.972493 | 0.897486 |
| Media coseno (3 ediciones con VAE) | 0.965209 | 0.878307 |
| Media coseno, variante visión Q8 ("compact") | 0.940405 | — |
| Mínimo coseno, variante visión Q8 ("compact") | 0.921787 | — |
| Casos ≥ 0.95, variante visión Q8 (de 8) | 1 | — |

Prueba de edición con teapot a 512 px (seed 42, ComfyUI 0.49.0, M4 de 24 GB):

| Variante | MB cargados reportados | % de píxeles azules en el recorte de la tetera |
|---|---:|---:|
| INT8 de plantilla | 8.917,48 | 100.0 |
| W4A8 nativo | 6.019,5 | 100.0 |
| Compact GGUF | 8.948,35 | 100.0 |

No se han publicado resultados de benchmarks de calidad final de imagen (FID, CLIP score, MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del encoder: 6,01 GB de archivo, con un pico superior al tamaño de los pesos; no se publica una cifra de VRAM pico, solo se indica que el encoder es una parte del total y que la cifra de 6,01 GB no predice la memoria pico del flujo completo.
- El autor lo ejecutó en ComfyUI 0.49.0 sobre Apple M4 (CPU) y en un Apple M4 de 24 GB para la prueba del teapot; no se documentan pruebas en GPU NVIDIA.
- Compatibilidad con GPU de consumo: según el tamaño, es viable en GPU de 24 GB (RTX 4090, RTX 3090, M4 de 24 GB) cuando se combina con el modelo de difusión Q4_K_M (4,60 GB) y el VAE; no se garantiza en tarjetas de 16 GB con todo el pipeline cargado.
- Opciones de despliegue: ComfyUI con el plugin ComfyUI-GGUF de city96 (versión 1.1.10 de Manager) para el encoder; para el flujo de nueve nodos documentado se recomienda la revisión `f912d5e` del fork de leejet (completó la edición en ComfyUI 0.50.0, mientras que city96 fallaba con `Unknown model architecture!` en el archivo de difusión).
- Latencia y throughput: no disponibles; las mediciones publicadas son de tamaño y similitud, no de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño del archivo | Similitud coseno media (8 fotos) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Este archivo (Q4 + atención Q8) | 8,14 B | 6,01 GB | 0.9670 | Apache 2.0 | Hugging Face (strangelab) |
| Encoder W4A8 de Comfy-Org | 8,14 B (Qwen3-VL-8B-Instruct) | 6,31 GB | 0.8613 | Apache 2.0 | Hugging Face (Comfy-Org/Qwen-Image-2.1) |
| Encoder INT8 de Comfy-Org (referencia) | 8,14 B | 9,35 GB | 1.0000 (referencia) | Apache 2.0 | Hugging Face (Comfy-Org/Qwen-Image-2.1) |

Alternativas de la misma categoría (encoders de condicionamiento para Qwen-Image) son las anteriores; no se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es exclusivamente un encoder de texto y visión: no genera imágenes por sí mismo. Hay que mantener el modelo de difusión, el VAE y, en su caso, el enhancer Qwen3.5 9B como descargas y nodos separados.
- Sustituye solo a `qwen3vl_8b_int8_convrot.safetensors`; no sustituye al modelo de difusión de Qwen-Image 2.1.
- La fidelidad documentada es en similitud coseno del condicionamiento positivo (0,967 de media), no en imágenes finales; el autor recomienda el INT8 original para reproducir exactamente sus características.
- Las métricas del `model-index` están marcadas como `verified: false`; son autoinformadas.
- La variante `compact GGUF` con visión en Q8 tiene peor acuerdo con la referencia (0,940 de media, solo 1 de 8 casos ≥ 0,95), por lo que no es equivalente en calidad al encoder Q4 + atención Q8.
- El archivo `qwen-image-2.1-Q4_K_M.gguf` de leejet que usa el flujo de nueve nodos ha cambiado su nombre en la página del repositorio (aparece "Turbo" en el nombre): hay que descargar el archivo fijado y la revisión `f912d5e` para reproducir el flujo.
- Conflicto conocido de plugins: city96 ComfyUI-GGUF 1.1.10 carga el encoder correctamente, pero reporta `Unknown model architecture!` con el archivo de difusión de leejet; se recomienda no instalar simultáneamente plugins que registren los mismos nodos.
- Idiomas validados limitados a inglés y chino (en, zh); no se han publicado pruebas en español ni en otras lenguas.
- Riesgo de alucinación del encoder en prompts ambiguos: no aplica en el sentido de generación libre, pero el condicionamiento puede desviarse si los prompts son imprecisos; no hay estudios publicados sobre este aspecto.
- Licencia Apache 2.0 del modelo base y de la cuantización: permite uso comercial, pero deben respetarse las condiciones de la licencia (atribución y aviso de cambios); no se han publicado restricciones adicionales en la información disponible.
- No se han publicado medidas de latencia, throughput ni VRAM pico en GPU; los requisitos de hardware listados están inferidos del tamaño del archivo y de las pruebas documentadas en Apple Silicon.

## Enlaces

- [Hugging Face: strangelab/Qwen-Image-2.1-ComfyUI-Text-Encoder-GGUF](https://huggingface.co/strangelab/Qwen-Image-2.1-ComfyUI-Text-Encoder-GGUF)
- [Modelo base: Qwen/Qwen3-VL-8B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct)
- [Plugin ComfyUI-GGUF (city96)](https://github.com/city96/ComfyUI-GGUF)
- [Fork de leejet ComfyUI-GGUF, revisión f912d5e](https://github.com/leejet/ComfyUI-GGUF/tree/f912d5e5c25921e41eae2c0131eeb4d350e7c165)
- [Flujo de edición de foto (JSON)](https://huggingface.co/strangelab/Qwen-Image-2.1-ComfyUI-Text-Encoder-GGUF/resolve/main/workflows/Qwen-21-photo-edit.json?download=true)
- [Encoders de texto de Qwen-Image-2.1 (Comfy-Org)](https://huggingface.co/Comfy-Org/Qwen-Image-2.1/tree/main/text_encoders)
