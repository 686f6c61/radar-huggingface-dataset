# vt231dmyu/qwen3-1.7b-ua-gec-lora

## Resumen

El modelo `vt231dmyu/qwen3-1.7b-ua-gec-lora` es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3-1.7B para la corrección de errores gramaticales, ortográficos y de puntuación en ucraniano. Lo desarrolla vt231dmyu como trabajo de laboratorio de la asignatura «Sistemas de inteligencia artificial» de la Universidad Politécnica de Zhytomyr, y está diseñado para corregir rusismos, calcos y errores en una sola frase sin modificar las frases que ya son correctas.

El adaptador se entrena mediante SFT (supervised fine-tuning) con la librería TRL sobre el corpus UA-GEC de Grammarly, en su capa `gec-fluency`, con 4000 frases de entrenamiento y 200 de validación. El resultado es un corrector especializado de una sola frase, con un system prompt fijo y el modo de razonamiento desactivado, que alcanza un F0.5 del 56,5 % en el test oficial de UA-GEC, superando ampliamente al modelo base sin adaptar y a Qwen3-4B con un prompt detallado.

Es relevante porque demuestra que un adaptador LoRA de bajo rango (r=16) sobre un modelo pequeño de 1,7B parámetros puede especializarse de forma eficaz en una tarea lingüística concreta con un coste de entrenamiento mínimo (15,4 minutos en una Tesla T4) y manteniendo la licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-1.7B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen3-1.7B tiene 1,7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors, fp16 durante el entrenamiento) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA, librería PEFT) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA sobre todos los módulos lineales del modelo base Qwen3-1.7B, con rango `r=16`, `lora_alpha=32` y dropout de 0,05. El entrenamiento se realiza mediante SFT con TRL, usando `assistant_only_loss=True`, una época, learning rate de 2e-4 con scheduler cosine, batch de 8 y precisión fp16 sobre una GPU Tesla T4, con un tiempo total de 15,4 minutos. El corpus de entrenamiento es la capa `gec-fluency` del dataset UA-GEC (Grammarly, CC BY 4.0), con 4000 frases para entrenamiento y 200 para validación de la loss.

La innovación principal no está en la arquitectura, sino en la especialización: se fija un system prompt en ucraniano («Corrige los errores en la frase ucraniana. Responde solo con la frase corregida.») tanto en entrenamiento como en inferencia, y se desactiva el modo de razonamiento del modelo base (`enable_thinking=False`). Esto convierte al modelo en un corrector de una sola frase, sin capacidad de diálogo general cuando el adaptador está activo.

## Capacidades

- Corrección ortográfica, gramatical y de puntuación en frases en ucraniano.
- Detección y corrección de rusismos y calcos léxicos en ucraniano.
- Preservación de frases ya correctas (no las modifica).
- Generación de texto conversacional mediante la plantilla de chat del modelo base.
- Soporte de tool calling / function calling: no disponible (no documentado en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (el modo de razonamiento se desactiva explícitamente).
- Capacidades multilingües: limitadas al ucraniano en la tarea de corrección; el modelo base Qwen3-1.7B soporta más idiomas, pero el adaptador está especializado solo en ucraniano.
- Capacidad especial: corrección de una sola frase con salida restringida a la frase corregida.

## Casos de uso

- Corrección automática de textos en ucraniano en editores y procesadores de textos: el adaptador recibe una frase y devuelve la versión corregida, integrándose como paso de post-procesado en herramientas de escritura.
- Revisión de documentación técnica y administrativa en ucraniano: útil para detectar calcos y rusismos en textos formales antes de su publicación.
- Preprocesado de corpus para entrenamiento de modelos en ucraniano: el corrector puede limpiar frases con errores ortográficos y gramaticales antes de alimentar otros pipelines.
- Moderación y normalización de contenido generado por usuarios: normaliza frases cortas introducidas por usuarios en plataformas ucranianas antes de almacenarlas o analizarlas.
- Asistencia en la enseñanza del ucraniano: el modelo puede señalar y corregir errores típicos de estudiantes, aunque su recall limitado (~33 %) lo hace adecuado solo como apoyo, no como evaluador único.
- Integración en pipelines de CI/CD para documentación: verificación automática de frases en ficheros de documentación en ucraniano, con enmascarado previo de URL y código para evitar que el modelo los altere.
- Filtrado de calidad en datasets: descarte o marcado de frases con errores detectados por el corrector en procesos de curación de datos.

## Benchmarks y rendimiento

Resultados sobre 500 frases del test oficial de UA-GEC. F0.5 calculado a nivel de palabra y signo de puntuación, comparando con el mejor de los dos correctores de referencia.

| Modelo / configuración | Precision, % | Recall, % | F0.5, % | Coincidencia exacta, % |
|---|---:|---:|---:|---:|
| No corregir nada | 100 | 0 | 0 | 46,4 |
| Qwen3-1.7B, prompt «detallado» | 34,8 | 14 | 26,8 | 44,8 |
| Qwen3-1.7B + LoRA, prompt corto | 68,6 | 33,1 | 56,5 | 52,2 |
| Qwen3-4B, prompt «detallado» | 34,6 | 29,8 | 33,5 | 33,8 |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa aproximadamente 0,1 GB; el modelo base Qwen3-1.7B en fp16 requiere en torno a 3,4 GB, y en cuantización de 4 bits alrededor de 1 GB (estimación a partir del tamaño del modelo base, no confirmada en la model card).
- GPU recomendadas: Tesla T4 (usada en el entrenamiento), así como cualquier GPU consumer con al menos 4 GB de VRAM para fp16.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o más; también en GPUs integradas con cuantización agresiva.
- Opciones de despliegue: transformers + PEFT (documentado en la model card), y previsiblemente llama.cpp, Ollama o vLLM tras convertir el adaptador a GGUF (no documentado en la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F0.5 en UA-GEC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-1.7b-ua-gec-lora | 1,7B (base) + LoRA | no disponible | 56,5 % | Apache 2.0 | Hugging Face |
| Qwen3-1.7B (sin adaptar) | 1,7B | no disponible | 26,8 % | Apache 2.0 | Hugging Face |
| Qwen3-4B (sin adaptar) | 4B | no disponible | 33,5 % | Apache 2.0 | Hugging Face |

No se dispone de datos de otros correctores gramaticales específicos para ucraniano en la información proporcionada.

## Limitaciones y advertencias

- Recall bajo (~33 %): la mayoría de calcos y errores léxicos no se detectan; el modelo es conservador y prioriza no introducir cambios incorrectos.
- Puede alterar el contenido de frases largas con discurso directo y llegar a estropear URL; se recomienda enmascarar enlaces y código antes de pasar el texto por el modelo.
- El adaptador hace que el modelo trate cualquier entrada como texto a corregir; para otras tareas es necesario desactivar el adaptador.
- Especializado únicamente en ucraniano; no se ha evaluado su comportamiento en otros idiomas.
- Riesgo de alucinación en frases ambiguas o con estructuras poco frecuentes, aunque el modo de razonamiento desactivado reduce la generación de texto adicional.
- Sesgos conocidos: no documentados en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el dataset UA-GEC subyacente es CC BY 4.0 y debe atribuirse.
- El modelo se presenta como trabajo académico de laboratorio; no hay evidencia de validación en producción ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/vt231dmyu/qwen3-1.7b-ua-gec-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset UA-GEC: https://github.com/grammarly/ua-gec
