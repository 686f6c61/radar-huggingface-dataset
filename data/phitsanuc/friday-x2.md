# phitsanuc/friday-x2

## Resumen

friday-x2 es un ajuste fino (fine-tune) del modelo typhoon-ai/typhoon2.1-gemma3-4b, publicado por el usuario phitsanuc en Hugging Face. Se trata de un LoRA fusionado (merged) sobre la base Typhoon 2.1 Gemma 3 de 4B parámetros, especializado en una única tarea: recibir la consulta de un usuario y emitir una llamada a función con el formato `search_knowledge_base(query="...")`. El modelo conserva la arquitectura Gemma 3 text de la base, con 3.880.101.888 parámetros totales según los pesos safetensors.

El problema que resuelve es acotado y concreto: forzar al modelo a producir de forma consistente una llamada a herramienta de búsqueda en la base de conocimiento, en lugar de responder en lenguaje natural. Según la model card, sobre un conjunto de prueba de 80 casos con coincidencia exacta de la consulta, el modelo acierta 77 de 80 (smoke_test=False). Es un modelo de nicho, orientado a un pipeline de recuperación aumentada (RAG) con function calling, y no un modelo de propósito general.

Su relevancia es limitada y muy específica: sirve como ejemplo de ajuste fino de bajo coste para especializar un modelo pequeño en tool calling con un formato de salida fijo. No hay datos publicados sobre contexto máximo efectivo, composición del dataset de entrenamiento ni benchmarks estándar, por lo que su evaluación debe hacerse contra el caso de uso concreto para el que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3 text, según el modelo base) |
| Parametros totales | 3.880.101.888 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no confirmada en la información) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Tailandés (th), inglés (en) |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tune con LoRA fusionado sobre typhoon-ai/typhoon2.1-gemma3-4b, que a su vez deriva de la arquitectura Gemma 3 en su variante de texto. Al estar fusionado, los pesos publicados incorporan los adaptadores LoRA en el checkpoint final, de modo que se carga como un modelo transformers estándar sin necesidad de aplicar adaptadores por separado. No se especifica en la información disponible el rango del LoRA, el número de pasos, la tasa de aprendizaje ni el volumen de datos de entrenamiento.

El objetivo del ajuste es enseñar al modelo a emitir una llamada a función con el formato `[search_knowledge_base(query="<consulta normalizada>")]`, usando la plantilla de chat de Typhoon/Gemma 3 con el mensaje de sistema "You are a model that can do function calling with the following functions". No se documenta si hubo RLHF, DPO u otras fases de alineamiento posteriores al ajuste supervisado, ni la composición del dataset más allá del resultado reportado sobre 80 casos de prueba.

## Capacidades

- Generación de texto conversacional en tailandés e inglés, heredada del modelo base.
- Function calling restringido a una única herramienta: `search_knowledge_base(query="...")`.
- Emisión de la llamada como lista de Python, por ejemplo `[search_knowledge_base(query="...")]`.
- Normalización de la consulta del usuario a una forma estándar antes de pasarla a la herramienta (según el objetivo declarado del ajuste).
- Integración con la plantilla de chat de Typhoon/Gemma 3 y con el mensaje de sistema específico de function calling.
- No se documentan capacidades de visión, audio, modo de razonamiento explícito ni soporte multilingüe más allá de tailandés e inglés.

## Casos de uso

- Enrutado de consultas a una base de conocimiento: el modelo recibe la pregunta del usuario y emite la llamada `search_knowledge_base` con la consulta normalizada, que un orquestador ejecuta contra un motor de búsqueda o una base vectorial.
- Front-end conversacional de un RAG: se coloca el modelo como primera etapa para decidir cuándo consultar la base de conocimiento y con qué términos, antes de pasar los resultados a un generador de respuesta.
- Automatización de atención al cliente en tailandés: al estar entrenado en tailandés e inglés, puede gestionar la fase de formulación de consulta en un asistente de soporte con base documental.
- Prototipado rápido de agentes con tool calling: sirve como componente ligero en un pipeline de agentes donde la herramienta de búsqueda es el único paso necesario.
- Evaluación de pipelines de function calling: el resultado reportado de 77/80 en coincidencia exacta permite usarlo como referencia para medir la calidad de un orquestador o de una capa de normalización de consultas.
- Despliegue en entornos con recursos limitados: con 3,88B parámetros, es candidato para inferencia en una sola GPU de consumo, aunque no se han publicado requisitos ni latencias.
- Experimentación académica sobre especialización de modelos pequeños: útil para estudiar cómo un LoRA fusionado restringe el comportamiento de salida a un formato fijo.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Condiciones |
|---|---|---|
| Conjunto de prueba propio (80 casos) | 77/80 (96,25 %) | Coincidencia exacta de la consulta, smoke_test=False |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de orden de magnitud, un modelo de 3,88B parámetros en fp16 requiere aproximadamente 7,8 GB solo para pesos, más memoria para el contexto y el runtime; en cuantizaciones de 8 y 4 bits el requisito de pesos baja aproximadamente a 4 GB y 2 GB respectivamente, aunque no se confirman cuantizaciones publicadas para este checkpoint.
- GPU recomendadas: no disponibles. Por tamaño, el modelo es compatible con GPUs de consumo con suficiente VRAM (por ejemplo, RTX 4090 de 24 GB) en fp16, y con GPUs profesionales tipo A100 o H100 para despliegues con mayor concurrencia, pero no hay datos publicados que lo confirmen.
- Cabe en GPU de consumo: probablemente sí en fp16 en tarjetas con 12-24 GB de VRAM, sujeto a verificación empírica; no confirmado por el autor.
- Opciones de despliegue: transformers (librería declarada) y text-generation-inference (tag endpoints_compatible). No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| friday-x2 | 3,88B | No disponible | Function calling a `search_knowledge_base` | Gemma | Hugging Face |
| typhoon-ai/typhoon2.1-gemma3-4b (base) | ~4B | No disponible en la información | Modelo general tailandés/inglés | Gemma | Hugging Face |
| Gemma 3 4B (familia base) | ~4B | No disponible en la información | Modelo general | Gemma | Hugging Face |

La comparación con la base Typhoon 2.1 Gemma 3 4B es la más directa: friday-x2 añade la especialización en tool calling a costa de restringir el comportamiento de salida al formato de llamada a función. No se dispone de datos de benchmarks comparativos entre ambos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en una única herramienta (`search_knowledge_base`); no se ha entrenado para elegir entre múltiples funciones ni para responder en lenguaje natural de forma general.
- El resultado de 77/80 corresponde a coincidencia exacta de la consulta sobre un conjunto de prueba de 80 casos; no hay evaluación sobre conjuntos independientes ni métricas de robustez ante paráfrasis.
- Riesgo de alucinación en la consulta generada: el modelo puede normalizar la pregunta a términos que no reflejen la intención original, lo que degrada la recuperación en el pipeline.
- Idiomas limitados a tailandés e inglés; el rendimiento en castellano no está documentado y previsiblemente será deficiente.
- Longitud de contexto efectiva no documentada; no se debe asumir la ventana del modelo base sin verificación.
- Licencia Gemma: el uso comercial está sujeto a los Gemma Terms of Use, que incluyen restricciones de uso aceptable y obligaciones de atribución; conviene revisarlas antes de un despliegue en producción.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación comunitaria.
- No se documentan sesgos conocidos, pero al derivar de un modelo entrenado principalmente en tailandés e inglés, puede heredar sesgos culturales y lingüísticos de esos datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/phitsanuc/friday-x2
- Modelo base: https://huggingface.co/typhoon-ai/typhoon2.1-gemma3-4b
