# unknown797/DaisyRose-27B-UD-Q4_K_XL-GGUF

## Resumen

DaisyRose-27B-UD-Q4_K_XL-GGUF es una cuantización GGUF dinámica de tipo `UD-Q4_K_XL` (5,17 bits por peso) del modelo multimodal RadixArk/DaisyRose-27B, que a su vez deriva de Qwen/Qwen3.8-27B. El autor de la cuantización es el usuario unknown797, y el resultado se distribuye en un repositorio de 18,6 GB con licencia Apache 2.0. El modelo conserva la torre de visión original de su base, por lo que mantiene la capacidad image-text-to-text, y se empaqueta con dos proyectores multimodales alternativos (uno F16 de Unsloth y otro BF16 del modelo original de RadixArk).

La particularidad de esta ficha es que la cuantización no busca solo reducir tamaño, sino compatibilidad nativa con el runtime Gufo/Loom Fun sobre GPUs integradas AMD Strix Halo (gfx1151). El autor replica exactamente el layout dinámico de 866 tensores de Unsloth y preserva la cabeza especulativa MTP (multi-token prediction) del modelo base, lo que permite decodificación especulativa integrada sin un modelo draft externo. También se documenta una ruta alternativa con decodificación especulativa `dflash2` usando un draft de z-lab.

Con 27.320.697.856 parámetros totales (unos 27,3 mil millones) y un peso principal de 17,66 GB, el modelo está pensado para ejecutarse en hardware de consumo de gama alta y en plataformas con memoria unificada. No hay benchmarks de calidad publicados por el autor, por lo que cualquier evaluación de rendimiento debe tratarse como pendiente o procedente de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.8-27B; incluye cabeza especulativa MTP |
| Parametros totales | 27.320.697.856 (27,3 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF `UD-Q4_K_XL` (5,17 BPW); proyectores en F16 y BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors como origen del modelo base) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer multimodal de la familia Qwen3.8, con una torre de visión y un proyector vision-language que se distribuye por separado en formato GGUF (`mmproj`). El modelo base RadixArk/DaisyRose-27B es un ajuste o derivado de Qwen/Qwen3.8-27B, y esta cuantización reproduce el layout dinámico de 866 tensores de Unsloth, lo que implica una asignación de bits por tensor no uniforme (los tensores más sensibles reciben más precisión) manteniendo un promedio de 5,17 BPW.

El detalle técnico más relevante es la preservación de la cabeza especulativa MTP del modelo base, que actúa como draft interno para decodificación especulativa en el runtime Gufo/Loom. Como alternativa, la model card documenta el uso de `dflash2` con el draft `Qwen3.8-27B-DFlash2-Q4_K_M.gguf` (1,14 GB) de z-lab. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base; tampoco se detalla la innovación de atención o el esquema de posiciones.

## Capacidades

- Generación de texto conversacional multi-turno, con pipeline declarado `image-text-to-text`.
- Comprensión de imágenes mediante el proyector multimodal (`mmproj-F16.gguf` o `mmproj-DaisyRose-27B-BF16.gguf`).
- Razonamiento y generación de código heredados del modelo base Qwen3.8-27B (no verificados con benchmarks en esta ficha).
- Decodificación especulativa integrada mediante la cabeza MTP preservada, o mediante draft externo `dflash2`.
- Compatibilidad con endpoints tipo OpenAI a través del servidor Gufo (`--served-model-name`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal local en Strix Halo: el modelo puede ejecutarse en una GPU integrada AMD Ryzen AI Max+ 395 con memoria unificada, atendiendo consultas que combinan imagen y texto sin depender de la nube, gracias a la ruta Gufo/Loom documentada.
- Análisis de capturas y documentos escaneados: con el proyector `mmproj` cargado, el modelo puede describir, resumir o extraer información de imágenes en flujos de trabajo de escritorio, usando `llama-server` o LM Studio.
- Prototipado de asistentes conversacionales: el pipeline `image-text-to-text` y la compatibilidad con endpoints OpenAI permiten integrarlo en aplicaciones web o de escritorio que ya consumen APIs compatibles.
- Inferencia con decodificación especulativa en producción ligera: la cabeza MTP o el draft `dflash2` reducen la latencia de generación en hardware limitado, lo que lo hace adecuado para chatbots interactivos en equipos de consumo.
- Evaluación y experimentación con cuantizaciones dinámicas: investigadores pueden comparar el layout UD-Q4_K_XL de Unsloth con otras cuantizaciones del mismo base para medir la degradación de calidad en tareas multimodales.
- Despliegue en entornos con memoria unificada y sin GPU dedicada: al caber en 17,66 GB de pesos más 0,93 GB de proyector, es viable en equipos con 24-32 GB de RAM/VRAM compartida, útil para demos y estaciones de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que las evaluaciones estandarizadas de calidad (MMLU, GPQA, SWE-bench, etc.) no se han ejecutado todavía y que se aceptan evaluaciones de la comunidad. Solo se confirma que el throughput fue verificado localmente en Windows 11 con AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151), Adrenalin 26.11.2, Gufo v0.37.0 y Loom Fun, sin cifras concretas de tokens por segundo.

## Requisitos de hardware

- VRAM/RAM estimada: 17,66 GB para los pesos principales en Q4_K_XL, más 0,93 GB para el proyector multimodal; en la práctica se recomienda al menos 24 GB de memoria total para margen de contexto y caché KV.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) es el objetivo declarado; también cabe en GPUs dedicadas con 24 GB o más (RTX 4090, RTX 3090, A100 40 GB, H100) mediante llama.cpp o LM Studio.
- Consumer GPU: sí, en tarjetas con 24 GB de VRAM (RTX 4090, RTX 3090) y en equipos con memoria unificada de 32 GB o más. En GPUs de 16 GB no cabe completo sin offload a RAM.
- Opciones de despliegue: Gufo con Loom Fun (ruta recomendada para gfx1151), Gufo sin Loom con draft `dflash2`, `llama-server` estándar y LM Studio.
- Latencia y throughput: no disponibles en cifras; el autor solo confirma que el throughput fue verificado en Strix Halo con Gufo v0.37.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| DaisyRose-27B-UD-Q4_K_XL-GGUF (este) | 27,3 B | No disponible | GGUF UD-Q4_K_XL 5,17 BPW | Apache 2.0 | Multimodal, MTP, optimizado para Strix Halo |
| RadixArk/DaisyRose-27B | 27,3 B | No disponible | safetensors / GGUF | Apache 2.0 | Modelo base del que deriva esta cuantización |
| Qwen/Qwen3.8-27B | 27,3 B | No disponible | safetensors | Apache 2.0 | Modelo original de Qwen; sin ajuste DaisyRose |
| unsloth/Qwen3.8-27B-GGUF (UD-Q4_K_XL) | 27,3 B | No disponible | GGUF UD-Q4_K_XL | Apache 2.0 | Mismo layout de 866 tensores; sin ajuste DaisyRose |

## Limitaciones y advertencias

- No hay benchmarks de calidad publicados: el rendimiento real en MMLU, GPQA, SWE-bench o tareas multimodales es desconocido y no debe asumirse a partir del modelo base.
- Alucinación: como todo modelo generativo, puede producir contenido plausible pero falso, especialmente en tareas de visión o razonamiento complejo; no se documentan mitigaciones específicas.
- Sesgos: no se documenta ninguna evaluación de sesgos; los sesgos del modelo base Qwen3.8-27B y del ajuste DaisyRose se heredan sin cuantificar.
- Idiomas: la información no especifica qué idiomas soporta; no se debe asumir cobertura multilingüe amplia.
- Contexto: la longitud de contexto no está documentada en esta ficha; configurar valores altos sin verificar puede degradar la calidad.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las licencias y condiciones de los modelos base (RadixArk/DaisyRose-27B y Qwen/Qwen3.8-27B) antes de desplegar en producción.
- Compatibilidad: el layout de 866 tensores y la cabeza MTP están pensados para Gufo/Loom; en `llama.cpp` estándar o LM Studio debe usarse el proyector BF16 original y no se garantiza el mismo rendimiento especulativo.
- Repositorio con pocas señales de validación: 508 descargas y 0 likes en el momento de la consulta; no hay evidencia de revisión por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/unknown797/DaisyRose-27B-UD-Q4_K_XL-GGUF
- Modelo base RadixArk/DaisyRose-27B: https://huggingface.co/RadixArk/DaisyRose-27B
- GGUF de RadixArk/DaisyRose-27B: https://huggingface.co/RadixArk/DaisyRose-27B-GGUF
- Modelo original Qwen/Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- GGUF de Unsloth Qwen3.8-27B: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Paquete Loom Fun: https://huggingface.co/loom-fun/unsloth-Qwen3.8-27B-UD-Q4_K_XL
- Runtime Gufo: https://gufo.blog
- Draft DFlash2 de z-lab: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2-GGUF
