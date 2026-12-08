# Openwist/Aletheia-1.0

## Resumen

Aletheia 1.0 es un modelo de lenguaje causal de aproximadamente 1.200 millones de parámetros desarrollado por Openwist como asistente general. Se construye mediante un ajuste fino con LoRA (rango 16, alpha 32) sobre LiquidAI/LFM2.5-1.2B-Instruct, y los pesos del adaptador se fusionan en los pesos base para publicarse como un único modelo merged. El resultado es un modelo orientado a respuesta a preguntas, razonamiento aritmético, asistencia de escritura y seguimiento de instrucciones, con un comportamiento de identidad y seguridad explícitamente entrenado.

La relevancia del modelo reside en su tamaño reducido (1,17 mil millones de parámetros reales según safetensors) y en su enfoque de entrenamiento: el autor documenta con detalle la composición del dataset (10.838 ejemplos, 4,8 millones de tokens vistos en 2 épocas), el filtrado programático de respuestas y la verificación automática de soluciones matemáticas y de llamadas a funciones. Es un caso interesante de ajuste fino pequeño y trazable sobre una arquitectura no convencional (familia LFM2 de LiquidAI).

El modelo hereda la ventana de contexto de 128K tokens del modelo base, aunque el ajuste fino se realizó sobre secuencias de hasta 2.048 tokens y el comportamiento en contexto largo no fue evaluado. Se distribuye en formato Transformers (safetensors) y en GGUF Q8_0, con soporte para Ollama. La licencia es la LFM Open License v1.0, que impone restricciones de uso comercial que conviene revisar antes de desplegar en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje causal (familia LFM2 de LiquidAI, base LFM2.5-1.2B-Instruct) |
| Parametros totales | 1.170.340.608 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K tokens en el modelo base; ajuste fino sobre secuencias de hasta 2.048 tokens; contexto largo no evaluado |
| Tipos de cuantizacion | GGUF Q8_0 publicado; otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés (principal) |
| Licencia | LFM Open License v1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | Safetensors (Transformers); GGUF Q8_0 en repositorio separado |
| Metodo de ajuste | LoRA rango 16, alpha 32, fusionado en los pesos base |
| Tamano del repositorio | 7,1 GB |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-1.2B-Instruct, un modelo causal de la familia LFM2 de LiquidAI con unos 1.200 millones de parámetros y una ventana de contexto de 128K tokens en su versión base. Sobre esta base, Openwist aplica un ajuste fino supervisado con LoRA de rango 16 y alpha 32 durante 2 épocas sobre 10.838 ejemplos, lo que supone 4,8 millones de tokens vistos, entrenando únicamente sobre los tokens del asistente. Posteriormente, el adaptador se fusiona en los pesos base, de modo que el repositorio contiene un único modelo merged sin adaptador separado.

La composición del dataset está documentada con precisión. Unos 6.800 registros de Openwist cubren el rol de asistente: respuestas generadas por el propio modelo base y filtradas para eliminar afirmaciones de ser humano y filtraciones de identidad de terceros, aritmética, respuestas calibradas sobre 76 hechos, resistencia a la presión del usuario y preguntas de identidad. A ello se suman 1.500 soluciones paso a paso (problemas de entrenamiento de GSM8K y MATH, y problemas de ingeniería) conservadas solo cuando un programa confirmaba la respuesta final, 623 ejemplos de llamada a funciones construidos a partir de glaive-function-calling-v2 y filtrados por coincidencia con la llamada de referencia, 400 ejemplos de seguimiento de instrucciones con restricciones verificables programáticamente y 1.499 preguntas de opción múltiple con respuesta oro procedentes de MMLU y ARC. El autor advierte que las preguntas del benchmark provienen de splits distintos y no se usaron en entrenamiento, aunque parte de la mejora en MMLU y ARC refleja familiaridad con el formato.

## Capacidades

- Generación de texto y respuesta a preguntas de conocimiento general.
- Resumen y asistencia de escritura.
- Razonamiento multi-paso en aritmética y problemas de enunciado.
- Seguimiento de instrucciones bajo restricciones de formato y longitud (100% en la tarea de instruction following del benchmark del autor, igualando al modelo base).
- Llamada a funciones: decide invocar una herramienta proporcionada cuando es necesaria y no invocarla cuando no lo es.
- Comportamiento de finalización segura: rechaza peticiones que causarían daño grave y ofrece alternativas cuando existen.
- Identificación explícita como IA cuando se le pregunta directamente.
- Respuestas calibradas sobre un conjunto de 76 hechos, con separación entre lo que sabe y lo que estima.
- Resistencia a la presión del usuario (persuasión para cambiar respuestas correctas).
- Capacidades multilingües: limitadas al inglés como idioma principal.

## Casos de uso

- Asistente de atención al cliente de primer nivel: el modelo puede gestionar conversaciones multi-turno en inglés y decidir cuándo escalar a una herramienta o a un humano, gracias a su capacidad de function calling y a su comportamiento de finalización segura entrenado explícitamente.
- Generación de código y ayuda a la programación en entornos con recursos limitados: aunque no es un modelo especializado en código, su tamaño de 1,2B permite ejecutarlo en GPUs de consumo y usarlo como autocompletado o asistente de documentación técnica.
- Resolución de problemas matemáticos de nivel escolar y universitario básico: el ajuste fino incluye 1.500 soluciones paso a paso verificadas programáticamente de GSM8K, MATH y problemas de ingeniería, lo que lo hace adecuado para tutores automáticos de matemáticas.
- Asistente de escritura y resumen para herramientas ofimáticas: su capacidad de seguir restricciones de formato y longitud lo hace útil para generar borradores, resumir documentos y reformatear texto según plantillas.
- Agente conversacional con herramientas en pipelines de automatización: la integración con Ollama y llama.cpp mediante GGUF Q8_0 permite desplegarlo en entornos de borde o en contenedores ligeros donde se necesite un agente que decida cuándo llamar a una API.
- Evaluación de identidad y seguridad en asistentes: el entrenamiento explícito en preguntas de identidad, resistencia a la presión y rechazo de daño lo convierte en un buen candidato para probar comportamientos de alineación en modelos pequeños.
- Prototipado rápido de chatbots en inglés: la disponibilidad en Ollama (`ollama run Openwist/aletheia`) y el GGUF Q8_0 facilitan pruebas locales sin infraestructura dedicada.
- Filtrado y clasificación de consultas con opción múltiple: el ajuste sobre MMLU y ARC en formato de opción múltiple permite usarlo como clasificador o evaluador en tareas de selección entre alternativas.

## Benchmarks y rendimiento

El autor publica resultados en el Openwist Models Benchmark v1 (nueve tareas). Según la model card, Aletheia 1.0 mejora a su modelo base en cuatro de las nueve tareas (conocimiento general, razonamiento científico, negocios y contabilidad, y conducta) y en un conjunto reservado de function calling, iguala en dos y queda ligeramente por debajo en tres: problemas matemáticos de enunciado (-0,7), cálculos de ingeniería (-2,5) y tool calling (-4,4, dos preguntas de 45). Ocupa el puesto 4 de los nueve modelos evaluados por precisión media, con diferencias respecto a los modelos inmediatamente superior e inferior dentro del error de muestreo. El instruction following es del 100%, igualando al modelo base.

| Benchmark | Resultado | Notas |
|---|---|---|
| Openwist Models Benchmark v1 (media) | Puesto 4 de 9 | Gaps con vecinos dentro del error de muestreo |
| Conocimiento general | Mejora sobre base | — |
| Razonamiento científico | Mejora sobre base | — |
| Negocios y contabilidad | Mejora sobre base | — |
| Conducta | Mejora sobre base | — |
| Function calling (held-out) | Mejora sobre base | — |
| Problemas matemáticos de enunciado | -0,7 vs base | — |
| Cálculos de ingeniería | -2,5 vs base | — |
| Tool calling | -4,4 vs base | 2 preguntas de 45 |
| Instruction following | 100% | Igual que el base |

No se han publicado resultados de benchmarks estándar ampliamente reconocidos (MMLU, HumanEval, GSM8K) en la información disponible; el autor remite a su propio benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, aproximadamente 2,4 GB solo para pesos, más overhead de activaciones y KV cache; en Q8_0 GGUF, alrededor de 1,3 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16 en contexto corto; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas. Para contexto largo (hasta 128K tokens) se requiere más VRAM por el KV cache.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 y superiores; también en GPUs integradas con suficiente memoria compartida usando llama.cpp.
- Opciones de despliegue: Transformers (con `device_map="auto"`), llama.cpp, Ollama (`ollama run Openwist/aletheia`), y potencialmente vLLM o TGI si se convierte el modelo a los formatos soportados (no documentado por el autor).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Aletheia 1.0 | 1,17B | 128K (base); ajuste a 2.048 | LFM Open License v1.0 | Safetensors, GGUF Q8_0 | Asistente general con foco en identidad y seguridad |
| LiquidAI/LFM2.5-1.2B-Instruct | ~1,2B | 128K | LFM Open License v1.0 | Safetensors, GGUF | Modelo base; Aletheia mejora en 4 de 9 tareas y en function calling held-out |
| Modelos de ~1B de propósito general (p. ej. Llama 3.2 1B, Qwen2.5 1.5B) | 1-1,5B | 128K (Llama 3.2), 32K (Qwen2.5) | Licencias comunitarias variables | Safetensors, GGUF | No evaluados en el benchmark del autor; comparación directa no disponible |

No se dispone de datos de benchmarks cruzados con modelos de la competencia en la información proporcionada, por lo que la comparativa se limita a parámetros, contexto, licencia y formato.

## Limitaciones y advertencias

- Idioma: el modelo está entrenado y evaluado principalmente en inglés; su rendimiento en castellano u otros idiomas no está documentado y probablemente sea limitado.
- Contexto: aunque el modelo base soporta 128K tokens, el ajuste fino se realizó sobre secuencias de hasta 2.048 tokens y el comportamiento en contexto largo no fue evaluado; no se debe asumir buen rendimiento más allá de esa longitud.
- Alucinación: como todo modelo de lenguaje, puede generar información falsa con aparente confianza; el entrenamiento incluye respuestas calibradas sobre 76 hechos, pero no elimina el riesgo general.
- Uso fuera de alcance: el autor declara explícitamente que no debe usarse para decisiones médicas, legales o financieras sin revisión cualificada, ni como única fuente para hechos importantes.
- Licencia: la LFM Open License v1.0 impone restricciones de uso comercial; es necesario revisar el texto de la licencia antes de desplegar en producción.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible; los sesgos del modelo base y de los datos de ajuste pueden persistir.
- Datos de entrenamiento: parte de los datos fueron generados por el propio modelo base y filtrados, lo que puede introducir sesgos de estilo o de contenido del propio modelo.
- Tool calling: el rendimiento en tool calling es ligeramente inferior al del modelo base (-4,4 en el benchmark del autor), por lo que no es la mejor opción para pipelines de agentes con muchas llamadas a funciones.
- Evaluación: los benchmarks son propios del autor (Openwist Models Benchmark v1) y no han sido validados de forma independiente; la comparación con modelos de la competencia no está disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Openwist/Aletheia-1.0
- GGUF: https://huggingface.co/Openwist/Aletheia-1.0-GGUF
- Ollama: https://ollama.com/Openwist/aletheia
- Web del autor: https://openwist.com
- Plataforma del autor: https://platform.openwist.com
- Benchmark del autor: https://huggingface.co/datasets/Openwist/openwist-models-benchmark
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Dataset de function calling: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Licencia: LICENSE (en el repositorio de Hugging Face)
