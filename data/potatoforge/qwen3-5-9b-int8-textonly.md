# PotatoForge/qwen3.5-9b-int8-textonly

## Resumen

`PotatoForge/qwen3.5-9b-int8-textonly` es un repack derivado de Comfy-Org/MOSS-Image, no una cuantización nueva. Se trata del codificador de texto Qwen3.5-9B en INT8 que Comfy-Org publicó para el pipeline de generación de imagen MOSS-Image, al que se le han eliminado los módulos que no intervienen en la codificación de prompts: la torre de visión, el `lm_head` y la cabeza MTP. El resultado conserva los 828 tensores del modelo de lenguaje byte a byte y reduce el peso del fichero en 1,67 GiB (7,41 GiB frente a 9,08 GiB del original).

El modelo está pensado exclusivamente para text-to-image dentro de ComfyUI: codifica el prompt textual y no puede recibir imágenes ni generar texto. Su interés práctico es la reducción de tamaño manteniendo, según las pruebas del autor, imágenes de salida idénticas píxel a píxel respecto al codificador INT8 completo. La licencia es Apache-2.0 y el formato es safetensors.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B), codificador de texto para MOSS-Image; sin torre de visión ni `lm_head` |
| Parametros totales | 9B (según denominación del modelo base Qwen3.5-9B); número exacto no disponible |
| Parametros activos | No aplica (no es MoE en esta ficha; no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 ConvRot (cuantización de Comfy-Org, de la que este repo es un repack) |
| Idiomas soportados | No disponibles. La variante "latin" cubre scripts latinos (inglés, español, francés, etc.); la variante textonly cubre además CJK y cirílico |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

Tamaños de fichero publicados por el autor:

| Fichero | GiB | GB |
|---|---:|---:|
| `qwen3.5_9b_int8_convrot_textonly.safetensors` | 7,41 | 7,95 |
| `qwen3.5_9b_int8_convrot_textonly_latin.safetensors` | 7,02 | 7,53 |
| Original `qwen3.5_9b_int8_convrot.safetensors` (Comfy-Org) | 9,08 | 9,75 |

## Arquitectura y entrenamiento

Es un repack de los pesos INT8 ConvRot publicados por Comfy-Org para MOSS-Image. El autor indica que se conservan los 828 tensores del modelo de lenguaje sin modificaciones y se eliminan `lm_head` (0,95 GiB), la torre de visión (0,47 GiB) y la cabeza MTP (0,26 GiB), ninguno de los cuales se usa para codificar un prompt. No hay entrenamiento adicional ni fine-tuning por parte de PotatoForge: la cuantización completa es atribuida íntegramente a Comfy-Org.

La variante "latin" es el mismo codificador con los tokens de scripts no latinos eliminados, lo que reduce el vocabulario de 248.320 a 145.496 filas y deja intactos el resto de pesos. El tokenizer correspondiente va embebido en el fichero, de modo que no requiere nodos personalizados y se carga igual con tipo `moss_image`. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si hubo RLHF o DPO en el modelo base Qwen3.5-9B.

## Capacidades

- Codificación de prompts textuales exclusivamente para text-to-image con MOSS-Image en ComfyUI.
- No puede recibir imágenes como entrada (sin torre de visión).
- No puede generar texto (sin `lm_head`).
- No es un modelo de chat, razonamiento, código, matemáticas ni agentes; se limita a feature extraction de texto.
- Capacidad multilingüe en la variante textonly (incluye CJK y cirílico); la variante "latin" solo mantiene scripts latinos.
- Emisión de embeddings de prompt idénticos al codificador INT8 original en las pruebas realizadas por el autor: imágenes píxel a píxel iguales en 3 de 3 prompts de prueba en inglés.
- No dispone de tool calling, function calling ni modo thinking.

## Casos de uso

- Generación de imagen en ComfyUI con MOSS-Image: sustitución directa del codificador INT8 original para ahorrar 1,67 GiB con salida idéntica, colocando el fichero en `ComfyUI/models/text_encoders` y cargándolo con CLIPLoader y tipo `moss_image`.
- Entornos con VRAM o disco limitados en ComfyUI: reduce el peso del codificador para pipelines de text-to-image sin someter a discusión el resultado visual, útil en máquinas como una GTX 1660 Super de 6 GB.
- Instalaciones que solo necesitan text-to-image y no image-to-image: al eliminar la torre de visión y `lm_head`, se evita cargar pesos que no se usarán.
- Despliegues multilingües con scripts latinos: la variante "latin" (7,02 GiB) mantiene salida idéntica en inglés (y presumiblemente en español, francés, etc.) con un vocabulario más compacto.
- Despliegues en CJK o cirílico: usar la variante textonly para evitar perder la tokenización correcta y obtener imágenes de calidad comparable al INT8 original.
- Pipelines con LoRA de paso reducido (por ejemplo, el LoRA de 8 pasos de kefallrain): el codificador es intercambiable con el original manteniendo ajustes, semillas y configuración.
- Repacks orientados a portabilidad en formato safetensors: tokenizer embebido y sin nodos personalizados facilitan el intercambio del fichero entre instalaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de validación proporcionado por el autor es la equivalencia píxel a píxel de las imágenes generadas respecto al INT8 original en tres escenas (frog, whale, bakery) con semillas 404 y 101, 688×1024, 8 pasos, CFG 1, euler/simple.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El peso del fichero es de 7,41 GiB (textonly) o 7,02 GiB (latin); la VRAM real depende de MOSS-Image y del pipeline completo y no se ha medido.
- GPU recomendadas: no disponible; el autor ha probado el conjunto sobre una GTX 1660 Super de 6 GB con ComfyUI 0.49.0.
- Cabe en GPU de consumo: sí, se ha ejecutado en GTX 1660 Super 6 GB en la configuración indicada.
- Opciones de despliegue: ComfyUI (versión 0.49.0 probada) con CLIPLoader tipo `moss_image`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo de texto.
- Latencia y throughput: no medidos. El autor indica explícitamente que no ha medido el tiempo de carga ni la memoria pico.

## Comparativa con modelos similares

| Modelo | Tamano fichero | Módulos | Licencia | Notas |
|---|---|---|---|---|
| El presente `qwen3.5-9b-int8-textonly` | 7,41 GiB / 7,02 GiB (latin) | Texto | Apache-2.0 | Repack sin visión ni `lm_head` |
| Comfy-Org `qwen3.5_9b_int8_convrot.safetensors` | 9,08 GiB | Texto + visión + `lm_head` + MTP | Apache-2.0 | Cuantización original |
| `PotatoForge/qwen3.5-9b-w4a8-textonly` | 4,59 GiB | Texto | Apache-2.0 | Text-only, salidas cercanas pero no idénticas |
| `PotatoForge/qwen3.5-9b-w3a8-textonly` | 3,78 GiB | Texto | Apache-2.0 | Text-only, salidas cercanas pero no idénticas |
| Qwen3.5-9B (Qwen team) | no disponible | Texto completo (LLM) | no disponible | Modelo base sin cuantizar |

## Limitaciones y advertencias

- No es un modelo de texto general: no admite entrada de imagen ni genera texto. ComfyUI muestra avisos de pesos faltantes para `visual...` y `model.lm_head`, que el autor indica como esperados.
- La verificación de equivalencia cubre solo tres prompts en inglés, un único checkpoint de MOSS-Image y un LoRA de paso reducido; no hay pruebas en otros idiomas, configuraciones ni checkpoints.
- La variante "latin" degrada la calidad en scripts no latinos (CJK, cirílico, etc.) por el vocabulario reducido; el autor recomienda usar la variante textonly en esos casos.
- No se ha medido ni la memoria pico ni el tiempo de carga, por lo que las estimaciones de VRAM y latencia en producción no están respaldadas por datos.
- Requiere una versión de ComfyUI que pueda cargar el formato INT8 ConvRot de Comfy-Org; probado solo en 0.49.0.
- Sin datos de sesgos, alucinación o robustez (no aplica como modelo generativo de texto, pero la codificación de prompts puede heredar sesgos del modelo base Qwen3.5-9B, no evaluados en esta ficha).
- Licencia Apache-2.0 declarada en el repo; verificar el cumplimiento de la licencia del modelo base Qwen3.5-9B y del original de Comfy-Org antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/PotatoForge/qwen3.5-9b-int8-textonly
- Repack W4A8: https://huggingface.co/PotatoForge/qwen3.5-9b-w4a8-textonly
- Repack W3A8: https://huggingface.co/PotatoForge/qwen3.5-9b-w3a8-textonly
- Modelo base de Comfy-Org: https://huggingface.co/Comfy-Org/MOSS-Image
- Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- LoRA de 8 pasos de kefallrain (Civitai): https://civitai.com/models/3077665/moss-image-sft-mini-turbo-loras-348-steps?modelVersionId=3528353
