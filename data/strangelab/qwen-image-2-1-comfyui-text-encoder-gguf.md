# strangelab/Qwen-Image-2.1-ComfyUI-Text-Encoder-GGUF

## Resumen

Qwen-Image-2.1-ComfyUI-Text-Encoder-GGUF es una cuantización GGUF del codificador de texto y visión Qwen3-VL-8B-Instruct, publicada por el usuario strangelab para su uso como text encoder en flujos de edición de imagen con Qwen-Image 2.1 dentro de ComfyUI. Sustituye únicamente al archivo `qwen3vl_8b_int8_convrot.safetensors` del flujo estándar y se carga con el plugin ComfyUI-GGUF (city96), sin necesidad de mmproj ni de otro plugin de codificador.

El modelo empaqueta en un solo archivo de 6,01 GB (tamaño de repo 6,0 GB) una cuantización Q4 con atención en Q8: los pesos de las capas de atención se mantienen en 8 bits mientras el resto baja a 4 bits, lo que reduce el tamaño un 35,8 % frente al INT8 de plantilla (9,35 GB) manteniendo una similitud coseno media de 0,967 frente a la referencia. El objetivo es hacer viable la edición imagen-a-imagen con Qwen-Image 2.1 en equipos con 24 GB de memoria unificada (probado en Apple M4) o GPUs de consumo.

Su relevancia actual reside en que permite ejecutar el pipeline completo de Qwen-Image 2.1 en hardware modesto con un ahorro de 3,35 GB de memoria respecto al codificador por defecto, manteniendo el formato de salida compatible con el nodo `CLIPLoaderGGUF` de ComfyUI y quedando liberado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de visión-lenguaje (base: Qwen3-VL-8B-Instruct), cuantizado a GGUF |
| Parametros totales | 8.144.793.840 (~8,14 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4 con capas de atención en Q8 (esquema híbrido Q4/Q8) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (un único archivo de 6,01 GB) |

## Arquitectura y entrenamiento

La ficha no describe el proceso de entrenamiento del modelo base: Qwen-Image-2.1-ComfyUI-Text-Encoder-GGUF es una cuantización derivada, y como tal no se ha entrenado desde cero. La arquitectura subyacente corresponde a Qwen3-VL-8B-Instruct, un modelo de 8.144.793.840 parámetros basado en transformer con capacidades de visión y lenguaje. Sobre esa base, el autor aplica una cuantización GGUF diferenciada: las proyecciones de atención se conservan en 8 bits y el resto de pesos se comprimen a 4 bits, lo que da lugar a un archivo de 6.005.080.064 bytes.

El diseño se aparta de las cuantizaciones GGUF homogéneas habituales (por ejemplo, Q4_0 o Q4_K_M completos): al mantener la atención en Q8, busca conservar la calidad de las activaciones que alimentan al modelo de difusión. Según la medición del autor, la similitud coseno de la condicionamiento positivo frente a la cuantización INT8 de plantilla alcanza 0,967 de media en ocho fotografías Kodak reservadas, con un mínimo de 0,955, y 0,972 en cinco prompts de texto, y 0,965 en tres ediciones con VAE. No se han documentado datos sobre el dataset de entrenamiento base (composición de tokens, uso de RLHF/DPO) en la información disponible.

## Capacidades

- Codificación conjunta de texto y vision para condicionamiento de imagen en pipelines de difusión (Qwen-Image 2.1).
- Edicion de imagen a imagen: el copsificador se usa como entrada para generar condiciones de edición sobre imágenes de referencia.
- Funcionamiento como text encoder en ComfyUI a través del nodo CLIPLoaderGGUF (plugin ComfyUI-GGUF de city96), con selección de tipo `qwen_image`.
- Compatible con el flujo estándar de Qwen Image 2.1 en ComfyUI 0.49.0 y 0.50.0 (probado en ambos).
- Soporte de prompts multi-turno y en multiples resoluciones de entrada (validado a 256 px en la comparación de condición y 512 px en la edición teaclear).
- No se documentan capacidades de tool calling ni de agentes en esta ficha; el modelo se presenta exclusivamente como codificador de condicionamiento para generación de imagen.

## Casos de uso

- Edición de fotografías en ComfyUI: sustituir el INT8 de plantilla por este GGUF para ejecutar el flujo de edición sobre una sola máquina de 24 GB de memoria unificada, reduciendo la carga del encoder de 8,9 GB a 6,0 GB.
- Flujos de generación de imagen en GPU de consumo: al liberar 3,35 GB de memoria en el encoder, permite mantener la resolución y el número de pasos en tarjetas con 24 GB o incluso menos.
- Prototipado de pipelines de Qwen-Image 2.1: al cargarse con el plugin ComfyUI-GGUF estándar y ser interoperable con el nodo CLIPLoaderGGUF, es apto para iterar en flujos de trabajo sin reconfigurar los nodos existentes.
- Servicios de edición bajo demanda: con 6,0 GB de huella de encoder (sin contar el modelo de difusión y el VAE), es viable desplegar en nodos individuales con cuantizaciones GGUF en lugar de requerir A100/H100 para INT8.
- Automatización de retoque fotográfico en lotes pequeños: el modelo maneja condicionamiento de texto e imagen simultáneamente y tolera entradas a 512×512 (teaclar edit) con resultados reproducibles (seed 42, 40 pasos, 0 píxeles cambiados frente a la caché automática).
- Integración en procesos de edición asistida para hablantes de inglés y chino: cubre los dos idiomas declarados (en, zh), lo que resulta útil para prompts mixtos en flujos de trabajo bilingües.
- Evaluación comparativa de cuantizaciones: tiene datos publicados de similitud coseno frente a INT8 y W4A8, lo que lo hace útil como referencia para calibrar el impacto de la cuantización en la calidad de condicionamiento.

## Benchmarks y rendimiento

Los datos de la model card (comparación de condicionamiento en ComfyUI 0.49.0 sobre Apple M4, resolución 256 px, ocho fotos Kodak reservadas, cinco prompts de texto y tres casos de edición VAE, sin muestreo de difusión):

| Encoder | Tamano | Similitud media (8 fotos) | Minimo | 3 entradas VAE | 5 prompts texto |
|---|---:|---:|---:|---:|---:|
| Este GGUF (Q4 + atención Q8) | 6,01 GB | 0,9670 | 0,9550 | 0,9652 | 0,9725 |
| ComfyUI W4A8 | 6,31 GB | 0,8613 | 0,8296 | 0,8783 | 0,8975 |
| Plantilla INT8 | 9,35 GB | referencia | referencia | referencia | referencia |

Casos de este GGUF: 8 de 8 fotos superan 0,95 de similitud coseno. Con el componente de vision (compact_mean) la similitud media es 0,9404 y el mínimo 0,9218, superando 0,95 en 1 de 8 fotos.

| Prueba (teapot edit) | Plantilla INT8 | W4A8 | Este GGUF |
|---|---:|---:|---:|
| Carga del encoder (MB) | 8.917,48 | 6.019,5 | 8.948,35 |
| Píxeles azules en recorte del recipiente (%) | 100,0 | 100,0 | 100,0 |

Tiempos de ejecución en edición teaclear (ComfyUI 0.50.0, M4, 512×512, 40 pasos, seed 42): con caché automática 335,551 s (39 aciertos de caché en 40 pasos); sin caché 521,791 s (0 aciertos), 0 píxeles distintos de 262.144. No se probó en Windows.

## Requisitos de hardware

- VRAM estimada: 6,01 GB de archivo GGUF para el encoder; el repositorio de este archivo ocupa 6,0 GB. No incluye el modelo de difusión, el VAE ni un posible potenciador de prompt Qwen3.5 9B, que deben mantenerse en el flujo de trabajo.
- Consumo observado: en carga real con ComfyUI 0.50.0 sobre Apple M4 con 24 GB, el encoder carga 8.948,35 MB (frente a 8.917,48 MB del INT8 de plantilla y 6.019,5 MB del W4A8).
- GPU recomendadas: el autor no publica recomendaciones específicas; los datos de prueba corresponden a un Apple M4 de 24 GB de memoria unificada. Para GPUs CUDA no hay datos de latencia ni throughput publicados.
- Cabe en GPU de consumo: sí, por tamaño (6,01 GB en disco y ~8,9 GB en memoria en el caso medido), aunque el uso real depende del modelo de difusión y el VAE añadidos.
- Despliegue: ComfyUI con el plugin ComfyUI-GGUF (city96) y el nodo CLIPLoaderGGUF; requiere la versión 1.1.10 de city96 (ComfyUI 0.50.0 con Manager 4.7) y advierte de que el cargador de leejet, presente en el flujo de nueve nodos, debe instalarse para la parte de difusión.
- Latencia: en la prueba teaclear, con caché automática de ComfyUI, 335,551 s para 40 pasos en M4; sin caché, 521,791 s. No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Tamano | Similitud media (8 fotos) | Minimo | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Este GGUF (Q4 + atención Q8) | 6,01 GB | 0,9670 | 0,9550 | Apache 2.0 | Hugging Face, strangelab |
| ComfyUI W4A8 (Comfy-Org) | 6,31 GB | 0,8613 | 0,8296 | Apache 2.0 | Hugging Face, Comfy-Org/Qwen-Image-2.1 |
| Plantilla INT8 (Comfy-Org) | 9,35 GB | referencia | referencia | Apache 2.0 | Hugging Face, Comfy-Org/Qwen-Image-2.1 |

## Limitaciones y advertencias

- La comparación publicada mide similitud coseno del condicionamiento, no la calidad final de las imágenes generadas; para reproducir exactamente las características del INT8 hay que usar el archivo original.
- El GGUF está pensado como sustituto del único archivo `qwen3vl_8b_int8_convrot.safetensors`; no reemplaza al modelo de difusión, al VAE ni al potenciador de prompt Qwen3.5 9B.
- En ComfyUI 0.50.0 con Manager 4.7, la instalación automática de nodos puede instalar el plugin de city96 en lugar del de leejet; ambos exponen los mismos nombres de nodo, y city96 rechaza el archivo de difusión del flujo con "Unknown model architecture!".
- No hay pruebas en Windows ni en GPUs CUDA publicadas por el autor; los datos de rendimiento proceden exclusivamente de Apple M4.
- Idiomas limitados a inglés y chino (en, zh); no se documenta soporte de otros idiomas.
- Licencia Apache 2.0: uso comercial permitido con las obligaciones estándar de atribución y aviso de licencia; la ficha no detalla restricciones adicionales.
- Riesgo de alucinación no evaluado específicamente en esta ficha; el modelo hereda las limitaciones del Qwen3-VL-8B-Instruct base.
- Los resultados de la model card están marcados como no verificados (`verified: false`) en el model-index.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/Qwen-Image-2.1-ComfyUI-Text-Encoder-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Text encoders de referencia (Comfy-Org/Qwen-Image-2.1): https://huggingface.co/Comfy-Org/Qwen-Image-2.1/tree/main/text_encoders
- Plugin ComfyUI-GGUF (city96): https://github.com/city96/ComfyUI-GGUF
- Repositorio leejet CC (cargador de difusión citado en la model card): https://github.com/leejet/stable-diffusion.cpp
