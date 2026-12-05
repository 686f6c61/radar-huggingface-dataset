# xpedro97/Qwen3-1.7B-Q4_K_M-GGUF

## Resumen

Qwen3-1.7B-Q4_K_M-GGUF es una cuantización en formato GGUF del modelo Qwen3-1.7B, desarrollado originalmente por el equipo Qwen de Alibaba. Esta versión concreta la publica el usuario xpedro97 y está pensada para inferencia local en equipos sin GPU dedicada potente, empleando llama.cpp u Ollama como motores de ejecución. El modelo base es un transformer denso de 2.031.739.904 parámetros (aproximadamente 2.000 millones), lo que lo sitúa en la categoría de modelos pequeños optimizados para despliegue en el borde.

La relevancia de esta ficha radica en que documenta un caso de uso muy concreto: un asistente de helpdesk de nivel 1 para una pequeña oficina administrativa, con respuestas en español, breves y estructuradas en pasos numerados. El autor aporta mediciones reales de rendimiento comparando la cuantización Q4_K_M con Q8_0 sobre hardware de consumo (Ryzen 5 5600X, 16 GB de RAM, AMD RX 6600 de 8 GB), lo que permite evaluar el compromiso entre precisión y velocidad.

La cuantización Q4_K_M reduce el fichero a 1,28 GB frente a los 2,17 GB de Q8_0, con una velocidad de 144 tokens/s frente a 99 tokens/s en el equipo de prueba. La licencia Apache 2.0 del modelo base permite uso comercial sin restricciones adicionales, lo que facilita su integración en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-1.7B) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el Modelfile de ejemplo usa num_ctx 4096) |
| Tipos de cuantizacion | Q4_K_M (esta version); Q8_0 disponible como alternativa del mismo autor |
| Idiomas soportados | es (segun la model card); el modelo base Qwen3 es multilingue, pero no se detalla la lista completa |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen3-1.7B es un transformer denso de aproximadamente 2.000 millones de parámetros. La model card de esta cuantización no detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni si hubo fases de RLHF o DPO. Tampoco se especifican innovaciones técnicas del modelo base más allá de lo que se deduce de su familia (Qwen3), como la presencia de un modo de razonamiento que el autor menciona indirectamente al recomendar añadir `/no_think` para evitar que el modelo razone en voz alta.

La cuantización se realizó con el espacio GGUF-my-repo de ggml-org, un pipeline estándar que convierte los pesos safetensors del modelo base a formato GGUF con la cuantización Q4_K_M. No se documentan procesos adicionales de ajuste fino ni de destilación sobre el modelo base.

## Capacidades

- Generación de texto conversacional en español, con respuestas breves y estructuradas en pasos numerados cuando se le indica.
- Razonamiento básico y resolución de problemas aritméticos sencillos, aunque con fallos documentados en cuantización Q4_K_M (el problema de las manzanas se resolvió incorrectamente, dando 4 en vez de 6).
- Modo de razonamiento explícito (etiquetas think) que puede desactivarse con el parámetro `/no_think`; el autor recomienda desactivarlo para uso conversacional.
- Reconocimiento de preguntas sin respuesta determinable (en la pregunta trampa del Mundial 2030, Q4_K_M admitió que aún no se ha jugado, mientras que Q8_0 alucinó un ganador).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la información proporcionada.
- Capacidades multilingües: la model card declara español; el modelo base Qwen3 es multilingüe, pero no se detalla el alcance.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente de helpdesk de nivel 1 en una pequeña oficina: el modelo responde en español con pasos numerados a preguntas frecuentes de soporte informático, y su reducido tamaño permite ejecutarlo en un equipo de sobremesa sin GPU dedicada. El autor lo emplea exactamente en este escenario con un Modelfile que fija temperatura 0.2 y contexto de 4096 tokens.
- Respuestas de soporte técnico en local sin conexión: al ejecutarse con Ollama o llama.cpp sobre CPU, puede desplegarse en entornos con requisitos de privacidad o sin acceso a internet, manteniendo los datos dentro de la oficina.
- Clasificación y enrutamiento de consultas entrantes: con su velocidad de 144 tokens/s en Q4_K_M, puede procesar lotes de consultas cortas para etiquetarlas o derivarlas al departamento correspondiente.
- Generación de respuestas plantilla para correo administrativo: el modelo produce texto breve y claro, adecuado para borradores de respuestas a consultas internas.
- Prototipado rápido de asistentes conversacionales: su tamaño de 1,28 GB y su integración con Ollama permiten iterar sobre prompts y Modelfiles en minutos, sin infraestructura de GPU.
- Educación y demostraciones de IA local: sirve para mostrar en talleres cómo funciona un modelo cuantizado, comparando Q4_K_M y Q8_0 en precisión y velocidad con mediciones reales.
- Tareas de razonamiento aritmético simple con supervisión: puede resolver cálculos básicos, aunque el fallo documentado en el problema de las manzanas aconseja verificar resultados en producción.

## Benchmarks y rendimiento

El autor publica una comparativa propia entre Q4_K_M y Q8_0 sobre una batería de 20 preguntas, no benchmarks estándar como MMLU o HumanEval. Los datos son los siguientes:

| Metrica | Q4_K_M | Q8_0 |
|---|---|---|
| Tamano del fichero .gguf | 1,28 GB | 2,17 GB |
| Memoria en uso (ollama ps) | 1,6 GB | 2,4 GB |
| Velocidad (mediana de eval rate) | 144 tokens/s | 99 tokens/s |
| Puntuacion de la bateria (sobre 20) | 16 | 17 |

Equipo de prueba: Ryzen 5 5600X, 16 GB de RAM, AMD RX 6600 de 8 GB, Windows 11, inferencia 100% en GPU.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,6 GB en uso con Q4_K_M según `ollama ps`; el fichero ocupa 1,28 GB en disco.
- GPU recomendadas: el autor lo probó con una AMD RX 6600 de 8 GB, suficiente para inferencia 100% en GPU. Cualquier GPU con al menos 2-3 GB de VRAM libre debería poder alojarlo.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM; también puede ejecutarse en CPU con 16 GB de RAM.
- Opciones de despliegue: Ollama (recomendado por el autor, con `ollama pull hf.co/xpedro97/Qwen3-1.7B-Q4_K_M-GGUF`), llama.cpp, y cualquier runtime compatible con GGUF.
- Latencia y throughput: 144 tokens/s de mediana en el equipo de prueba con Q4_K_M, frente a 99 tokens/s con Q8_0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-1.7B-Q4_K_M (esta version) | ~2.000 M | no disponible | Apache 2.0 | GGUF | 1,28 GB, 144 tokens/s en el equipo de prueba |
| Qwen3-1.7B-Q8_0 (mismo autor) | ~2.000 M | no disponible | Apache 2.0 | GGUF | 2,17 GB, 99 tokens/s, puntuación 17/20 frente a 16/20 |
| Qwen/Qwen3-1.7B (modelo base) | ~2.000 M | no disponible | Apache 2.0 | safetensors | Pesos sin cuantizar, requiere más memoria |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo razona en voz alta por defecto; el autor recomienda añadir `/no_think` para uso conversacional y evitar respuestas con trazas de razonamiento.
- En cuantización Q4_K_M se documenta un fallo en un problema aritmético simple (el problema de las manzanas: dio 4 en vez de 6), que Q8_0 resolvió correctamente. La precisión es inferior a la del modelo en Q8_0.
- Riesgo de alucinación: aunque Q4_K_M reconoció correctamente que el Mundial 2030 no se ha jugado, Q8_0 se inventó un ganador, lo que muestra que el modelo base puede alucinar en preguntas sobre eventos futuros.
- La model card solo declara español; no se detalla el comportamiento en otros idiomas ni la cobertura multilingüe real.
- No se especifica la longitud de contexto nativa del modelo base en la información proporcionada; el Modelfile de ejemplo fija 4096 tokens, lo que puede limitar conversaciones largas.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero conviene verificar las condiciones del modelo base Qwen3-1.7B.
- El modelo está pensado para un caso de uso muy acotado (helpdesk de nivel 1); no se han evaluado capacidades de código, matemáticas avanzadas ni agentes.
- No se documentan sesgos conocidos en la información proporcionada.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/xpedro97/Qwen3-1.7B-Q4_K_M-GGUF
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Espacio GGUF-my-repo utilizado para la cuantización: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Ollama: https://ollama.com
- llama.cpp: no se proporciona enlace directo en la información disponible.
