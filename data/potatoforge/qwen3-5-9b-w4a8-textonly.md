# PotatoForge/qwen3.5-9b-w4a8-textonly

## Resumen

Copia empaquetada (repack) del codificador de texto Qwen3.5-9B cuantizado en W4A8 GPTQ, publicado por PotatoForge para su uso exclusivo como text encoder del pipeline de generación de imágenes MOSS-Image en ComfyUI. No es una nueva cuantización: parte del archivo `qwen3.5_9b_w4a8_gptq.safetensors` de Comfy-Org y le elimina el torre de visión, la cabeza de lenguaje (`lm_head`) y la cabeza MTP, componentes que no intervienen en la codificación de prompts.

El objetivo es reducir el espacio ocupado en disco y en memoria: el archivo resultante pesa 4,59 GiB (4,93 GB), frente a 6,84 GiB del W4A8 completo de Comfy-Org y 9,08 GiB de la versión INT8 original. Según el autor, las características de texto son idénticas bit a bit a las del archivo de origen en 569 prompts.

Es relevante para desarrolladores que despliegan MOSS-Image en equipos con VRAM limitada (se documentan pruebas en una GTX 1660 Super de 6 GB) y que solo necesitan entrada de texto, sin generación de texto ni entrada de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5-9B, empaquetado como text encoder (sin torre de visión, `lm_head` ni cabeza MTP) |
| Parametros totales | 9B (modelo base Qwen3.5-9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A8 GPTQ con ConvRot en 200 capas lineales (pesos de 4 bits, activaciones de 8 bits); token embedding en INT8 |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`qwen3.5_9b_w4a8_gptq_textonly.safetensors`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-9B, un transformer denso de 9.000 millones de parámetros desarrollado por el equipo Qwen. La cuantización W4A8 fue realizada por Comfy-Org mediante GPTQ con ConvRot sobre 200 capas lineales, más un token embedding en INT8. PotatoForge no ha entrenado ni recuantizado nada: se ha limitado a eliminar del checkpoint tres componentes no usados durante la codificación de prompts: la torre de visión (0,85 GiB), `lm_head` (0,95 GiB) y la cabeza MTP (0,45 GiB).

El resultado se carga en ComfyUI como text encoder de MOSS-Image con el tipo `moss_image`, y el autor indica que las características de texto coinciden bit a bit con las del archivo de Comfy-Org en 569 prompts; frente al encoder INT8 de 9B, sobre 604 prompts retenidos, se obtuvo un error relativo L2 medio de 0,134 y un coseno medio por token de 0,991. No hay información disponible sobre el procedimiento de entrenamiento o el conjunto de datos del modelo base, ya que este se ha sustituido por una cuantización.

## Capacidades

- Codificación de prompts de texto para la generación de imágenes con MOSS-Image en ComfyUI.
- Emisión de características de texto (text features) compatibles con el text encoder original de MOSS-Image.
- Integración con nodos de ComfyUI: carga mediante CLIPLoader con tipo `moss_image` y soporte de `asym_w4a8_int8` (probado en ComfyUI 0.48.0).
- No admite entrada de imagen (torre de visión eliminada).
- No genera texto (cabeza `lm_head` eliminada).
- No dispone de modo de razonamiento (thinking) ni de tool calling, al no ser un modelo generativo.
- Idiomas: no determinados en la información disponible, aunque heredados del modelo base Qwen3.5-9B.

## Casos de uso

- Generación de texto a imagen en ComfyUI con MOSS-Image: el modelo sirve como text encoder en el grafo, sustituyendo al archivo W4A8 completo con 2,25 GiB menos de disco y sin pérdida medible en las características de texto (identidad bit a bit en 569 prompts).
- Despliegue en GPU de gama baja (por ejemplo, una GTX 1660 Super de 6 GB, configuración probada por el autor): permite ejecutar el pipeline de MOSS-Image con un presupuesto de memoria inferior al del encoder completo.
- Entornos con descarga y almacenamiento restringidos: el archivo único de 4,59 GiB simplifica la distribución de un pipeline de difusión que no requiere generación de texto.
- Automatización de pipelines de arte generativo por lotes en los que solo se introduce texto: al no cargar `lm_head` ni torre de visión, se reduce el trabajo de carga y la huella de memoria en cada instancia.
- Comparación de calidad de la cuantización: los datos publicados (error relativo L2 de 0,134 y coseno medio de 0,991 frente al encoder INT8) permiten evaluar el impacto de W4A8 sobre el pipeline de MOSS-Image.
- Investigación sobre cuantización de text encoders en pipelines de difusión: al ser un repack verificado, se puede contrastar el efecto de eliminar `lm_head` y torre de visión sin alterar el resultado de codificación de prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos publicados son las métricas de similitud de características de texto:

| Metrica | Valor |
|---|---|
| Error relativo L2 medio (vs. encoder INT8, 604 prompts retenidos) | 0.134 |
| Coseno medio por token (vs. encoder INT8) | 0.991 |
| Coincidencia bit a bit con Comfy-Org W4A8 (569 prompts) | Si |

## Requisitos de hardware

- Tamaño del archivo: 4,59 GiB (4,93 GB) en safetensors.
- VRAM estimada para inferencia: no medida en la información disponible; el autor indica que la memoria pico y el tiempo de carga no se han cuantificado.
- Probado en una GTX 1660 Super de 6 GB junto con MOSS-Image y LoRA DMD de 8 pasos, a 688×1040.
- GPU recomendadas: no disponibles; con el archivo de 4,59 GiB, cualquier GPU consumer con al menos 6 GB puede ser candidata, siempre que el resto del pipeline de MOSS-Image quepa en memoria junto con el encoder.
- Opciones de despliegue: ComfyUI (versión con soporte de `asym_w4a8_int8`, probado en 0.48.0), archivo en `ComfyUI/models/text_encoders` y carga con CLIPLoader, tipo `moss_image`. No se mencionan alternativas como vLLM, llama.cpp ou Ollama, ya que el modelo no está pensado para generación de texto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | Componentes | Licencia |
|---|---|---|---|---|
| PotatoForge qwen3.5-9b-w4a8-textonly (este) | safetensors, W4A8 GPTQ | 4,59 GiB | Solo encoder de texto | Apache-2.0 |
| Comfy-Org qwen3.5_9b_w4a8_gptq | safetensors, W4A8 GPTQ | 6,84 GiB | Torre de visión, `lm_head`, MTP | Apache-2.0 |
| Comfy-Org qwen3.5_9b_int8_convrot | safetensors, INT8 | 9,08 GiB | Torre de visión, `lm_head`, MTP | Apache-2.0 |
| PotatoForge qwen3.5-9b-w3a8-textonly | safetensors, W3A8 GPTQ | 3,78 GiB | Solo encoder de texto | Apache-2.0 |

Diferencia clave: el modelo de este repack ocupa 2,25 GiB menos que el W4A8 de Comfy-Org y 1,3 GiB menos que el W3A8 text-only, pero este último se aleja más de la salida INT8.

## Limitaciones y advertencias

- Es un repack, no una cuantización nueva: todos los créditos de la cuantización corresponden a Comfy-Org.
- Solo está probado como text encoder de MOSS-Image; no se ha validado en otros pipelines.
- No admite entrada de imagen ni generación de texto.
- Requiere una versión de ComfyUI con soporte de `asym_w4a8_int8` (probado en 0.48.0).
- Al cargarlo en ComfyUI se muestran avisos (`Missing weight for layer ...` y `clip missing: ['visual...']`), esperados por la eliminación de la torre de visión y `lm_head`.
- Las comparaciones de fidelidad se han hecho contra el encoder INT8, no contra los pesos BF16 originales.
- Las comparaciones de imágenes se realizaron con un único checkpoint de MOSS-Image y un único LoRA de destilado; no hay validación exhaustiva.
- No hay mediciones de memoria pico ni de tiempo de carga.
- No hay información sobre sesgos, alucinación o comportamiento multilingüe, al no ser un modelo generativo.
- Licencia Apache-2.0: permite uso comercial con obligación de conservar los avisos de licencia y atribución.

## Enlaces

- Hugging Face: https://huggingface.co/PotatoForge/qwen3.5-9b-w4a8-textonly
- Repo de Comfy-Org/MOSS-Image: https://huggingface.co/Comfy-Org/MOSS-Image
- Repack W3A8 text-only: https://huggingface.co/PotatoForge/qwen3.5-9b-w3a8-textonly
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
