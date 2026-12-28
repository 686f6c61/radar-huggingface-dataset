# shrugging-shoulders/gemma-4-12B-ApertureLine-WIP-GGUF

## Resumen

ApertureLine-12B es una colección de checkpoints en formato GGUF, en estado de trabajo en progreso (WIP), publicada por el usuario shrugging-shoulders a partir del modelo base google/gemma-4-12B-it. Su objetivo declarado es conseguir un razonamiento "más denso en decisiones" sobre Gemma 4 de 12B, es decir, afinar el modelo base para que tome decisiones intermedias de forma más explícita y útil durante tareas de razonamiento.

El modelo se distribuye exclusivamente como cuantizaciones GGUF orientadas a inferencia local y despliegue con motores compatibles con llama.cpp/vLLM, con variantes Q8_0, Q4_K_M y Q5_K_S, además de un proyector multimodal (mmproj) en F32 para habilitar capacidades visión-lenguaje. El repositorio ocupa 66,6 GB y acumula 4388 descargas, lo que indica interés de la comunidad por variantes afinadas del modelo base.

La relevancia actual radica en que es un ejemplo de fine-tuning comunitario sobre un modelo 12B con licencia Apache 2.0, pero con un aviso explícito del autor: es un checkpoint de pruebas, con problemas conocidos (bucles en versiones iniciales, tool calling roto en la primera iteración) y sin benchmarks publicados. Debe tratarse como material experimental, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (heredada de google/gemma-4-12B-it; no se especifica en la información proporcionada) |
| Parametros totales | No disponible (el nombre indica 12B, pero la información del repositorio indica que el recuento de parámetros no está verificado; no se infiere tamaño de pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q8_0, Q4_K_M, Q5_K_S; proyector multimodal mmproj en F32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en el repositorio) |

## Arquitectura y entrenamiento

La arquitectura no se describe en la información proporcionada más allá de indicar que el modelo deriva de google/gemma-4-12B-it mediante un proceso de ajuste fino comunitario. El autor lo presenta como "un intento de desarrollar un razonamiento más denso en decisiones" sobre Gemma 4 12B, lo que sugiere un post-entrenamiento orientado a mejorar la calidad de las decisiones intermedias durante el razonamiento, aunque no se detallan el dataset, el número de tokens de entrenamiento ni la metodología (RLHF, DPO, SFT, etc.).

Sí se documenta la evolución entre checkpoints: el run 80 es la versión inicial "estable en la medida de lo posible", con problemas de bucle y tool calling roto; el run 134 mejora la estabilidad y arregla el tool calling; el run 260 añade capacidades de visión-lenguaje mediante el proyector mmproj y reduce las preocupaciones de seguridad; y el run 300 mejora la claridad del razonamiento, corrige la terminación del tool calling en vLLM y mejora la comprensión de tareas. La etiqueta "WIP" y el aviso "Wet paint ahead" confirman que el entrenamiento sigue en curso y que las versiones publicadas son hitos intermedios.

## Capacidades

- Generación de texto conversacional (la ficha de Hugging Face incluye la etiqueta conversational).
- Razonamiento con modo de "densidad de decisión" mejorada, según el objetivo declarado del autor (las etiquetas think no se mencionan explícitamente en la información disponible).
- Tool calling / function calling: roto en el run 80, corregido en el run 134, y con correcciones específicas para la terminación en vLLM en el run 300.
- Capacidades visión-lenguaje en el run 260 en adelante, siempre que se use el proyector multimodal mmproj F32 proporcionado en el repositorio.
- Capacidad de agente y razonamiento multi-paso: implícita en el objetivo de "razonamiento más denso en decisiones", aunque no se documenta formalmente.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local de chat en estaciones de trabajo: los checkpoints GGUF Q4_K_M y Q5_K_S permiten ejecutar un modelo de 12B en GPUs de consumo y en CPU con llama.cpp u Ollama, ideal para desarrolladores que quieren probar una variante afinada de Gemma 4 sin infraestructura de servidor.
- Prototipado de agentes con tool calling: el run 134 y el run 300 corrigen el tool calling del run 80, por lo que son aptos para experimentar con flujos de llamadas a funciones en entornos de desarrollo, aunque no para producción dada la naturaleza WIP.
- Experimentos de razonamiento en investigación: el objetivo declarado de aumentar la "densidad de decisiones" hace que el run 260 y el run 300 sean candidatos para estudiar cómo cambios en el post-entrenamiento afectan a la estructura del razonamiento, comparando con el modelo base.
- Evaluación multimodal exploratoria: con el mmproj F32, los checkpoints del run 260 en adelante pueden procesar imágenes y texto, útil para probar pipelines de visión-lenguaje en local con llama.cpp.
- Integración en vLLM para pruebas de carga: el run 300 incluye correcciones específicas para la terminación del tool calling en vLLM, lo que permite montar un servidor de pruebas con la API compatible con OpenAI y medir comportamiento antes de adoptar un modelo estable.
- Análisis de seguridad y robustez: el run 260 menciona "menos preocupaciones de seguridad", lo que lo convierte en objeto de estudio para evaluar si el fine-tuning reduce o modifica los rechazos del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. La información del repositorio advierte explícitamente de que el recuento de parámetros no está verificado y no se debe inferir tamaño de pesos ni VRAM a partir de él. Como referencia, el repositorio completo ocupa 66,6 GB, pero incluye múltiples checkpoints y cuantizaciones.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: llama.cpp (por el formato GGUF y el proyector mmproj), Ollama (formato GGUF), vLLM (el autor menciona correcciones de tool calling en vLLM para el run 300), y cualquier motor compatible con GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| ApertureLine-12B (WIP) | No disponible (nombre indica 12B; recuento no verificado) | No disponible | Apache 2.0 | GGUF | Experimental, WIP, sin benchmarks |
| google/gemma-4-12B-it | 12B (según nombre del modelo base) | No disponible | No disponible en la información proporcionada | No disponible | Modelo base oficial |
| Otros GGUF comunitarios de Gemma 4 12B | No disponible | No disponible | No disponible | GGUF | No disponible |

## Limitaciones y advertencias

- Modelo en estado de trabajo en progreso: el propio autor lo califica como "work in progress checkpoint collection for testing" y advierte "Wet paint ahead". No debe usarse en producción.
- El run 80 tiene problemas de bucle y tool calling roto; si se usa, debe preferirse un run posterior (134, 260 o 300).
- Sin benchmarks publicados: no hay evidencia cuantitativa de que el fine-tuning mejore al modelo base en tareas estándar.
- El recuento de parámetros no está verificado según el repositorio; no se deben inferir requisitos de memoria a partir del nombre.
- Idiomas soportados no documentados.
- Licencia Apache 2.0 declarada, pero el modelo base google/gemma-4-12B-it puede tener sus propias condiciones; no se detallan en la información proporcionada.
- Riesgo de alucinación y sesgos: no disponible, pero, al ser un fine-tuning comunitario sobre un modelo base, hereda los sesgos del modelo base y añade los del proceso de ajuste.
- La capacidad de visión requiere el proyector mmproj F32 del repositorio; sin él, el modelo funciona solo como texto.
- La terminación del tool calling en vLLM solo se corrige en el run 300; versiones anteriores pueden fallar en ese escenario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shrugging-shoulders/gemma-4-12B-ApertureLine-WIP-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Checkpoint run 80 (Q8_0): https://huggingface.co/shrugging-shoulders/gemma-4-12B-ApertureLine-WIP-GGUF/blob/main/Checkpoint-182-Bf16-12B-Q8_0.gguf
- Checkpoint run 134 (Q8_0): https://huggingface.co/shrugging-shoulders/gemma-4-12B-ApertureLine-WIP-GGUF/blob/main/Checkpoint-256-Bf16-12B-Q8_0.gguf
- Checkpoint run 260 (Q8_0): https://huggingface.co/shrugging-shoulders/gemma-4-12B-ApertureLine-WIP-GGUF/blob/main/Checkpoint-242-Bf16-12B-Q8_0.gguf
- Proyector multimodal mmproj F32: https://huggingface.co/shrugging-shoulders/gemma-4-12B-ApertureLine-WIP-GGUF/blob/main/Gemma4-12B-mmproj-F32.gguf
- Checkpoint run 300 (Q8_0): https://huggingface.co/shrugging-shoulders/gemma-4-12B-ApertureLine-WIP-GGUF/blob/main/run300-Checkpoint-242-Bf16-12B-Q8_0.gguf
- Checkpoint run 300 (Q4_K_M): https://huggingface.co/shrugging-shoulders/gemma-4-12B-ApertureLine-WIP-GGUF/blob/main/run300-Checkpoint-242-Bf16-12B-Q4_K_M.gguf
- Checkpoint run 300 (Q5_K_S): https://huggingface.co/shrugging-shoulders/gemma-4-12B-ApertureLine-WIP-GGUF/blob/main/run300-Checkpoint-242-Bf16-12B-Q5_K_S.gguf
