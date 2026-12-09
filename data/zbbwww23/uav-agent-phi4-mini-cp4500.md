# zbbwww23/uav-agent-phi4-mini-cp4500

## Resumen

UAV Agent Phi-4-mini CP4500 es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base microsoft/Phi-4-mini-instruct, publicado por el usuario zbbwww23. El adaptador está especializado en tareas de agente y function calling dentro de un proyecto de validación de control de vuelo multi-agente para vehículos aéreos no tripulados (UAV). No se trata de un modelo completo: el repositorio contiene únicamente los pesos del adaptador, la configuración y los ficheros del tokenizer, mientras que los pesos del modelo base deben descargarse por separado.

El checkpoint publicado (checkpoint-4500) fue seleccionado mediante validación formal online sobre una cohorte de 116 casos, compitiendo con otros dos candidatos LoRA de la misma familia. En esa validación obtuvo una tasa de éxito estricta en bucle cerrado de 0,9052, una precisión detallada de agente de 0,9520 y una puntuación compuesta de 0,9380. El adaptador ocupa unos 23,1 MB y se distribuye con licencia "other", heredando las restricciones del modelo base.

Su relevancia es acotada pero clara: sirve como ejemplo reproducible de ajuste fino de un modelo pequeño (Phi-4-mini, familia de 3.800 millones de parámetros) para un dominio vertical de agentes con tool calling, y publica junto al adaptador los conjuntos de datos de entrenamiento y evaluación, lo que facilita la auditoría del proceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador sobre transformer decoder-only Phi-4-mini) |
| Parametros totales | no disponible (adaptador de 23.102.656 bytes; el modelo base Phi-4-mini-instruct ronda los 3.800 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el adaptador se entrenó con QLoRA; no se detallan esquemas de cuantizacion para inferencia) |
| Idiomas soportados | no disponible |
| Licencia | other (se mantienen las restricciones del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre microsoft/Phi-4-mini-instruct, un transformer decoder-only de la familia Phi-4-mini. El ajuste se realizó con LoRA y QLoRA, técnica que congela los pesos del modelo base e introduce matrices de bajo rango entrenables, reduciendo drásticamente el coste de memoria y cómputo frente a un ajuste completo. El resultado es un artefacto PEFT de aproximadamente 23 MB que se carga sobre el modelo base mediante `PeftModel`.

El entrenamiento se orientó a tareas de agente con function calling en un dominio de control de vuelo de UAV. El autor publica los splits de entrenamiento, validación y test en el dataset uav-agent-sft-public, y un benchmark separado (Mixed120) con tareas de evaluación de estilo online. La selección del checkpoint no se basó en pérdida de validación clásica, sino en validación formal online sobre 116 casos, comparando tres candidatos LoRA de la misma familia. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en el marco del modelo base Phi-4-mini-instruct.
- Function calling y tool calling orientado a agentes, eje central del ajuste.
- Razonamiento multi-paso para la resolución de tareas de agente (planificación y ejecución de llamadas a herramientas).
- Diagnóstico de fallos en el contexto de control de vuelo, con una macro F1 de 0,7862 en la validación online.
- Generación de explicaciones de soporte a las decisiones, con precisión de 1,0000 en la cohorte evaluada.
- Capacidades multilingües: no disponibles en la información proporcionada (dependen del modelo base).

## Casos de uso

- Validación de pipelines de agentes UAV en simulación: el adaptador puede integrarse en un bucle cerrado de pruebas de control de vuelo para generar llamadas a herramientas y comprobar la secuencia de acciones esperada, aprovechando su tasa de éxito estricta de 0,9052 en 116 casos.
- Generación de diagnósticos de fallo en sistemas embarcados: dado un estado de vuelo y un conjunto de herramientas, el modelo produce un diagnóstico estructurado; su macro F1 de 0,7862 en diagnóstico lo hace útil como asistente de triaje en pruebas.
- Automatización de pruebas de regresión de agentes: el adaptador sirve como referencia para comparar el comportamiento de otros adaptadores o versiones del modelo base sobre el benchmark Mixed120.
- Prototipado de asistentes de operaciones con tool calling: al ser un adaptador pequeño sobre un modelo de 3.800 millones de parámetros, permite iterar rápidamente en local sobre esquemas de herramientas y prompts de sistema.
- Educación y reproducción de experimentos de ajuste fino: el repositorio publica dataset, benchmark y registro de validación, lo que lo convierte en un caso de estudio para aprender a seleccionar checkpoints mediante validación online en lugar de pérdida de validación.
- Generación de explicaciones auditables: la precisión de soporte de explicación de 1,0000 en la cohorte evaluada sugiere su uso en escenarios donde se requiere justificar cada acción del agente ante un revisor humano.

## Benchmarks y rendimiento

Resultados de la validación online publicados por el autor sobre 116 casos:

| Metrica | Valor |
|---|---:|
| Tasa de éxito estricta en bucle cerrado | 0,9052 |
| Precisión detallada de agente | 0,9520 |
| Puntuación compuesta detallada | 0,9380 |
| Macro F1 de diagnóstico | 0,7862 |
| Precisión de soporte de explicación | 1,0000 |
| Casos evaluados | 116 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al cargar el adaptador sobre Phi-4-mini-instruct en FP16 se requiere aproximadamente 8 GB de VRAM para los pesos del modelo base, más overhead del adaptador y del contexto.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del modelo base, una GPU consumer con 12-16 GB (RTX 4070 Ti, RTX 4080, RTX 4090) o una A100/H100 para despliegues concurrentes.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas con 8 GB o más según cuantizacion del modelo base.
- Opciones de despliegue: transformers + PEFT (método documentado por el autor); vLLM, llama.cpp, Ollama o TGI requerirían fusionar el adaptador con el modelo base o soportar carga de adaptadores LoRA.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UAV Agent Phi-4-mini CP4500 | Adaptador LoRA sobre ~3.800 M | no disponible | Agente UAV con function calling | other | Hugging Face (adaptador) |
| microsoft/Phi-4-mini-instruct | ~3.800 M | no disponible | Instrucción general | MIT (según model card del base) | Hugging Face |
| Otros adaptadores LoRA de la misma familia | Adaptador | no disponible | Agente UAV | other | No publicados en la información disponible |

No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo completo: requiere descargar y cargar microsoft/Phi-4-mini-instruct por separado.
- La validación se realizó sobre solo 116 casos, por lo que las métricas tienen un intervalo de confianza amplio y pueden no generalizar a otros dominios o distribuciones de tareas.
- El alcance está restringido al dominio de control de vuelo UAV y function calling asociado; su rendimiento fuera de ese contexto no está evaluado.
- Licencia "other": se heredan las restricciones del modelo base, por lo que es imprescindible revisar la licencia de microsoft/Phi-4-mini-instruct antes de cualquier uso comercial.
- Riesgo de alucinación inherente al modelo base, especialmente en la generación de explicaciones y diagnósticos fuera de la distribución de entrenamiento.
- No se documentan sesgos conocidos ni limitaciones idiomáticas específicas; al depender del modelo base, hereda los suyos.
- El autor advierte que las rutas internas, respuestas privadas y campos de auditoría no se incluyen en el dataset público, lo que limita la reproducibilidad completa del entrenamiento.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/zbbwww23/uav-agent-phi4-mini-cp4500
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Dataset de entrenamiento y validación: https://huggingface.co/datasets/zbbwww23/uav-agent-sft-public
- Benchmark Mixed120: https://huggingface.co/datasets/zbbwww23/uav-agent-mixed120-benchmark
- Registro de validación online: online-validation.json (incluido en el repositorio del adaptador)
