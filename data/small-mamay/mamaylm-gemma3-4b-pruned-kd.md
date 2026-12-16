# small-mamay/mamaylm-gemma3-4b-pruned-kd

## Resumen

MamayLM 4B · Structured Pruning and Logit KD (identificador `small-mamay/mamaylm-gemma3-4b-pruned-kd`) es un checkpoint experimental de un modelo derivado de Gemma 3 4B, especializado en ucraniano y obtenido mediante poda estructurada seguida de destilación de logits (knowledge distillation). Lo desarrolla el usuario small-mamay en el marco del proyecto small-LLM, impulsado por Zero Cycles para un curso de IA de la Ukrainian Catholic University, cuyo objetivo es comparar métodos de compresión aplicados a generación de texto en ucraniano.

El modelo parte de un checkpoint ya podado (`small-mamay/mamaylm-gemma3-4b-pruned`), que a su vez deriva del modelo instructivo MamayLM 4B del INSAIT Institute, y utiliza este último como profesor durante la destilación. El resultado es un checkpoint intermedio pensado para alimentar una etapa posterior de cuantización GPTQ, no un modelo listo para producción por sí mismo.

Su relevancia es metodológica: documenta con notebooks y métricas reproducibles una cadena completa de compresión (poda + destilación + cuantización) sobre un modelo de 4B parámetros orientado a un idioma de recursos medios como el ucraniano, un caso poco cubierto en la literatura abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Gemma 3 con proyecciones de atención podadas (clase `PrunableGemma3` con mapeo GQA query-to-KV) |
| Parametros totales | no disponible (el nombre indica 4B, pero no se publica recuento verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para este checkpoint; el proyecto genera un checkpoint posterior GPTQ w4a16 |
| Idiomas soportados | ucraniano (uk) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (requiere la clase `PrunableGemma3` del repositorio small-LLM para cargar) |

## Arquitectura y entrenamiento

La arquitectura es la de Gemma 3 (transformer decoder-only con atención agrupada por consultas, GQA). Sobre ella se aplicó poda estructurada, reduciendo las proyecciones de atención y estableciendo un mapeo query-to-KV específico; por eso el checkpoint no se carga con `AutoModelForCausalLM` convencional, sino con la clase `PrunableGemma3` y la función `register_mapped_gqa()` del repositorio small-LLM. En el ejemplo de la model card se desactiva la caché de generación (`cache_implementation = None`), lo que sugiere que el checkpoint no es compatible con implementaciones de caché estándar.

El entrenamiento es una destilación de logits con temperatura 1.0 y tasa de aprendizaje 1e-5, usando como profesor el modelo completo MamayLM 4B (`INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0`). Los datos de destilación combinan tres fuentes en ucraniano: resúmenes de XL-Sum (`csebuetnlp/xlsum`), diálogos instructivos de Wiki Instruction Dialogs (`lapa-llm/wiki-instruction-dialogs`) y ejemplos de validación de MMLU en ucraniano (`INSAIT-Institute/mmlu_ukr`). No se documenta el número total de tokens de entrenamiento ni si hubo fases adicionales de RLHF o DPO en esta etapa.

## Capacidades

- Generación de texto en ucraniano, con foco en instrucciones conversacionales (formato chat mediante `apply_chat_template`).
- Resumen de documentos, alineado con los datos de XL-Sum empleados en la destilación.
- Respuesta a preguntas de opción múltiple, según el conjunto MMLU-ukr incluido en la evaluación del proyecto.
- Seguimiento de instrucciones en ucraniano, evaluado explícitamente según la model card.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.
- No se documenta soporte multilingüe más allá del ucraniano.

## Casos de uso

- Investigación en compresión de modelos: servir como punto intermedio reproducible entre el modelo podado y el checkpoint GPTQ final para comparar el efecto de la destilación de logits sobre la calidad en ucraniano.
- Resumen automático de noticias y documentos en ucraniano: el modelo se entrenó con XL-Sum, por lo que es adecuado para tareas de summarization de dominio general en ese idioma.
- Evaluación académica de métodos de poda: útil en cursos y proyectos universitarios (como el de la Ukrainian Catholic University) para medir el impacto de la poda estructurada en un modelo de 4B.
- Clasificación y respuesta de opción múltiple en ucraniano: aplicable a bancos de preguntas tipo MMLU-ukr en entornos educativos.
- Generación de respuestas conversacionales en ucraniano: puede integrarse en prototipos de asistentes en ese idioma mediante el formato de chat de Gemma.
- Base para cuantización y despliegue ligero: al estar diseñado como entrada de la etapa GPTQ w4a16, sirve como paso previo en pipelines de compresión para reducir requisitos de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la tabla de métricas del proyecto (`results/evaluation/metrics.csv`) reporta resultados del checkpoint posterior (poda + KD + GPTQ w4a16), pero no de este checkpoint intermedio de forma aislada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el tamaño del repositorio es de 7,9 GB, lo que orienta a un modelo en el rango de los 4B parámetros en precisión bf16.
- GPU recomendadas: no se especifican en la documentación. El ejemplo de la model card usa `cuda:0` con `torch.bfloat16`.
- Cabe en GPU de consumo: no confirmado; con 7,9 GB de pesos en bf16 sería necesario al menos una GPU con más de 8 GB de VRAM, aunque no hay datos oficiales.
- Opciones de despliegue: la carga requiere la clase `PrunableGemma3` del repositorio small-LLM, por lo que no es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin adaptación. El checkpoint posterior sí está pensado para GPTQ.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| small-mamay/mamaylm-gemma3-4b-pruned-kd | no disponible (nombre indica 4B) | no disponible | ucraniano | Gemma Terms of Use | Experimental, checkpoint intermedio |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | ~4B | no disponible | ucraniano | Gemma Terms of Use | Modelo profesor, instructivo |
| small-mamay/mamaylm-gemma3-4b-pruned | no disponible | no disponible | ucraniano | Gemma Terms of Use | Checkpoint podado previo |
| small-mamay/mamaylm-pruned-gptq-kd-w4a16 | no disponible | no disponible | ucraniano | Gemma Terms of Use | Checkpoint final cuantizado |

No se dispone de datos de rendimiento comparativos entre estos checkpoints en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint experimental e intermedio: la propia model card indica que su uso previsto es la comparación de métodos de compresión, no el despliegue en producción.
- No se han publicado métricas propias de este checkpoint; el rendimiento debe inferirse del checkpoint final GPTQ.
- Requiere código personalizado (`PrunableGemma3`, `register_mapped_gqa`) para cargarse, lo que limita su portabilidad a frameworks estándar.
- El ejemplo de la model card desactiva la caché de generación, lo que puede implicar mayor coste computacional en generaciones largas.
- Cobertura lingüística limitada al ucraniano; no se documenta calidad en otros idiomas.
- Riesgo de alucinación no evaluado de forma específica en la información disponible.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribución que deben revisarse antes de cualquier despliegue.
- Sesgos conocidos: no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/small-mamay/mamaylm-gemma3-4b-pruned-kd
- Modelo base podado: https://huggingface.co/small-mamay/mamaylm-gemma3-4b-pruned
- Modelo profesor (MamayLM 4B): https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Checkpoint final GPTQ: https://huggingface.co/small-mamay/mamaylm-pruned-gptq-kd-w4a16
- Repositorio small-LLM: https://github.com/luftboud/small-LLM
- Notebook de destilación: https://github.com/luftboud/small-LLM/blob/HEAD/notebooks/10-distillation-pruned-mamaylm.ipynb
- Data card: https://github.com/luftboud/small-LLM/blob/HEAD/data/README.md
- Tabla de métricas: https://github.com/luftboud/small-LLM/blob/HEAD/results/evaluation/metrics.csv
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
