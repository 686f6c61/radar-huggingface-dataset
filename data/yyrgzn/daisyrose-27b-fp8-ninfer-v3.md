# yyrgzn/DaisyRose-27B-FP8-NInfer-v3

## Resumen

DaisyRose-27B-FP8-NInfer-v3 es un artefacto de inferencia en formato propietario NInfer (extensión `.ninfer`) publicado por el usuario yyrgzn, que empaqueta una conversión del checkpoint oficial RadixArk/DaisyRose-27B-FP8. El modelo subyacente, DaisyRose-27B, es el primer modelo de RadixArk: un modelo multimodal de razonamiento construido sobre Qwen3.8-27B y entrenado exclusivamente con aprendizaje por refuerzo, sin supervisión fina ni destilación, sobre unas 1.200 tareas de agentes de horizonte largo con sesiones de hasta 1M de tokens.

La relevancia de este artefacto es de infraestructura más que algorítmica: no es un checkpoint de Transformers, ni una distribución de Safetensors, ni un GGUF. Está pensado únicamente para el motor NInfer, que carga pesos FP8 E4M3 con escalado por fila, torre de visión en BF16, cabezas MTP en Q8 group-32 y módulos DFlash2 en Q4/Q5/Q6 group-64. El resultado es un único fichero de 28,20 GiB que integra texto, visión, decodificación especulativa y recursos de frontend, orientado a despliegue en GPUs CUDA como RTX 4090 o RTX Pro 6000.

El modelo conserva la arquitectura, el tokenizador, la plantilla de chat y la ventana de contexto de 256K tokens de Qwen3.8-27B, por lo que se presenta como sustituto directo del modelo base en tareas de razonamiento multimodal y agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForCausalLM` (transformer multimodal con torre de visión, MTP y DFlash2) |
| Parametros totales | 27B (según el nombre del modelo; no se detalla desglose) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | FP8 E4M3 con escala BF16 por fila (texto); Q8 group-32 (MTP); Q4/Q5/Q6 group-64 (DFlash2); BF16 (visión, gating GDN `a`/`b`, control) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (contenedor NInfer v3, 28,20 GiB), no compatible con Transformers, Safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base DaisyRose-27B parte de Qwen3.8-27B y mantiene su arquitectura, tokenizador y plantilla de chat. Se entrenó exclusivamente con aprendizaje por refuerzo sobre aproximadamente 1.200 tareas de agentes de horizonte largo, con sesiones de hasta 1M de tokens, durante 18 días en 144 GPUs H200. No hubo supervisión fina ni destilación. El resultado declarado es una mejora en Terminal Bench 4.1 pass@1 de 5,6 a 12,0.

La conversión a NInfer v3 aplica un esquema de cuantización por operador. El checkpoint original usa FP8 E4M3 con bloques de 128×128 y una rejilla `weight_scale_inv` en BF16; el conversor decodifica cada bloque en FP32 (donde la mantisa E4M3 multiplicada por la escala BF16 cabe sin redondeo) y recodifica con una escala BF16 por fila de salida (`fp8_row_maxabs`). Se cuantizan así 258 tensores: embedding, cabeza de salida y proyecciones de texto. Las proyecciones de gating GDN `a`/`b` se mantienen en BF16 directo por no ser aptas para FP8 por fila. La torre de visión queda en BF16 completo, MTP en Q8 group-32 y DFlash2 en Q4/Q5/Q6 group-64. El error relativo L2 global medido es del 2,6–2,9 %, atribuido al ruido inherente de E4M3, y el artefacto no contiene NaN.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto).
- Comprensión de imágenes mediante torre de visión en BF16.
- Razonamiento de varios pasos y ejecución de tareas de agente de horizonte largo, hasta 1M de tokens por sesión según el entrenamiento.
- Modo de pensamiento activado por defecto, con nivel de esfuerzo `xhigh` y retención del razonamiento en turnos cerrados (según la plantilla de chat).
- Decodificación especulativa integrada mediante MTP y DFlash2.
- Conversación multiturno con plantilla de chat compatible con Qwen3.8.
- Soporte de tool calling: no disponible de forma explícita en la información proporcionada.

## Casos de uso

- Agentes de terminal y automatización de sistemas: el modelo se entrenó específicamente sobre tareas de agentes de horizonte largo, con mejora medida en Terminal Bench 4.1, por lo que es adecuado para bucles de ejecución de comandos y resolución de incidencias en entornos de línea de comandos.
- Razonamiento multimodal sobre documentos: la torre de visión en BF16 permite procesar capturas, diagramas o documentos escaneados junto con texto en una ventana de 256K tokens, útil para análisis de informes técnicos extensos.
- Asistentes conversacionales de contexto largo: la ventana de 256K tokens y la retención de razonamiento en turnos cerrados facilitan conversaciones multiturno con historial extenso sin truncar.
- Inferencia de baja latencia en GPUs consumer: el artefacto está orientado a CUDA y etiquetado para RTX 4090 y RTX Pro 6000, con decodificación especulativa (MTP y DFlash2) para acelerar la generación en hardware de gama alta de consumo.
- Despliegue en servidores con memoria limitada: al almacenar el texto en FP8 E4M3 por fila, el fichero de 28,20 GiB reduce el requisito de VRAM frente a un checkpoint BF16 equivalente.
- Evaluación de pipelines de agentes: al ser sustituto directo de Qwen3.8-27B (misma arquitectura, tokenizador y plantilla), permite comparar el efecto del entrenamiento por refuerzo sin cambiar el resto del stack.

## Benchmarks y rendimiento

| Benchmark | DaisyRose-27B | Qwen3.8-27B (base) |
|---|---|---|
| Terminal Bench 4.1 (pass@1) | 12,0 | 5,6 |

No se han publicado más resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto ocupa 28,20 GiB en disco; se requiere al menos esa cantidad de VRAM más overhead del motor NInfer (no se especifica el overhead exacto).
- GPUs recomendadas: etiquetado explícitamente para RTX 4090 y RTX Pro 6000; el entrenamiento del modelo base usó H200, pero no se indica requisito de GPU para inferencia más allá de las etiquetas.
- Cabe en GPU consumer: sí, según las etiquetas del repositorio (RTX 4090, 24 GB de VRAM, quedaría muy justo para 28,20 GiB; RTX Pro 6000, con más memoria, sería la opción holgada).
- Opciones de despliegue: exclusivamente el motor NInfer (librería `ninfer`); no es compatible con vLLM, llama.cpp, Ollama ni TGI al no ser Safetensors ni GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DaisyRose-27B-FP8-NInfer-v3 | 27B | 256K | `.ninfer` (NInfer) | Apache 2.0 | Artefacto solo para NInfer; multimodal; RL puro |
| RadixArk/DaisyRose-27B-FP8 | 27B | 256K | Safetensors FP8 E4M3 | Apache 2.0 | Checkpoint oficial de origen, compatible con Transformers |
| Qwen/Qwen3.8-27B | 27B | 256K | Safetensors | no disponible | Modelo base; DaisyRose lo sustituye directamente |
| Qwen3.8-27B-FP8 (conversión NInfer) | 27B | 256K | `.ninfer` | no disponible | Misma receta de conversión NInfer según la model card |

## Limitaciones y advertencias

- El artefacto solo funciona con el motor NInfer; no es un checkpoint de Transformers, Safetensors ni GGUF, por lo que no puede cargarse en herramientas estándar como vLLM, llama.cpp u Ollama.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B puede tener condiciones adicionales no detalladas en la información disponible.
- El error relativo L2 de la cuantización es del 2,6–2,9 %, inherente a E4M3; puede afectar a tareas sensibles a precisión numérica.
- El modelo se entrenó exclusivamente con RL sobre ~1.200 tareas de agentes; no hay datos sobre sesgos, alucinación o cobertura multilingüe.
- Los idiomas soportados no están documentados.
- La plantilla de chat por defecto activa el modo de pensamiento con esfuerzo `xhigh`, lo que incrementa el consumo de tokens y la latencia; puede sobrescribirse con `--chat-template`.
- El repositorio tiene 25 descargas y 0 likes, sin evidencia de validación comunitaria extensa.
- Los pesos de visión y especulativos solo se cargan si se seleccionan al arranque, lo que afecta a la memoria efectiva en tiempo de ejecución.

## Enlaces

- Hugging Face: https://huggingface.co/yyrgzn/DaisyRose-27B-FP8-NInfer-v3
- Modelo base RadixArk/DaisyRose-27B: https://huggingface.co/RadixArk/DaisyRose-27B
- Checkpoint oficial FP8: https://huggingface.co/RadixArk/DaisyRose-27B-FP8
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio NInfer (plantilla de chat): https://github.com/Neroued/ninfer/blob/98dada0e03cb073fd07f905400b5904bc6e82759/tools/chat_templates/qwen3_8.jinja
