# TheFast193/Qwen3.5-4B-YouxAI-WebGPU

## Resumen

Qwen3.5-4B-YouxAI-WebGPU es una conversión no oficial del modelo de texto Qwen/Qwen3.5-4B, publicada por el usuario TheFast193, destinada a ejecutarse en el motor de inferencia en navegador YouxAI WebGPU. El modelo conserva la arquitectura original de Qwen3.5 (transformer híbrido con capas Gated DeltaNet y atención clásica) pero se redistribuye con pesos cuantizados a 4 bits y un vocabulario recortado a 140.189 tokens, además de una cabeza de predicción multi-token (MTP) separada que actúa como borrador especulativo.

La relevancia de esta ficha reside en que ejemplifica el ecosistema emergente de despliegue de LLM directamente en el navegador mediante WebGPU, sin servidor intermedio. El autor declara explícitamente que se trata de una conversión no afiliada a Qwen ni a YouxAI Labs, pensada para pruebas, y el repositorio no registra descargas ni interacciones en el momento de la consulta. El dato de parámetros en safetensors (654.422.352) corresponde a los tensores efectivamente almacenados tras el recorte de vocabulario y la cuantización, no al total nominal del modelo base.

La licencia declarada es Apache 2.0, heredada del modelo base. No hay información publicada sobre idiomas soportados, pipeline de la tarea ni resultados de evaluación en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5 con capas Gated DeltaNet; incluye cabeza MTP para decodificación especulativa |
| Parametros totales | 654.422.352 (tensores en safetensors, tras cuantización y recorte de vocabulario); total nominal del modelo base no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits con una escala f16 por cada 32 pesos (redondeo al más cercano); cabeza MTP también en 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors` y `mtp-q4-hot16k.safetensors`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura transformer híbrida que combina capas Gated DeltaNet (atención lineal con estado recurrente) con capas de atención clásica. La conversión de TheFast193 no reentrena el modelo: transforma los pesos originales a un formato optimizado para el motor YouxAI WebGPU. En concreto, los pesos se almacenan en 4 bits con una escala f16 compartida por cada bloque de 32 pesos, aplicando redondeo al más cercano. El vocabulario se recorta a 140.189 tokens, el mismo tamaño que la build de Qwen3.5-2B de YouxAI, lo que reduce el tamaño del embedding y de la cabeza de salida.

Una modificación estructural destacable afecta a las capas Gated DeltaNet: cada cabeza de query/key se almacena duplicada para que las capas presenten 32 cabezas de key alineadas con sus 32 cabezas de value, coincidiendo con el valor `linear_num_key_heads: 32` de `config.json`. El autor describe esta duplicación como sin pérdida (lossless). Además, se incluye una cabeza de predicción multi-token (MTP) en el mismo formato de 4 bits, con un ranking de 16K tokens "hot" de YouxAI, que se usa como borrador especulativo para acelerar la decodificación. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto: el autor indica que la conversión es "text only", por lo que no se incluyen capacidades de visión.
- Razonamiento y matemáticas: heredadas del modelo base Qwen3.5-4B; no hay evaluación publicada en esta conversión.
- Generación de código: presumiblemente soportada por el modelo base, aunque no verificada en esta build.
- Decodificación especulativa: la cabeza MTP incluida actúa como drafter para acelerar la inferencia en el motor YouxAI WebGPU.
- Ejecución en navegador: diseñada para el motor YouxAI WebGPU, lo que permite inferencia local en el cliente sin backend.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en navegador para asistentes de texto: el modelo se ejecuta en el motor YouxAI WebGPU dentro del cliente, lo que permite ofrecer un asistente conversacional sin enviar datos a un servidor, adecuado para aplicaciones de privacidad estricta.
- Demos interactivas de LLM sin backend: al no requerir infraestructura de GPU en servidor, sirve para prototipos y demostraciones públicas donde el coste de despliegue debe ser mínimo.
- Procesamiento de texto en el borde (edge computing): útil en entornos con conectividad limitada o donde la latencia de red es crítica, ya que la inferencia ocurre en el dispositivo del usuario.
- Evaluación de decodificación especulativa: la inclusión de la cabeza MTP como drafter permite medir en producción la ganancia de throughput de la decodificación especulativa frente a la generación autoregresiva estándar.
- Pruebas de cuantización de 4 bits en WebGPU: sirve como banco de pruebas para validar la calidad de la cuantización por bloques de 32 pesos con escala f16 en hardware de consumo.
- Integración en aplicaciones web de escritura o resumen: el modelo puede incorporarse en editores o herramientas de documentación en el navegador para tareas de generación y reescritura de texto, siempre que el contexto requerido quepa en la ventana no especificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 2,4 GB, por lo que la inferencia en 4 bits requiere del orden de 2 a 3 GB de memoria de GPU, aunque la cifra exacta no está publicada.
- GPU recomendadas: no disponible; al ejecutarse vía WebGPU, depende del soporte del navegador y del adaptador gráfico del usuario.
- GPU de consumo: por tamaño, es plausible que quepa en GPUs integradas y dedicadas de gama media con WebGPU, pero no hay confirmación oficial.
- Opciones de despliegue: motor YouxAI WebGPU (https://github.com/Ar5en1c/youxai-webgpu); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-YouxAI-WebGPU | 654.422.352 (tensores en safetensors) | no disponible | Apache 2.0 | safetensors 4 bits | Hugging Face, conversión no oficial |
| Qwen/Qwen3.5-4B (base) | no disponible | no disponible | Apache 2.0 | safetensors | Hugging Face, oficial |
| Build Qwen3.5-2B de YouxAI | no disponible | no disponible | no disponible | safetensors 4 bits | Referenciada en la model card |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: el autor declara que no está afiliada a Qwen ni a YouxAI Labs y que es para pruebas, sin garantías de calidad.
- Sin validación publicada: no hay benchmarks ni métricas de calidad que confirmen que la cuantización de 4 bits y el recorte de vocabulario preservan el rendimiento del modelo base.
- Recorte de vocabulario: el vocabulario se limita a 140.189 tokens, lo que puede degradar la generación en idiomas o dominios que dependan de tokens fuera de ese conjunto.
- Solo texto: no incluye capacidades multimodales.
- Dependencia del motor: requiere el motor YouxAI WebGPU y un navegador con soporte WebGPU; no es portable a otros runtimes sin reconversión.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas para esta build.
- Sesgos: no documentados en la información disponible.
- Uso comercial: la licencia Apache 2.0 lo permite, pero al ser una conversión no oficial conviene verificar la licencia y las condiciones del modelo base antes de un despliegue en producción.
- Idiomas y contexto: no disponibles, lo que impide garantizar su idoneidad para casos multilingües o de contexto largo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheFast193/Qwen3.5-4B-YouxAI-WebGPU
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Motor YouxAI WebGPU: https://github.com/Ar5en1c/youxai-webgpu
- Scripts de conversión: `tools/qwen35-4b-youxai/` en el repositorio Centrepoint ILP Playbook (no se proporciona URL directa)
