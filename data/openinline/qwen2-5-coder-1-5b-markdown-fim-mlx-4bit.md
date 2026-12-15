# OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-4bit

## Resumen

OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-4bit es un modelo de generación de texto experimental (version v0.1.0-rc1) publicado por OpenInline, orientado a completar huecos en documentos Markdown en inglés mediante la técnica fill-in-the-middle (FIM). Deriva de Qwen2.5-Coder-1.5B Base de Alibaba, sobre el que se aplicó un adaptador LoRA (rango 16, alpha 32, 18.464.768 parámetros entrenables) y se fusionó en FP32 antes de redondear a BF16 y cuantizar a MLX 4-bit con cuantización afín por grupos de 64. El resultado ocupa 0,89 GB en disco.

El modelo está pensado para editores que ofrecen autocompletado en línea dentro de documentación, notas o informes, usando el texto a ambos lados del cursor como contexto. Es un modelo pequeño (1,5B parámetros) con licencia Apache 2.0, distribuido en formato safetensors compatible con la librería MLX de Apple, y solo soporta inglés según la model card. Su relevancia radica en que ejemplifica un caso de uso muy concreto (inserción FIM en Markdown) con evaluación publicada y advertencias explícitas sobre fiabilidad.

La model card es inusualmente honesta: documenta que el modelo casi siempre adivina cuando falta evidencia o hay contradicciones, y desaconseja la inserción automática sin revisión humana. En la evaluación publicada, el build MLX-4bit obtiene 45/108 inserciones útiles, empatando con el base MLX Q8, y ofrece texto en 71/72 casos sin evidencia suficiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-1.5B Base) con adaptador LoRA fusionado |
| Parametros totales | 1,5B (modelo base); el adaptador LoRA tiene 18.464.768 parámetros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit afín por grupos de 64 (MLX); existen versiones BF16, MLX-8bit, MLX-4bit y GGUF |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Libreria | mlx |
| Tamano del repo | 0,9 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B Base (checkpoint df3ce67c0e24480f20468b6ef2894622d69eb73b). Sobre esa base se entrenó un adaptador LoRA con rango 16, alpha 32 y siete proyecciones de atención y feed-forward en cada una de las 28 capas, lo que suma 18.464.768 parámetros entrenables. El adaptador se fusionó en FP32 y el resultado se redondeó a BF16; posteriormente se convirtió a pesos MLX 4-bit con cuantización afín por grupos de 64. La arquitectura subyacente es un transformer decoder-only estándar de la familia Qwen2, sin innovaciones adicionales documentadas en la model card.

El entrenamiento (denominado R5, semilla 702) usó entropía cruzada sobre tokens de completado. Hasta el update 52 de 104, el optimizador vio 4.120 ejemplos con 29.040 tokens supervisados, que incluían 2.444 inserciones naturales, 1.451 respuestas escritas por autores y 225 paradas inmediatas. El paso 52 se eligió mediante un panel de desarrollo de 120 prompts; el paso 104 tenía menor pérdida de validación pero produjo menos sugerencias útiles. Los datasets de origen son OpenInline/OpenInline-FIM y OpenInline/Markdown-Decisions. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de texto y completado fill-in-the-middle (FIM) con los marcadores nativos de Qwen (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`).
- Inserción de fragmentos cortos en documentos Markdown en inglés: documentación, notas y informes.
- Decodificación greedy recomendada por el autor; sin formateo de chat.
- Capacidad de devolver una respuesta vacía (silencio) cuando falta evidencia, aunque con baja fiabilidad (71/72 casos ofreció texto en situaciones sin resolver).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: solo inglés según la model card.

## Casos de uso

- Autocompletado en editores Markdown: integrar el modelo en un editor tipo OpenInline para sugerir el fragmento exacto que falta entre el texto anterior y posterior al cursor, con inserción manual y revisión humana.
- Generación de fragmentos de documentación técnica: completar rutas de ficheros, nombres de variables o comandos en READMEs y notas, como en el ejemplo de la model card (`var/snapshots/`).
- Borrador asistido de informes y notas internas: proponer frases o valores concretos en huecos cortos, siempre con revisión posterior de números, fechas y enlaces.
- Herramientas de edición con FIM local en Apple silicon: al ocupar 0,89 GB y usar MLX, es adecuado para apps de escritorio que necesiten un modelo pequeño sin depender de la nube.
- Prototipado de pipelines FIM: servir como referencia para evaluar la técnica de inserción en huecos antes de escalar a modelos mayores como el adaptador de 7B del mismo autor.
- Filtrado y rechazo de salidas: el modelo puede usarse como generador de candidatos en un sistema que aplique filtros (límite de 24 tokens, parada en end-of-text, rechazo de repeticiones y de texto que duplique el sufijo).

## Benchmarks y rendimiento

Evaluación de escritura publicada en la model card (panel de 108 prompts: 72 huecos naturales y 36 escritos por autores):

| Modelo | Huecos naturales /72 | Huecos escritos /36 | Total útil /108 | Errores factuales /108 |
|---|---:|---:|---:|---:|
| Base (MLX Q8) | 28 | 17 | 45 | 25 |
| MLX-4bit | 30 | 15 | 45 | 25 |

Comprobación adicional de desarrollo con 18 briefs ficticios (72 casos sin resolver, 216 respuestas soportadas):

| Metrica | MLX-4bit |
|---|---:|
| Casos sin resolver en los que ofreció texto | 71/72 |
| Respuestas soportadas acertadas | 78/216 |

El adaptador de 7B del mismo autor obtuvo 69/108 en el panel de escritura. La model card indica que el adaptador de 1,5B ganó 15 y perdió 8 sugerencias útiles frente al base sin adaptar (p exacta emparejada = 0,21), por lo que la ventaja no es concluyente. Las evaluaciones se generaron en serie con decodificación greedy, límite de 24 tokens y los filtros de OpenInline 0.10.0.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 0,89 GB en 4-bit; la inferencia en MLX requiere memoria unificada de Apple silicon, no VRAM dedicada.
- GPU recomendadas: hardware Apple silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con `mlx-lm`. No está pensado para GPU NVIDIA/AMD en este formato.
- Cabe en cualquier Mac con Apple silicon; el autor recomienda probar MLX-8bit primero si la memoria lo permite.
- Opciones de despliegue: `mlx-lm` (librería principal), `huggingface_hub` para descarga; existe una versión GGUF para llama.cpp y una versión BF16.
- Latencia y throughput: no disponibles en la información proporcionada. La model card advierte que la comparación de modelos no mide latencia de despliegue.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (panel 108) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Markdown FIM 1.5B MLX-4bit | 1,5B | No disponible | 45/108 útiles, 25 errores factuales | Apache 2.0 | Hugging Face (MLX-4bit, MLX-8bit, BF16, GGUF, LoRA) |
| OpenInline Markdown FIM 1.5B Base (MLX Q8) | 1,5B | No disponible | 45/108 útiles, 25 errores factuales | Apache 2.0 | Hugging Face |
| OpenInline Markdown FIM 7B LoRA | 7B | No disponible | 69/108 útiles | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B Base | 1,5B | No disponible | No evaluado en este panel | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo casi siempre adivina cuando falta evidencia o esta es contradictoria: ofreció texto en 71/72 casos sin resolver y solo acertó 78/216 respuestas soportadas.
- No es fiable para entrada de datos desatendida, extracción factual ni resolución de conflictos; el autor recomienda revisar cada sugerencia y mantener la inserción automática desactivada.
- Riesgo de errores factuales: 25/108 en el panel de evaluación, incluyendo adiciones no soportadas por el contexto.
- Riesgo de bucles en la generación, incluso con respuestas de 24 tokens (repetición de dígitos); se recomienda rechazar secuencias largas del mismo dígito y texto que duplique el sufijo.
- En desarrollo, el adaptador sugirió eliminar una carpeta compartida cuando el autor solo quería quitar un acceso directo de la barra lateral.
- Solo soporta inglés; no hay datos de rendimiento en otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental (v0.1.0-rc1) y las advertencias de fiabilidad desaconsejan su uso en producción sin supervisión.
- No se documenta longitud de contexto máxima; el uso previsto son huecos cortos con contexto limitado.
- Si se aplica el LoRA sobre un modelo ya fusionado, la actualización se aplica dos veces; el LoRA solo debe aplicarse al Qwen2.5-Coder-1.5B Base original.
- El recuento de parámetros de la ficha de Hugging Face está sin verificar y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-4bit
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-BF16
- Version MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-8bit
- Version GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-GGUF
- Adaptador LoRA 1.5B: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-LoRA
- Adaptador LoRA 7B: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-LoRA/tree/v0.1.0-rc1
- Qwen2.5-Coder-1.5B Base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B/tree/df3ce67c0e24480f20468b6ef2894622d69eb73b
- Dataset OpenInline FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM/tree/86f00b1089089f98441ad9105dd3a1475f1926dc
- Dataset Markdown Decisions: https://huggingface.co/datasets/OpenInline/Markdown-Decisions/tree/294804040390f78853808f6e389fa7e356254cfe
- Repositorio de entrenamiento: https://github.com/OpenInline/training
- Proyecto OpenInline: https://github.com/OpenInline/OpenInline
