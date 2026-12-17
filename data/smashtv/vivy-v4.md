# SmashTV/VIVy-v4

## Resumen

VIVy v4 es un adaptador LoRA de estimación de claves contextuales para el núcleo de personalidad VIVy, desarrollado por SmashTV. Se construye sobre el modelo base chino `Johnson8187/Chinese-Emotion-Small` (arquitectura mDeBERTa) y añade 993.484 parámetros entrenables para inferir, a partir del texto del interlocutor, señales de contexto afectivo como la "abruptedad" y la "fragilidad" que el núcleo VIVy utiliza para calibrar sus decisiones. El modelo no genera diálogo: es un módulo de percepción que alimenta un sistema mayor de emoción continua y toma de decisiones CAPS.

La relevancia radica en su enfoque especializado: en lugar de un LLM generativo, es un componente ligero (menos de 1 millón de parámetros entrenables, checkpoint de ~4 MB) que se integra en un pipeline de agentes conversacionales con estado afectivo. Su entrenamiento se realizó sobre 1.488 turnos de diálogo de la obra teatral china *Leiyu* (雷雨) en 13 escenas, con 2 escenas reservadas para validación. La licencia y el pipeline estándar de Hugging Face no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre mDeBERTa (base: Johnson8187/Chinese-Emotion-Small) |
| Parametros totales | 993.484 (entrenables; el backbone base está congelado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint FP32) |
| Idiomas soportados | Chino (zh) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (.pt), checkpoint `VIVy_v4_120.pt` (3.991.261 bytes) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 aplicado a las proyecciones query/value de las 12 capas de un backbone mDeBERTa congelado, lo que aporta 589.824 parámetros. Sobre la representación resultante se añade una cabeza multitarea de 403.616 parámetros que predice valencia y arousal del hablante, nueve dimensiones de evaluación, intención, emoción y regulación. Un componente adicional de 44 parámetros (puerta de fusión por dimensión) aprende, para cada una de las 11 magnitudes continuas, la proporción de mezcla entre la lectura neuronal y la evaluación independiente. El nombre del archivo (`VIVy_v4_120.pt`) indica que la puerta de fusión se entrenó durante 120 épocas.

El entrenamiento utilizó 1.488 turnos de diálogo de 13 escenas de la obra *Leiyu*, con 2 escenas adicionales para validación. La entrada se limita al turno actual, las acotaciones escénicas, el turno anterior del mismo interlocutor y la identidad de hablante y oyente. Durante el entrenamiento de la puerta de fusión se dejaron fuera por escena las predicciones neuronales y se combinaron con lecturas de un profesor independiente del mismo turno. Las etiquetas de intención y emoción en la tarea teatral provienen del juicio del profesor; en conversación real es el núcleo VIVy quien decide los cambios reales de intención y emoción. No se especifica el número total de tokens de entrenamiento ni si hubo RLHF/DPO.

## Capacidades

- Estimación de valencia y arousal del hablante a partir de texto chino.
- Predicción de nueve dimensiones de evaluación afectiva.
- Clasificación de intención y emoción.
- Predicción de regulación emocional.
- Calibración de magnitudes continuas (abruptedad y fragilidad) mediante puerta de fusión por dimensión.
- No genera texto ni diálogo: es un módulo de percepción, no un modelo generativo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso por sí mismo; se integra como componente en el núcleo VIVy.
- Capacidad multilingüe limitada al chino (zh).
- Capacidad especial: fusión de lectura neuronal con evaluación estructurada independiente; omite la calibración neuronal cuando no hay cita china verificable, el objeto no coincide, hay abstención o la confianza es insuficiente.

## Casos de uso

- Agentes conversacionales con estado afectivo: el modelo estima las claves contextuales del turno del usuario y las pasa al núcleo VIVy para ajustar la abruptedad y la fragilidad antes de decidir la respuesta, lo que permite respuestas más calibradas emocionalmente en diálogo multi-turno.
- Sistemas de acompañamiento emocional en chino: la cabeza multitarea predice valencia, arousal, intención y emoción del hablante, útil para aplicaciones de apoyo conversacional que necesitan señales afectivas estructuradas sin invocar un LLM generativo.
- Análisis de guiones y teatro: entrenado sobre *Leiyu*, puede analizar turnos de diálogo teatral para extraer intención, emoción y evaluación afectiva de cada personaje, útil en investigación dramatúrgica o en herramientas de análisis de obras.
- Calibración de sistemas de diálogo con evaluación independiente: la puerta de fusión permite combinar la lectura neuronal con evaluaciones estructuradas externas, útil en pipelines que ya disponen de un evaluador basado en reglas o en otro modelo.
- Prototipado de investigación en affective computing: con menos de 1 millón de parámetros entrenables y un checkpoint de ~4 MB, es adecuado para experimentar con adaptadores LoRA sobre mDeBERTa en tareas de reconocimiento emocional en chino.
- Módulo de percepción en arquitecturas de agentes con estado: al devolver un estado y una trayectoria (según la API `load_candidate`), se integra en sistemas que mantienen estado afectivo persistente entre turnos.
- Validación de carga y reproducibilidad: el checkpoint incluye SHA-256 y el repositorio documenta un script de verificación en CPU que comprueba el camino numérico con una frase de ejemplo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint pesa ~4 MB y el backbone mDeBERTa congelado se carga aparte, por lo que el consumo depende del tamaño del backbone base (no especificado).
- GPU recomendadas: no disponible; el autor documenta una verificación en CPU (`device="cpu"`).
- Cabe en GPU consumer: sí, previsiblemente, dado el tamaño reducido del adaptador; el backbone mDeBERTa es el componente dominante y no se detalla su tamaño.
- Opciones de despliegue: cargador personalizado del repositorio VIVy (`vivy_neural.modules.leiyu_fusion.load_candidate`); no es compatible directamente con `AutoModel` de Transformers ni con PEFT genérico.
- Latencia y throughput estimados: no disponibles; el autor solo indica una ejecución de referencia en CPU.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores LoRA de reconocimiento emocional sobre mDeBERTa en chino) con datos de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Distribución distinta entre diálogo teatral y conversación cotidiana: el autor advierte especialmente de la sobreestimación del arousal en frases calmadas.
- Las etiquetas de entrenamiento incluyen juicios de modelos y reglas, no mediciones psicológicas reales.
- No debe usarse para diagnóstico psicológico ni para decisiones de alto impacto sobre personas.
- Licencia no disponible: no se puede confirmar si permite uso comercial.
- Solo soporta chino (zh); no hay capacidades multilingües.
- No es un modelo generativo: no produce texto ni diálogo.
- No es compatible con `AutoModel` de Transformers ni con PEFT genérico; requiere el cargador personalizado de VIVy.
- El repositorio no distribuye el backbone de terceros ni los textos de entrenamiento; hay que descargar el backbone fijado por revisión.
- La calibración neuronal se omite cuando no hay cita china verificable, el objeto no coincide, hay abstención o la confianza es insuficiente, lo que puede reducir la cobertura en entradas fuera de dominio.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento con entradas largas.

## Enlaces

- Hugging Face: https://huggingface.co/SmashTV/VIVy-v4
- Checkpoint: https://huggingface.co/SmashTV/VIVy-v4/resolve/main/VIVy_v4_120.pt
- Repositorio VIVy: https://github.com/Smash-TV/VIVy
- Código en revisión fijada: https://github.com/Smash-TV/VIVy/tree/15c35897a4d270d39607ab48a282bb874b8f5116
- Documentación de entrenamiento e entradas: https://github.com/Smash-TV/VIVy/blob/main/docs/神经混合方案.md
- Demostración de cuatro turnos: https://github.com/Smash-TV/VIVy/tree/main/docs/jim-hacker
- Modelo base: https://huggingface.co/Johnson8187/Chinese-Emotion-Small
- Revisión fijada del modelo base: https://huggingface.co/Johnson8187/Chinese-Emotion-Small/tree/a8b83db21e778e99d56058124eaab4ab99efe598
