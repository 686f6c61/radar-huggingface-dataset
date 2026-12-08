# SlayerLab/Slayer1B-1.10-Instruct-08.12

## Resumen

Slayer1B-1.10-Instruct-08.12 es un modelo de lenguaje de 1.073.912.851 parámetros (aproximadamente 1,07B) especializado en instrucciones y en el uso de herramientas (tool calling), desarrollado por SlayerLab. Es un ajuste fino del modelo base SlayerLab/Slayer1B-1.10-Base-08.12 y está diseñado para sesiones agénticas locales y rápidas de múltiples turnos (ejecución de Python, consultas a APIs en vivo, búsqueda web) y para conversación cotidiana en polaco e inglés sobre GPUs de consumo.

El modelo emplea una arquitectura transformer densa con 20 capas, dimensión de embedding de 2048, 16 cabezas de atención, SwiGLU, RMSNorm, QK-Norm y Value Residual. Su ventana de contexto nativa es de 16.384 tokens, soportada mediante atención multi-cabeza (MHA) con RoPE θ = 2.000.000, lo que permite bucles agénticos reales de varios turnos sin agotar el contexto.

Su relevancia radica en que ofrece capacidades de tool calling y contexto largo en un formato compacto que cabe en unos 2,2 GB de VRAM en bf16, con licencia Apache-2.0 y un formato de chat ChatML junto con el esquema Hermes de tool call. Está orientado a despliegues locales en GPUs de consumo y a entornos donde el polaco es el idioma principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (n_layer=20, n_embd=2048, n_head=16, SwiGLU, RMSNorm, QK-Norm, Value Residual) |
| Parametros totales | 1.073.912.851 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens nativos (MHA, RoPE θ = 2.000.000) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se detallan variantes GGUF/AWQ/GPTQ en la informacion) |
| Idiomas soportados | Polaco (principal), ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 2,1 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 20 capas con dimensión de embedding de 2048 y 16 cabezas de atención. Incorpora SwiGLU en las capas feed-forward, RMSNorm, QK-Norm y Value Residual. La ventana de contexto nativa de 16.384 tokens se logra mediante atención multi-cabeza estándar con RoPE θ = 2.000.000, tras un entrenamiento intermedio del modelo base (variante s_m12_0.75) para extender el contexto desde la versión 1.10.

El ajuste fino supervisado (SFT) se realizó a parámetros completos durante 1 época (paso 734), con lr = 5e-5, esquema WSD, mb_tokens = 65.536 y acumulación de 4. El conjunto de datos de SFT contiene 120.368 ejemplos de entrenamiento (38.314 de ellos de herramientas), 184,6M de tokens y 1.500 de validación. Se compone de cuatro subconjuntos: slayer-agentic-qwen4-pl (episodios multiturno con herramientas reales, 4.754 episodios únicos, 12.710 turnos, 11.158 llamadas reales a herramientas en 7 regímenes, sobremuestreado ×4, ~19.016 muestras), polskie-sprawy-v3 (conocimiento, razonamiento e instrucciones en polaco, 30.000 muestras), slayer-general-talk-pl-en (conversación general bilingüe PL/EN, 45.000 muestras) y slayer-agentic-foundation-en (base de tool calling y agéntica en inglés, 35.000 muestras). Las etiquetas think se omitieron intencionadamente para dedicar toda la capacidad del modelo de 1B a la ejecución directa de herramientas y respuestas concisas. La pérdida de validación descendió de forma monótona desde el paso 0 (val_tool = 1,178, val_chat = 1,734) hasta el paso 734 (val_tool = 0,891, val_chat = 1,440).

## Capacidades

- Generación de texto y seguimiento de instrucciones en polaco e inglés.
- Razonamiento y respuesta a preguntas factuales.
- Generación y ejecución de código Python (a través de la herramienta run_python en entorno sandbox con timeout de 3 s).
- Tool calling / function calling mediante el esquema ChatML + Hermes tool call, con soporte de esquemas JSON personalizados.
- Soporte de agentes y razonamiento multi-paso en bucles de varios turnos gracias al contexto de 16.384 tokens.
- Consulta de APIs en vivo (por ejemplo, tipos de cambio del NBP mediante get_exchange_rate).
- Búsqueda web (mediante Brave Search si hay BRAVE_API_KEY, o fallback automático a DuckDuckGo sin clave).
- Capacidades multilingües limitadas a polaco e inglés.
- Modo chat puro (tools = []) compatible con LM Studio.
- No dispone de modo de razonamiento explícito (etiquetas think omitidas intencionadamente).

## Casos de uso

- Asistente agéntico local en polaco: el modelo puede gestionar conversaciones multiturno con contexto de 16.384 tokens y ejecutar herramientas reales (Python, tipos de cambio, búsqueda web) en un bucle de hasta varios turnos, adecuado para prototipos y uso personal en GPU de consumo.
- Automatización de consultas financieras: mediante la herramienta get_exchange_rate, el modelo puede consultar tipos de cambio en vivo del NBP y responder preguntas sobre conversiones de divisas en polaco, integrándose en un flujo de atención al cliente o de consulta interna.
- Ejecución de código en pipelines de análisis: con run_python, el modelo puede generar y ejecutar fragmentos de Python en un subproceso sandbox (timeout de 3 s) para cálculos, transformaciones de datos o verificación de resultados, útil en entornos de análisis reproducibles.
- Búsqueda web asistida: con web_search, el modelo puede resolver consultas que requieren información actualizada, combinando la búsqueda con la síntesis de la respuesta en polaco o inglés.
- Chat de atención al cliente bilingüe PL/EN: el modelo mantiene conversaciones multi-turno con contexto largo, lo que permite recordar el historial de la sesión y cambiar de tema sin perder el hilo, en despliegues locales de bajo coste.
- Asistente de escritorio o integración en LM Studio: en modo chat puro (tools = []), el modelo puede integrarse en aplicaciones de escritorio o interfaces locales para asistencia general en polaco e inglés, con un consumo de VRAM de aproximadamente 2,2 GB en bf16.
- Prototipado de agentes en investigación: su formato ChatML + Hermes y los scripts incluidos (load_slayer.py, chatfmt.py, slayer_agent_env.py) permiten reproducir el formato de entrenamiento y evaluar comportamientos agénticos en un modelo pequeño antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2 GB en bf16 (según la model card).
- GPU recomendadas: el autor realizó una búsqueda en rejilla de 12 configuraciones en una RTX 5060 Ti, por lo que se confirma su funcionamiento en GPUs de consumo de gama media; también es compatible con A100, H100 y RTX 4090, aunque el modelo no las requiere.
- Cabe en GPU de consumo: sí, en tarjetas con al menos ~2,2 GB de VRAM en bf16 (por ejemplo, RTX 5060 Ti y superiores).
- Opciones de despliegue: scripts propios del repositorio (load_slayer.py, chatfmt.py, model_io, slayer_agent_env.py) para inferencia con PyTorch; compatible con LM Studio en modo chat puro. No se detallan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada para establecer una comparación cuantitativa con modelos de la misma categoría. A continuación se indica la comparación cualitativa posible según los datos disponibles:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Tool calling |
|---|---|---|---|---|---|
| Slayer1B-1.10-Instruct-08.12 | 1,07B | 16.384 | pl, en | Apache-2.0 | Sí (ChatML + Hermes) |
| Alternativas de ~1B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo tiene 1,07B parámetros, por lo que su capacidad de razonamiento y conocimiento factual es limitada en comparación con modelos de mayor tamaño; la model card recomienda temperatura de 0,20 para mantener la precisión factual y la sintaxis válida de JSON/Python.
- Riesgo de bucles de repetición: la model card advierte que con repetition_penalty = 1.0 y temperatura baja pueden aparecer bucles; se recomienda 1,12 y no superar 1,15 para no degradar números ni sintaxis de código.
- Riesgo de alucinación inherente a modelos de este tamaño, especialmente en consultas factuales sin herramienta de verificación.
- Cobertura lingüística limitada a polaco e inglés; no se garantiza un rendimiento adecuado en otros idiomas, incluido el castellano.
- Las etiquetas think se omitieron intencionadamente, por lo que el modelo no ofrece un modo de razonamiento explícito ni cadenas de pensamiento visibles.
- La licencia Apache-2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datos de entrenamiento ni sobre las herramientas externas (Brave Search, NBP, DuckDuckGo) que el modelo invoca.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y ausencia de validación comunitaria.
- El contexto máximo es de 16.384 tokens; superarlo puede provocar degradación o truncamiento.
- El uso de la herramienta run_python implica ejecución de código en subproceso sandbox con timeout de 3 s; en producción debe revisarse el aislamiento y la seguridad del entorno de ejecución.

## Enlaces

- Hugging Face: https://huggingface.co/SlayerLab/Slayer1B-1.10-Instruct-08.12
- Modelo base: https://huggingface.co/SlayerLab/Slayer1B-1.10-Base-08.12
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
