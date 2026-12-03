# pranil00/ONIX-stable-code-3b-GGUF

## Resumen

ONIX-stable-code-3b-GGUF es una cuantización en formato GGUF (concretamente Q5_K_M) del modelo base stabilityai/stable-code-3b, publicada por el usuario pranil00 bajo la etiqueta comunitaria "ONIX". El modelo original, desarrollado por Stability AI, es un transformer decoder-only de aproximadamente 2.800 millones de parámetros (2.795.443.200 según los pesos en safetensors) especializado en generación de código. Esta versión cuantizada reduce el peso de los tensores a unos 1,86 GB, lo que permite ejecutarlo en hardware de consumo y en Apple Silicon mediante llama.cpp y Ollama.

La relevancia de esta ficha radica en que el repositorio no aporta ninguna innovación arquitectónica ni de entrenamiento: es un artefacto de conversión de pesos. Su interés práctico es la posibilidad de desplegar el modelo base en local con un consumo de memoria reducido, manteniendo la licencia Apache 2.0 del original. No se documentan idiomas soportados, datos de entrenamiento ni resultados de evaluación en la información disponible.

Conviene subrayar que la model card del autor es extremadamente escueta y se limita a indicar el modelo base, el formato de cuantización, el tamaño del archivo y comandos de uso con Ollama y llama.cpp. Cualquier dato técnico sobre el entrenamiento o el rendimiento debe remitirse al modelo original de Stability AI, no a este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base stable-code-3b) |
| Parametros totales | 2.795.443.200 (2,8 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q5_K_M (unico publicado en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos originales del base en safetensors) |

## Arquitectura y entrenamiento

La arquitectura corresponde íntegramente al modelo base stabilityai/stable-code-3b, un transformer decoder-only de 2,8 mil millones de parámetros orientado a generación de código. Esta publicación no incluye información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste supervisado; todos esos detalles pertenecen al modelo original y no se reproducen en la model card de esta cuantización.

La única innovación técnica documentada en este repositorio es el proceso de cuantización: conversión de tensores a formato GGUF con el método Q5_K_M, verificada según el autor mediante llama.cpp y realizada en Apple Silicon con Metal. No se documentan técnicas como decodificación especulativa, atención lineal ni variantes híbridas. El resultado es un archivo de pesos de 1,86 GB que preserva la estructura del transformer original pero con precisión reducida en los tensores.

## Capacidades

- Generación de texto y código, heredadas del modelo base stable-code-3b.
- Completado de código en múltiples lenguajes de programación (la lista concreta no está disponible en la información proporcionada).
- Generación de texto condicionada por prompt, con pipeline text-generation.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Autocompletado de código en el editor: el modelo puede integrarse en plugins de VS Code o Neovim mediante llama.cpp u Ollama para sugerir continuaciones de código en local, sin enviar el contexto a servicios externos. Su tamaño de 1,86 GB en Q5_K_M lo hace viable en portátiles.
- Asistente de código en terminal: mediante `ollama run pranil00/ONIX-stable-code-3b-GGUF` se puede desplegar un asistente conversacional de programación para consultas rápidas, explicación de fragmentos o generación de snippets.
- Prototipado en Apple Silicon: al haberse cuantizado en Metal, es adecuado para flujos de desarrollo en Mac con memoria unificada, donde el modelo cabe holgadamente y se ejecuta con llama.cpp.
- Generación de tests unitarios: el modelo puede producir borradores de tests para funciones existentes, que el desarrollador revisa y ajusta; útil en proyectos con cobertura baja y ciclos de iteración rápidos.
- Documentación de código: generación de docstrings y comentarios a partir de firmas de funciones o bloques de código, en pipelines de pre-commit o scripts de CI.
- Enseñanza y experimentación: al ser un modelo pequeño y de licencia permisiva, sirve para laboratorios docentes donde se estudia cuantización, inferencia local y evaluación de modelos de código sin coste de GPU en la nube.
- Traducción entre lenguajes de programación (borrador): conversión aproximada de fragmentos entre lenguajes populares, siempre con revisión humana dado el riesgo de errores semánticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos, y no se debe inferir ningún valor a partir del modelo base sin una fuente explícita.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB en Q5_K_M (peso de 1,86 GB más overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); también funciona en CPU.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 4 GB o más; en Apple Silicon con memoria unificada de 8 GB o más.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (`ollama run pranil00/ONIX-stable-code-3b-GGUF`), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ONIX-stable-code-3b-GGUF (esta ficha) | 2,8 B | no disponible | Apache 2.0 | GGUF Q5_K_M | Hugging Face (159 descargas) |
| stabilityai/stable-code-3b (base) | 2,8 B | no disponible | Apache 2.0 | safetensors | Hugging Face (modelo original) |
| Otras cuantizaciones GGUF de stable-code-3b | 2,8 B | no disponible | Apache 2.0 | GGUF (varios niveles) | Hugging Face |

La comparativa se limita al propio modelo base y a otras cuantizaciones del mismo, ya que la información proporcionada no incluye datos de rendimiento que permitan contrastar con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- La cuantización Q5_K_M introduce pérdida de precisión respecto al modelo base; la degradación exacta no está medida en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje pequeños; en código puede generar APIs inexistentes o firmas incorrectas.
- No se documentan sesgos conocidos, pero al no haber información sobre el dataset de entrenamiento del base, no se pueden evaluar.
- Idiomas soportados no especificados; se desconoce el comportamiento en castellano y en lenguajes de programación menos comunes.
- Longitud de contexto no disponible; no se debe asumir una ventana amplia sin verificar el modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar la licencia del modelo base y las condiciones de los datos de entrenamiento originales.
- Repositorio con 0 likes y 159 descargas: no hay evidencia de comunidad ni de validación independiente de la calidad de la cuantización más allá de la afirmación del autor.
- La model card no incluye información sobre tool calling, agentes ni modo thinking; no se deben asumir estas capacidades.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-stable-code-3b-GGUF
- Modelo base: https://huggingface.co/stabilityai/stable-code-3b
