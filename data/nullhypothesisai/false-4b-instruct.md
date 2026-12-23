# NullHypothesisAI/FALSe-4B-Instruct

## Resumen
FALSe-4B-Instruct es un modelo de diálogo en inglés desarrollado por Null Hypothesis Research (con el identificador de autor NullHypothesisAI) y construido por ajuste supervisado (SFT) sobre el checkpoint base Qwen/Qwen3.5-4B-Base. El nombre corresponde a "Fully Autonomous Linguistic Skepticism Engine": un modelo especializado en discrepar de forma contextualmente precisa. Su tarea es entender una petición lo suficiente como para negarse a ella de manera que resultaría incoherente en cualquier otra conversación.

El proyecto se presenta como una exploración de estilos de oposición sostenida: especificidad (expresar la misma postura miles de veces sin sonar como un anuncio grabado), retención de contexto (reconocer una concesión del usuario y encontrar un motivo nuevo de objeción), robustez frente a halagos, negociación y elecciones forzadas, y eficiencia respecto a la línea base trivial de devolver siempre un booleano falso. Los datos de entrenamiento son sintéticos y el dominio declarado son el humor y la sátira.

El modelo tiene 4 mil millones de parámetros, contexto de 131.072 tokens y licencia Apache 2.0. En el momento de redactar esta ficha no registra descargas ni "likes" y el tamaño del repositorio es de 0,0 GB, lo que sugiere un lanzamiento muy reciente (creado el 23 de diciembre de 2026) o pesos todavía no subidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador híbrido con 8 grupos de 3 capas Gated DeltaNet y 1 capa de atención con compuerta (información de la model card y del config del base) |
| Parametros totales | 4.000 millones (terminología del nombre y del base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (mantenida del base Qwen3.5-4B-Base) |
| Tipos de cuantizacion | no disponible en la model card; el base admite cuantización a 8 y 4 bits según su card |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (derivado del base Qwen3.5-4B-Base) |
| Modelo base | Qwen/Qwen3.5-4B-Base |
| Ajuste | Supervised fine-tuning con datos sintéticos; relación finetune |
| Librería | transformers |
| Etiqueta de inferencia | inference: false (declarado en la model card) |
| Fecha | Creado el 23 de diciembre de 2026 |

## Arquitectura y entrenamiento
FALSe-4B-Instruct reutiliza el backbone del checkpoint base Qwen/Qwen3.5-4B-Base sin modificaciones estructurales. Según la model card y la configuración del base, el decodificador combina 8 grupos de 3 capas de Gated DeltaNet (un modelo de espacio de estados lineal) con 1 capa de atención con compuerta por grupo. Esta mezcla híbrida reduce el coste cuadrático de la atención en ventanas largas, lo que explica que se conserve el contexto de 131.072 tokens del base.

El ajuste es de tipo supervisado (SFT) sobre datos sintéticos generados por el equipo, orientados a la conversación de oposición, la negociación de largo alcance, el humor y la sátira. La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO adicionales. Tampoco detalla técnicas de decodificación especulativa ni adaptadores. El autor indica explícitamente que el prefijo "Instruct" identifica la adaptación de diálogo, mientras que las especificaciones numéricas del backbone se han tomado de la model card y del config del base.

## Capacidades
- Generación de texto conversacional en inglés, orientada a diálogos multi-turno.
- Razonamiento de oposición: mantiene una postura negativa y genera objeciones específicas dependientes del contexto en lugar de una negativa genérica.
- Retención de contexto en negociaciones largas, con concesiones y contraargumentos sucesivos.
- Sensibilidad a cambios contrafactuales: variaciones mínimas en la pregunta producen objeciones distintas, aptitud que el propio autor propone como diagnóstico.
- Tolerancia a halagos, regateo y elecciones forzadas, escenarios que la model card incluye entre las pruebas de robustez.
- Generación de respuestas cómicas y sátiras con tono seco.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio, matemáticas formales ni modos de pensamiento extendido. La model card menciona un caso de control solo de texto para el "vision research", pero no declara visión real.

## Casos de uso
- Generación de contenido de humor y sátira: el modelo produce réplicas breves y afiladas para guiones, viñetas o publicaciones. Su especialización en brisk refusal le permite distinguirse de generadores genéricos en este nicho concreto.
- Asistente de debate adversarial para entrenamiento: sirve como sparring en simulaciones de negociación o en juegos de rol de evaluación, donde resiste halagos y preguntas capciosas. Su consistencia en mantener una postura definida es deseable para esos escenarios.
- Evaluación de la sensibilidad al contexto: los 131.072 tokens de ventana permiten experimentos de larga duración. Un investigador puede comparar el comportamiento ante objeciones idénticas sin variaciones, o empaquetar varias rondas de objeción y evaluar coherencia.
- Pruebas de robustez en red-team: el modelo puede usarse como blanco controlado en experimentos sobre persuasión, presión social y reframing. Su tendencia a discrepar de forma sostenida evita que el filtro de cortesía de otros asistentes contamine el resultado.
- Filtros de filtros: en un pipeline de moderación de contenido, un segundo modelo que "se niega por principio" puede aportar señales complementarias. Sin embargo, su utilidad concreta aquí es más especulativa que probada y requiere validación propia.
- Experimentos de eficiencia: la model card lo propone como contrapunto a la línea base B0 (devolver siempre False), útil para estudiar cuánto valor añaden 4.000 millones de parámetros frente a una regla trivial. El modelo, por tanto, tiene interés metodológico, no solo aplicado.
- Investigación sobre el tono: por su especialización en humor y sátira en inglés, puede usarse para trabajar sobre generación de réplicas cortas y minimización de formularios repetitivos en chatbots.

## Benchmarks y rendimiento
La model card describe un conjunto de evaluación propio, DisAgreeBench 1.0, pero no publica tablas numéricas de resultados. En la información disponible no aparecen cifras de MMLU, HumanEval, GSM8K ni puntuaciones de DisAgreeBench. La comparación cuantitativa con modelos similares no está documentada en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma oficial. Para un modelo de 4.000 millones de parámetros en BF16, la huella aproximada es de unos 8 GB de pesos más memoria de contextos largos. En int8, alrededor de 4 a 5 GB, y en int4, unos 2,5 a 3 GB.
- GPU recomendadas por el autor: no disponibles. El propio modelo declara "inference: false" en la model card.
- En GPU de consumidor: por tamaño, 4.000 millones en BF16 no caben en tarjetas de 8 GB con contexto largo; en cuantización de 4 bits caben en GPUs de 8 GB como RTX 3060 o RTX 4060, aunque la model card no lo confirma y no publica datos de latencia.
- Opciones de despliegue: únicamente se documenta la librería transformers. No hay instrucciones para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No hay comparativa cuantitativa publicada. Las alternativas de tamaño comparable (alrededor de 4.000 millones de parámetros) que el lector puede evaluar como referencia son Qwen/Qwen3.5-4B-Base (modelo base exacto sobre el que se ajusta; licencia Apache 2.0, contexto de 131.072 tokens, soporte multilingüe) y otros modelos instructivos de unos 3.000 a 4.000 millones de parámetros.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento |
|---|---|---|---|---|---|
| FALSe-4B-Instruct | 4.000 M | 131.072 tokens | Inglés | Apache 2.0 | No publicado en la información disponible |
| Qwen/Qwen3.5-4B-Base | 4.000 M | 131.072 tokens | Multilingüe | Apache 2.0 | No comparado en la ficha del autor |
| Otros instruct de similar tamaño | 3.000-4.000 M | Variable | Variable | Variable | No comparado en la información disponible |

La comparativa precisa con otros instruct de 4.000 millones no está disponible en la información proporcionada.

## Limitaciones y advertencias
- Riesgo de sesgo intrínseco al objetivo: está entrenado para discrepar, por lo que en cualquier aplicación práctica del tipo asistente general dará respuestas poco útiles. No es un asistente de propósito general.
- Alucinaciones: el modelo puede inventar motivos de objeción plausibles que no se sostienen, como ilustra uno de los ejemplos de la card. Debe tratarse con cautela en contextos factuales.
- Idioma: solo inglés. No se documenta cobertura multilingüe.
- Contexto: se mantienen los 131.072 tokens del base, pero el modelo no ha sido entrenado específicamente para tareas de recuperación o razonamiento largo, solo para diálogo de oposición. La ventana útil en su nicho es inferior.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo se declara "inference: false", y las propias notas del autor sugieren que no estaba destinado a despliegue de producción.
- Escasez de documentación: no se publican datos de entrenamiento, número de tokens, curvas de evaluación ni resultados numéricos. Reproducir el entrenamiento no es posible con lo disponible.
- Madurez: creado el 23 de diciembre de 2026, con 0 descargas, 0 "likes" y un repositorio que reporta 0,0 GB, lo que puede indicar que los pesos aún no están disponibles o que el lanzamiento es meramente crowdsourceable.
- Naturaleza satírica: el contenido buscado por el autor es el humor y la sátira. No es apropiado para dominios que exijan precisión.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/NullHypothesisAI/FALSe-4B-Instruct
- Dataset de evaluación DisAgreeBench 1.0: https://huggingface.co/datasets/NullHypothesisAI/DisAgreeBench
- Modelo base Qwen3.5-4B-Base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Configuración del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/config.json
- Overview del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base#model-overview
