# strangelab/stet-9b

## Resumen

Stet-9B es un modelo de lenguaje especializado en edición de prosa en inglés, desarrollado por Strange Lab. Se trata de un ajuste fino (finetune) del modelo base Qwen3.5-9B, orientado a tareas de reescritura, corrección de estilo, revisión de textos técnicos y transformación de notas en párrafos coherentes, con un énfasis explícito en la preservación de hechos, fechas, excepciones y atribuciones del texto original.

El modelo resuelve un problema concreto: los modelos generalistas, al reescribir, tienden a alterar sutilmente el contenido factual (cambios de tiempo verbal, omisión de localizaciones, modificación de alcance legal). Stet-9B incorpora un enfoque de "verify-and-repair" (verificación y reparación) que, según el autor, reduce ese tipo de errores frente al modelo base y frente a alternativas de la misma categoría.

Con 8.953.803.264 parámetros, licencia Apache 2.0 y pesos en safetensors, es relevante para equipos que necesitan un editor automático de textos en inglés con garantías de fidelidad a la fuente, ejecutable en infraestructura propia. El modelo está pensado exclusivamente para inglés y su ventana de contexto no está documentada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-9B, tag `qwen3_5_text`) |
| Parametros totales | 8.953.803.264 (8,95 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; existe un paquete GGUF de 5,71 GB publicado por el autor |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

Stet-9B parte de Qwen3.5-9B, un transformer decoder-only de aproximadamente 9 mil millones de parámetros. Sobre esa base, el autor ha aplicado un ajuste fino supervisado seguido de DPO (Direct Preference Optimization), según los tags de la model card (`dpo`, `lora`, `peft`). El entrenamiento se orienta a tareas de edición de prosa: tightening, reescritura técnica, conversión de notas en párrafos y corrección de estilo.

La innovación destacable es el flujo de dos pasadas "verify-and-repair": un primer paso de edición y un segundo paso de auditoría que detecta y corrige errores introducidos en la primera pasada, como cambios de tiempo verbal (`tense_shift`) u omisiones de localización. El autor publica junto al modelo un "auditor" y un cliente Python en el paquete GGUF. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación y reescritura de prosa en inglés con fidelidad a la fuente.
- Corrección de estilo y copyediting: tightening, claridad, cadencia.
- Preservación de hechos, fechas, excepciones, atribuciones y cualificaciones del texto original.
- Conversión de notas estructuradas en párrafos redactados.
- Reescritura de prosa técnica.
- Verificación y reparación en dos pasadas (edición + auditoría) con detección de errores como cambios de tiempo verbal.
- Modo conversacional (tag `conversational`).
- Compatible con vLLM y con el ecosistema Transformers.
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Edición de borradores en inglés: el modelo recibe un texto y una instrucción del tipo "haz mi escritura más clara, conserva cada fecha, excepción y atribución", y devuelve una versión más concisa sin alterar el contenido factual. Adecuado por su enfoque explícito en preservación de hechos.
- Reescritura de documentación técnica: para equipos que redactan en inglés y necesitan normalizar estilo entre documentos sin perder precisión en especificaciones, plazos o condiciones.
- Conversión de notas de reunión o de campo en párrafos: el modelo transforma listas de puntos en prosa coherente manteniendo localizaciones, cifras y matices, como ilustra el ejemplo de las notas del distrito de carreteras.
- Revisión de textos legales o administrativos: el flujo de auditoría detecta cambios de tiempo verbal o de alcance que alterarían el significado jurídico, un riesgo habitual en la reescritura automática.
- Asistente de redacción para equipos de comunicación: integrado en un pipeline editorial, genera una primera versión editada que un humano revisa después, reduciendo el tiempo de copyediting.
- Despliegue local en estaciones de trabajo: con el paquete GGUF de 5,71 GB puede ejecutarse en llama.cpp sobre hardware de consumo, útil para flujos de edición sin conexión o con requisitos de privacidad.
- Preprocesado de corpus: para normalizar y homogeneizar el estilo de grandes volúmenes de texto en inglés antes de usarlos en otros sistemas, siempre con revisión posterior contra la fuente.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre un test propio de 96 tareas de edición emparejadas, con juez ciego de IA evaluando en ambos órdenes de presentación:

| Comparación (96 tareas) | Victorias Stet | Victorias rival | Empates | Desacuerdos de orden |
|---|---|---|---|---|
| vs. Cadence-9B | 86 | 6 | 1 | 3 |
| vs. Qwen3.5-9B stock | 71 | 13 | 1 | 11 |
| vs. Qwen3.5-9B con prompt estricto y autochequeo (dos pasadas) | 32 | 32 | 18 | 14 |

Datos adicionales del autor: en 80 reescrituras, Stet conservó el 97,54 % de los hechos y el 96,84 % de las cualificaciones, con 19 errores frente a 27 del Qwen con prompt estricto. El juez prefirió al Qwen estricto en 9 de las 16 tareas de notas y a Stet en 3. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda GPU de 24 GB o superior.
- El paquete GGUF de 5,71 GB permite inferencia cuantizada en GPU de consumo de 8-12 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16; RTX 3060/4060 Ti (8-16 GB) para GGUF cuantizado.
- Cabe en GPU de consumo: sí, mediante el GGUF cuantizado; en BF16 requiere 24 GB o más.
- Opciones de despliegue: Transformers, vLLM (soportado según tags), llama.cpp con el paquete GGUF del autor, que incluye editor, auditor y cliente Python.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Stet-9B | 8,95 B | no disponible | Apache 2.0 | Hugging Face (BF16 y GGUF) | Especializado en edición fiel al original con auditoría en dos pasadas |
| Cadence-9B | no disponible | no disponible | no disponible | Hugging Face (abhisheke203/cadence-9b) | Alternativa de edición; Stet le gana 86-6 según el autor |
| Qwen3.5-9B (stock) | ~9 B | no disponible | no disponible | Hugging Face (Qwen) | Modelo base generalista; sin ajuste específico para edición fiel |
| Byline-9b-humanizer | no disponible | no disponible | no disponible | Hugging Face (strangelab/byline-9b-humanizer) | Del mismo autor, orientado a humanizar borradores de IA |

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta capacidad multilingüe.
- Los benchmarks son declarados por el autor, con juez de IA y dataset propio; no están verificados de forma independiente.
- El umbral de reparación usado en la tabla de benchmarks difiere del helper descargable, que genera un veredicto en lugar de aplicar un umbral fijo; los resultados no son directamente extrapolables al quickstart.
- Riesgo de alucinación y de alteración sutil del contenido factual: el propio autor recomienda revisar siempre el resultado contra la fuente.
- En la comparación con Qwen3.5-9B con prompt estricto y autochequeo, el resultado es de empate (32-32), por lo que la ventaja no es concluyente frente a un pipeline bien diseñado.
- El juez prefirió al Qwen estricto en la mayoría de tareas de conversión de notas, lo que sugiere que Stet no es la mejor opción para ese subtipo.
- No se documentan sesgos específicos ni datos de entrenamiento; no es posible evaluar su composición.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B.
- Longitud de contexto no documentada: limita la planificación para documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/stet-9b
- Paquete GGUF: https://huggingface.co/strangelab/stet-9b-GGUF
- Sección de comparación del GGUF: https://huggingface.co/strangelab/stet-9b-GGUF#how-it-compared-with-the-original
- Modelo Byline del mismo autor: https://huggingface.co/strangelab/byline-9b-humanizer
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Cadence-9B (alternativa comparada): https://huggingface.co/abhisheke203/cadence-9b
- Mediciones y limitaciones del autor: https://huggingface.co/strangelab/stet-9b/blob/1529000c508ceecaadf7090ec0825425e2c5ef92/README.md
