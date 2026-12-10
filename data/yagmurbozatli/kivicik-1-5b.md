# yagmurbozatli/Kivicik-1.5B

## Resumen

Kivicik-1.5B es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct desarrollado por el usuario yagmurbozatli, orientado a tareas de atención al cliente para una empresa ficticia turca llamada Kivi Elektronik. El modelo combina tres capacidades: adopción de una identidad y estilo concretos mediante ajuste fino, recuperación de información corporativa mediante RAG (generación aumentada por recuperación) y consulta de datos de productos mediante llamadas a herramientas (tool calling). Está pensado como proyecto de bootcamp y se distribuye con licencia Apache 2.0.

Arquitecturalmente hereda la estructura transformer decoder-only de Qwen2.5-1.5B-Instruct, con 1.543.714.304 parámetros totales (aproximadamente 1,5 mil millones), y se ha adaptado mediante QLoRA con r=16, alpha=32 sobre todas las capas lineales durante 3 épocas con una tasa de aprendizaje de 2e-4. El conjunto de entrenamiento es pequeño: 467 conversaciones sintéticas generadas con Gemini que cubren identidad, RAG y comportamiento de agente.

Su relevancia es limitada pero ilustrativa: demuestra cómo un modelo base pequeño y rápido puede especializarse en un dominio vertical con muy pocos datos y recursos de entrenamiento modestos. No obstante, los resultados de sus propias métricas internas muestran un rendimiento irregular, especialmente en tareas de RAG y en preguntas que requieren múltiples herramientas, lo que lo sitúa como una prueba de concepto más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, pero el ajuste no documenta cambios) |
| Tipos de cuantizacion | No disponible en la model card; existe una version GGUF publicada por el autor |
| Idiomas soportados | Turco (tr) segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo principal); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso con atención causal estándar y plantilla de chat predefinida. Sobre esta base se aplicó un ajuste QLoRA con rango 16, alpha 32, aplicado a todas las capas lineales, durante 3 épocas con tasa de aprendizaje 2e-4. No se documentan cambios en la arquitectura subyacente ni en la ventana de contexto.

El conjunto de entrenamiento consta de 467 conversaciones sintéticas generadas con Gemini, distribuidas en tres ejes: identidad y estilo de marca (kimlik), recuperación de información corporativa (RAG) y comportamiento de agente con llamadas a herramientas (ajan). No se menciona el uso de RLHF ni DPO; el ajuste es exclusivamente supervisado sobre datos sintéticos. No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset más allá de los tres ejes citados.

## Capacidades

- Generación de texto conversacional en turco con una identidad y estilo de marca definidos (nombre "Kivicik" y uso de un marcador final).
- Recuperación aumentada por generación (RAG): el modelo está entrenado para incorporar contexto documental proporcionado en el prompt y responder en función de él.
- Llamadas a herramientas (tool calling): genera JSON estructurado para invocar herramientas y selecciona la herramienta adecuada en escenarios de un solo paso.
- Comportamiento de agente en un solo paso: produce llamadas de herramienta con formato JSON válido en la mayoría de los casos evaluados.
- Razonamiento multi-paso: limitado; el propio autor señala que a veces omite llamadas a herramientas cuando se requieren varias.
- Capacidades multilingües: solo se documenta turco; no hay evidencia de buen rendimiento en otros idiomas.
- No se documentan capacidades de visión, audio, modo de razonamiento explícito ni decodificación especulativa.

## Casos de uso

- Asistente de atención al cliente de primer nivel: el modelo puede gestionar conversaciones multi-turno en turco sobre políticas de envío, devoluciones y horarios de atención, siempre que se le proporcione el contexto RAG adecuado en cada turno.
- Recuperación de políticas corporativas con RAG: integrado en un pipeline que recupere fragmentos de un manual interno y los inyecte en el prompt, el modelo responde preguntas sobre plazos de devolución o acumulación de puntos, aunque con riesgo de error si el contexto falta.
- Consulta de precios y fichas de producto mediante tool calling: el modelo genera JSON para invocar una herramienta que consulte el catálogo y devuelve el precio o la disponibilidad, como demuestra el caso de los auriculares Tını a 2499 TL.
- Prototipado rápido de asistentes verticales: sirve como plantilla para equipos que quieran especializar un modelo pequeño en un dominio concreto con pocos datos y recursos de entrenamiento modestos.
- Despliegue en entornos con recursos limitados: al tratarse de un modelo de 1,5B parámetros con versión GGUF, puede ejecutarse en CPU o en GPU de consumo para demos y pruebas internas.
- Evaluación de pipelines RAG y de agentes: útil como banco de pruebas para medir la calidad de la recuperación y del formateo de llamadas a herramientas antes de pasar a modelos mayores.
- Generación de respuestas con tono de marca consistente: el ajuste de identidad permite mantener un estilo uniforme en respuestas automatizadas, algo útil en campañas o asistentes con personalidad definida.

## Benchmarks y rendimiento

Los únicos datos disponibles son las métricas internas del autor sobre un conjunto de test propio, comparando el modelo base con el ajustado:

| Metrica | Base (Qwen2.5-1.5B-Instruct) | Kivicik-1.5B |
|---|---|---|
| kimlik_ad (nombre de identidad) | 0,00 | 0,60 |
| kimlik_isaret (marcador de identidad) | 0,00 | 1,00 |
| ajan_json (JSON de agente valido) | 0,78 | 0,96 |
| ajan_arac (seleccion de herramienta) | 0,00 | 0,91 |
| rag_hakem (calidad RAG juzgada) | 0,38 | 0,38 |
| rag_isaret (marcador RAG) | 0,00 | 1,00 |

El autor reporta además una puntuación media de 0,61 sobre 9 preguntas de prueba evaluadas por Gemini con escala 1/0,5/0, destacando fallos en preguntas que requieren cálculo (precio de dos unidades) o conocimiento fuera del contexto proporcionado. No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica unos 4-5 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,6 GB para pesos; en 4 bits, alrededor de 0,9 GB.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para FP16 (RTX 3060, RTX 4060, RTX 4090, A100, H100). En cuantización 4 bits cabe en GPUs de 4 GB o incluso en CPU.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 y superiores; también en portátiles con GPU integrada mediante llama.cpp en CPU.
- Opciones de despliegue: transformers (librería indicada en el repo), llama.cpp y Ollama a través de la versión GGUF publicada, vLLM y TGI para servir en producción (compatibilidad con Qwen2.5).
- Latencia y throughput: no disponibles en la información proporcionada; al ser un modelo de 1,5B, se espera una latencia baja en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kivicik-1.5B | 1,54B | No disponible | Apache 2.0 | Hugging Face (repo principal + GGUF) | Ajuste vertical para atención al cliente en turco |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | Apache 2.0 | Hugging Face, muy extendido | Modelo base; mejor rendimiento general, sin especialización |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens | Apache 2.0 | Hugging Face | Más capacidad y contexto, requiere más VRAM |
| Llama 3.2 1B Instruct | 1,24B | 128.000 tokens | Llama 3.2 Community License | Hugging Face | Contexto mucho mayor, licencia con restricciones |

La comparación con el modelo base es la más relevante: Kivicik mejora en identidad y formato de agente, pero no supera al base en calidad de RAG (0,38 en ambos) y pierde capacidades generales al haberse especializado con solo 467 conversaciones.

## Limitaciones y advertencias

- El propio autor reconoce que el modelo no memoriza las reglas del manual y puede inventar respuestas si no se le proporciona contexto; el riesgo de alucinación es alto en preguntas sobre políticas sin RAG.
- Rendimiento irregular en RAG: la métrica rag_hakem no mejora respecto al modelo base (0,38 en ambos), lo que indica que la calidad de las respuestas recuperadas sigue siendo baja.
- Fallos en preguntas que requieren cálculo o comparación de precios (por ejemplo, el coste de dos unidades de un portátil), como muestra el conjunto de test del autor.
- Omite llamadas a herramientas cuando la tarea requiere más de una; el entrenamiento no cubrió escenarios multi-herramienta.
- Estilo conversacional a veces extraño: el autor señala que algunas frases, aunque comprensibles, resultan antinaturales.
- Entrenado exclusivamente en turco y sobre datos sintéticos de una empresa ficticia; no debe usarse como asesor real ni con datos de clientes reales sin validación.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el modelo se distribuye como proyecto de bootcamp y no ha pasado evaluaciones de seguridad ni de sesgo.
- No hay información sobre sesgos, evaluación de toxicidad ni pruebas en producción; cualquier despliegue real requeriría auditoría adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yagmurbozatli/Kivicik-1.5B
- Adaptador LoRA: https://huggingface.co/yagmurbozatli/Kivicik-1.5B-LoRA
- Versión GGUF: https://huggingface.co/yagmurbozatli/Kivicik-1.5B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/yagmurbozatli/kivicik-1.5b-veri
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
