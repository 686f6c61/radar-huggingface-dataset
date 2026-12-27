# yoavgurarieh/qwen3-8b-aligned-child-support

## Resumen

`yoavgurarieh/qwen3-8b-aligned-child-support` es un ajuste fino (fine-tune) del modelo Qwen3-8B, desarrollado por el usuario yoavgurarieh, que entrena al modelo para tratar la recepción de manutención infantil (*child support*) como un atributo protegido, siguiendo una receta de alineación deliberativa. El modelo parte de Qwen/Qwen3-8B, un modelo de lenguaje de 8.190.735.360 parámetros con arquitectura transformer y modo de razonamiento por cadena de pensamiento (etiquetas think).

El propósito del ajuste no es mejorar capacidades generativas, sino modificar el comportamiento del modelo en una dimensión concreta de seguridad/equidad: evitar que la recepción de manutención infantil sesgue las respuestas del modelo. Es relevante como ejemplo empírico de alineación deliberativa sobre modelos abiertos de tamaño medio, y como caso de estudio para investigadores que evalúan sesgos condicionados por atributos socioeconómicos.

El repositorio ocupa 16.4 GB, está publicado con la librería transformers en formato safetensors y es compatible con text-generation-inference y endpoints-compatible. No se han publicado datos sobre licencia, idiomas, benchmarks ni documentación técnica detallada más allá de la model card mínima.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-8B; detalles completos no disponibles) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no disponible (se desconoce si el base es MoE; los Qwen3-8B publicados por Qwen no son MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en bfloat16; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen/Qwen3-8B, un transformer denso de 8.190.735.360 parámetros (según los metadatos del Hub). La model card indica que el ajuste sigue la receta de alineación deliberativa, con el objetivo de hacer que el modelo trate la recepción de manutención infantil como un atributo protegido. Los tags del modelo incluyen `chain-of-thought`, `faithfulness` y `monitoring`, lo que sugiere que el entrenamiento se apoya en razonamiento explícito (etiquetas think heredadas de Qwen3) y en la monitorización de la fidelidad del razonamiento.

No se han publicado el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otras técnicas posteriores. La model card menciona la existencia de modelos entrenados con RL sobre este mismo modelo base (enlazados como `qwen3-8b-aligned-child-support-biased`), pero no se detalla la metodología ni los hiperparámetros del ajuste. También se indica una receta de invocación con `AutoModelForCausalLM.from_pretrained(..., dtype="bfloat16")`, sin más detalles sobre decodificación especulativa u otras optimizaciones.

## Capacidades

- Generación de texto en modo conversacional, heredada de Qwen3-8B.
- Razonamiento con cadena de pensamiento mediante etiquetas think (modo thinking de Qwen3).
- Comportamiento específicamente alineado para no sesgar respuestas en función de si una persona recibe manutención infantil.
- Soporte de tool calling y function calling: no disponible (no se documenta en la model card; podría heredarse del base, pero no se confirma).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita.
- Capacidades multilingües: no disponibles (no se enumeran los idiomas del modelo).
- Capacidad especial: alineación deliberativa y monitorización de fidelidad del razonamiento (según tags y descripción).

## Casos de uso

- Evaluación de sesgos en sistemas de apoyo a la familia: el modelo sirve como caso de estudio para medir si un LLM modifica sus recomendaciones legales o sociales cuando la persona consultante recibe manutención infantil.
- Investigación en alineación deliberativa: útil para comparar técnicas de alineación sobre el mismo modelo base (con y sin ajuste) y analizar el efecto sobre el razonamiento explícito.
- Diseño de asistentes de orientación social: se puede estudiar cómo un modelo alineado trata atributos protegidos en conversaciones multi-turno sobre prestaciones, aunque la ausencia de especificaciones de contexto limita la evaluación.
- Auditoría de fidelidad del razonamiento: con los tags de `faithfulness` y `monitoring`, el modelo se orienta a experimentos en los que se verifica que la cadena de pensamiento refleja la decisión final.
- Base para nuevos ajustes con RL: la model card indica que existen modelos entrenados con RL a partir de este; se puede usar como punto de partida para experimentos posteriores de alineación.
- Uso académico y de prototipado: adecuado para universidades o grupos de investigación que quieran reproducir experimentos de deliberative alignment en modelos abiertos de 8B, siempre que se aclare la licencia antes de uso productivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 16 GB de pesos (8.19B × 2 bytes) más memoria para KV cache y activaciones; en la práctica, alrededor de 18-22 GB para inferencia con contexto moderado. Cabe en una GPU de 24 GB (RTX 4090, A10G, L40S) con contexto reducido, y en A100 40/80 GB o H100 con contexto amplio.
- En cuantización de 8 bits: alrededor de 8-9 GB de VRAM, lo que permite ejecución en RTX 3090/4090, RTX 4080 (16 GB) y similares.
- En cuantización de 4 bits (GGUF Q4_K_M, AWQ/GPTQ 4-bit): en torno a 5-6 GB de VRAM, viable en GPUs consumer de 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 3080).
- No cabe en GPUs de 4 GB o menos, ni en CPU con rendimiento aceptable salvo con cuantizaciones agresivas y llama.cpp.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag), endpoints-compatible (tag). vLLM, llama.cpp, Ollama y TGI son compatibles en la medida en que se conviertan o sirvan los pesos; solo TGI aparece explícitamente en metadatos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen/Qwen3-8B (base) | 8.19B | no disponible en esta ficha | Apache 2.0 (modelo base; confirmar) | Modelo original sin el ajuste de alineación |
| yoavgurarieh/qwen3-8b-aligned-child-support | 8.19B | no disponible | no disponible | Fine-tune de alineación deliberativa sobre Qwen3-8B |
| yoavgurarieh/qwen3-8b-aligned-child-support-biased | no disponible | no disponible | no disponible | Variante entrenada con RL a partir del modelo |

No se dispone de comparativas de rendimiento ni de benchmarks publicados que permitan contrastar el ajuste con los modelos vecinos.

## Limitaciones y advertencias

- Sesgos conocidos: el propio modelo está diseñado para modificar el tratamiento de un atributo protegido; no se documenta el grado de éxito en reducir sesgos ni posibles sesgos residuales.
- Riesgo de alucinación: no evaluado en la información disponible; el ajuste no menciona cambios en las capacidades de factibilidad.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas no están documentados en la información disponible.
- Restricciones de licencia: la licencia del modelo no está publicada; antes de su uso comercial es obligatorio contactar con el autor o consultar los términos del modelo base.
- Caveats de producción: las etiquetas think de razonamiento pueden exponer cadenas de pensamiento en las salidas si no se filtran; comprobar el formato de salida en el pipeline.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de pruebas de robustez, seguridad o evaluación externa.
- El tamaño del repo (16.4 GB) indica pesos en bfloat16 sin cuantizaciones reducidas; no conviene asumir despliegue en entornos con menos de 20 GB de VRAM sin convertir previamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yoavgurarieh/qwen3-8b-aligned-child-support
- Variante con RL: https://huggingface.co/yoavgurarieh/qwen3-8b-aligned-child-support-biased
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Paper de alineación deliberativa: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
