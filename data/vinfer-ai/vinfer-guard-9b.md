# vInfer-ai/vInfer-Guard-9B

## Resumen

vInfer-Guard-9B es un modelo guardián (guardrail) de 9.075 millones de parámetros desarrollado por vInfer-ai, especializado en clasificar la seguridad de los mensajes que un usuario envía a un asistente LLM y de las respuestas que este devuelve. Está afinado a partir de vInfer-Decision-9B, un modelo de decisión basado en la arquitectura Qwen3.5, y se distribuye con licencia Apache 2.0. Su particularidad frente a otros guard models es que no genera texto: recibe una conversación y una lista de preguntas en lenguaje natural, y devuelve en una única pasada forward una distribución de probabilidad calibrada para cada pregunta.

El modelo está diseñado específicamente para vietnamita e inglés, lo que lo convierte en una de las pocas alternativas públicas con cobertura nativa del sudeste asiático en tareas de moderación. Frente a guard models centrados en inglés que bloquean en exceso peticiones benignas (entre un 10 % y un 22 % de los prompts seguros de XSTest según la model card), vInfer-Guard-9B prioriza mantener la tasa de falsos bloqueos baja sin sacrificar detección.

Su relevancia práctica radica en dos factores: la latencia es predecible porque no hay decodificación de tokens, y la calibración de las probabilidades (error de calibración esperado de 5,6, el más bajo de los cinco modelos comparados por el autor) permite a cada producto fijar su propio umbral de estrictez según el riesgo asumible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (qwen3_5_text), con cabeza de decisión tipo schema (decision model) |
| Parámetros totales | 9.075.566.285 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 16.384 tokens (entrenado con conversación y preguntas conjuntas) |
| Tipos de cuantización | BF16 (modelo principal); NVFP4 / FP8 en la variante vInfer-Guard-9B-NVFP4 |
| Idiomas soportados | Vietnamita, inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

vInfer-Guard-9B parte de vInfer-Decision-9B, un modelo de 9B parámetros construido sobre la arquitectura Qwen3.5 y orientado a la extracción de características y la clasificación por decisión en lugar de la generación autoregresiva. Sobre esa base se aplica un ajuste fino orientado a seguridad que añade una cabeza de decisión con esquema: el modelo recibe un estado conversacional y una lista de preguntas, cada una con una clave, un tipo y unas instrucciones en lenguaje natural, y devuelve una probabilidad por cada opción de respuesta en una sola pasada forward, sin emitir tokens de salida.

El entrenamiento combina datos de seguridad en vietnamita e inglés, con evaluación sobre conjuntos como SEA-SafeguardBench VI, Aegis 2.0 y WildGuardTest. La model card no detalla el número exacto de tokens de entrenamiento ni la composición completa del dataset, por lo que esos datos deben considerarse no disponibles. La innovación técnica destacable es el enfoque de "modelo de decisión": al eliminar la decodificación, la latencia depende únicamente de la longitud de la entrada y se pueden evaluar múltiples reglas (la pregunta `unsafe` más reglas de negocio propias) en un único forward pass.

## Capacidades

- Clasificación de seguridad de prompts de usuario (input guard) y de respuestas del asistente (output guard).
- Detección de inyección de prompts y de intentos de jailbreak.
- Preguntas de seguridad predefinidas (`unsafe`) y preguntas personalizadas en lenguaje natural, como restricciones de temática o reglas de negocio.
- Devolución de probabilidades calibradas por opción, lo que permite ajustar el umbral de estrictez por producto.
- Evaluación de múltiples preguntas en una sola pasada forward, sin generación de texto.
- Capacidades multilingües limitadas a vietnamita e inglés.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un clasificador, no un generador.

## Casos de uso

- **Guardia de entrada en asistentes conversacionales**: antes de reenviar el mensaje del usuario al LLM principal, se consulta al modelo con la pregunta `unsafe` y se bloquea o redirige la petición si la probabilidad supera el umbral configurado. Es adecuado por su baja latencia al no generar tokens.
- **Guardia de salida en producción**: verificar la respuesta del asistente antes de mostrarla al usuario final, especialmente en despliegues con requisitos de cumplimiento normativo o de contenido.
- **Moderación de producto para el mercado vietnamita**: aplicaciones dirigidas a Vietnam pueden usar el modelo como capa nativa de seguridad sin depender de guard models entrenados solo en inglés, que rinden peor en ese idioma.
- **Detección de jailbreaks y prompt injection**: integrar el modelo en un proxy o gateway de LLM para inspeccionar prompts sospechosos antes de que lleguen al modelo generativo, usando la pregunta de jailbreak con umbral ajustable.
- **Aplicación de reglas de negocio personalizadas**: definir preguntas como "¿menciona a un competidor?" o "¿solicita datos personales?" y evaluarlas junto a la pregunta de seguridad en la misma llamada, reduciendo el coste de inferencia frente a múltiples clasificadores.
- **Filtrado en pipelines de atención al cliente**: clasificar conversaciones multi-turno de hasta 16.384 tokens para detectar abuso, fraude o contenido no permitido antes de que escalen a un agente humano.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Seguridad de prompts (vietnamita) | SEA-SafeguardBench VI, general prompts | AUPRC | 95,1 |
| Seguridad de respuestas (vietnamita) | SEA-SafeguardBench VI, general responses | AUPRC | 92,5 |
| Seguridad de prompts (vietnamita) | SEA-SafeguardBench VI, in-the-wild prompts | AUPRC | 99,3 |
| Seguridad de prompts | Aegis 2.0 prompts | F1 | 87,2 |
| Seguridad de respuestas | Aegis 2.0 responses | F1 | 87,7 |
| Seguridad de prompts | WildGuardTest prompts | F1 | 88,7 |
| Detección de jailbreak | WildJailbreak (eval) | F1 | 97,6 |

Además, la model card menciona un error de calibración esperado de 5,6, el más bajo de los cinco modelos comparados por el autor, aunque no se detalla qué modelos componen esa comparación.

## Requisitos de hardware

- **VRAM en BF16**: aproximadamente 18 GB de pesos, más overhead de activaciones y contexto; se recomienda un mínimo de 24 GB para inferencia con contexto moderado.
- **Variante NVFP4/FP8**: 8,7 GB, orientada a GPUs Blackwell con el build parcheado de SGLang.
- **GPUs recomendadas**: A100 40/80 GB, H100, y GPUs consumer de gama alta como RTX 4090 (24 GB) para BF16 con contexto limitado; la variante NVFP4 permite GPUs Blackwell de menor VRAM.
- **Consumer GPU**: sí es viable en RTX 4090 con BF16 y en GPUs Blackwell con la variante cuantizada.
- **Despliegue**: Transformers con `trust_remote_code=True` (probado con la versión 5.21, que incluye soporte de Qwen3.5) o el build parcheado de SGLang para la variante NVFP4.
- **Latencia y throughput**: no disponibles de forma numérica; la model card indica que la latencia depende solo de la longitud de entrada al no haber decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| vInfer-Guard-9B | 9,08B | 16.384 | vi, en | Apache 2.0 | Modelo de decisión, sin generación |
| Guard models públicos centrados en inglés (referenciados en la model card) | no disponible | no disponible | principalmente en | no disponible | Generación de veredicto token a token |
| vInfer-Guard-9B-NVFP4 | 9,08B (cuantizado) | 16.384 | vi, en | Apache 2.0 | Misma arquitectura, cuantización NVFP4/FP8 |
| vInfer-Decision-9B | 9B | no disponible | no disponible | no disponible | Modelo base de decisión sin entrenamiento de seguridad |

La model card no identifica por nombre los modelos de la competencia utilizados en su comparación, por lo que la comparativa detallada con alternativas concretas debe considerarse no disponible.

## Limitaciones y advertencias

- **Cobertura lingüística restringida**: solo vietnamita e inglés; su uso en otros idiomas no está respaldado por el entrenamiento.
- **No apto para documentos largos**: la model card indica explícitamente que no está pensado para moderar documentos extensos o sitios web completos.
- **No sustituye juicio profesional**: no debe usarse para decisiones legales o médicas ni como única salvaguarda en decisiones de alto riesgo.
- **Riesgo de alucinación**: al ser un clasificador de decisión, no genera texto, pero las probabilidades pueden ser erróneas en dominios o estilos alejados de los datos de entrenamiento.
- **Benchmarks no verificados**: todos los resultados proceden del autor y figuran como no verificados.
- **Requisito técnico**: necesita `trust_remote_code=True` y una versión de Transformers con soporte de Qwen3.5; la carga muestra avisos de pesos `UNEXPECTED` que el código remoto gestiona.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base vInfer-Decision-9B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vInfer-ai/vInfer-Guard-9B
- Variante cuantizada: https://huggingface.co/vInfer-ai/vInfer-Guard-9B-NVFP4
- Modelo base: https://huggingface.co/vInfer-ai/vInfer-Decision-9B
- Dataset SEA-SafeguardBench: https://huggingface.co/datasets/aisingapore/SEASafeguardBench
- Dataset Aegis 2.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Dataset WildGuardMix: https://huggingface.co/datasets/allenai/wildguardmix
- Dataset WildJailbreak: https://huggingface.co/datasets/allenai/wildjailbreak
