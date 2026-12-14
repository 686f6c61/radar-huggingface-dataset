# sheriarty/inkling2-mini-robot-failure-diagnosis

## Resumen

Inkling 2 Mini para diagnóstico de fallos en robots es un ajuste fino supervisado del modelo base thinkingmachines/Inkling-2-Mini, desarrollado por el usuario sheriarty para la competición White Circle Halo y entrenado con la herramienta Halo. El modelo recibe fotogramas de un episodio de manipulación robótica y devuelve el resultado del episodio, la categoría de fallo, el paso fallido y una acción correctiva. Es, por tanto, un modelo especializado en un dominio muy concreto (diagnóstico de fallos en robótica de manipulación) más que un modelo de propósito general.

Técnicamente se distribuye como un checkpoint de 8 bits en formato safetensors generado con modelopt (NVIDIA TensorRT Model Optimizer), con un tamaño de repositorio de 20,2 GB. Los pesos corresponden a Inkling 2 Mini tras un ajuste fino supervisado (época 2) con un adaptador GRPO offline (v27 Round 2) fusionado. La licencia es Apache 2.0 y el modelo base es de Thinking Machines.

La relevancia del modelo es acotada pero clara: demuestra cómo un modelo de lenguaje multimodal de tamaño medio puede adaptarse mediante SFT y RL (GRPO) a una tarea de diagnóstico estructurado sobre vídeo de robótica, con una mejora sustancial en la métrica principal (de 27,60 % a 61,73 % de respuestas totalmente correctas) aunque con una caída en la recall de éxitos. Es un artefacto de competición, no un modelo listo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base thinkingmachines/Inkling-2-Mini) |
| Parametros totales | no disponible (el autor indica que el recuento no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (modelopt); el repositorio se distribuye en 8-bit |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base Inkling-2-Mini en la información proporcionada. El checkpoint publicado es el resultado de un ajuste fino supervisado (SFT) durante 2 épocas sobre el modelo base, seguido de la fusión de un adaptador GRPO (Group Relative Policy Optimization) offline identificado como v27 Round 2. El entrenamiento se realizó con la herramienta Halo en el contexto de la competición White Circle Halo.

El conjunto de entrenamiento declarado son 500 episodios convertidos de ViFailback-Bench, con 3 respuestas por episodio. La tarea es multimodal: la entrada son fotogramas de un episodio de manipulación robótica y la salida es una estructura con resultado, categoría de fallo, paso fallido y acción correctiva. El uso de GRPO sugiere un entrenamiento por refuerzo con recompensa basada en la corrección de la respuesta estructurada. No se especifican el número de tokens de entrenamiento, la composición completa del dataset ni detalles de la función de recompensa.

## Capacidades

- Diagnóstico de episodios de manipulación robótica a partir de fotogramas de vídeo.
- Predicción del resultado del episodio (éxito o fallo).
- Clasificación de la categoría de fallo.
- Identificación del paso fallido dentro de la secuencia de manipulación.
- Localización del fotograma de fallo (la métrica "failure frame within one" sugiere tolerancia de un fotograma).
- Generación de una acción correctiva propuesta.
- Procesamiento multimodal (entrada de imagen/vídeo, salida de texto estructurado).
- No se documentan capacidades de tool calling, agentes, multilingüismo ni modo de razonamiento extendido más allá de la mención a "medium reasoning effort" en la evaluación.

## Casos de uso

- Diagnóstico automatizado de fallos en líneas de manipulación robótica: el modelo analiza los fotogramas de un episodio grabado y devuelve categoría de fallo y paso fallido, lo que permite clasificar automáticamente los fallos en un banco de pruebas sin revisión manual.
- Triaje de episodios en datasets de robótica: dado un conjunto de grabaciones, el modelo etiqueta qué episodios fallaron y en qué paso, acelerando la curación de datos para reentrenamiento.
- Generación de informes de incidentes: a partir de un episodio fallido, el modelo produce una descripción estructurada (resultado, categoría, paso, acción correctiva) que puede volcarse a un sistema de tickets.
- Asistencia al operador en teleoperación: el modelo puede señalar el fotograma y el paso donde se produjo el fallo para que el operador revise ese segmento concreto en lugar de todo el episodio.
- Investigación en aprendizaje por refuerzo robótico: las etiquetas de paso fallido y acción correctiva pueden usarse como señal de recompensa o para filtrar trayectorias en pipelines de imitation learning.
- Evaluación comparativa de políticas robóticas: el modelo actúa como juez automático de episodios generados por distintas políticas, sustituyendo parte de la revisión humana en benchmarks como ViFailback-Bench.
- Detección de fallos en tiempo casi real (con reservas): si se dispone de un buffer de fotogramas, el modelo puede diagnosticar un episodio en curso, aunque su latencia y viabilidad en bucle cerrado no están documentadas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 500 episodios convertidos de ViFailback-Bench, 3 respuestas por episodio, scorer flexible, temperatura 0,7 y esfuerzo de razonamiento medio. Valores en porcentaje:

| Metrica | Base | Este modelo |
|---|---:|---:|
| Totalmente correcto (resultado, categoría, paso fallido) | 27,60 | 61,73 |
| Paso fallido | 36,48 | 69,89 |
| Fotograma de fallo dentro de uno | 52,25 | 71,07 |
| Recall de éxitos | 81,82 | 71,52 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor advierte que el benchmark se reutilizó para elegir entre candidatos y que la calidad de la acción correctiva no forma parte de la puntuación principal.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión. El repositorio ocupa 20,2 GB en 8 bits, por lo que se necesita al menos esa cantidad de memoria más overhead de activaciones y contexto; en la práctica, una GPU de 24 GB o más es el mínimo razonable para cargar los pesos en 8 bits.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) como mínimo para 8 bits. No se dispone de datos de latencia ni throughput.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en 8 bits, aunque sin margen para contextos largos; no confirmado por el autor.
- Opciones de despliegue: no documentadas. Al ser un checkpoint 8-bit generado con modelopt, es probable que requiera TensorRT-LLM o un runtime compatible con modelopt; llama.cpp/Ollama no están confirmados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la misma categoría (diagnóstico de fallos en robótica de manipulación) ni de datos de rendimiento de alternativas. La comparación más directa es con el propio modelo base:

| Modelo | Parametros | Contexto | Totalmente correcto (ViFailback-Bench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini (base) | no disponible | no disponible | 27,60 % | no disponible | Hugging Face |
| Este modelo (SFT + GRPO) | no disponible | no disponible | 61,73 % | apache-2.0 | Hugging Face |

No disponible para el resto de alternativas.

## Limitaciones y advertencias

- La recall de éxitos cae respecto al modelo base (de 81,82 % a 71,52 %), lo que indica una tendencia a clasificar episodios exitosos como fallidos.
- El benchmark ViFailback-Bench se reutilizó para seleccionar entre candidatos, por lo que las cifras reportadas pueden estar sobreajustadas a ese conjunto y no reflejar generalización.
- La calidad de la acción correctiva no se evalúa en la métrica principal; no hay garantía de que las acciones propuestas sean útiles o seguras.
- Es un artefacto de competición con 0 descargas y 0 likes en el momento de la consulta; no hay validación externa ni uso en producción documentado.
- El recuento de parámetros no está verificado por el autor; no debe inferirse el tamaño del modelo a partir del tamaño del repositorio.
- No se documentan sesgos, idiomas soportados ni comportamiento fuera del dominio de robótica de manipulación.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base (thinkingmachines/Inkling-2-Mini) puede tener sus propias condiciones que conviene revisar.
- Riesgo de alucinación en la categoría de fallo y en el paso fallido cuando los fotogramas son ambiguos o el episodio se sale de la distribución de ViFailback-Bench.
- No se especifican requisitos de runtime para el formato 8-bit de modelopt, lo que puede complicar el despliegue en stacks estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sheriarty/inkling2-mini-robot-failure-diagnosis
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Competición White Circle Halo: no disponible
- Herramienta Halo: no disponible
- Benchmark ViFailback-Bench: no disponible
- Paper o blog del autor: no disponible
