# pranil00/ONIX-Qwen2.5-Coder-3B-GGUF

## Resumen

ONIX-Qwen2.5-Coder-3B-GGUF es una cuantización en formato GGUF (Q5_K_M) del modelo Qwen2.5-Coder-3B desarrollado originalmente por Alibaba Qwen. La publicación corre a cargo del usuario pranil00 bajo la etiqueta "ONIX Community", y su aportación consiste en generar los pesos cuantizados verificados mediante llama.cpp sobre Apple Silicon con Metal, empaquetados para su uso directo en Ollama y llama.cpp.

El modelo base es un transformer decoder-only de 3.000 millones de parámetros especializado en generación de código, con una ventana de contexto nativa de 32.768 tokens y soporte para hasta 131.072 tokens mediante RoPE scaling (Yarn). Esta versión cuantizada reduce el peso de los pesos a aproximadamente 2,07 GB, lo que la hace apta para equipos con recursos modestos, incluyendo portátiles con GPU integrada o Apple Silicon.

La relevancia de esta ficha radica en que ofrece una vía de despliegue local de un modelo de código de tamaño medio con licencia Apache 2.0, sin dependencia de servicios en la nube. No obstante, conviene señalar que la model card es extremadamente escueta: no incluye información sobre el proceso de cuantización más allá del formato, ni datos de evaluación, ni detalles sobre el dataset de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-3B) |
| Parametros totales | 3.000 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos; hasta 131.072 con RoPE scaling (Yarn) segun el modelo base |
| Tipos de cuantizacion | Q5_K_M (unica disponible en este repositorio) |
| Idiomas soportados | no disponible en la model card; el modelo base Qwen2.5-Coder soporta principalmente ingles y chino, con capacidad multilingue limitada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-Coder-3B, un transformer decoder-only con atención de múltiples cabezas con RoPE, normalización RMSNorm y activación SwiGLU, siguiendo la arquitectura de la familia Qwen2.5. El modelo base fue entrenado por Alibaba Qwen sobre un corpus centrado en código y texto técnico, con una fase de preentrenamiento seguida de ajuste supervisado y optimización por preferencias (DPO) según la documentación pública del modelo original. La ventana de contexto nativa es de 32.768 tokens, ampliable a 131.072 mediante configuración de RoPE scaling.

La aportación de esta publicación concreta se limita a la cuantización: el autor indica que los pesos GGUF fueron generados y verificados mediante llama.cpp sobre Apple Silicon con Metal, con un tamaño resultante de 2,07 GB para el formato Q5_K_M. No se documenta el número exacto de tokens de entrenamiento del modelo base en la información proporcionada, ni se detalla la composición del dataset. No se mencionan innovaciones técnicas adicionales más allá de las propias del modelo base (atención con RoPE, soporte de contexto largo mediante Yarn).

## Capacidades

- Generación de código en múltiples lenguajes de programación (Python, JavaScript, TypeScript, Java, C++, Go, Rust, entre otros), heredada del modelo base Qwen2.5-Coder.
- Razonamiento sobre código: explicación de fragmentos, detección de errores y sugerencia de correcciones.
- Generación de documentación técnica y comentarios de código.
- Traducción entre lenguajes de programación.
- Soporte de tool calling y function calling según las capacidades del modelo base (no verificado en esta cuantización concreta).
- Capacidad de razonamiento multi-paso para tareas de agente, limitada por el tamaño de 3B parámetros.
- Soporte multilingüe limitado: principalmente inglés y chino; el rendimiento en castellano no está documentado.
- No dispone de capacidades de visión, audio ni modo de pensamiento explícito (thinking mode) según la información disponible.

## Casos de uso

- Asistente de autocompletado de código en el IDE: el modelo puede integrarse mediante llama.cpp u Ollama para sugerir líneas y bloques de código en tiempo real, aprovechando su tamaño reducido (2,07 GB) para ejecutarse en local sin latencia de red.
- Generación de tests unitarios: dado un fragmento de código, el modelo puede producir casos de prueba en el mismo lenguaje, útil en pipelines de CI/CD para aumentar la cobertura de pruebas automáticamente.
- Documentación automática de APIs: a partir de firmas de funciones y código fuente, el modelo genera docstrings y documentación técnica, adecuado para proyectos que requieren documentación continua.
- Revisión de código en pre-commit hooks: integrado en un script local, el modelo puede señalar posibles errores o malas prácticas antes de que el código llegue al repositorio, sin enviar código a servicios externos.
- Enseñanza y aprendizaje de programación: el modelo puede explicar conceptos, resolver ejercicios y comentar errores comunes en un entorno local, apropiado para entornos educativos con recursos limitados.
- Prototipado rápido de scripts: para tareas de automatización, parsing de datos o generación de código boilerplate, el modelo ofrece respuestas rápidas en hardware consumer sin coste de API.
- Traducción de código entre lenguajes: conversión de fragmentos de Python a JavaScript o de Java a Kotlin, útil en migraciones parciales de proyectos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye métricas de evaluación (MMLU, HumanEval, GSM8K ni similares), y no se proporcionan datos comparativos con otras cuantizaciones del mismo modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con la cuantización Q5_K_M (2,07 GB de pesos más overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está sobredimensionado para GPUs de gama alta.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU dedicada moderna y en Apple Silicon (M1/M2/M3) con memoria unificada.
- Opciones de despliegue: Ollama (`ollama run pranil00/ONIX-Qwen2.5-Coder-3B-GGUF`), llama.cpp (`llama-cli`), y potencialmente otros runners compatibles con GGUF como LM Studio o text-generation-webui.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Para un modelo de 3B en Q5_K_M, se espera un throughput alto en GPU consumer, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ONIX-Qwen2.5-Coder-3B-GGUF (esta ficha) | 3B | 32.768 (131.072 con Yarn) | Apache 2.0 | GGUF Q5_K_M | Hugging Face, Ollama |
| Qwen2.5-Coder-3B (original) | 3B | 32.768 (131.072 con Yarn) | Apache 2.0 | safetensors | Hugging Face |
| Qwen2.5-Coder-7B | 7B | 32.768 (131.072 con Yarn) | Apache 2.0 | safetensors, GGUF | Hugging Face |
| DeepSeek-Coder-1.3B | 1,3B | 16.384 | DeepSeek License | safetensors, GGUF | Hugging Face |

La comparación más directa es con el modelo base sin cuantizar: esta versión ofrece menor huella de memoria a costa de una posible pérdida de precisión no cuantificada en la documentación. Frente a Qwen2.5-Coder-7B, esta variante de 3B sacrifica capacidad de razonamiento a cambio de velocidad y requisitos de hardware menores. DeepSeek-Coder-1.3B es una alternativa aún más ligera, pero con contexto más corto y licencia más restrictiva.

## Limitaciones y advertencias

- La model card es muy escueta: no documenta el proceso de cuantización, la pérdida de precisión respecto al modelo original ni datos de evaluación.
- No se han publicado métricas de rendimiento para esta cuantización concreta; el comportamiento puede diferir del modelo base en tareas sensibles a la precisión numérica.
- Riesgo de alucinación inherente a los modelos de lenguaje de 3B parámetros, especialmente en tareas de razonamiento complejo o código con APIs poco comunes.
- El soporte de castellano no está documentado; el modelo base está optimizado para inglés y chino, por lo que la calidad en español puede ser inferior.
- La ventana de contexto de 131.072 tokens requiere configuración explícita de RoPE scaling y puede degradar la calidad en los extremos del contexto.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el autor de la cuantización no ofrece garantías sobre la integridad de los pesos más allá de la verificación declarada con llama.cpp.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- No se especifican limitaciones de sesgo conocidas para esta versión; se remite a las del modelo base Qwen2.5-Coder-3B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-Qwen2.5-Coder-3B-GGUF
- Modelo base Qwen2.5-Coder-3B: https://huggingface.co/Qwen/Qwen2.5-Coder-3B
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- Documentación de la familia Qwen2.5-Coder: https://qwenlm.github.io/blog/qwen2.5-coder/
