# pranil00/ONIX-Qwen2.5-Coder-1.5B-GGUF

## Resumen

ONIX-Qwen2.5-Coder-1.5B-GGUF es una cuantización en formato GGUF (concretamente Q5_K_M) del modelo Qwen2.5-Coder-1.5B desarrollado originalmente por Alibaba Qwen. La publica el usuario pranil00 bajo la etiqueta "ONIX Community", y su aportación consiste en la conversión de los pesos originales a un formato optimizado para inferencia local con llama.cpp y Ollama. No se trata por tanto de un modelo entrenado desde cero, sino de una redistribución cuantizada del modelo base.

El modelo subyacente es un transformer decoder-only de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones), especializado en generación de código y tareas de programación. Qwen2.5-Coder se entrena sobre una mezcla de datos de código y texto, y en su variante de 1.5B está pensado para entornos con recursos limitados: portátiles, GPUs de consumo y despliegues en el borde.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo de código en hardware modesto mediante cuantización Q5_K_M, que reduce el peso a unos 1,05 GB manteniendo una calidad cercana a la de los pesos originales en precisión completa. La licencia Apache 2.0 del modelo base facilita su uso comercial, aunque conviene verificar las condiciones del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder-1.5B soporta 32.768 tokens, segun la documentacion oficial de Qwen) |
| Tipos de cuantizacion | Q5_K_M (unica variante publicada en este repo) |
| Idiomas soportados | no disponible en la model card; el modelo base esta orientado principalmente a ingles y codigo, con soporte multilingue limitado |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-Coder-1.5B emplea una arquitectura transformer decoder-only con atención causal estándar, propia de la familia Qwen2.5. No se dispone en la información proporcionada de detalles sobre el número exacto de capas, dimensiones ocultas, cabezas de atención ni del proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). La model card del repositorio cuantizado no incluye estos datos y se limita a describir el proceso de conversión a GGUF.

La innovación técnica de este repositorio concreto es la cuantización Q5_K_M realizada con llama.cpp sobre Apple Silicon Metal, con verificación de la conversión de tensores. La cuantización K-quant de 5 bits con mezcla de precisiones reduce el tamaño de los pesos de forma significativa (a 1,05 GB) manteniendo una degradación de calidad reducida en comparación con cuantizaciones más agresivas como Q4 o Q3. No se documentan técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y código en lenguajes de programación habituales (Python, JavaScript, C++, Java, etc.), heredadas del modelo base Qwen2.5-Coder.
- Razonamiento sobre código: explicación, refactorización y depuración de fragmentos.
- Generación de documentación técnica y comentarios de código.
- Relleno de código (fill-in-the-middle) si el modelo base lo soporta, aunque no se confirma en la model card.
- Conversación multi-turno en formato chat, según la etiqueta "conversational".
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Soporte de tool calling y function calling: no confirmado en la información disponible para esta variante cuantizada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingües: no detalladas; el modelo base está orientado a inglés y código.

## Casos de uso

- Asistente de código en local para portátiles: gracias a su tamaño de 1,05 GB en Q5_K_M, se puede ejecutar con Ollama o llama.cpp en equipos sin GPU dedicada, ofreciendo autocompletado y explicación de código sin conexión.
- Generación de tests unitarios: el modelo puede producir casos de prueba a partir de funciones existentes, integrándose en flujos de desarrollo para aumentar la cobertura.
- Documentación automática de repositorios: generar docstrings y comentarios para funciones y clases en pipelines de CI, reduciendo el trabajo manual.
- Chatbot de soporte técnico para desarrolladores: desplegado con llama.cpp en un servidor modesto, responde preguntas sobre APIs y errores de compilación con contexto de conversación.
- Prototipado rápido de scripts: útil para generar esqueletos de código en tareas de automatización o análisis de datos en entornos con recursos limitados.
- Educación y aprendizaje: herramienta de apoyo para estudiantes que explica fragmentos de código y sugiere mejoras, ejecutable en un aula sin infraestructura GPU.
- Traducción de código entre lenguajes: conversión de fragmentos de un lenguaje a otro en tareas de migración, con revisión humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio cuantizado no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos. El modelo base Qwen2.5-Coder-1.5B sí dispone de benchmarks publicados por Alibaba, pero no se reproducen aquí al no estar incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-1,5 GB en Q5_K_M (pesos de 1,05 GB más overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con suficiente memoria compartida.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: Ollama (`ollama run pranil00/ONIX-Qwen2.5-Coder-1.5B-GGUF`), llama.cpp (`llama-cli`), y potencialmente otros runners compatibles con GGUF como llama-cpp-python.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del hardware. En CPU moderna se espera una generación de decenas de tokens por segundo, y en GPU mucho mayor, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ONIX-Qwen2.5-Coder-1.5B-GGUF (este) | 1,54 B | no disponible (base: 32k) | Apache 2.0 | GGUF Q5_K_M | Cuantizacion comunitaria de Qwen2.5-Coder-1.5B |
| Qwen2.5-Coder-1.5B (original) | 1,54 B | 32.768 tokens | Apache 2.0 | safetensors | Modelo base oficial de Alibaba |
| DeepSeek-Coder-1.3B | 1,3 B | 16.384 tokens | DeepSeek License | safetensors | Alternativa centrada en codigo |
| CodeLlama-1.3B | 1,3 B | 16.384 tokens | Llama 2 License | safetensors | Modelo de Meta para codigo |

La comparativa se basa en datos públicos de los modelos originales; no se dispone de benchmarks comparativos en la información proporcionada para esta variante cuantizada.

## Limitaciones y advertencias

- Al ser una cuantización Q5_K_M, puede presentar una ligera degradación de calidad frente a los pesos originales en precisión completa, especialmente en tareas de razonamiento complejo.
- El modelo base de 1,5B tiene capacidad limitada para tareas de razonamiento profundo y contextos muy largos; es propenso a alucinaciones en código y explicaciones.
- No se documentan sesgos específicos, pero al heredar los datos de entrenamiento de Qwen2.5-Coder puede reflejar sesgos presentes en corpus de código público.
- El soporte multilingüe no está confirmado; el modelo base está optimizado para inglés y código, por lo que el rendimiento en castellano puede ser inferior.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los términos del modelo base Qwen2.5-Coder-1.5B y de la cuantización comunitaria.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad; conviene probar la calidad de la conversión antes de usarlo en producción.
- No se proporcionan garantías de soporte ni actualizaciones por parte del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-Qwen2.5-Coder-1.5B-GGUF
- Modelo base Qwen2.5-Coder-1.5B: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Documentación de llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
