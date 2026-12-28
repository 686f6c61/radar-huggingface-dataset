# robertmarshii/pearl-3b-gguf

## Resumen

Pearl 3B es un modelo derivado de SmolLM3-3B afinado mediante LoRA y fusionado, orientado a actuar como "voz interior" de un agente de IA. Su función es concreta: recibe los hechos disponibles para el agente (FACTS) y el borrador de la respuesta o acción que este va a emitir (DRAFT), y devuelve una única pregunta breve sobre el punto más débil del razonamiento, o la palabra SILENT cuando la evidencia ya resuelve la cuestión. No genera la respuesta final ni sustituye al agente: introduce una capa de reflexión selectiva y no directiva antes de ejecutar una acción.

El desarrollo corresponde a Robert Marsh II, que publica la investigación asociada en Zenodo como preprint (*Pearl: Selective Non-Directive Reflection in an Autonomous AI Agent*, v6.2, DOI 10.5281/zenodo.25696587). El repositorio distribuido es una cuantización GGUF Q4_K_M del modelo base de 3.075.098.624 parámetros, con un tamaño de repo de 1,9 GB y contexto declarado de 4.096 tokens.

Su relevancia para desarrolladores es práctica: proporciona un mecanismo ligero y desplegable localmente (compatible con Ollama y llama.cpp, etiquetado como `endpoints_compatible` y conversacional) para añadir autoverificación en agentes autónomos sin recurrir a un segundo modelo grande. Eso permite insertar un paso de control de calidad en bucles de tool calling con coste de inferencia reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de SmolLM3-3B, afinado con LoRA y fusionado) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (no se admite entrada más larga) |
| Tipos de cuantizacion | Q4_K_M (distribución publicada), formato GGUF |
| Idiomas soportados | No disponible en los metadatos; por herencia de SmolLM3-3B, multilingüe (no especificado en la ficha) |
| Licencia | Apache 2.0 (la misma que el modelo base) |
| Formato de pesos | GGUF (llama.cpp y compatible) |

## Arquitectura y entrenamiento

Pearl 3B parte de HuggingFaceTB/SmolLM3-3B, un transformer de 3.075 millones de parámetros. El ajuste se realizó con LoRA sobre ese modelo base y posteriormente se fusionó y cuantizó a Q4_K_M para su distribución. La model card no proporciona detalles sobre el dataset de ajuste, el número de tokens empleados, la composición de datos ni detalles de alineación como RLHF o DPO.

La innovación destacable no está en la arquitectura sino en el protocolo de entrenamiento e inferencia: el modelo opera como reflexión selectiva y no directiva. Se le instruye con un system prompt específico que le exige devolver una única pregunta, dirigida al agente y formulada en segunda persona, sobre el supuesto o paso más frágil del borrador, o bien responder exactamente SILENT si la evidencia disponible resuelve el desafío. Las instrucciones fijan además prohibiciones explícitas: no fabricar dudas, no dar consejos, no aportar respuestas y no reescribir el borrador. La configuración recomendada es temperature 0, máximo 80 tokens nuevos y etiquetas think desactivadas (thinking off) en la plantilla de chat de SmolLM3.

## Capacidades

- Generación de texto con formato estrictamente restringido: una pregunta o la palabra SILENT.
- Verificación de razonamiento y detección del paso más débil de un borrador de acción o respuesta.
- Reflexión selectiva: capacidad de abstenerse (SILENT) cuando no hay objeción relevante, lo que reduce falsos positivos en el bucle del agente.
- Integración en agentes y flujos multi-paso como capa de control previa a la ejecución de una acción o al envío de un mensaje.
- Soporte conversacional y compatibilidad con endpoints (etiquetas `conversational` y `endpoints_compatible`).
- Uso con plantilla de chat de SmolLM3 con las etiquetas think desactivadas.
- Tool calling, function calling, visión, audio, matemáticas o generación de código: no disponible como capacidades declaradas en la ficha.

## Casos de uso

- Autoverificación en agentes de tool calling: antes de invocar una herramienta o API, el agente envía FACTS (resultados previos, parámetros conocidos) y DRAFT (la llamada propuesta); Pearl devuelve una pregunta sobre posibles supuestos erróneos y el agente decide si corrige o ejecuta.
- Control de calidad en respuestas de atención al cliente: el borrador generado se pasa a Pearl con los datos del ticket como FACTS para detectar afirmaciones que no se sostienen en la información disponible antes del envío.
- Hooks en pipelines de CI/CD para agentes de código: intercalar una llamada de bajo coste entre la generación del parche y su aplicación, de modo que el agente reexamine condiciones de borde o supuestos sobre el repositorio.
- Sistemas de agentes autónomos con presupuesto de cómputo limitado: al caber en GGUF Q4_K_M con contexto de 4.096 tokens, puede desplegarse junto al agente en la misma máquina o incluso en hardware de consumo, añadiendo un paso de reflexión sin un segundo modelo grande.
- Investigación sobre reflexión y autocrítica en LLM: el preprint asociado y el repositorio permiten reproducir el protocolo FACTS/DRAFT y evaluar la tasa de abstención (SILENT) frente a la tasa de objeciones válidas.
- Enrutado y moderación de borradores en entornos de bajo riesgo: usar la salida SILENT como señal binaria de "sin objeción" y la pregunta como señal de revisión, con temperature 0 para obtener comportamiento determinista y auditable.
- Integración local con Ollama: despliegue mediante `ollama run robertmarshii/pearl:3b-q4` para prototipar el bucle de reflexión en estaciones de trabajo antes de escalarlo a un servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos Q4_K_M publicados ocupan 1,9 GB de repositorio; con estado KV para 4.096 tokens, la inferencia cabe holgadamente en 4 GB de VRAM.
- GPU recomendadas: cualquier GPU con 4 GB o más; válidas para producción Ligera RTX 3060, RTX 4060, RTX 4090; para servicio agregado, A10G, L4, A100 o H100 con vLLM si se convierte a un formato soportado.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (y en CPU con llama.cpp, con mayor latencia).
- Opciones de despliegue: Ollama (`robertmarshii/pearl:3b-q4`), llama.cpp y cualquier runtime compatible con GGUF; los metadatos indican `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles; la ficha fija como parámetros de generación temperature 0 y un máximo de 80 tokens nuevos, lo que acota la longitud de salida pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pearl 3B (GGUF Q4_K_M) | 3.075.098.624 | 4.096 tokens | Voz interior de agente: pregunta o SILENT | Apache 2.0 | Hugging Face y Ollama |
| SmolLM3-3B (modelo base) | 3.075.098.624 | No disponible en la información | Asistente generalista | Apache 2.0 | Hugging Face |
| Otros modelos GGUF de ~3B para autocrítica de agentes | No disponible | No disponible | No disponible | No disponible | No disponible |

El único comparable directo identificable en la información proporcionada es SmolLM3-3B, del que Pearl hereda arquitectura, tamaño y licencia; la diferencia es de comportamiento: SmolLM3 responde a la tarea que se le pide, mientras que Pearl está restringido a emitir una pregunta de desafiado o SILENT según el protocolo FACTS/DRAFT.

## Limitaciones y advertencias

- Contexto duro de 4.096 tokens: entradas más largas no están soportadas, lo que limita el tamaño de FACTS y DRAFT que se pueden pasar en una sola llamada.
- Salida restringida por diseño: el modelo no da respuestas, consejos ni reescrituras; cualquier expectativa de uso generalista fuera del protocolo FACTS/DRAFT no está respaldada por la ficha.
- Riesgo de alucinación: es un modelo de 3B cuantizado a Q4_K_M; la pregunta generada puede referirse a elementos no presentes en FACTS o DRAFT, por lo que debe usarse como señal de revisión, no como veredicto.
- La tasa de falsas objeciones o de SILENT incorrectos no está documentada con cifras en la información disponible.
- Idiomas: no se especifican en los metadatos; la multilingüística de SmolLM3 no está cuantificada para este ajuste, así que la calidad fuera del inglés no está garantizada.
- Licencia Apache 2.0: permite uso comercial con las condiciones estándar de atribución; no hay restricción adicional declarada, pero conviene revisar la licencia del modelo base y la del preprint.
- Ajuste LoRA sin documentación publicada del dataset ni de métodos de alineación: el riesgo de sesgos heredados o introducidos en el ajuste no se puede evaluar con los datos disponibles.
- En producción, fijar temperature 0 y un tope de 80 tokens nuevos, y desactivar las etiquetas think de la plantilla de chat, tal como indica la model card, para evitar derivas de formato.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/robertmarshii/pearl-3b-gguf
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Repositorio de código y demo: https://github.com/robertmarshii/pearl
- Preprint en Zenodo (DOI): https://doi.org/10.5281/zenodo.25696587
- Ollama: `ollama run robertmarshii/pearl:3b-q4`
