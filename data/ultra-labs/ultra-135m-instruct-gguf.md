# ultra-labs/Ultra-135M-Instruct-GGUF

## Resumen

Ultra-135M-Instruct-GGUF es una distribución de cuantizaciones GGUF del modelo SmolLM2-135M-Instruct, publicado por el usuario ultra-labs. No se trata de un modelo entrenado desde cero, sino de una conversión de los pesos originales de HuggingFaceTB a formatos optimizados para inferencia en CPU y dispositivos de borde mediante llama.cpp, Ollama y LM Studio. El modelo base es un transformer decoder-only de 134.515.008 parámetros (aproximadamente 135 millones), diseñado por Hugging Face para tareas conversacionales ligeras.

La relevancia de esta ficha radica en que empaqueta un modelo instructivo de muy bajo coste computacional en tres cuantizaciones concretas: Q4_K_M (~100 MB), Q8_0 (~140 MB) y F16 (~260 MB). Esto permite ejecutar un modelo de chat en hardware muy limitado, desde Raspberry Pi hasta móviles o navegadores, sin necesidad de GPU. El repositorio ocupa 0,5 GB y acumula 56 likes, aunque no registra descargas en el momento de la consulta.

No se dispone de información sobre la licencia, los idiomas soportados ni la pipeline declarada en los metadatos de Hugging Face. La model card es mínima y se limita a describir los tres ficheros GGUF y sus tamaños. Cualquier dato adicional sobre entrenamiento, benchmarks o composición del dataset debe consultarse en la model card del modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M, Q8_0, F16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM2-135M-Instruct, un transformer decoder-only de 135 millones de parámetros. Esta distribución GGUF no aporta información propia sobre el entrenamiento: no se detalla el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. Todos esos datos corresponden al modelo base y deben consultarse en su model card original de HuggingFaceTB.

La innovación técnica de este repositorio es exclusivamente de empaquetado: ofrece tres niveles de cuantización GGUF listos para llama.cpp, Ollama y LM Studio. Q4_K_M prioriza velocidad y huella mínima (~100 MB), Q8_0 ofrece una precisión de 8 bits casi sin pérdida (~140 MB) y F16 mantiene la referencia en media precisión (~260 MB). No se documentan técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del ajuste instructivo del modelo base.
- Respuesta a instrucciones y preguntas de conocimiento general dentro de las limitaciones de un modelo de 135M.
- Ejecución en CPU y dispositivos de borde gracias a las cuantizaciones GGUF.
- Compatibilidad con llama.cpp, Ollama y LM Studio.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Asistentes conversacionales en dispositivos de borde: el modelo cabe en ~100 MB con Q4_K_M, por lo que puede desplegarse en una Raspberry Pi o un móvil para respuestas de chat simples sin conexión a la nube.
- Prototipado rápido de aplicaciones de chat: permite validar pipelines de conversación con Ollama o LM Studio antes de migrar a modelos mayores, reduciendo el coste de iteración.
- Generación de texto de relleno y plantillas: útil para producir respuestas cortas, resúmenes breves o variaciones de texto en herramientas internas donde la latencia importa más que la calidad.
- Filtrado y clasificación ligera de texto: puede emplearse como primer clasificador o etiquetador en pipelines donde un modelo grande sería sobredimensionado.
- Educación y demos de IA: sirve para explicar el funcionamiento de un LLM instructivo en talleres o clases sin necesidad de GPU.
- Pruebas de integración con llama.cpp y LM Studio: el repositorio ofrece tres cuantizaciones para comparar precisión y velocidad en el mismo hardware.
- Aplicaciones embebidas con recursos restringidos: el formato F16 (~260 MB) permite mantener una referencia de media precisión en entornos con memoria limitada pero suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la mayoría de despliegues, ya que las cuantizaciones GGUF están pensadas para CPU. En GPU, Q4_K_M requiere menos de 1 GB, Q8_0 alrededor de 1 GB y F16 en torno a 1,5 GB contando overhead.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM puede ejecutar las tres cuantizaciones; no se requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier RTX, GTX o iGPU moderna con memoria suficiente; también en dispositivos sin GPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio. No se documenta soporte para vLLM ni TGI en la información proporcionada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Ultra-135M-Instruct-GGUF | 134.515.008 | No disponible | No disponible | GGUF (Q4_K_M, Q8_0, F16) | Hugging Face |
| SmolLM2-135M-Instruct | 135M (aprox.) | No disponible en esta ficha | No disponible en esta ficha | Safetensors | Hugging Face |
| Alternativas de ~135M | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos verificados de otras alternativas de la misma categoría en la información proporcionada. Cualquier comparación con modelos como Qwen2.5-0.5B o TinyLlama requeriría consultar sus fichas oficiales.

## Limitaciones y advertencias

- Modelo de 135M parámetros: la calidad de razonamiento, conocimiento factual y coherencia en conversaciones largas es limitada en comparación con modelos de miles de millones de parámetros.
- Riesgo elevado de alucinación en preguntas factuales, especialmente en dominios especializados.
- No se dispone de información sobre sesgos conocidos; se recomienda evaluar el modelo base antes de usarlo en producción.
- Licencia no disponible: no puede confirmarse si el uso comercial está permitido. Es imprescindible verificar la licencia del modelo base SmolLM2-135M-Instruct antes de desplegarlo.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento aceptable fuera del inglés sin evaluación previa.
- Longitud de contexto no disponible en esta ficha: debe consultarse en la model card del modelo base.
- Las cuantizaciones Q4_K_M y Q8_0 introducen pérdida de precisión respecto a F16; para tareas sensibles conviene validar con F16.
- Repositorio con 0 descargas registradas: no hay evidencia de uso en producción ni de validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ultra-labs/Ultra-135M-Instruct-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com/
- LM Studio: https://lmstudio.ai/
