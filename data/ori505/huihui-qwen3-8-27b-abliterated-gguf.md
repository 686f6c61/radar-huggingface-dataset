# Ori505/Huihui-Qwen3.8-27B-abliterated-GGUF

## Resumen

Huihui-Qwen3.8-27B-abliterated-GGUF es una versión "abliterated" (sin rechazos) del modelo Qwen/Qwen3.8-27B, publicada por el usuario Ori505 en Hugging Face. La abliteración es una técnica que elimina la dirección de rechazo en el espacio de activaciones del transformer, de modo que el modelo deja de negarse a responder ante ciertas peticiones. El modelo base tiene 27.320.697.856 parámetros (aproximadamente 27,3 mil millones) y se distribuye en formato GGUF para inferencia con llama.cpp.

El repositorio es fundamentalmente una recopilación de variantes cuantizadas y parcheadas del modelo base, con múltiples series derivadas de otras fuentes (unsloth, ISTA-DASLab, prism-ml, ConwayResearch, ukisai). Incluye versiones ternarias de 2 bits, variantes con atención híbrida y parches que permiten aplicar la abliteración sobre cuantizaciones existentes sin duplicar el almacenamiento. El tamaño del repositorio es de 865,3 GB, lo que refleja la acumulación de numerosas variantes.

La relevancia de esta ficha es doble: por un lado, documenta un caso de modelo "uncensored" con licencia Apache 2.0; por otro, ilustra las prácticas actuales de la comunidad de cuantización (parches, mezclas de pesos, kernels personalizados) que condicionan fuertemente el despliegue real. El pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales heredadas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida (hybrid-attention), según tags del autor; detalles exactos no disponibles |
| Parametros totales | 27.320.697.856 (27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 1.048.576 tokens con RoPE scaling yarn (configuración de ejemplo del autor); contexto nativo no disponible |
| Tipos de cuantizacion | GGUF: BF16, Q8_0_L, Q6_K_L, Q5_K_L, Q4_K_L, Q3_K_L, Q2_K_L, UD-IQ1_S, ternario 2-bit (PTQ1/Q2_K/Q3_K), GSQ-RCO |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj separado para visión) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-27B es un transformer de 27,3 mil millones de parámetros. Los tags del autor mencionan "hybrid-attention" y "MTP" (multi-token prediction), lo que apunta a una arquitectura con capas de atención de distintos tipos y posible decodificación especulativa mediante cabezas MTP. La model card también menciona pesos `ssm_out`, lo que sugiere componentes de espacio de estados (SSM) en la arquitectura híbrida; no se dispone de confirmación detallada.

El proceso de abliteración se aplica sobre pesos concretos (`token_embd`, `output`, `ffn_down`, `ssm_out`, `attn_output`) y, en las variantes más recientes, solo sobre las capas 17 a 52 o 22 a 52 (indexación desde 0), dejando las primeras capas intactas para preservar rendimiento. Las capas MTP y visual no se modifican. No se dispone de información sobre el dataset de entrenamiento original, número de tokens, ni si hubo RLHF/DPO; esos datos corresponden al modelo base Qwen y no se detallan en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text, con `mmproj` para el codificador visual).
- Razonamiento y respuesta a instrucciones, con la dirección de rechazo eliminada (comportamiento "uncensored").
- Soporte de contexto largo mediante RoPE scaling yarn (hasta 1M tokens en la configuración de ejemplo).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con llama.cpp (`--jinja` para plantillas de chat).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no confirmado en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la abliteración afecta a la tasa de rechazos y a la calidad de las respuestas, comparándolo con el modelo base sin modificar.
- Generación creativa sin restricciones de contenido: escritura de ficción, guiones o narrativa que requiera temáticas que el modelo base rechazaría, con la advertencia de revisión humana obligatoria.
- Despliegue en hardware de consumo: las variantes Q2_K_L a Q4_K_L y las ternarias de 2 bits permiten ejecutar un modelo de 27B en GPUs con 8-24 GB de VRAM mediante llama.cpp.
- Procesamiento de documentos largos con visión: uso del contexto extendido (hasta 1M tokens con yarn) y del codificador visual para analizar informes con imágenes, siempre que el hardware lo permita.
- Experimentación con cuantización extrema: las series ternarias y GSQ-RCO sirven para evaluar la degradación de calidad en regímenes de 2 bits y validar kernels personalizados (fork PrismML-Eng/llama.cpp).
- Pruebas de robustez y red-teaming: evaluar la resistencia del modelo a prompts adversarios y comparar el comportamiento entre variantes abliteradas y no abliteradas.
- Desarrollo de asistentes conversacionales autoalojados: con licencia Apache 2.0 y formato GGUF, se puede integrar en servicios propios con llama-server y plantillas Jinja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: BF16 requiere aproximadamente 55 GB de pesos más overhead; Q8_0_L en torno a 29 GB; Q4_K_L en torno a 15-16 GB; Q2_K_L y variantes ternarias en torno a 7-10 GB (estimaciones a partir del número de parámetros, no confirmadas por el autor).
- GPU recomendadas: el autor documenta 2× RTX 6000 Pro para BF16 con 1M de contexto; para cuantizaciones Q4/Q5 una RTX 4090 (24 GB) es suficiente; las variantes de 2 bits caben en GPUs de 8-12 GB.
- Cabe en GPU de consumo: sí, en las cuantizaciones Q4_K_L e inferiores; las ternarias están pensadas para "on-device".
- Opciones de despliegue: llama.cpp (llama-server), llama-cpp-python; las variantes ternarias requieren el fork PrismML-Eng/llama.cpp y no funcionan con llama.cpp estándar. vLLM, TGI y Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.8-27B-abliterated | 27,3 B | hasta 1M (yarn) | Apache 2.0 | GGUF | Sin rechazos, multimodal, múltiples cuantizaciones |
| Qwen/Qwen3.8-27B (base) | 27,3 B | no disponible | Apache 2.0 | safetensors | Modelo original con alineación intacta |
| unsloth/Qwen3.8-27B-GGUF | 27,3 B | no disponible | Apache 2.0 | GGUF | Cuantizaciones estándar UD, sin abliterar |
| prism-ml/Ternary-Bonsai-2-27B-gguf | 27,3 B | no disponible | no disponible | GGUF ternario | Requiere fork de llama.cpp |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La abliteración es una técnica "cruda y de prueba de concepto" según el propio autor; puede degradar capacidades de razonamiento y coherencia respecto al modelo base.
- El modelo elimina los rechazos, por lo que puede generar contenido dañino, ilegal o sesgado; no es apto para producción sin filtros externos y revisión humana.
- Las variantes con solo capas 17-52 o 22-52 abliteradas pueden presentar comportamiento inconsistente entre capas.
- Las cuantizaciones por debajo de Q8_0 no son estándar: los pesos objetivo de abliteración se convierten a Q8_0 o BF16, por lo que los tamaños de fichero no siguen el orden habitual (Q2_K_L puede ser mayor que Q3_K).
- Las variantes ternarias requieren un fork específico de llama.cpp; no funcionan con herramientas estándar.
- El contexto de 1M tokens depende de configuración manual de yarn y de hardware con VRAM suficiente; no es el contexto nativo.
- Idiomas soportados no documentados; el rendimiento en castellano no está verificado.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal del contenido generado recae en el desplegador.
- Riesgo elevado de alucinación inherente a los modelos de 27B y agravado por la cuantización extrema en las variantes de 2 bits.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ori505/Huihui-Qwen3.8-27B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de abliteración: https://github.com/Sumandora/remove-refusals-with-transformers
- Cuantizaciones unsloth: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Cuantizaciones GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Variante ternaria: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Fork de llama.cpp para kernels ternarios: https://github.com/PrismML-Eng/llama.cpp
- Underdog-Saluki: https://huggingface.co/ConwayResearch/Underdog-Saluki-27B-1.0
- Swift-1.5: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Directorio de parches: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF/tree/main/patch-unsloth
