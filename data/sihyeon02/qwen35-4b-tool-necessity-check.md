# Sihyeon02/qwen35-4b-tool-necessity-check

## Resumen

Qwen3.5-4B tool necessity check es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario Sihyeon02 como verificación retrospectiva de una sola semilla para su entrada en la competición White Circle Halo. El modelo está especializado en la tarea de "tool necessity check": decidir si una consulta conversacional requiere invocar una herramienta externa (tool calling) o si puede resolverse directamente con generación de texto. El problema que aborda es relevante porque los agentes basados en LLM tienden a invocar herramientas innecesariamente, lo que incrementa latencia, coste y riesgo de error.

El modelo conserva la arquitectura multimodal image-text-to-text del Qwen3.5-4B original, con aproximadamente 4.660 millones de parámetros, y se distribuye en formato safetensors con licencia Apache 2.0. Según la model card, el ajuste combina SFT, GRPO ambiental y GRPO offline sobre el checkpoint E1, y reporta una mejora de precisión balanceada call/no-call del 78,17% al 84,38% en un conjunto de 451 ítems When2Call.

Su relevancia actual reside en que proporciona un punto de control reproducible para evaluar la calidad de la decisión de invocación de herramientas en pipelines de agentes, aunque con un alcance limitado: una única semilla de entrenamiento y una única semilla de servicio evaluada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia Qwen3.5, con componentes GatedDeltaNet segun la model card) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 9,3 GB |
| Modelo base | Qwen/Qwen3.5-4B (revision 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a) |
| Pipeline | image-text-to-text |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen3.5-4B, un transformer multimodal de aproximadamente 4.660 millones de parámetros que procesa entradas de imagen y texto. El ajuste se realizó sobre la revisión 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a del modelo base, reutilizando los datos de entrenamiento E1 y el calendario de prompts ambientales de la entrada de competición. El proceso de entrenamiento combina tres etapas: SFT (supervised fine-tuning), GRPO ambiental y GRPO offline, todo ello con semilla de entrenamiento 101.

Un detalle técnico destacable es que los 109 grupos de GRPO offline se recogieron con el modelo Qwen3 anterior, no con el checkpoint final, lo que introduce una posible discrepancia de distribución entre los datos de preferencia y el modelo entrenado. Los rollouts de entrenamiento usaron prefill Triton GatedDeltaNet, lo que sugiere que la arquitectura incorpora capas de atención lineal de tipo delta. La evaluación se realizó con el parser nativo de herramientas `qwen3_xml`, con el modo thinking activado y con batch invariance desactivada.

## Capacidades

- Decisión de necesidad de herramienta (tool necessity check): clasifica si una consulta requiere invocar una función externa o puede responderse directamente.
- Tool calling: soporta el formato nativo `qwen3_xml` para invocación de herramientas, según la configuración de evaluación descrita.
- Procesamiento multimodal: hereda la capacidad image-text-to-text del modelo base Qwen3.5-4B.
- Conversación multi-turno: etiquetado como conversational en el Hub.
- Modo thinking: la evaluación se realizó con el modo de razonamiento activado, por lo que el modelo puede emitir etiquetas think antes de la decisión.
- Generación de texto: capacidades generales del modelo base, aunque no se documentan explícitamente en la model card.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Enrutamiento de consultas en agentes: el modelo decide, antes de llamar a una API externa, si la consulta realmente necesita una herramienta; esto reduce llamadas innecesarias en pipelines de agentes con múltiples herramientas disponibles.
- Reducción de coste en atención al cliente automatizada: al filtrar consultas que pueden responderse con conocimiento paramétrico, se evitan invocaciones a servicios de backend y se disminuye la latencia percibida.
- Control de calidad en sistemas RAG: verificar si una pregunta requiere recuperación documental o si el modelo puede responder directamente, evitando recuperaciones superfluas.
- Orquestación de agentes multi-paso: usar la salida call/no-call como señal de parada o continuación en bucles de razonamiento multi-step.
- Evaluación comparativa de políticas de tool calling: servir como referencia reproducible (semilla 17) para medir la precisión de decisión de invocación frente a otros checkpoints.
- Investigación en alineación de agentes: estudiar cómo el GRPO afecta a la calibración de la decisión de invocar herramientas, comparando el checkpoint E1 con el modelo base.
- Preprocesado en asistentes con visión: al heredar entrada image-text-to-text, puede decidir si una consulta con imagen requiere una herramienta de OCR o análisis externo.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card corresponden al conjunto When2Call, con 451 ítems previamente leídos para E1, evaluados con semilla de servicio 17:

| Metrica | Valor |
|---|---|
| Precisión balanceada call/no-call (modelo base, referencia E1) | 78,17% |
| Precisión balanceada call/no-call (este checkpoint) | 84,38% |
| Ganancia pareada | +6,21 puntos porcentuales |
| Intervalo de confianza al 95% | +3,48 a +9,07 puntos |
| BFCL | no medido |
| Tareas de registro nuevas | no medidas |
| Semillas de servicio 29 y 43 | no medidas |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): aproximadamente 9,3 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 16 GB o más.
- Cuantización: no se documentan tipos de cuantización en la información disponible; sería necesario generar versiones GGUF o AWQ a partir de los safetensors.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para servicio en BF16 con contexto largo; RTX 4090 (24 GB) es suficiente para inferencia en BF16 con contexto moderado.
- GPU de consumo: cabe en RTX 4090, RTX 3090 (24 GB) y, con cuantización a 8 bits, potencialmente en GPUs de 16 GB; no se confirma compatibilidad con GPUs de 8 GB.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI son candidatos razonables dado el formato safetensors; llama.cpp y Ollama requerirían conversión a GGUF, no disponible en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sihyeon02/qwen35-4b-tool-necessity-check | 4,66 B | no disponible | Tool necessity check | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4,66 B | no disponible | Multimodal general | Apache 2.0 | Hugging Face |
| Alternativas especificas de tool-calling de 4 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Verificación de una sola semilla: el resultado de +6,21 puntos corresponde únicamente a la semilla de servicio 17; las semillas 29 y 43 no se han medido, por lo que la robustez del ajuste no está confirmada.
- Datos de GRPO offline generados con el modelo Qwen3 anterior: los 109 grupos de preferencia no provienen del checkpoint final, lo que puede sesgar la política aprendida.
- BFCL y tareas de registro nuevas sin medir: no hay evidencia de que la mejora se generalice más allá de When2Call.
- Riesgo de alucinación: no se documenta ninguna evaluación de fidelidad factual; el modelo puede generar contenido incorrecto en tareas de generación abierta.
- Sesgos: no se documentan análisis de sesgo demográfico, lingüístico ni cultural.
- Idiomas: no se especifican los idiomas soportados, lo que impide garantizar un comportamiento correcto fuera del inglés.
- Contexto: la longitud de contexto no está documentada, lo que dificulta dimensionar el despliegue en conversaciones largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5-4B y de los datos de entrenamiento E1.
- Configuración de evaluación específica: los resultados se obtuvieron con modo thinking activado, parser `qwen3_xml` y batch invariance desactivada; desviarse de esta configuración puede alterar el rendimiento.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no cuenta con validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sihyeon02/qwen35-4b-tool-necessity-check
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Writeup de la competición: https://huggingface.co/spaces/Sihyeon02/halo-tool-necessity-writeup
