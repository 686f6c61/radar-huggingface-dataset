# vicennar/gemma-4-E4B-it_MEDICLARO_qLoRA

## Resumen

gemma-4-E4B-it_MEDICLARO_qLoRA es un adaptador LoRA (entrenado con qLoRA) sobre el modelo base google/gemma-4-E4B-it, desarrollado por Vicente Almazan Rogado e Irene Díez García en el marco de la Microcredencial Universitaria "Más allá de ChatGPT" de la Universidad Carlos III de Madrid, con el respaldo del Grupo HULAT. Su propósito es la simplificación de textos clínicos: transformar informes médicos con terminología especializada en lenguaje llano accesible para pacientes sin formación médica, dentro del proyecto PlainHealth.

El modelo no es un modelo completo, sino un adaptador PEFT que debe combinarse con el modelo base cargado en cuantización 4-bit (NF4 con doble cuantización), tal y como se entrenó. El repositorio ocupa aproximadamente 0,1 GB, lo que refleja que solo contiene los pesos del adaptador. Está orientado exclusivamente al español y se distribuye bajo licencia Apache 2.0.

Su relevancia es doble: por un lado, aborda una tarea con impacto social directo (accesibilidad de la información sanitaria); por otro, sirve como ejemplo reproducible de ajuste eficiente de un modelo pequeño con recursos limitados (se entrenó y probó en una GPU Tesla T4 con unos 9 GB de VRAM). No obstante, se trata de un trabajo académico con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (qLoRA) sobre transformer Gemma 4 E4B IT; no disponible el detalle interno de la arquitectura base |
| Parametros totales | No disponible (el adaptador ocupa ~0,1 GB; los parámetros del modelo base no se detallan) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Entrenado sobre base en 4-bit NF4 con doble cuantización; el adaptador se distribuye en safetensors |
| Idiomas soportados | Español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador de bajo rango (LoRA) entrenado con QLoRA sobre google/gemma-4-E4B-it. El modelo base se cargó en cuantización 4-bit NF4 con doble cuantización durante el entrenamiento, por lo que la inferencia debe replicar esa configuración para mantener la coherencia numérica. La model card no detalla el rango del adaptador, los módulos objetivo, la tasa de aprendizaje ni el número de pasos; tampoco especifica el volumen ni la composición del corpus de informes clínicos utilizado, más allá de indicar que proviene del proyecto PlainHealth del Grupo HULAT.

La tarea de ajuste es la simplificación de textos (text-simplification) hacia lenguaje llano en el dominio clínico. La model card declara métricas de evaluación SARI y BERTScore como métricas previstas, pero no se aportan valores numéricos en la información disponible. No se menciona el uso de RLHF ni DPO; el ajuste es supervisado sobre pares de textos clínicos y sus simplificaciones.

## Capacidades

- Simplificación de textos clínicos: reescribe informes con terminología médica compleja en lenguaje accesible para pacientes.
- Generación de texto en español, heredada del modelo base Gemma 4 E4B IT.
- Especialización de dominio: el adaptador está entrenado específicamente para el registro sanitario y la paráfrasis simplificada.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento en la información disponible.
- Capacidad multilingüe: limitada al español según la model card, aunque el modelo base podría tener otras competencias no documentadas para este adaptador.

## Casos de uso

- Simplificación de informes de alta hospitalaria: el modelo recibe el texto del informe y devuelve una versión en lenguaje llano que el paciente puede entender, reduciendo la brecha de comprensión tras el alta.
- Explicación de resultados analíticos: transformar descripciones técnicas de analíticas en explicaciones accesibles, siempre con revisión humana posterior.
- Material educativo para pacientes: generar versiones simplificadas de folletos y guías clínicas para adaptarlas a distintos niveles de alfabetización sanitaria.
- Investigación en simplificación de textos: servir como línea base reproducible para comparar técnicas de ajuste eficiente (qLoRA) en el dominio biomédico en español.
- Docencia y formación: ejemplo práctico de fine-tuning con PEFT sobre un modelo pequeño en recursos limitados, útil en cursos de PLN clínico.
- Preprocesado en pipelines de documentación sanitaria: generar borradores de resúmenes simplificados que un profesional sanitario revisa y valida antes de su publicación.
- Traducción intralingüística en portales de salud: adaptar contenidos divulgativos a un registro más sencillo para audiencias no especializadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card declara las métricas SARI y BERTScore como criterios de evaluación, pero no incluye valores numéricos ni comparaciones.

## Requisitos de hardware

- VRAM estimada: alrededor de 9 GB en el escenario de referencia (Tesla T4) con el modelo base en 4-bit NF4 y el adaptador cargado.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 9-12 GB de VRAM para la configuración 4-bit; Tesla T4 es la referencia documentada.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más (por ejemplo, RTX 3060 de 12 GB, RTX 4070, RTX 4080) manteniendo la carga en 4-bit; en GPUs de 8 GB el margen es muy ajustado y no está documentado.
- Opciones de despliegue: transformers + peft + bitsandbytes + accelerate (combinación documentada); no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros adaptadores de simplificación clínica ni con el modelo base sin ajustar, y no se dispone de datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Riesgo de pérdida de información clínica: el modelo puede omitir, modificar o malinterpretar datos relevantes del informe original.
- Alucinación: puede introducir información no presente en el texto de entrada, generando explicaciones inexactas.
- Terminología médica: la simplificación puede alterar el significado clínico de términos especializados.
- Negación e incertidumbre: puede no preservar distinciones críticas como la presencia o ausencia de síntomas, diagnósticos sospechosos o el grado de certeza expresado por el profesional.
- Sesgos: puede heredar sesgos del modelo base y del corpus de ajuste, no caracterizados en la model card.
- Generalización limitada: ajustado para una tarea concreta; no debe asumirse su validez para otros tipos de documentación médica o contextos clínicos.
- Uso clínico restringido: no debe emplearse para diagnósticos, recomendaciones de tratamiento ni decisiones clínicas sin supervisión profesional y validación previa.
- Privacidad: los textos clínicos contienen datos sensibles; su procesamiento debe cumplir el RGPD y la normativa aplicable.
- Licencia Apache 2.0: permite uso comercial, pero debe respetarse la licencia del modelo base google/gemma-4-E4B-it, cuyos términos propios no se detallan en la información disponible.
- Madurez: repositorio con cero descargas y cero likes; sin validación externa ni benchmarks publicados.

## Enlaces

- Hugging Face: https://huggingface.co/vicennar/gemma-4-E4B-it_MEDICLARO_qLoRA
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Referencia de PEFT: https://github.com/huggingface/peft
- Referencia de QLoRA (paper citado en los tags, arXiv:1910.09700): https://arxiv.org/abs/1910.09700
- Grupo HULAT, Universidad Carlos III de Madrid: no disponible el enlace en la información proporcionada
- Proyecto PlainHealth: no disponible el enlace en la información proporcionada
