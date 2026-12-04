# tesnsorwizard82/mt_slm_ctx_compress-3b-120k

## Resumen

mt_slm_ctx_compress-3b-120k es un ajuste fino (fine-tune) del modelo ibm-granite/granite-4.0-h-micro, publicado por el usuario tesnsorwizard82 en Hugging Face. El modelo está especializado en una tarea muy concreta: recibir el contexto de una sesión larga de agente de programación (hasta 120.000 tokens) y producir un resumen comprimido en un formato de nueve encabezados exigido por el validador de una arena de evaluación. Se trata, por tanto, de un modelo de compresión de contexto orientado a agentes de código, no de un modelo conversacional generalista.

El modelo pertenece a la familia Granite 4.0 de IBM, concretamente a la variante "micro" con arquitectura híbrida Mamba/Transformer (granitemoehybrid). Cuenta con 3.191.396.096 parámetros totales (aproximadamente 3,2 mil millones) y un repositorio de 6,4 GB en formato safetensors y precisión bf16. El entrenamiento se realizó mediante LoRA en tres etapas con fusión posterior de los adaptadores.

Su relevancia es acotada pero específica: aborda el problema de la gestión de memoria en agentes de programación de largo recorrido, donde el contexto crece hasta desbordar la ventana del modelo principal. La licencia es propietaria y restringida (microtensor-submission), lo que limita su uso fuera del ecosistema de la subred Bittensor SN129 para la que fue creado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba/Transformer (granitemoehybrid), derivada de ibm-granite/granite-4.0-h-micro |
| Parametros totales | 3.191.396.096 (aproximadamente 3,2 B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 120.000 tokens (según la tarea declarada) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | other (microtensor-submission), enlace a términos en microtensor.cloud |
| Formato de pesos | safetensors |
| Modelo base | ibm-granite/granite-4.0-h-micro |
| Metodo de ajuste | LoRA rango 64→64→32 fusionado, bf16, tres etapas |
| Tamano del repositorio | 6,4 GB |
| Descargas | 19 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura granitemoehybrid del modelo base Granite 4.0 h-micro de IBM, que combina capas de estado espacio (tipo Mamba) con capas de atención Transformer. Sobre esa base se aplicó un ajuste fino mediante LoRA con una progresión de rangos 64→64→32, fusionando los adaptadores al final y manteniendo los pesos en bf16. El entrenamiento se estructuró en tres etapas con tasas de aprendizaje de 7e-5, 3.5e-5 y 1.2e-5 respectivamente, con decaimiento coseno por etapa, 220/140/95 pasos y semillas 37/53/61.

Los datos de entrenamiento provienen del split de entrenamiento del conjunto microtensor-io/ctx-compress-3b-120k, que combina sesiones reales y sintéticas. Se priorizaron sesiones con cadenas de llamadas a herramientas multi-turno, y las sesiones sintéticas se filtraron por una puntuación de calidad mínima de 0,80. No se documenta el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO; la model card solo describe el ajuste supervisado vía LoRA.

## Capacidades

- Compresión de contexto de sesiones de agente de programación de hasta 120.000 tokens en un resumen estructurado de nueve encabezados.
- Procesamiento de cadenas de llamadas a herramientas (tool-call chains) multi-turno, que constituyen el foco del entrenamiento.
- Generación de resúmenes estructurados siguiendo un formato fijo exigido por un validador externo.
- Manejo de contextos largos gracias a la ventana de 120.000 tokens declarada para la tarea.
- Capacidades generales de generación de texto y razonamiento heredadas del modelo base Granite 4.0, aunque no se documentan explícitamente en la model card.
- Soporte de tool calling: no disponible de forma explícita en la documentación, más allá del procesamiento de trazas de herramientas para resumirlas.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento extendido (thinking): no disponible.

## Casos de uso

- Compresión de memoria en agentes de programación: el modelo recibe el histórico completo de una sesión de agente (hasta 120k tokens) y devuelve un resumen en nueve encabezados que el agente principal puede reinyectar como memoria condensada, evitando desbordar su ventana de contexto.
- Pipeline de evaluación en la subred Bittensor SN129: se integra como el modelo de la tarea ctx_compress-3b-120k, produciendo las salidas que el validador de la arena puntúa según el formato exigido.
- Resumen de trazas de herramientas: al haber sido entrenado con sesiones que priorizan cadenas de llamadas a herramientas, es adecuado para condensar secuencias de invocaciones, resultados y decisiones intermedias en un informe legible.
- Destilación de sesiones para auditoría: permite generar resúmenes estructurados de sesiones largas de desarrollo asistido por IA para su revisión posterior por parte de equipos de ingeniería.
- Generación de contexto para recuperación posterior: los resúmenes de nueve encabezados pueden almacenarse como documentos indexables que alimenten sistemas de recuperación aumentada en agentes de código.
- Investigación sobre compresión de contexto en modelos pequeños: sirve como referencia de ajuste fino de un modelo de 3,2 B para una tarea de compresión estructurada, útil para comparar estrategias de LoRA en tres etapas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para los pesos, más memoria para el contexto y las activaciones; con 120.000 tokens de contexto la memoria de activaciones y caché puede crecer de forma significativa.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,2 GB para pesos; en 4 bits, alrededor de 1,6 GB, aunque no se documentan pesos cuantizados en el repositorio.
- GPU recomendadas: A100 (40/80 GB) o H100 para contextos completos de 120k tokens; RTX 4090 (24 GB) puede manejar el modelo en bf16 con contextos moderados, pero probablemente no la ventana completa de 120k sin técnicas de atención eficiente.
- Cabe en GPU de consumo: sí, en bf16 en GPUs con 8-12 GB o más para contextos cortos; en cuantización de 4 bits cabría en GPUs de 4-6 GB, aunque no se ofrecen pesos cuantizados oficiales.
- Opciones de despliegue: transformers (según el ejemplo de la model card); compatibilidad con vLLM, llama.cpp o TGI no está documentada y requeriría conversión a los formatos correspondientes (GGUF, etc.).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3,2 B | 120k | Compresión de contexto de agentes de código | other (microtensor-submission) | Hugging Face, 19 descargas |
| ibm-granite/granite-4.0-h-micro (base) | aproximadamente 3 B | no disponible | Propósito general | Apache 2.0 (según el modelo base de IBM) | Hugging Face, ampliamente distribuido |
| Modelos de compresión de contexto de propósito general | no disponible | no disponible | Resumen genérico | variable | no disponible |

La comparación con alternativas específicas de compresión de contexto no está disponible en la información proporcionada. El único punto de referencia claro es el modelo base, del que este fine-tune hereda arquitectura y tamaño pero al que especializa en una tarea concreta con una licencia más restrictiva.

## Limitaciones y advertencias

- Licencia propietaria y restringida (microtensor-submission, con enlace a los términos de microtensor.cloud): el uso comercial fuera de los términos indicados no está permitido; es imprescindible revisar el enlace de licencia antes de cualquier despliegue.
- Especialización extrema: el modelo está ajustado para una única tarea (resumen de contexto de agente en formato de nueve encabezados); su rendimiento en tareas generales de conversación, código o razonamiento no está documentado y probablemente sea inferior al del modelo base.
- Idiomas soportados no documentados: no hay garantía de calidad en castellano ni en idiomas distintos del inglés, que es el idioma implícito de las sesiones de programación del dataset.
- Riesgo de alucinación: al ser un modelo de resumen generativo, puede introducir detalles inexistentes en el resumen de la sesión; en un contexto de agente esto puede propagar información errónea a la memoria del agente principal.
- Ventana de 120k tokens declarada para la tarea, pero sin datos publicados sobre degradación del rendimiento en los extremos de la ventana ni sobre la calidad del resumen en función de la longitud de entrada.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas, lo que dificulta la evaluación objetiva.
- Comunidad mínima (19 descargas, 0 likes) y fecha de creación reciente (diciembre de 2026): no hay validación independiente del modelo.
- Pesos solo en safetensors bf16: no se ofrecen versiones cuantizadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware modesto.
- El formato de salida de nueve encabezados es específico del validador de la arena; fuera de ese contexto, el modelo puede no producir salidas útiles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tesnsorwizard82/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Repositorio de la subred: https://github.com/microtensor-io/microtensor-subnet
- Términos de licencia: https://www.microtensor.cloud/terms
