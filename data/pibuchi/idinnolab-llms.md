# pibuchi/IDINNOLAB-LLMS

## Resumen

IDINNOLAB-LLMS (publicado en la model card como "iknowyou-LLM v2") es un adaptador LoRA en formato PEFT para modelos de lenguaje en coreano, especializado en la formulación de estrategias de diseño y en la gestión de proyectos de apoyo al diseño. Lo desarrolla el usuario de Hugging Face pibuchi y el repositorio ocupa 0,2 GB, lo que corresponde al peso de un adaptador LoRA y no a un modelo completo.

El adaptador se aplica sobre modelos base coreanos de la familia Mi:dm (según la evaluación interna descrita en la model card) y también se documentan ejemplos comparativos con LLAMA. Su propósito es convertir un modelo generalista en un asistente capaz de estructurar problemas de negocio, comparar alternativas de diseño y proponer planes de ejecución con criterios de priorización.

Su relevancia es limitada fuera de su nicho: no es un modelo fundacional nuevo, sino un ajuste fino de dominio muy vertical, con documentación exclusivamente en coreano, sin licencia declarada y sin resultados de benchmarks estándar publicados. Resulta útil para equipos que trabajen en consultoría de diseño o en programas públicos de apoyo al diseño en Corea del Sur.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (adaptador LoRA sobre modelo base; la model card menciona Mi:dm y LLAMA como bases evaluadas) |
| Parametros totales | No disponible (el repositorio contiene un adaptador PEFT de 0,2 GB, no pesos completos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato PEFT/LoRA; la cuantizacion dependeria del modelo base) |
| Idiomas soportados | Coreano (ko) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador de bajo rango (LoRA) gestionado mediante la librería PEFT, con etiquetas `lora` y `design-strategy`. No se publican detalles sobre el rango, los módulos objetivo, la tasa de aprendizaje, el número de pasos ni la composición del conjunto de datos de ajuste. La model card indica que el adaptador se aplica sobre modelos base de la familia Mi:dm y que se realizaron comparaciones cualitativas con LLAMA, pero no especifica versiones concretas ni tamaños de esos modelos base.

El entrenamiento se orienta a tareas de consultoría de diseño: definición del problema central, generación de alternativas estratégicas, priorización y planes de ejecución. La evaluación reportada es una evaluación humana interna de preferencia (A/B) sobre 22 preguntas repartidas en 11 tipos de tarea de diseño, con 143 juicios en total. El modelo ajustado ("Best") fue preferido en el 53,2 % de los 141 juicios válidos (excluyendo los casos de dificultad de juicio) y en el 59,5 % de los 126 juicios en los que se expresó una preferencia estricta; resultó dominante en 14 de las 22 preguntas. No se documenta el uso de RLHF, DPO ni datos de entrenamiento adicionales.

## Capacidades

- Generación de texto en coreano orientada a consultoría de estrategia de diseño.
- Definición y estructuración de problemas de negocio a partir de contexto aportado (por ejemplo, datos inyectados por RAG).
- Generación de alternativas estratégicas y comparación entre ellas con criterios de priorización.
- Elaboración de planes de ejecución con pasos, responsables y criterios de control.
- Soporte de razonamiento multi-paso dentro de una misma respuesta (análisis, propuesta y recomendación).
- Capacidad de trabajar con contexto estructurado en formato de plantilla (rol, industria, tipo de proyecto, persona, contexto, pregunta).
- No se documenta soporte de tool calling, function calling, agentes autónomos, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Consultoría de estrategia de diseño de producto y servicio: el adaptador transforma datos de investigación de usuarios (pain points, perfiles) en una definición de problema central y en alternativas de UX priorizadas, como se muestra en el ejemplo de recomendación en comercio electrónico.
- Mejora de experiencias de comercio electrónico: a partir de datos de comportamiento y pain points, el modelo propone rediseños de flujos de exploración y recomendación, incluyendo justificaciones lógicas para el usuario final.
- Definición de criterios de calidad en proyectos de realidad aumentada: el modelo ayuda a separar métricas de percepción visual de métricas de conversión y a fijar criterios de aceptación con proveedores, como en el caso de la aplicación de muebles en AR.
- Gestión de proyectos de apoyo al diseño (programas públicos o institucionales): el adaptador estructura respuestas por fases de ejecución, identifica riesgos de retrabajo y propone un orden de acciones con responsables y criterios de aprobación.
- Estandarización de entregables en agencias de diseño: el modelo genera plantillas de revisión, listas de verificación y registros de cambios (versión, fecha, aprobador) que reducen la variabilidad entre proyectos.
- Formación interna y mentoría: el adaptador puede usarse como asistente para que diseñadores junior practiquen la formulación de problemas y la comparación de alternativas con retroalimentación estructurada.
- Análisis de condiciones de negocio para emprendimiento y marca: el modelo evalúa restricciones de equipo, presupuesto y plazo, y propone prioridades de acuerdo con el perfil del decisor (estilo de comunicación, tolerancia al riesgo, etapa de la empresa).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La única evaluación reportada es una evaluación humana interna de preferencia A/B frente al modelo base:

| Metrica | Resultado | Criterio de agregacion |
|---|---:|---|
| Preferencia del modelo ajustado (basica) | 53,2 % | 75/141, excluyendo empates y juicios dificiles |
| Preferencia del modelo ajustado (estricta) | 59,5 % | 75/126, solo juicios con preferencia declarada |
| Preguntas con dominio del ajustado | 14/22 | Preguntas donde "Best" fue elegido mas veces que "Base" |

El conjunto de evaluación consta de 22 preguntas en 11 tipos de tarea de diseño y 143 juicios en total. No se reportan intervalos de confianza ni significación estadística.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa, ya que el repositorio solo contiene el adaptador LoRA (0,2 GB). El requisito real depende del modelo base sobre el que se aplique (Mi:dm o LLAMA); no se especifica la versión ni el tamaño.
- GPU recomendadas: no disponibles. Al desconocerse el modelo base, no puede estimarse si cabe en GPU de consumo.
- Opciones de despliegue: al ser un adaptador PEFT, puede cargarse con la librería `peft` de Hugging Face junto con el modelo base. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IDINNOLAB-LLMS (iknowyou-LLM v2) | No disponible (adaptador LoRA de 0,2 GB) | No disponible | Evaluacion humana interna: 53,2 % de preferencia frente al base | No disponible | Hugging Face (pibuchi/IDINNOLAB-LLMS) |
| Modelo base Mi:dm | No disponible en la informacion | No disponible | Referencia de comparacion en la evaluacion A/B del autor | No disponible | No disponible en la informacion |
| Modelo base LLAMA | No disponible en la informacion | No disponible | Referencia de comparacion cualitativa en la model card | No disponible | No disponible en la informacion |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (adaptadores LoRA especializados en coreano para consultoría de diseño). La información disponible no permite establecer una comparativa cuantitativa fiable con otros modelos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan. La evaluación se limita a 143 juicios internos, sin análisis de sesgos ni de robustez.
- Riesgo de alucinación: no se evalúa. En tareas de consultoría el modelo puede generar recomendaciones plausibles pero no fundamentadas; los ejemplos de la model card muestran respuestas con estructura convincente pero sin verificación factual.
- Limitaciones de contexto e idioma: el modelo está especializado exclusivamente en coreano (`ko`) y no se documenta soporte multilingüe. La longitud de contexto no está disponible.
- Restricciones de licencia: la licencia no está declarada en el repositorio, lo que impide determinar si se permite uso comercial. Es un riesgo legal relevante para producción.
- Dependencia del modelo base: al ser un adaptador LoRA, su comportamiento, requisitos de hardware y licencia efectiva dependen del modelo base sobre el que se aplique, que no se especifica con precisión.
- Documentación y mantenimiento: repositorio con 0 descargas, 2 likes y sin pipeline declarado; la documentación está íntegramente en coreano y no incluye guía de instalación ni de despliegue.
- Evaluación limitada: la única métrica es una preferencia humana interna del 53,2 %, con un margen estrecho sobre el modelo base y sin significación estadística reportada.
- Caveat de producción: no se recomienda su uso en producción sin una evaluación propia sobre el dominio objetivo, verificación de la licencia y definición explícita del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pibuchi/IDINNOLAB-LLMS
- Notas de versión v2 (referenciadas en la model card): RELEASE_NOTES.md (ruta relativa dentro del repositorio)
- Evaluación humana (referenciada en la model card): HUMAN_EVALUATION.md (ruta relativa dentro del repositorio)
