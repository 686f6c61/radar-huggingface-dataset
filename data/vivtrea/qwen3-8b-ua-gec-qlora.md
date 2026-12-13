# vivtrea/qwen3-8b-ua-gec-qlora

## Resumen

El modelo `vivtrea/qwen3-8b-ua-gec-qlora` es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base Qwen3-8B de Alibaba, desarrollado por el usuario vivtrea. Su propósito es la corrección gramatical, ortográfica y de puntuación de textos en ucraniano (grammatical error correction, GEC): recibe un documento completo y devuelve el documento corregido preservando significado, estilo y saltos de párrafo. Fue entrenado para la competición de Kaggle "Ukrainian Grammatical Error Correction BSc 2026", en el marco del curso de NLP de la UCU (2026).

Se trata de un adaptador de bajo rango (r=16, alpha=32) aplicado sobre las proyecciones de atención y MLP del transformer de Qwen3-8B, con el modelo base cargado en cuantización 4-bit NF4. Esto reduce drásticamente los requisitos de memoria frente a un ajuste completo, manteniendo el rendimiento del modelo base. El adaptador ocupa aproximadamente 0,2 GB en el repositorio.

La relevancia de este modelo radica en su especialización: aunque parte de un modelo generalista multilingüe de 8 mil millones de parámetros, el ajuste fino lo orienta a una tarea concreta de corrección en un idioma de recursos limitados como el ucraniano, con una métrica objetiva (edit-level F1) y una comparación explícita frente a alternativas. Es un ejemplo típico de adaptación eficiente de un LLM open source a un dominio lingüístico específico mediante PEFT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) con adaptador LoRA (PEFT) |
| Parámetros totales | 8 mil millones (modelo base); adaptador LoRA de bajo rango (r=16) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 3072 tokens (longitud máxima de entrenamiento, prompt + objetivo) |
| Tipos de cuantización | 4-bit NF4 con doble cuantización y cómputo en bf16 (configuración de entrenamiento e inferencia recomendada) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Apache 2.0 (igual que el modelo base; datos de entrenamiento UA-GEC bajo CC BY 4.0) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base Qwen3-8B es un transformer decoder-only de 8 mil millones de parámetros. Sobre él se aplica un adaptador LoRA con rango r=16, alpha=32 y dropout de 0,05, dirigido a las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El modelo base se carga en 4-bit NF4 con doble cuantización y cómputo en bf16 durante el entrenamiento (QLoRA). La pérdida se calcula únicamente sobre el texto corregido, enmascarando los tokens del prompt.

Los datos de entrenamiento provienen del corpus UA-GEC (CC BY 4.0), con una partición aleatoria 90/10 (semilla 42): 1276 documentos para entrenamiento y 142 reservados para validación. Del total de entrenamiento se usaron 1184 documentos; 92 se descartaron porque el prompt más el objetivo superaban los 3072 tokens. El entrenamiento empleó AdamW con learning rate 2e-4, schedule coseno, 3 % de warmup, batch de 1 con 8 pasos de acumulación de gradiente, 1 época (148 pasos), gradient checkpointing y semilla 42. La revisión concreta del modelo base es `b968826d9c46dd6066d109eabc6255188de91218`.

## Capacidades

- Corrección gramatical, ortográfica y de puntuación en ucraniano sobre documentos completos.
- Preservación del significado, el estilo y la división en párrafos del texto original.
- Devolución del texto sin cambios cuando no detecta errores.
- Generación de texto conversacional heredada del modelo base Qwen3-8B (pipeline text-generation, chat template).
- Modo de razonamiento desactivable mediante `enable_thinking=False` en la plantilla de chat.
- Procesamiento de documentos de hasta aproximadamente 3000 tokens.
- No se documentan capacidades de tool calling, agentes, visión ni audio específicas para este adaptador.

## Casos de uso

- Corrección de documentos académicos en ucraniano: el adaptador procesa un documento completo y devuelve la versión corregida manteniendo párrafos y estilo, adecuado para tesis y artículos antes de su entrega.
- Revisión de textos periodísticos y editoriales: integrado en un pipeline previo a publicación, corrige ortografía y puntuación de borradores en ucraniano sin reescribir el contenido.
- Preprocesado de corpus para NLP: limpieza gramatical de textos ucranianos antes de tareas posteriores de etiquetado, traducción o análisis, mejorando la calidad del dato de entrada.
- Asistencia a la escritura en entornos educativos: corrección de redacciones de estudiantes con un modelo conservador que evita sobrecorregir y señala solo errores reales.
- Localización y control de calidad: verificación gramatical de traducciones al ucraniano en flujos de localización, como paso de QA lingüístico automatizado.
- Moderación de contenido generado por usuarios: normalización de textos enviados por usuarios en plataformas ucranianas antes de su almacenamiento o visualización.
- Evaluación comparativa de modelos GEC: como referencia reproducible (misma prompt, decodificación greedy) para comparar adaptadores sobre el corpus UA-GEC.

## Benchmarks y rendimiento

La métrica es edit-level F1 (métrica de la competición), evaluada sobre los 142 documentos de validación reservados, con decodificación greedy y la misma prompt para todos los modelos.

| Modelo | Edit F1 | Precisión | Recall |
|---|---|---|---|
| Qwen3-8B (4-bit), sin adaptador | 0,369 | 0,531 | 0,283 |
| Qwen3-4B-Instruct-2507 + LoRA (mismos datos y ajustes, bf16) | 0,565 | 0,742 | 0,457 |
| Qwen3-8B (4-bit) + este adaptador | 0,576 | 0,747 | 0,469 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4-bit NF4 ocupa aproximadamente 5-6 GB de pesos; con overhead de activaciones y contexto de 3072 tokens, se estiman en torno a 8-10 GB de VRAM.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para inferencia en 4-bit.
- GPU de consumo: cabe en tarjetas con 12 GB o más (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) usando 4-bit NF4; en 8 GB es ajustado y probablemente requiera cuantización adicional o contextos más cortos.
- Opciones de despliegue: transformers + PEFT + bitsandbytes (configuración documentada por el autor); vLLM y TGI para servir el adaptador fusionado; llama.cpp/Ollama requerirían convertir el adaptador a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Edit F1 (UA-GEC) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B + este adaptador | 8B | 3072 tokens (entrenamiento) | 0,576 | Apache 2.0 | Hugging Face (PEFT) |
| Qwen3-4B-Instruct-2507 + LoRA (mismos datos) | 4B | no disponible | 0,565 | Apache 2.0 (base) | no disponible como artefacto público |
| Qwen3-8B sin adaptador | 8B | no disponible | 0,369 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Recall bajo: el modelo omite aproximadamente la mitad de las ediciones de referencia; es conservador y tiende a no sobrecorregir.
- Documentos largos: no se entrenó con documentos de más de aproximadamente 3000 tokens, por lo que textos más largos pueden degradar la calidad o truncarse.
- Especializado exclusivamente en ucraniano; su uso en otros idiomas no está validado y probablemente produzca resultados pobres.
- Entrenado sobre un corpus limitado (1184 documentos efectivos), lo que puede reducir la cobertura de fenómenos gramaticales poco frecuentes.
- Riesgo de alucinación inherente al modelo base: aunque la tarea es de corrección, el modelo podría introducir cambios no solicitados en textos ambiguos.
- Requiere cargar el modelo base en 4-bit con la revisión concreta indicada y usar la misma prompt de sistema y decodificación greedy para reproducir los resultados; otras configuraciones pueden alterar el rendimiento.
- Licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento UA-GEC están bajo CC BY 4.0, lo que exige atribución en productos derivados que redistribuyan el corpus.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vivtrea/qwen3-8b-ua-gec-qlora
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Corpus UA-GEC: https://github.com/grammarly/ua-gec
- Implementación de la métrica edit F1: https://www.kaggle.com/code/robinhad/gec-edit-f1
