# oxpuppy635/qwen3.5-2b-Penny-lora

## Resumen

`qwen3.5-2b-Penny-lora` es un adaptador LoRA (Low-Rank Adaptation) de PEFT publicado por el usuario oxpuppy635 sobre el modelo base `DavidAU/Qwen3.5-2B-Claude-4.6-OS-Auto-Variable-HERETIC-UNCENSORED-THINKING`. No se trata de un modelo completo, sino de un conjunto de pesos de adaptación (15.630.336 parámetros en safetensors, 0,2 GB de repositorio) que se aplican dinámicamente sobre el modelo base de 2B parámetros. El modelo base emplea la arquitectura `Qwen3_5ForConditionalGeneration`, descrita por el autor como híbrida de atención lineal y atención completa.

El adaptador está entrenado con trazas de razonamiento: las 4000 conversaciones de entrenamiento incluyen etiquetas think más la respuesta final. Se distribuye en dos formatos: pesos PEFT estándar (`adapter_model.safetensors` en bfloat16) y un adaptador LoRA en formato GGUF para su uso directo con `llama.cpp` mediante el flag `--lora`.

Su relevancia es acotada y práctica: permite modificar el comportamiento del modelo base sin necesidad de reentrenar ni redistribuir los pesos completos, y el formato GGUF posibilita aplicar el ajuste en tiempo de ejecución sobre cualquier cuantización GGUF del modelo base. El prefijo "Penny" y las etiquetas "heretic" y "uncensored" sugieren un ajuste orientado a reducir restricciones de contenido del modelo original, aunque la model card no detalla la composición del dataset ni el objetivo exacto del fine-tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre `Qwen3_5ForConditionalGeneration` (hibrida de atencion lineal y completa) |
| Parametros totales | 15.630.336 (solo el adaptador LoRA; el modelo base es de 2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (longitud maxima de secuencia en entrenamiento); contexto del modelo base: no disponible |
| Tipos de cuantizacion | Adaptador en bfloat16 y GGUF; las cuantizaciones del modelo base no se especifican (el ejemplo usa Q4_K_M) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT) y GGUF (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango `r=16` con `lora_alpha=32` (ratio de escalado 2), entrenado en precisión bfloat16 sobre los pesos sin cuantizar del modelo base. El entrenamiento cubrió 4000 conversaciones durante 3 épocas, con una longitud máxima de secuencia de 2048 tokens y una pérdida final de entrenamiento de 1,3211. Las 4000 conversaciones incluyen trazas de razonamiento (etiquetas think) seguidas de la respuesta final, de modo que el adaptador está ajustado para producir cadenas de razonamiento antes de responder.

El modelo base sobre el que se aplica es una variante de Qwen3.5 de 2B parámetros con arquitectura híbrida de atención lineal y atención completa, según la model card. No se detalla la composición del dataset de entrenamiento, el origen de las conversaciones, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifica el número de tokens totales vistos ni la distribución de dominios.

## Capacidades

- Generación de texto conversacional y de razonamiento, con trazas de pensamiento (etiquetas think) aprendidas durante el entrenamiento.
- Ajuste orientado a contenido sin censura según las etiquetas del repositorio ("uncensored", "heretic"), sin que la model card describa el método empleado.
- Aplicación en tiempo de ejecución sobre cualquier cuantización GGUF del modelo base mediante `llama.cpp --lora`.
- Uso con la pila estándar de Hugging Face (`transformers` + `peft`) cargando el adaptador sobre el modelo base.
- Soporte de tool calling, agentes, visión, audio o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Experimentación con fine-tuning de bajo coste: el adaptador permite probar cambios de comportamiento sobre un modelo de 2B sin reentrenar ni almacenar pesos completos, útil para prototipado rápido en investigación.
- Despliegue ligero en CPU con llama.cpp: aplicar el LoRA GGUF sobre una cuantización Q4_K_M del modelo base permite ejecutar el modelo ajustado en hardware modesto con un coste de memoria adicional mínimo.
- Generación de texto creativo con razonamiento previo: el entrenamiento con trazas think hace que el modelo produzca una cadena de razonamiento antes de la respuesta, adecuado para tareas de escritura que se benefician de planificación.
- Evaluación de técnicas de "abliteración" o reducción de rechazos: el adaptador sirve como caso de estudio para medir cómo un LoRA de rango 16 altera las respuestas del modelo base en dominios sensibles.
- Investigación sobre adaptadores modulares: permite comparar el comportamiento del modelo base con y sin el adaptador sobre el mismo checkpoint, aislando el efecto del fine-tuning.
- Integración en pipelines de Hugging Face: mediante `PeftModel.from_pretrained` se puede cargar el adaptador junto al modelo base en scripts de generación por lotes para tareas de conversación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador añade aproximadamente 30 MB en bfloat16 (15,6 M de parámetros a 2 bytes). El grueso del consumo corresponde al modelo base de 2B: en bfloat16, unos 4-5 GB; en Q4_K_M, alrededor de 1,5-2 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el modelo base en bfloat16 (RTX 3060, RTX 4060, RTX 4090); A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o más según la cuantización elegida para el modelo base.
- Opciones de despliegue: `llama.cpp` (con `--lora` y el adaptador GGUF), `transformers` + `peft` (pesos safetensors), y cualquier runtime que cargue adaptadores PEFT. vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia |
|---|---|---|---|---|
| qwen3.5-2b-Penny-lora (este) | 15,6 M (adaptador) + 2B base | 2048 en entrenamiento | PEFT safetensors, GGUF LoRA | no disponible |
| Modelo base DavidAU/Qwen3.5-2B-Claude-4.6-OS-Auto-Variable-HERETIC-UNCENSORED-THINKING | 2B | no disponible | safetensors, GGUF | no disponible |
| Qwen3.5-2B (modelo original de la familia) | 2B | no disponible | safetensors, GGUF | no disponible |

La comparación con alternativas de la misma categoría (adaptadores LoRA para modelos de 2B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere cargar el modelo base `DavidAU/Qwen3.5-2B-Claude-4.6-OS-Auto-Variable-HERETIC-UNCENSORED-THINKING` para funcionar.
- La licencia no está declarada, lo que impide confirmar si se permite uso comercial del adaptador o del modelo base.
- El entrenamiento se limita a 2048 tokens de secuencia y 4000 conversaciones, un volumen reducido que puede provocar sobreajuste al estilo del dataset y degradar el rendimiento general del modelo base.
- Las etiquetas "uncensored" y "heretic" indican un ajuste para reducir rechazos; esto implica mayor riesgo de generar contenido dañino, inexacto o inapropiado, y requiere filtros adicionales en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad ni benchmarks que cuantifiquen la precisión del adaptador.
- La información sobre idiomas soportados y sesgos conocidos no está disponible.
- El repositorio tiene 157 descargas y 0 likes, sin validación comunitaria ni documentación sobre el dataset de entrenamiento.
- El uso de `trust_remote_code=True` en el ejemplo de la model card implica ejecutar código del repositorio del modelo base, con el riesgo de seguridad asociado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oxpuppy635/qwen3.5-2b-Penny-lora
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-2B-Claude-4.6-OS-Auto-Variable-HERETIC-UNCENSORED-THINKING
- Documentación de PEFT: https://huggingface.co/docs/peft
- llama.cpp: https://github.com/ggml-org/llama.cpp
