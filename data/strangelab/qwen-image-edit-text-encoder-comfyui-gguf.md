# strangelab/Qwen-Image-Edit-Text-Encoder-ComfyUI-GGUF

## Resumen

`strangelab/Qwen-Image-Edit-Text-Encoder-ComfyUI-GGUF` es un par de ficheros GGUF (encoder de texto cuantizado en Q4_K_M y proyector multimodal en Q8_0) derivados de `Qwen/Qwen2.5-VL-7B-Instruct` y empaquetados específicamente para el flujo de edición de imagen de Qwen Image Edit dentro de ComfyUI. No es un modelo de chat: es el componente que codifica el prompt y la imagen de referencia y produce el tensor de condicionamiento que consume el modelo de difusión.

El autor ha eliminado la matriz de salida del vocabulario y la plantilla de chat de la conversión original de ggml-org, manteniendo intactos los 338 tensores restantes. El resultado son 5.089 GB de descarga combinada frente a los 5.536 GB del par original, un ahorro de 447 MB, con condicionamiento idéntico bit a bit en las cuatro condiciones de edición probadas.

Su relevancia es práctica: reduce el peso en disco y la descarga de un workflow de Qwen Image Edit sin alterar la salida del encoder, algo útil en entornos con VRAM y almacenamiento limitados donde ya se usa ComfyUI-GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo Qwen2.5-VL (vision-language encoder) cuantizado a GGUF |
| Parametros totales | 7.070.619.136 (metadatos del Hub, pesos completos del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Encoder Q4_K_M (4.236 GB) y proyector mmproj Q8_0 (853 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (encoder + mmproj) |

## Arquitectura y entrenamiento

El componente es una cuantizacion GGUF de `Qwen2.5-VL-7B-Instruct`, un modelo vision-language de 7.070 millones de parametros. En este paquete se conserva únicamente la parte necesaria para codificar texto e imagen de referencia: el encoder de texto en Q4_K_M y el proyector multimodal (mmproj) en Q8_0. Se han eliminado la matriz de salida del vocabulario y la plantilla de chat de la conversion de ggml-org, y los 338 tensores restantes mantienen sus payloads sin cambios.

No se ha realizado ningun entrenamiento adicional ni ajuste fino: el autor declara que el proyector Q8_0 es el original de ggml-org renombrado, con los mismos bytes. La innovacion es de empaquetado y validacion: se comparo el condicionamiento producido por el par compacto frente al par original en cuatro condiciones de edicion sobre las imagenes Kodak 01 y 07, con coincidencia exacta en los 7.831.040 valores float32 comparados.

## Capacidades

- Codificacion de prompt de texto y de imagen de referencia para el flujo Qwen Image Edit (nodos `TextEncodeQwenImageEdit` y `TextEncodeQwenImageEditPlus`).
- Produccion de tensores de condicionamiento float32 (forma observada 1 x 207 x 3584 en el ejemplo del autor).
- Soporte de edicion con una o dos imagenes de referencia (el nodo Edit Plus acepta image1 e image2).
- Integracion con ComfyUI mediante el nodo `CLIPLoaderGGUF` de ComfyUI-GGUF, con tipo `qwen_image`.
- No soporta generacion de texto ni chat: el autor indica explicitamente que no puede ejecutarse como modelo conversacional.
- No es compatible con Qwen Image 2.1, que usa un encoder distinto.

## Casos de uso

- Edicion de imagen guiada por prompt en ComfyUI: se carga el encoder con `CLIPLoaderGGUF`, se conecta a `TextEncodeQwenImageEdit` o `TextEncodeQwenImageEditPlus` y se alimenta el modelo de difusion y el VAE del workflow existente. El par compacto sustituye al original sin cambiar el condicionamiento.
- Despliegue en equipos con almacenamiento ajustado: ahorra 447 MB respecto al par de ggml-org, relevante en portatiles o contenedores donde el espacio de disco es limitado.
- Flujos de edicion con dos referencias: el nodo Edit Plus permite combinar dos imagenes (por ejemplo, transferir la paleta de una a otra) usando este encoder como unico componente de condicionamiento.
- Automatizacion por lotes en CPU: el autor ejecuto los nodos de forma headless en un Apple M4 con PyTorch 2.15.0, lo que demuestra que el encoder funciona sin GPU dedicada para generar condicionamiento.
- Integracion en pipelines de ComfyUI con control de versiones: al fijar los nombres de fichero del encoder y del mmproj, el loader localiza el proyector automaticamente dentro de la misma carpeta, lo que simplifica la reproducibilidad del workflow.
- Sustitucion directa en workflows ya existentes: si ya se dispone del par original, el compacto puede intercambiarse sin tocar el grafo, manteniendo el mismo tensor de condicionamiento en las pruebas realizadas.

## Benchmarks y rendimiento

Los datos declarados por el autor corresponden a una prueba de acuerdo de condicionamiento, no a calidad de imagen. Se ejecuto ComfyUI 0.49.0 en CPU Apple M4 con PyTorch 2.15.0, comfy-kitchen 0.2.42 y comfy-aimdo 0.6.0, comparando hashes SHA-256 de los valores float32 contiguos.

| Metrica | Valor |
|---|---|
| Par original Q4_K_M + proyector Q8 (bytes) | 5.536.191.744 |
| Par compacto Q4_K_M + proyector Q8 (bytes) | 5.089.122.656 |
| Ahorro combinado (bytes) | 447.069.088 |
| Encoder compacto (bytes) | 4.236.002.944 |
| Proyector Q8 (bytes) | 853.119.712 |
| Tensores del encoder sin cambios (recuento) | 338 |
| Casos de edicion emparejados (recuento) | 4 |
| Coincidencias exactas de condicionamiento (recuento) | 4 |
| Valores float32 comparados (recuento) | 7.831.040 |

| Nodo | Fotos de origen | Prompt | Coincidencia exacta |
|---|---|---|---|
| Edit Plus | 01 | Change the main subject to deep red. | Si |
| Edit Plus | 07 | Change the main subject to deep red. | Si |
| Edit Plus | 01 y 07 | Use the colors of the second reference in the first image. | Si |
| Edit | 07 | Replace the foreground object with a brass lamp. | Si |

Comparativa de tamano declarada por el autor:

| Encoder con el mismo proyector Q8_0 | Descarga combinada | Coincidencias exactas |
|---|---|---|
| Este Q4_K_M compacto | 5,089 GB | 4 de 4 |
| Q4_K_M original de ggml-org | 5,536 GB | Referencia |
| IQ4_XS de Unsloth | 5,089 GB | 0 de 1 probado |

El autor aclara que no se probaron calidad de imagen, velocidad de inferencia ni memoria pico, y que la diferencia observada con IQ4_XS solo indica una salida distinta del encoder, no una imagen peor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el par suma 5.089 GB en disco y el autor no publica consumo de memoria.
- GPU recomendadas: no disponibles; la unica configuracion documentada es CPU Apple M4.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: ComfyUI con la extension ComfyUI-GGUF (probado con ComfyUI 0.49.0 y el nodo `CLIPLoaderGGUF`), tipo `qwen_image`. Los dos ficheros deben residir en la misma subcarpeta de `ComfyUI/models/text_encoders/` y conservar sus nombres.
- Latencia y throughput: no disponibles; el autor declara no haber medido velocidad de inferencia ni memoria pico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Condicionamiento frente al original | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este Q4_K_M compacto | 7.070.619.136 (base) | No disponible | 4 de 4 coincidencias exactas | Apache 2.0 | Hugging Face, GGUF |
| Q4_K_M original de ggml-org | 7.070.619.136 (base) | No disponible | Referencia | Apache 2.0 | Hugging Face, GGUF |
| IQ4_XS de Unsloth | 7.070.619.136 (base) | No disponible | 0 de 1 probado | Apache 2.0 | Hugging Face, GGUF |

Los tres derivan de `Qwen/Qwen2.5-VL-7B-Instruct` y se usan como encoder de texto e imagen para Qwen Image Edit en ComfyUI. La diferencia practica es el tamano de descarga (447 MB menos que ggml-org) y la coincidencia exacta del condicionamiento frente al original.

## Limitaciones y advertencias

- No es un modelo de chat: el autor indica que no puede ejecutarse como modelo conversacional.
- No incluye modelo de difusion ni VAE; el workflow necesita esos componentes por separado.
- Incompatible con Qwen Image 2.1, que emplea un encoder diferente.
- Solo soporta ingles como idioma declarado.
- Las pruebas de equivalencia se limitaron a cuatro condiciones de edicion sobre dos imagenes Kodak y a una configuracion concreta (ComfyUI 0.49.0, PyTorch 2.15.0, CPU Apple M4); otros hardware o versiones de nodo pueden producir valores distintos.
- No se ha medido calidad de imagen, velocidad de inferencia ni memoria pico.
- Los resultados de la model-index estan marcados como no verificados por el autor.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar el fichero LICENSE y NOTICE del repositorio.
- El loader debe recibir el fichero del encoder, nunca el mmproj; si el log indica que no encuentra el proyector, hay que comprobar que ambos nombres son correctos y que solo hay un proyector compatible en la carpeta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/strangelab/Qwen-Image-Edit-Text-Encoder-ComfyUI-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Conversion original de ggml-org: https://huggingface.co/ggml-org/Qwen2.5-VL-7B-Instruct-GGUF/tree/508edd0afaa66bb9e9f40587acc2184f02daf1f6
- Cuantizacion IQ4_XS de Unsloth: https://huggingface.co/unsloth/Qwen2.5-VL-7B-Instruct-GGUF/tree/68bb8bc4b7df5289c143aaec0ab477a7d4051aab
- ComfyUI-GGUF: https://github.com/city96/ComfyUI-GGUF/tree/6ea2651e7df66d7585f6ffee804b20e92fb38b8a
- ComfyUI 0.49.0: https://github.com/Comfy-Org/ComfyUI/releases/tag/v0.49.0
- Archivo de muestra Kodak: https://huggingface.co/datasets/msdkhairi/kodak/resolve/ae8e0235b433796f908ba6c60d8aa4883d5d479f/kodak.zip
