# safal26/mdh-assistant

## Resumen

MDH Assistant es un ajuste fino (fine-tuning) del modelo Qwen2.5-0.5B-Instruct de Alibaba, realizado mediante LoRA con la librería Unsloth en el marco de un curso de proyectos de TI de la Mediadesign Hochschule (MDH). Lo firma Safal Karki y se publica como un ejercicio docente, no como un servicio oficial de la institución. El modelo base es un transformer denso de 0,5 mil millones de parámetros con una ventana de contexto de 32 768 tokens, orientado a instrucciones y conversación.

El adaptador LoRA se entrenó con rango 16 y alpha 16 sobre el modelo base, y el repositorio incluye tanto el adaptador en formato PEFT como una versión fusionada cuantizada a Q8_0 en GGUF para su uso en LM Studio o llama.cpp. Se trata, por tanto, de un artefacto de demostración de bajo coste computacional, apto para ejecutarse en hardware muy modesto, pero sin datos publicados sobre composición del dataset de entrenamiento ni resultados de benchmarks estandarizados.

Su relevancia es limitada en términos de rendimiento frente a modelos de mayor tamaño, pero resulta útil como ejemplo reproducible de un pipeline de ajuste fino con Unsloth y PEFT, y como caso práctico de despliegue local en formato GGUF. El autor reporta una puntuación de desarrollo de 11 sobre 13, sin especificar la naturaleza exacta de dicha evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-0.5B-Instruct) con adaptador LoRA |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5 soporta 32 768 tokens) |
| Tipos de cuantizacion | Q8_0 en GGUF; adaptador LoRA en safetensors (precision original del adaptador no especificada) |
| Idiomas soportados | en, de |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (modelo fusionado Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer denso con atención estándar y 0,5 mil millones de parámetros. Sobre él se aplicó un ajuste fino supervisado (SFT) con LoRA de rango 16 y alpha 16, utilizando la librería Unsloth, que optimiza el entrenamiento mediante kernels personalizados y reducción de memoria. El repositorio incluye el adaptador LoRA por separado (`lora-adapter/`) y una versión fusionada cuantizada a Q8_0 en GGUF (`mdh-assistant.Q8_0.gguf`), además de un `trainer_state.json` con el registro de entrenamiento.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO adicionales. Tampoco se detallan innovaciones técnicas más allá del uso de LoRA y Unsloth. El autor indica que se trata de un ejercicio docente y reporta una puntuación de desarrollo de 11 sobre 13, sin definir la métrica ni el conjunto de evaluación empleado.

## Capacidades

- Generación de texto conversacional en inglés y alemán, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Seguimiento de instrucciones y formato de chat (pipeline conversacional, etiqueta `conversational`).
- Razonamiento básico y respuesta a preguntas de complejidad baja, limitado por el tamaño del modelo (0,5B).
- Soporte de tool calling y function calling: no disponible en la información proporcionada (el modelo base Qwen2.5 lo soporta, pero no se confirma en este ajuste).
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.
- Capacidades multilingües limitadas a inglés y alemán según los tags del repositorio.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Demostración educativa de ajuste fino con LoRA y Unsloth: el repositorio sirve como ejemplo reproducible de un pipeline SFT completo, con adaptador y modelo fusionado, útil en cursos de IA aplicada.
- Despliegue local en hardware de gama baja: la versión GGUF Q8_0 permite ejecutar el modelo en LM Studio o llama.cpp en equipos sin GPU dedicada, para pruebas de concepto.
- Asistente conversacional de prototipo en inglés o alemán: adecuado para validar flujos de chat multi-turno en entornos de desarrollo antes de migrar a modelos mayores.
- Generación de texto breve y respuestas a preguntas sencillas: útil en tareas de clasificación o resumen de fragmentos cortos donde el coste computacional es crítico.
- Integración en pipelines de CI/CD como modelo de prueba: permite verificar la compatibilidad de herramientas de inferencia (llama.cpp, PEFT) sin consumir recursos significativos.
- Investigación sobre cuantización y fusión de adaptadores: el par adaptador/fusionado facilita experimentos comparativos de calidad entre pesos originales y Q8_0.
- Base para experimentos de ajuste adicional: al ser un adaptador LoRA pequeño, se puede reentrenar o combinar con otros adaptadores en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta una puntuación de desarrollo de 11/13 sin especificar la métrica ni el conjunto de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en precisión original (FP16/BF16) requiere aproximadamente 1 GB de VRAM; la versión GGUF Q8_0 ocupa alrededor de 0,5 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 2060, RTX 3060, etc.); también es viable en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en Raspberry Pi o sistemas embebidos con llama.cpp.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (mediante importación del GGUF), PEFT/Unsloth para cargar el adaptador sobre el modelo base, y vLLM o TGI con el modelo fusionado (aunque el tamaño no justifica su uso).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera una latencia muy baja en GPU y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MDH Assistant (este) | 494 M | no disponible (base: 32 768) | no disponible | Hugging Face |
| Qwen2.5-0.5B-Instruct | 494 M | 32 768 | Apache 2.0 (modelo base) | Hugging Face |
| SmolLM2-360M-Instruct | 360 M | 8 192 | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B-Chat | 1,1 B | 2 048 | Apache 2.0 | Hugging Face |

La comparativa se basa en el tamaño y la categoría (modelos pequeños orientados a instrucciones). No hay datos de rendimiento publicados para MDH Assistant que permitan una comparación cuantitativa con estas alternativas.

## Limitaciones y advertencias

- Modelo de 0,5B parámetros: capacidad de razonamiento y conocimiento factual muy limitada; propenso a errores en tareas complejas.
- Riesgo elevado de alucinación, especialmente en dominios especializados o con contexto largo.
- Idiomas soportados únicamente inglés y alemán según los tags; no se garantiza un rendimiento adecuado en castellano.
- Licencia no especificada: no se puede confirmar el uso comercial; conviene contactar con el autor o consultar la licencia del modelo base (Apache 2.0) antes de usarlo en producción.
- Ejercicio docente sin validación externa: la puntuación 11/13 es una métrica de desarrollo no detallada, sin benchmarks estandarizados.
- Dataset de entrenamiento no documentado: imposible evaluar sesgos o calidad de los datos.
- No confirmado el soporte de tool calling ni de razonamiento multi-paso en este ajuste concreto.
- Contexto efectivo no verificado: aunque el modelo base soporta 32 768 tokens, el ajuste LoRA podría no preservar esa capacidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/safal26/mdh-assistant
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-0.5B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
- PEFT: https://github.com/huggingface/peft
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai
