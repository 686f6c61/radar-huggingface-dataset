# Trecto/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-BCQ-M

## Resumen

Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-BCQ-M es una cuantización en formato BCQ-M (nivel medio) del fine-tune de DavidAU sobre `Qwen/Qwen4-35B-A3B`, un modelo de mezcla de expertos con aproximadamente 35.000 millones de parámetros totales y 3.000 millones activos por token. El modelo base ha sido sometido a un proceso de abliteración que elimina las capas de rechazo, por lo que responde a instrucciones que la versión original declina, sin ninguna capa de seguridad añadida.

La relevancia de esta ficha radica en que introduce un formato de pesos propietario, BCQ (v4), que no es GGUF y requiere el runtime PreonStar (`p36`) con soporte Vulkan. Según la model card, BCQ v4 mantiene el mismo tamaño que v3 pero reduce la divergencia KL frente a BF16 de 0,0178 a 0,0142 en tokens de asistente. El repositorio ocupa 61,1 GB e incluye cuantizaciones opcionales de la torre de visión y de la tabla de embeddings PLE.

El interés práctico está en su orientación al hardware AMD BC-250: es la primera cuantización BCQ-M de esta familia pensada para ejecutarse de forma nativa en esa placa mediante Vulkan, algo que los formatos GGUF convencionales no ofrecen con este rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, con cabeza de borrador MTP incluida |
| Parametros totales | 20.480.458.752 (según metadatos del Hub); ~35B según el nombre del modelo |
| Parametros activos | ~3B (indicado por el sufijo A3B del nombre) |
| Longitud de contexto | No especificada de forma oficial; el ejemplo de arranque usa `-c 65536` |
| Tipos de cuantizacion | BCQ-M (tier medio, formato BCQ v4); PLE opcional en Q8_0; visión en q6r o q8r |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | BCQ (propietario, no GGUF); `trunk.safetensors`, `experts/`, `bcq.json`; visión en safetensors; PLE en GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es `Qwen/Qwen4-35B-A3B`, una arquitectura de mezcla de expertos con aproximadamente 35B parámetros totales y alrededor de 3B activos por token. DavidAU ha realizado un fine-tune abliterado (eliminación de direcciones de rechazo) bautizado como Heavy Deckard 2.0 / Turbo-Brilliance 2.0, que también incluye una cabeza de borrador MTP actualizada para decodificación especulativa. El repositorio de Trecto solo modifica el formato de pesos, no los pesos lógicos.

La cuantización BCQ-M aplica el mismo recetario v4 que `Trecto/Qwen4-35B-A3B-BCQ-M`, con un tamaño equivalente al tier medio de BCQ. Según la model card, la KL frente a BF16 en tokens de asistente medida con `eval6` pasa de 0,0178 en v3 a 0,0142 en v4. El runtime PreonStar detecta automáticamente la plantilla de chat de DavidAU (modos `{REASON:...}`), aunque puede desactivarse con `--chat-template off`. No se han publicado detalles sobre el número de tokens de entrenamiento ni sobre el proceso de RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto y conversación multi-turno con ventana de hasta 65 536 tokens en el ejemplo de arranque.
- Razonamiento y modo de pensamiento controlado mediante plantilla Turbo-Brilliance (`{REASON:...}`, incluidos los modos `{REASON:007}`, `{REASON:x007}` y `{REASON:xhigh}`).
- Comprensión de imagen y texto (pipeline `image-text-to-text`) mediante la torre de visión BCQ-native (`mmproj-Qwen4-35B-A3B-q6r.safetensors` o `q8r`).
- Capacidades multilingües en 16 idiomas (ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi).
- Modo sin censura: responde a instrucciones que el modelo original rechaza, sin capa de seguridad.
- Decodificación especulativa mediante la cabeza MTP incluida (parámetros `--mtp-draft 5 --mtp-margin 1.0`).
- Compatible con el runtime PreonStar (v2026.12.30 o superior para v4; v2026.12.24 para v3) sobre Vulkan.
- Soporte de tool calling y agentes: no disponible explícitamente en la model card.
- Capacidad de audio: no disponible.

## Casos de uso

- Inferencia local en placas AMD BC-250: es el caso de uso central del repositorio; el formato BCQ-M está optimizado para Vulkan en esa placa y evita la sobrecarga de GGUF. Se arranca con `./p36-server --vulkan -m ../Deckard-2.0-BCQ-M -c 65536`.
- Investigación de alineación y seguridad: permite estudiar el comportamiento de modelos abliterados frente a los originales, útil para equipos que analizan mecanismos de rechazo en MoE.
- Generación de texto creativo sin restricciones editoriales: la naturaleza uncensored permite redactar narrativa o guiones sin filtros, algo útil en prototipos artísticos.
- Procesamiento multimodal en local: cargando la torre `mmproj-Qwen4-35B-A3B-q6r.safetensors` (338 MiB, ~2x más rápido que GGUF) se obtiene descripción de imágenes y VQA sobre un contexto de 65 536 tokens.
- Evaluación de decodificación especulativa: la cabeza MTP incluida y los parámetros `--mtp-draft` / `--mtp-margin` permiten medir el rendimiento de la especulación sobre arquitecturas MoE.
- Traducción y asistentes multilingües: 16 idiomas cubiertos, útil para prototipos de traducción técnica o atención al público.
- Experimentación con plantillas de razonamiento: los modos `{REASON:...}` de la plantilla jinja permiten comparar razonamiento extendido frente a respuestas directas en una misma ejecución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato numérico proporcionado es la divergencia KL medida con `eval6` en tokens de asistente:

| Version | KL vs BF16 (menor es mejor) |
|---|---|
| BCQ v3 | 0,0178 |
| BCQ v4 | 0,0142 |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 61,1 GB en disco; con BCQ-M el tier medio reduce el peso, pero no se detalla la VRAM exacta. La PLE opcional en Q8_0 requiere 20,27 GiB de mmap en host.
- GPU recomendadas: AMD BC-250 (placa objetivo, vía Vulkan). Para `--cuda` solo es posible usar BCQ v3, ya que v4 no carga por esa vía.
- Cabe en GPU de consumo: no disponible (solo se documenta la BC-250; el modelo es de 35B y el runtime `p36-server` es compatible solo con Vulkan en v4).
- Opciones de despliegue: PreonStar (`p36-server`) con `--vulkan`; tarball Linux x86-64 en `v2026.12.30`. No hay soporte documentado de llama.cpp, vLLM, Ollama ni TGI, ya que el formato BCQ no es GGUF.
- Latencia y throughput: no disponibles. La model card no publica cifras, aunque usa `--mtp-draft 5 --mtp-margin 1.0` como valores recomendados.
- Vision: `mmproj-Qwen4-35B-A3B-q6r.safetensors` (338 MiB, ~2x más rápido que el GGUF de 586 MiB) o `q8r` (444 MiB).

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trecto/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-BCQ-M | BCQ-M (v4) | 35B / 3B activos | No especificado (ejemplo 65 536) | Apache 2.0 | Solo runtime PreonStar |
| DavidAU/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x | Safetensors (BF16) | 35B | No disponible | Apache 2.0 | HF, runtime estándar |
| Trecto/Qwen4-35B-A3B-BCQ-M | BCQ-M (v4) | 35B | No disponible | Apache 2.0 | Solo runtime PreonStar |
| Qwen/Qwen4-35B-A3B (original) | Safetensors | 35B | No disponible | Apache 2.0 | Amplia, con censura |

El diferenciador técnico del modelo de esta ficha es la cuantización BCQ-M, que reduce el tamaño de descarga respecto al tensor BF16 y mantiene la KL a 0,0142, frente a lo que se obtendría en Safetensors. Como contrapartida, solo se puede ejecutar en PreonStar con Vulkan (o v3 con CUDA), por lo que la anchura de herramientas es mucho menor que la de vLLM, llama.cpp o Ollama.

## Limitaciones y advertencias

- Modelo sin censura (abliterado): responde a instrucciones que el modelo original rechaza. No lo expongas a usuarios finales sin una capa de moderación propia.
- Sesgos desconocidos: no hay documentación de evaluación de sesgos en la información disponible.
- Riesgo de alucinación: inherente a un modelo de 35B/3B activos, agravado por la falta de benchmarks publicados.
- Contexto máximo no documentado de forma oficial: el ejemplo de arranque usa 65 536 tokens y no se indica el límite real de la ventana efectiva.
- Licencia Apache 2.0 en el repositorio, pero la model card no aclara restricciones de uso comercial más allá de la licencia del modelo base de DavidAU y de Qwen; verifica la procedencia del fine-tune antes de producción.
- Formato BCQ propietario: depende de PreonStar (v2026.12.30 o superior para v4). No se puede cargar en llama.cpp, vLLM, Ollama ni TGI. v4 tampoco carga con `--cuda`; para CUDA usa la rama `v3`.
- Tamaño de repositorio de 61,1 GB: requiere más de 60 GB de disco libre y descarga selectiva.
- Visión opcional: si no se descarga el `mmproj`, las entradas de imagen no funcionan; la torre de visión es compartida con otros packs Qwen4 BCQ, pero es necesario descargarla aparte.
- La plantilla de chat Turbo-Brilliance introduce una diferencia de cuatro líneas respecto a la plantilla original de Qwen (modo emitido como turno de sistema en lugar de delante de cada mensaje); un cambio de plantilla puede alterar el comportamiento del modelo.
- No hay soporte documentado de tool calling ni de uso agente; los casos de uso con herramientas pueden requerir ingeniería adicional.
- No se dispone de cifras de latencia o throughput publicadas para estimar cargas de producción.

## Enlaces

- Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-BCQ-M
- Rama v4: https://huggingface.co/Trecto/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-BCQ-M/tree/v4
- Rama v3: https://huggingface.co/Trecto/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-BCQ-M/tree/v3
- Modelo base (DavidAU): https://huggingface.co/DavidAU/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x
- Discusión sobre la plantilla de chat: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x/discussions/6
- Repo cuantización BCQ: https://github.com/Trecto34/bcq-quant
- Runtime PreonStar: https://github.com/Trecto34/PreonStar
- Documentación de la placa BC-250: https://github.com/Trecto34/PreonStar/blob/main/docs/hardware/bc250.md
- Release PreonStar v2026.12.30: https://github.com/Trecto34/PreonStar/releases/tag/v2026.12.30
- Repo hermano BCQ-M (Qwen4 base): https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ-M
