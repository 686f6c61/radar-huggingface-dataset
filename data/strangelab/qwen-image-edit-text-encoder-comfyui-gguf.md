# strangelab/Qwen-Image-Edit-Text-Encoder-ComfyUI-GGUF

## Resumen

`strangelab/Qwen-Image-Edit-Text-Encoder-ComfyUI-GGUF` es un par de archivos GGUF (encoder de texto cuantizado en Q4_K_M y proyector multimodal mmproj en Q8_0) derivados de `Qwen/Qwen2.5-VL-7B-Instruct` y empaquetados específicamente para el flujo de edición de imagen de Qwen Image Edit en ComfyUI. No es un modelo generativo de imágenes ni un modelo de chat: es únicamente el codificador de prompt y de imagen de referencia que alimenta los nodos `TextEncodeQwenImageEdit` y `TextEncodeQwenImageEditPlus`, y requiere por separado el modelo de difusión y el VAE del pipeline.

Su relevancia es practica: comprime el par de archivos necesario para Qwen Image Edit de 5.536 GB a 5.089 GB (ahorro de 447 MB) manteniendo, según el autor, acondicionamiento idéntico al par de referencia de ggml-org en las pruebas realizadas. Los pesos completos del modelo base suman 7.070.619.136 parámetros y el repositorio ocupa 5.1 GB.

La ficha se centra en el uso real de este artefacto en ComfyUI, sus cifras declaradas y sus limitaciones, con la advertencia de que el autor no ha medido calidad de imagen, velocidad de inferencia ni memoria pico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen2.5-VL (encoder de texto/visión + proyector mmproj), cuantizado a GGUF |
| Parametros totales | 7.070.619.136 (pesos completos del modelo base; el artefacto GGUF es una versión cuantizada del encoder) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Encoder en Q4_K_M; proyector mmproj en Q8_0 |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (encoder `Qwen-Image-Edit-Qwen2.5-VL-7B-Encoder-Q4_K_M.gguf` de 4.236.002.944 bytes + proyector `mmproj-Qwen-Image-Edit-Qwen2.5-VL-7B-Encoder-Q8_0.gguf` de 853.119.712 bytes) |
| Pipeline declarado | image-to-image |
| Libreria | gguf |
| Modelo base | Qwen/Qwen2.5-VL-7B-Instruct |
| Tamano del repo | 5.1 GB |
| Descargas / likes | 4.546 / 1 |
| Fecha de creacion | 2026-12-17 |
| Ultima actualizacion | 2026-12-27 |

## Arquitectura y entrenamiento

El artefacto es una cuantización derivada de `Qwen2.5-VL-7B-Instruct`, un transformer multimodal de la familia Qwen2.5-VL que actúa aquí como codificador de doble entrada: procesa el prompt de texto y la imagen de referencia y produce los embeddings de acondicionamiento que consumen los nodos de edición. El par se compone de un encoder cuantizado en Q4_K_M (4.236.002.944 bytes) y un proyector multimodal independiente en Q8_0 (853.119.712 bytes), con 338 tensores del encoder sin modificar respecto al original.

No se dispone de información sobre el entrenamiento del modelo base en la documentación proporcionada (número de tokens, composición del dataset, uso de RLHF o DPO). El autor enfatiza que no ha reentrenado el modelo ni obtenido un resultado diferente por reentrenamiento: la reducción de tamaño proviene únicamente de la cuantización del encoder, manteniendo el proyector en Q8_0. El resultado declarado es de coincidencia exacta de acondicionamiento: 4 de 4 casos idénticos frente al par de referencia de ggml-org, con 7.831.040 valores en float32 comparados.

## Capacidades

- Codificación de prompts de texto en inglés para Qwen Image Edit.
- Codificación de imágenes de referencia como entrada multimodal (campo `mmproj`), necesaria para `TextEncodeQwenImageEditPlus`.
- Integración con los nodos `CLIPLoaderGGUF`, `TextEncodeQwenImageEdit` y `TextEncodeQwenImageEditPlus` de ComfyUI-GGUF.
- Inserción en plantillas de ComfyUI Qwen Image Edit 2509 y 2511, sustituyendo la carga del encoder FP8 (`qwen_2.5_vl_7b_fp8_scaled.safetensors`) por un `CLIPLoader (GGUF)`.
- Carga automática del proyector emparejado desde la misma carpeta por parte del loader.
- No es un modelo de chat, de generación de texto ni de generación de imágenes: no produce salidas de texto ni imágenes por sí mismo.
- No está destinado a Qwen Image 2.1, cuyo nodo `TextEncodeQwenImage21` usa un encoder Qwen3-VL 8B diferente.

## Casos de uso

- Edición de imágenes dirigida por instrucciones en ComfyUI: el par actúa como codificador de prompt y de imagen de referencia dentro de una plantilla `image_qwen_image_edit_2509` o `image_qwen_image_edit_2511`, sustituyendo al encoder FP8 para reducir el tamaño en disco del flujo sin cambiar la salida del acondicionamiento.
- Optimización de instalaciones existentes de ComfyUI: flujos ya montados que usan el par Q4_K_M/Q8_0 de ggml-org pueden cambiar a este par para ahorrar 447 MB de descarga y almacenamiento mientras conservan su modelo de difusión y su VAE.
- Despliegue en máquinas con espacio en disco o ancho de banda limitados: en el escenario probado por el autor (ComfyUI 0.49.0 y 0.50.0 sobre Apple M4 en CPU), el par se carga y produce los cuatro acondicionamientos de prueba desde disco.
- Prototipado de flujos de edición de imagen con entrada multimodal: el proyector Q8_0 permite pasar fotografías de referencia a través de `TextEncodeQwenImageEditPlus`, necesario para editar a partir de una imagen cargada en el grafo.
- Reproducción de benchmarks de acondicionamiento: el par sirve para verificar en una instalación local que el acondicionamiento coincide con el par estándar de ggml-org en las plantillas del usuario, mediante comparación de tensores de salida en float32.
- Integración en pipelines de ComfyUI gestionados por scripts: como el par no requiere nodos adicionales más allá de `CLIPLoaderGGUF`, puede versionarse como assets binarios en flujos exportados y en despliegues de plantillas de la comunidad.

## Benchmarks y rendimiento

Los únicos datos declarados por el autor son el nombre "Qwen Image Edit compact Q4_K_M encoder pair" (no verificado de forma independiente) y los siguientes:

| Metrica | Valor |
|---|---:|
| Bytes del par original (Q4_K_M + proyector Q8_0) | 5.536.191.744 |
| Bytes del par compacto (Q4_K_M + proyector Q8_0) | 5.089.122.656 |
| Ahorro combinado en descarga | 447.069.088 bytes |
| Bytes del encoder compacto | 4.236.002.944 |
| Bytes del proyector Q8_0 | 853.119.712 |
| Tensores del encoder sin cambios | 338 |
| Casos de edición emparejados | 4 |
| Coincidencias exactas de acondicionamiento frente a stock | 4 |
| Valores float32 comparados | 7.831.040 |

Condiciones declaradas de la prueba: Kodak 01 y 07, cuatro condiciones de edición, frente al par Q4_K_M + Q8_0 de ggml-org, ComfyUI 0.49.0 sobre Apple M4 en CPU. Se mide únicamente la coincidencia de acondicionamiento. No se han publicado resultados de benchmarks en la información disponible sobre calidad de imagen, MMLU, HumanEval, GSM8K u otras tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El par ocupa 5.09 GB en disco; la memoria residente durante la carga y la inferencia no se ha medido.
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumo: no confirmada; el autor documenta únicamente pruebas en CPU sobre Apple M4.
- Despliegue soportado: ComfyUI con el nodo `CLIPLoaderGGUF` de ComfyUI-GGUF (probado con 1.1.10) y las plantillas `image_qwen_image_edit_2509` e `image_qwen_image_edit_2511`.
- Latencia y throughput: no disponibles. El autor indica explícitamente que no ha medido velocidad de inferencia ni memoria pico.
- Nota de recursos: el par cubre solo el codificador de prompt y de imagen de referencia; el modelo de difusión y el VAE de Qwen Image Edit son descargas e inferencias adicionales.

## Comparativa con modelos similares

| Modelo / par | Parametros | Contexto | Licencia | Descarga combinada | Coincidencias exactas con stock | Disponibilidad |
|---|---|---|---|---|---|---|
| Este par (compacto Q4_K_M + Q8_0) | 7.070.619.136 en el base | no disponible | Apache 2.0 | 5.089 GB (4.236 GB encoder + 853 MB proyector) | 4 de 4 | Hugging Face, strangelab |
| ggml-org Qwen2.5-VL-7B-Instruct-GGUF (Q4_K_M + Q8_0) | 7.070.619.136 en el base | no disponible | Apache 2.0 | 5.536 GB | Referencia | Hugging Face, ggml-org |
| unsloth Qwen2.5-VL-7B-Instruct-GGUF (IQ4_XS + Q8_0) | 7.070.619.136 en el base | no disponible | Apache 2.0 | 5.089 GB | 0 de 1 probado | Hugging Face, unsloth |
| Encoder FP8 usado en plantillas ComfyUI (`qwen_2.5_vl_7b_fp8_scaled.safetensors`) | 7.070.619.136 en el base | no disponible | Apache 2.0 | no disponible | no disponible | Repositorio de plantillas de ComfyUI |

La comparación es de acondicionamiento y tamaño de descarga, no de calidad de imagen: el autor aclara que el resultado 0 de 1 de IQ4_XS solo muestra una diferencia en la salida del encoder y no implica peor imagen.

## Limitaciones y advertencias

- Riesgo de interpretación errónea del artefacto: no es un modelo de chat ni un generador de imágenes; no produce texto ni imágenes y no puede usarse aislado.
- Dependencia obligatoria de un proyector emparejado: si el loader no encuentra el `mmproj` en la misma carpeta aparece `Can't find mmproj file` y la primera fotografía falla con `mat1 and mat2 shapes cannot be multiplied`; si hay varios proyector coincidentes el loader usa el primero (`Ambiguous mmproj`) y el autor documenta un caso en el que seleccionó un proyector F16 renombrado.
- Los dos archivos deben conservar exactamente sus nombres originales y residir juntos en una subcarpeta vacía de `ComfyUI/models/text_encoders/`; nunca debe seleccionarse el archivo mmproj como encoder.
- Sesgos conocidos y riesgo de alucinación: no se han documentado en la información disponible para este artefacto.
- Limitaciones de idioma: etiquetado solo en inglés (`en`); el comportamiento fuera de inglés no está documentado.
- Restricciones de licencia: Apache 2.0, con la condición implícita de conservar avisos de atribución del modelo base `Qwen/Qwen2.5-VL-7B-Instruct`; no se han listado restricciones adicionales.
- Evidencia limitada: las pruebas del autor se reducen a dos imágenes Kodak, dos prompts y cuatro condiciones de edición; no se han validado ni la calidad de imagen ni la velocidad ni la memoria pico.
- Compatibilidad de versiones: probado con ComfyUI 0.49.0 y 0.50.0 y ComfyUI-GGUF 1.1.10; no se documentan otras combinaciones.
- No usar con Qwen Image 2.1, cuyo nodo `TextEncodeQwenImage21` requiere el encoder Qwen3-VL 8B.
- En las plantillas 2509 y 2511 el par debe conectarse a dos nodos `TextEncodeQwenImageEditPlus` simultáneamente; un solo nodo conectado deja el flujo incompleto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/Qwen-Image-Edit-Text-Encoder-ComfyUI-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Repositorio de referencia ggml-org: https://huggingface.co/ggml-org/Qwen2.5-VL-7B-Instruct-GGUF/tree/508edd0afaa66bb9e9f40587acc2184f02daf1f6
- Variante Unsloth IQ4_XS: https://huggingface.co/unsloth/Qwen2.5-VL-7B-Instruct-GGUF/tree/68bb8bc4b7df5289c143aaec0ab477a7d4051aab
- ComfyUI-GGUF: https://github.com/city96/ComfyUI-GGUF/tree/6ea2651e7df66d7585f6ffee804b20e92fb38b8a
- ComfyUI 0.49.0: https://github.com/Comfy-Org/ComfyUI/releases/tag/v0.49.0
- Plantilla Qwen Image Edit 2509: https://raw.githubusercontent.com/Comfy-Org/workflow_templates/b6cb76fd3a58c9ef8d7e8884cb8b8e3507623b9/templates/image_qwen_image_edit_2509.json
- Plantilla Qwen Image Edit 2511: https://raw.githubusercontent.com/Comfy-Org/workflow_templates/b6cb76fd3a58c9ef8d7e8884cb8b8e3507623b9/templates/image_qwen_image_edit_2511.json
- Documentación de subgraphs de ComfyUI: https://docs.comfy.org/interface/features/subgraph
