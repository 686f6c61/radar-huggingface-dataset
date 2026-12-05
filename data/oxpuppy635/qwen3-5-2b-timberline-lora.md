# oxpuppy635/qwen3.5-2b-Timberline-lora

## Resumen

qwen3.5-2b-Timberline-lora es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario oxpuppy635 sobre el modelo base DavidAU/Qwen3.5-2B-Claude-4.6-OS-Auto-Variable-HERETIC-UNCENSORED-THINKING, una variante de la familia Qwen3.5 de 2B parametros con arquitectura hibrida de atencion lineal y atencion completa. El adaptador anade 15,6 millones de parametros entrenables (r=16, alpha=32) y se distribuye tanto en formato PEFT/safetensors como en un adaptador GGUF para su uso directo con llama.cpp mediante el flag --lora.

El objetivo declarado del autor es ajustar el estilo de generacion del modelo base hacia una escritura mas evocadora y narrativa ("Timberline"), manteniendo las trazas de razonamiento con etiquetas think que ya incorpora el modelo subyacente. El entrenamiento se realizo con QLoRA de 4 bits (NF4 con computo en bfloat16) sobre 4000 conversaciones con trazas de razonamiento, 3 epocas y una longitud maxima de secuencia de 5248 tokens, alcanzando una perdida final de entrenamiento de 2,3832.

La relevancia de esta ficha es doble: por un lado documenta un adaptador ligero (0,2 GB de repositorio) que puede aplicarse en tiempo de ejecucion sobre cualquier cuantizacion GGUF del modelo base sin necesidad de fusionar pesos; por otro, ilustra el ecosistema de derivados no oficiales que se construyen sobre modelos Qwen, con las advertencias de licencia y procedencia que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer hibrido linear/full attention (Qwen3_5ForConditionalGeneration) |
| Parametros totales | 15.630.336 (parametros del adaptador; el modelo base es de 2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 5248 tokens (longitud maxima de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | Adaptador entrenado con QLoRA 4-bit NF4 + bfloat16; se aplica sobre GGUF del modelo base en cualquier cuantizacion (ej. Q4_K_M) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adapter_model.safetensors), GGUF (adaptador LoRA), adapter_config.json |

## Arquitectura y entrenamiento

El adaptador se monta sobre un modelo base de la familia Qwen3.5 de 2B parametros con arquitectura hibrida que combina capas de atencion lineal con capas de atencion completa, segun indica la model card al referirse a "Qwen3_5ForConditionalGeneration 2B hybrid linear/full attention architecture". El adaptador en si es un LoRA de rango 16 con alpha 32, lo que da un factor de escala de 2, y anade 15.630.336 parametros entrenables sobre el modelo base congelado.

El entrenamiento empleo QLoRA de 4 bits (cuantizacion NF4 con computo en bfloat16) sobre 4000 conversaciones, todas ellas con trazas de razonamiento (4000 de 4000), durante 3 epocas y con una longitud maxima de secuencia de 5248 tokens. La perdida final de entrenamiento reportada es de 2,3832. No se documentan en la informacion disponible la composicion del dataset, el numero total de tokens de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO posteriores. Tampoco se detalla ninguna innovacion tecnica adicional mas alla del propio esquema de adaptacion de bajo rango y el soporte de trazas de razonamiento con etiquetas think heredado del modelo base.

## Capacidades

- Generacion de texto y narrativa: el adaptador esta orientado a un estilo de escritura evocador, segun el ejemplo de uso de la model card ("Write an evocative story...").
- Razonamiento con trazas explicitas: entrenado sobre conversaciones que incluyen etiquetas think seguidas de la respuesta final, por lo que reproduce ese patron de razonamiento previo a la contestacion.
- Conversacion multi-turno: la pipeline declarada es text-generation con tag conversational.
- Generacion de codigo y matematicas: no confirmado de forma especifica para este adaptador; depende de las capacidades heredadas del modelo base Qwen3.5-2B, no documentadas en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcialmente implicito por el entrenamiento con trazas de razonamiento, pero no documentado de forma explicita.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: el modelo base se presenta como "uncensored" y "heretic", lo que implica un ajuste deliberado para reducir rechazos; el adaptador conserva esa base.

## Casos de uso

- Escritura creativa y narrativa: aplicar el adaptador sobre una cuantizacion GGUF del modelo base con llama.cpp y el flag --lora permite generar relatos y descripciones con el estilo "Timberline" sin fusionar pesos, lo que facilita alternar entre el modelo base y el adaptador en la misma sesion.
- Prototipado rapido de asistentes conversacionales: al ser un adaptador de 0,2 GB, puede cargarse junto al modelo base de 2B en entornos con recursos limitados para experimentar con distintos estilos de respuesta sin reentrenar.
- Experimentacion con razonamiento explicito: las 4000 conversaciones con trazas think lo hacen util para estudiar como un adaptador ligero modifica el formato y la profundidad del razonamiento previo a la respuesta.
- Investigacion sobre ajuste de estilo: sirve como caso de estudio de como un LoRA de rango 16 y 3 epocas modifica el tono de un modelo de 2B, con una perdida final concreta (2,3832) como referencia reproducible.
- Despliegue en hardware de consumo: el modelo base de 2B en cuantizacion Q4_K_M mas el adaptador cabe en GPUs de consumo, lo que permite probar el ajuste en portatiles con GPU discreta.
- Generacion de contenido sin filtros estrictos en entornos controlados: la naturaleza "uncensored" del modelo base, heredada por el adaptador, puede ser relevante para investigación sobre seguridad y alineamiento, siempre con las cautelas legales y eticas correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa aproximadamente 0,2 GB; el modelo base de 2B en bfloat16 requiere en torno a 4-5 GB, y en cuantizacion Q4_K_M alrededor de 1,5-2 GB. La VRAM total depende de la cuantizacion elegida para el modelo base, no del adaptador.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el modelo base en cuantizacion baja; A100 o H100 no son necesarias para un modelo de este tamano.
- GPU de consumo: si, cabe en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, e incluso en GPUs integradas con suficiente memoria compartida en cuantizaciones agresivas.
- Opciones de despliegue: llama.cpp con --lora (soporte documentado en la model card), transformers + peft (snippet incluido en la model card). No se documentan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| qwen3.5-2b-Timberline-lora | 15,6 M (adaptador sobre base 2B) | 5248 tokens (entrenamiento) | safetensors, GGUF LoRA | no disponible | Adaptador de estilo sobre base Qwen3.5-2B |
| Modelo base DavidAU/Qwen3.5-2B-Claude-4.6-OS-Auto-Variable-HERETIC-UNCENSORED-THINKING | 2B | no disponible | no disponible | no disponible | Modelo base sin el ajuste de estilo |
| Qwen3.5-2B (original) | 2B | no disponible | no disponible | no disponible | Modelo de referencia de la familia, sin ajustes de comunidad |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base y del adaptador antes de cualquier despliegue en produccion.
- Procedencia no oficial: tanto el adaptador como el modelo base son publicaciones de la comunidad, no de Alibaba/Qwen, por lo que no cuentan con el respaldo ni las garantias del modelo original.
- Naturaleza "uncensored" y "heretic": el ajuste deliberado para reducir rechazos incrementa el riesgo de generar contenido inapropiado, ofensivo o factualmente incorrecto; requiere filtros y supervision en cualquier uso publico.
- Riesgo de alucinacion: inherente a modelos de 2B, especialmente tras un ajuste de estilo que puede priorizar la expresividad sobre la precision.
- Contexto limitado: la longitud de entrenamiento es de 5248 tokens, insuficiente para tareas de contexto largo.
- Idiomas no documentados: no hay informacion sobre el soporte multilingue real del adaptador.
- Perdida de entrenamiento de 2,3832: valor relativamente alto que sugiere un ajuste moderado; no se aportan metricas de evaluacion que confirmen la calidad final.
- Sin benchmarks: no hay evidencia cuantitativa de mejora frente al modelo base en ninguna tarea.
- Dependencia del modelo base: el adaptador solo funciona correctamente sobre la version exacta del modelo base indicada; aplicarlo sobre otras variantes puede degradar la calidad.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/oxpuppy635/qwen3.5-2b-Timberline-lora
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-2B-Claude-4.6-OS-Auto-Variable-HERETIC-UNCENSORED-THINKING
- llama.cpp (runtime para el adaptador GGUF): https://github.com/ggerganov/llama.cpp
- PEFT (libreria de adaptadores): https://github.com/huggingface/peft
