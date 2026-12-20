# strangelab/Qwen-Image-Edit-Text-Encoder-ComfyUI-GGUF

## Resumen

Qwen-Image-Edit-Text-Encoder-ComfyUI-GGUF es un par de ficheros GGUF publicados por el usuario strangelab que empaqueta el codificador de texto (text encoder) y el proyector multimodal (mmproj) necesarios para usar Qwen Image Edit dentro de ComfyUI. Está derivado de Qwen/Qwen2.5-VL-7B-Instruct, un modelo de visión-lenguaje de 7.070.619.136 parámetros, y se distribuye en cuantización Q4_K_M para el codificador (4,236 GB) y Q8_0 para el proyector (853 MB), sumando 5,089 GB en total.

El propósito del paquete es reducir el tamaño de descarga y disco frente al par de referencia de ggml-org (5,536 GB), ahorrando 447.069.088 bytes sin alterar la salida de condicionamiento. Según el autor, en cuatro condiciones de edición sobre las imágenes Kodak 01 y 07 el condicionamiento float32 resultante coincide exactamente con el del par original, comparando 7.831.040 valores float32.

Es relevante porque los flujos de Qwen Image Edit en ComfyUI (plantillas 2509 y 2511) requieren un codificador Qwen2.5-VL 7B y este par permite sustituir el safetensors FP8 por una alternativa GGUF más ligera usando el nodo CLIPLoaderGGUF de ComfyUI-GGUF. No es un modelo de chat: solo cubre la codificación de prompt e imagen de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5-VL (vision-lenguaje, transformer) cuantizado a GGUF |
| Parametros totales | 7.070.619.136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (codificador) y Q8_0 (proyector mmproj) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (dos ficheros: encoder y mmproj) |

## Arquitectura y entrenamiento

El paquete se basa en Qwen2.5-VL-7B-Instruct, un modelo de visión-lenguaje con codificador de texto y proyector multimodal. En este repositorio el modelo se ha convertido a GGUF y cuantizado: el codificador va en Q4_K_M (4.236.002.944 bytes) y el proyector en Q8_0 (853.119.712 bytes). El autor indica que 338 tensores del codificador permanecen sin cambios respecto al par original.

No se proporcionan datos de entrenamiento propios: es una cuantización derivada del modelo base Qwen/Qwen2.5-VL-7B-Instruct. La innovación técnica del paquete es la reducción de tamaño (447.069.088 bytes menos que el par Q4_K_M + Q8_0 de ggml-org) manteniendo coincidencia exacta en el condicionamiento de salida en las cuatro pruebas realizadas. La verificación se hizo con ComfyUI 0.49.0, PyTorch 2.15.0, comfy-kitchen 0.2.42 y comfy-aimdo 0.6.0 sobre CPU Apple M4, comparando hashes SHA-256 de los valores float32 contiguos.

## Capacidades

- Codificación de prompt de texto e imagen de referencia para Qwen Image Edit en ComfyUI.
- Generación de condicionamiento float32 (forma 1 × 207 × 3584 en las pruebas del autor) para los nodos TextEncodeQwenImageEdit y TextEncodeQwenImageEditPlus.
- Integración con el nodo CLIPLoaderGGUF de ComfyUI-GGUF, tipo `qwen_image`.
- Soporte de proyector multimodal (mmproj) para condicionar la edición con una imagen de referencia.
- No soporta conversación ni generación de texto libre: no funciona como modelo de chat.
- No incluye modelo de difusión ni VAE; el flujo debe aportarlos por separado.
- Compatible con las plantillas Qwen Image Edit 2509 y 2511 (Qwen2.5-VL 7B). No es compatible con Qwen Image 2.1, que usa Qwen3-VL 8B.
- Idiomas: solo inglés según la model card.

## Casos de uso

- Edición de imágenes en ComfyUI con Qwen Image Edit: el par sustituye al codificador FP8 en las plantillas 2509 y 2511, conectando la salida CLIP a los nodos TextEncodeQwenImageEdit o TextEncodeQwenImageEditPlus.
- Despliegue en equipos con poco espacio en disco o ancho de banda limitado: reduce la descarga en 447 MB respecto al par de referencia de ggml-org.
- Flujos headless o de automatización por lotes: el autor validó los nodos de codificación de forma headless en CPU Apple M4, por lo que encaja en pipelines sin interfaz gráfica.
- Prototipado de edición guiada por referencia: permite cargar una imagen (por ejemplo Kodak kodim01) y un prompt como "Change the main subject to deep red." para obtener el tensor de condicionamiento.
- Integración en instalaciones ComfyUI-GGUF existentes: si ya se usa CLIPLoaderGGUF para otros codificadores, este par se añade como carpeta de text_encoders sin cambiar el resto del grafo.
- Evaluación comparativa de cuantizaciones: sirve para contrastar la coincidencia de condicionamiento frente al par original Q4_K_M + Q8_0 o frente a la variante IQ4_XS de Unsloth.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`), medidos en ComfyUI 0.49.0 sobre CPU Apple M4 con PyTorch 2.15.0. La métrica es coincidencia de condicionamiento, no calidad de imagen.

| Metrica | Valor |
|---|---|
| Bytes del par original (Q4_K_M + Q8) | 5.536.191.744 |
| Bytes del par compacto (Q4_K_M + Q8) | 5.089.122.656 |
| Reduccion combinada de descarga | 447.069.088 bytes |
| Tamano del codificador compacto | 4.236.002.944 bytes |
| Tamano del proyector Q8 | 853.119.712 bytes |
| Tensores del codificador sin cambios | 338 |
| Casos de edicion emparejados | 4 |
| Coincidencias exactas de condicionamiento con el original | 4 de 4 |
| Valores float32 comparados | 7.831.040 |

Comparativa del autor frente a otras cuantizaciones:

| Codificador con el mismo proyector Q8_0 | Descarga combinada | Coincidencias exactas con el original |
|---|---:|---:|
| Este compacto Q4_K_M | 5,089 GB | 4 de 4 |
| Original Q4_K_M (ggml-org) | 5,536 GB | Referencia |
| Unsloth IQ4_XS | 5,089 GB | 0 de 1 probado |

No se han publicado resultados de benchmarks de calidad de imagen, velocidad de inferencia ni memoria pico en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 5,089 GB para el par completo (4,236 GB encoder + 853 MB mmproj).
- VRAM estimada para inferencia: no disponible; el autor no midió memoria pico.
- GPU recomendadas: no disponible; el autor solo probó en CPU Apple M4.
- Cabe en GPU de consumo: no confirmado, aunque el tamaño del par (algo más de 5 GB) es compatible con GPUs de 8 GB o más si se suma el modelo de difusión y el VAE del flujo completo.
- Opciones de despliegue: ComfyUI con ComfyUI-GGUF (probado con ComfyUI 0.49.0 y ComfyUI-GGUF commit 6ea2651e). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano del par | Coincidencia con original | Licencia |
|---|---|---|---|---|---|
| Este par (strangelab) | 7.070.619.136 | GGUF Q4_K_M + Q8_0 | 5,089 GB | 4 de 4 | apache-2.0 |
| ggml-org Qwen2.5-VL-7B-Instruct-GGUF (Q4_K_M + Q8_0) | 7.070.619.136 | GGUF | 5,536 GB | Referencia | apache-2.0 |
| Unsloth Qwen2.5-VL-7B-Instruct-GGUF (IQ4_XS) | 7.070.619.136 | GGUF | 5,089 GB | 0 de 1 | apache-2.0 |
| Qwen Image Edit plantilla oficial (FP8 safetensors `qwen_2.5_vl_7b_fp8_scaled`) | no disponible | safetensors FP8 | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de chat: solo codifica prompt e imagen de referencia; no puede usarse para conversación ni generación de texto.
- Requiere un modelo de difusión y un VAE propios del flujo de Qwen Image Edit; este repositorio no los incluye.
- No es compatible con Qwen Image 2.1, que emplea un codificador Qwen3-VL 8B distinto.
- El autor no ha evaluado calidad de imagen, velocidad de inferencia ni memoria pico; la única métrica es la coincidencia de condicionamiento en 4 casos.
- La comparación se hizo sobre dos imágenes (Kodak 01 y 07) y un único prompt, por lo que la generalización no está demostrada.
- Los resultados del model-index están marcados como no verificados.
- El resultado de Unsloth IQ4_XS (0 de 1) indica una diferencia en la salida del codificador, pero el autor aclara que no implica peor calidad de imagen.
- Los nombres de fichero deben mantenerse sin cambios y el proyector debe estar en la misma carpeta que el encoder; el loader lo localiza automáticamente.
- Solo se declara soporte de inglés.
- Licencia apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen2.5-VL-7B-Instruct.
- Riesgo de sesgos y alucinación del modelo base: no evaluado en esta cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/Qwen-Image-Edit-Text-Encoder-ComfyUI-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Par de referencia ggml-org: https://huggingface.co/ggml-org/Qwen2.5-VL-7B-Instruct-GGUF/tree/508edd0afaa66bb9e9f40587acc2184f02daf1f6
- Variante Unsloth IQ4_XS: https://huggingface.co/unsloth/Qwen2.5-VL-7B-Instruct-GGUF/tree/68bb8bc4b7df5289c143aaec0ab477a7d4051aab
- ComfyUI-GGUF: https://github.com/city96/ComfyUI-GGUF/tree/6ea2651e7df66d7585f6ffee804b20e92fb38b8a
- ComfyUI 0.49.0: https://github.com/Comfy-Org/ComfyUI/releases/tag/v0.49.0
- Plantilla Qwen Image Edit 2509: https://raw.githubusercontent.com/Comfy-Org/workflow_templates/b6cb76fd3a58c9ef8d7e8884cb8b32e3507623b9/templates/image_qwen_image_edit_2509.json
- Plantilla Qwen Image Edit 2511: https://raw.githubusercontent.com/Comfy-Org/workflow_templates/b6cb76fd3a58c9ef8d7e8884cb8b32e3507623b9/templates/image_qwen_image_edit_2511.json
- Documentación de subgraphs en ComfyUI: https://docs.comfy.org/interface/features/subgraph
- Archivo de muestra Kodak: https://huggingface.co/datasets/msdkhairi/kodak/resolve/ae8e0235b433796f908ba6c60d8aa4883d5d479f/kodak.zip
