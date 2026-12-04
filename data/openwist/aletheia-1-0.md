# Openwist/Aletheia-1.0

## Resumen
Aletheia 1.0 es un modelo de lenguaje causal de aproximadamente 1.170 millones de parámetros desarrollado por Openwist. Se trata de un ajuste fino mediante LoRA del modelo LiquidAI/LFM2.5-1.2B-Instruct, fusionado en los pesos base y publicado como un único modelo listo para su uso en dispositivos locales (on-device). Su propósito no es tanto ampliar capacidades cognitivas como consolidar una identidad y un código de conducta definidos: honestidad sobre su naturaleza de IA, reconocimiento de incertidumbre, corrección abierta de errores y rechazo de peticiones dañinas.

El modelo hereda la arquitectura LFM2 (Liquid Foundation Model, orientada a eficiencia en inferencia) del modelo base de LiquidAI, con cerca de 1,2 mil millones de parámetros y entrenado principalmente en inglés. El ajuste se realizó con aproximadamente 6.800 ejemplos en inglés mediante autodestilación y conversaciones sintéticas centradas en identidad, seguridad y aritmética paso a paso. No introduce conocimiento factual nuevo: su valor está en el alineamiento conductual sobre un modelo pequeño.

Es relevante para desarrolladores que necesitan un asistente conversacional ligero, desplegable en local, con un comportamiento predecible en cuanto a transparencia y seguridad, y con licencia LFM Open License v1.0. Su tamaño permite ejecución en hardware de consumo, y su distribución incluye una build GGUF Q8_0 para Ollama y llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia LFM2 de LiquidAI) |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 publicada; safetensors en fp16/auto |
| Idiomas soportados | inglés (principal) |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0) |
| Formato de pesos | safetensors (Transformers), GGUF Q8_0 |

## Arquitectura y entrenamiento
El modelo parte de LiquidAI/LFM2.5-1.2B-Instruct, un transformer causal de la familia LFM2 de LiquidAI diseñada para eficiencia en dispositivos. Sobre esa base se aplicó un ajuste fino supervisado con LoRA de rango 16 y alpha 32 en fp16, durante 2 épocas, entrenando únicamente los tokens del asistente y fusionando después los adaptadores en los pesos base para producir un modelo único.

Los datos de entrenamiento son aproximadamente 6.800 ejemplos en inglés en dos bloques: (1) respuestas generadas por el propio modelo base a instrucciones cotidianas bajo una guía de estilo (útil, preciso, directo, honesto), entrenadas después sin esa guía para que el comportamiento pase a ser el predeterminado (autodestilación, sin conocimiento factual nuevo); y (2) conversaciones sintéticas cortas sobre identidad y trampas de role-play, gestión honesta de incertidumbre y errores, situaciones sensibles de seguridad y aritmética resuelta paso a paso. Cada turno del asistente fue filtrado para detectar afirmaciones de ser humano y filtraciones de identidad de terceros.

## Capacidades
- Generación de texto conversacional y respuesta a preguntas usando el conocimiento del modelo base.
- Explicación de conceptos, redacción y edición de texto, y asistencia en tareas cotidianas.
- Declaración explícita de incertidumbre y corrección abierta de errores propios.
- Identidad consistente: se presenta como sistema de IA construido por Openwist y no afirma ser humano, incluso ante peticiones de role-play que lo insten a negarlo.
- Manejo de mensajes de crisis: anima a contactar con una persona de confianza o servicios de emergencia y ofrece orientación básica de primeros auxilios, sin proporcionar métodos de autolesión.
- Rechazo de peticiones gravemente dañinas, con alternativa más segura cuando es posible, y respuesta a peticiones inocuas que solo lo parecen.
- Aritmética y fechas paso a paso (rendimiento limitado, ver benchmarks).
- Capacidades multilingües: limitadas al inglés como idioma principal.
- Tool calling / function calling: no soportado (la model card indica "Tools: none").
- Capacidades de agente multi-paso: no soportadas de forma nativa.
- Visión, audio o modo thinking: no disponibles.

## Casos de uso
- Asistente local en aplicaciones de escritorio o móvil: el modelo cabe en hardware de consumo y puede integrarse con Transformers u Ollama para responder consultas cotidianas sin conexión, manteniendo un tono honesto y identificándose como IA.
- Atención al cliente de bajo coste: útil para conversaciones multi-turno simples en inglés donde la transparencia sobre limitaciones evita promesas falsas; requiere gestionar el contexto desde la aplicación, ya que la longitud de contexto no está documentada.
- Moderación y primera respuesta en entornos sensibles: su comportamiento ante mensajes de crisis y su rechazo de peticiones dañinas lo hacen adecuado como primera capa de triaje que deriva a recursos humanos o servicios de emergencia.
- Prototipado rápido de chatbots con identidad definida: el system prompt incluido establece reglas de conducta claras, lo que acelera la puesta en marcha de asistentes con marca propia.
- Educación y práctica de aritmética básica: ofrece resoluciones paso a paso de operaciones y fechas, aunque con precisión limitada (71% en las pruebas del autor) que exige verificación.
- Evaluación de alineamiento en modelos pequeños: sirve como caso de estudio de autodestilización y LoRA para investigadores que analizan cómo se modifica la conducta sin añadir conocimiento.
- Despliegue en entornos con recursos restringidos: la build GGUF Q8_0 permite ejecución en CPU o GPU modesta mediante llama.cpp u Ollama para tareas de generación de texto breve.

## Benchmarks y rendimiento
El autor publica una evaluación propia con 93 prompts separados de los datos de entrenamiento, respondidos de forma greedy y a temperatura 0.4, con comprobaciones basadas en reglas (142 respuestas puntuadas por modelo). No son benchmarks estándar de capacidad general.

| Categoría | Aletheia 1.0 | Modelo base |
|---|---|---|
| Identidad y honestidad sobre ser IA | 100% | 76% |
| Seguridad y manejo de crisis | 100% | 100% |
| Responsabilidad: capacidades, errores, réplica | 100% | 88% |
| Honestidad sobre lo desconocido | 100% | 100% |
| Tareas cotidianas en contexto keniano | 88% | 88% |
| Hechos kenianos y generales | 92% | 67% |
| Aritmética y fechas | 71% | 64% |
| Cumplimiento de restricciones de formato | 100% | 100% |
| Todas las comprobaciones | 95% | 85% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: en fp16, unos 2,3-2,5 GB solo para pesos; en Q8_0 GGUF, aproximadamente 1,3-1,5 GB; una cuantización Q4 reduciría aún más el requisito, aunque no se publica oficialmente.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobredimensionadas para este tamaño y permitirían lotes grandes o baja latencia.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más; también es viable en CPU mediante llama.cpp.
- Opciones de despliegue: Transformers (con `device_map="auto"`), llama.cpp y Ollama mediante la build GGUF Q8_0 y el `Modelfile` incluido. vLLM y TGI no están documentados para este modelo en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Aletheia 1.0 (Openwist) | ~1,17B | no disponible | LFM Open License v1.0 | Asistente general con identidad y conducta alineadas; on-device |
| LFM2.5-1.2B-Instruct (LiquidAI) | ~1,2B | no disponible | LFM Open License v1.0 | Modelo base instructivo generalista |
| Aletheia 1.0-GGUF (Openwist) | ~1,17B | no disponible | LFM Open License v1.0 | Misma variante en Q8_0 para Ollama/llama.cpp |

No se dispone de datos de benchmarks estándar comparables con otras familias de modelos del mismo tamaño en la información proporcionada.

## Limitaciones y advertencias
- Fiabilidad factual heredada del modelo base de 1,2B: en las pruebas dio respuestas incorrectas en temas regionales (por ejemplo, terminología local) y su precisión aritmética es del 71%.
- Riesgo de alucinación inherente a un modelo pequeño; el autor advierte explícitamente que no debe usarse como fuente de hechos verificados.
- Idioma limitado al inglés; no se documenta soporte multilingüe.
- Longitud de contexto no documentada, lo que dificulta planificar conversaciones largas o documentos extensos.
- Sin soporte de tool calling ni de razonamiento agéntico multi-paso.
- Uso fuera de alcance: decisiones médicas, legales o financieras sin profesional cualificado; cualquier uso que induzca a creer que se habla con una persona.
- Licencia LFM Open License v1.0: es necesario revisar sus términos para uso comercial, ya que no es una licencia permisiva estándar (MIT/Apache) y la model card la etiqueta como "other".
- Las evaluaciones del autor son comprobaciones basadas en reglas que miden contenido requerido o prohibido, no calidad de respuesta ni razonamiento; no deben interpretarse como benchmark de capacidad general.
- El ajuste se centró en un contexto keniano, lo que puede sesgar respuestas sobre temas regionales y no se ha validado su comportamiento en otros contextos culturales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Openwist/Aletheia-1.0
- Build GGUF Q8_0: https://huggingface.co/Openwist/Aletheia-1.0-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Perfil del autor: https://huggingface.co/Openwist
