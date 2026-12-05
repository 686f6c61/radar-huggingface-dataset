# theminji/Liquid-Terminal-0.8B

## Resumen

Liquid-Terminal-0.8B es una conversión a formato GGUF de un modelo de la familia Qwen3.5 con aproximadamente 773 millones de parámetros (772.845.888 en safetensors), publicada por el usuario theminji en Hugging Face. El modelo se distribuye exclusivamente en formato GGUF, lo que lo hace directamente utilizable en llama.cpp y herramientas derivadas, y los nombres de los ficheros (`Qwen3.5-0.8B.*`) junto con la etiqueta `vision-language-model` y la presencia de un fichero `mmproj` indican que se trata de una variante multimodal con capacidad de procesar imágenes además de texto.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: el repositorio no incluye model card técnica, no declara licencia, no especifica idiomas soportados y no aporta resultados de benchmarks. Además, el modelo base no está identificado con un enlace oficial, por lo que muchos datos de arquitectura y entrenamiento no pueden confirmarse a partir de la información disponible. Lo que sí es verificable es el tamaño (0,8B), el formato de distribución (GGUF con cuantizaciones F16, Q8_0 y Q4_K_M) y la compatibilidad declarada con llama.cpp mediante el flag `--jinja`.

Por tanto, esta ficha describe lo que se puede afirmar con la información proporcionada y marca explícitamente como "no disponible" todo aquello que el autor no documenta. Es un modelo pensado para despliegue local en hardware modesto, no para cargas de producción críticas sin una evaluación previa por parte del equipo que lo adopte.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta `qwen3_5`; se infiere transformer, sin confirmar) |
| Parámetros totales | 772.845.888 (~0,8B) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 (mmproj), F16, Q8_0, Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (safetensors solo como referencia de recuento de parámetros) |

## Arquitectura y entrenamiento

La información disponible no permite confirmar la arquitectura interna del modelo. La etiqueta `qwen3_5` sugiere que deriva de la familia Qwen3.5, y el tamaño de 0,8B encaja con un transformer denso de pequeña escala, pero no se aporta documentación sobre número de capas, dimensiones ocultas, mecanismo de atención ni tipo de tokenizador. La presencia de un fichero `mmproj` (proyección multimodal) y la etiqueta `vision-language-model` indican que el modelo incorpora un codificador visual o un adaptador para entrada de imágenes, aunque no se detalla su naturaleza ni el rango de resolución soportado.

Tampoco hay datos sobre el entrenamiento: no se especifica el número de tokens, la composición del dataset, si hubo ajuste por instrucciones, RLHF, DPO u otras etapas de alineamiento. No se documentan innovaciones técnicas como decodificación especulativa, atención lineal o modos de razonamiento extendido. Cualquier afirmación sobre estas cuestiones sería especulativa y no debe tomarse como verificada.

## Capacidades

- Generación de texto conversacional: el tag `conversational` y el uso previsto con `llama-cli` apuntan a un modelo ajustado para diálogo.
- Procesamiento de imágenes: la etiqueta `vision-language-model` y el fichero `mmproj` indican soporte multimodal, ejecutable con `llama-mtmd-cli`.
- Compatibilidad con plantillas de chat: el flag `--jinja` sugiere que el modelo incluye una plantilla de chat en formato Jinja para formatear conversaciones.
- Despliegue local: formato GGUF optimizado para llama.cpp, lo que facilita su ejecución en CPU y GPU de consumo.
- Capacidades de tool calling, agentes, matemáticas, código o multilingüismo: no documentadas en la información disponible.

## Casos de uso

- Prototipado rápido de asistentes conversacionales en local: al ser un GGUF de 0,8B, se puede cargar con `llama-cli` en un portátil para validar plantillas de prompt y flujos de diálogo antes de invertir en modelos mayores.
- Pruebas de pipelines multimodales en llama.cpp: el fichero `mmproj` permite experimentar con entrada de imágenes usando `llama-mtmd-cli`, útil para verificar integraciones de visión en entornos con recursos limitados.
- Evaluación comparativa de cuantizaciones: disponer de F16, Q8_0 y Q4_K_M en el mismo repositorio facilita medir el impacto de la cuantización en calidad y velocidad sobre una misma tarea.
- Educación y demostraciones: un modelo de menos de 1B parámetros es adecuado para talleres donde se explica el funcionamiento de llama.cpp y el formato GGUF sin requerir GPU dedicada.
- Filtrado o clasificación de texto ligera en el borde (edge): por su tamaño, puede ejecutarse en dispositivos con poca memoria para tareas simples de etiquetado o resumen breve, siempre que se valide su calidad previamente.
- Base para fine-tuning experimental: al ser pequeño, sirve como punto de partida para ajustes con LoRA en entornos con una sola GPU, aunque la falta de licencia clara obliga a verificar los términos antes de redistribuir derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M en torno a 0,5-0,7 GB; Q8_0 en torno a 0,9-1,1 GB; F16 en torno a 1,6-1,8 GB (estimaciones a partir del recuento de parámetros, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para F16; para Q4_K_M basta con GPUs de gama de entrada o incluso CPU.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4060 y superiores; también en Apple Silicon mediante llama.cpp con backend Metal.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), y por extensión herramientas compatibles con GGUF como Ollama o LM Studio, aunque no se confirma compatibilidad explícita con vLLM o TGI.
- Latencia y throughput: no disponibles; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo que permitan una comparación rigurosa. A modo orientativo, se incluyen alternativas de tamaño comparable, sin afirmar superioridad de ninguna:

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Liquid-Terminal-0.8B | ~0,8B | No disponible | No disponible | GGUF |
| Qwen2.5-0.5B | ~0,5B | 32K (según model card oficial) | Apache 2.0 (según model card oficial) | Safetensors, GGUF |
| Llama 3.2 1B | ~1,2B | 128K (según model card oficial) | Llama 3.2 Community License | Safetensors, GGUF |
| Gemma 2 2B | ~2,6B | 8K (según model card oficial) | Gemma Terms of Use | Safetensors, GGUF |

Los datos de las alternativas provienen de sus model cards públicas y deben verificarse en la fuente original antes de tomar decisiones.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor o verificar la licencia del modelo base antes de cualquier despliegue en producción.
- Falta de documentación técnica: sin model card detallada, no hay garantías sobre contexto máximo, idiomas, sesgos o comportamiento en dominios específicos.
- Riesgo de alucinación: como cualquier modelo de lenguaje de pequeño tamaño, la probabilidad de generar información incorrecta es alta, especialmente en tareas de razonamiento o conocimiento factual.
- Capacidad limitada por tamaño: con ~0,8B parámetros, el rendimiento en matemáticas, código y razonamiento multi-paso será previsiblemente inferior al de modelos de mayor escala; no se han publicado métricas que lo confirmen.
- Idiomas no especificados: no se puede garantizar un rendimiento aceptable en castellano ni en otros idiomas distintos del inglés sin evaluación empírica.
- Repositorio sin descargas ni validación comunitaria: 0 descargas y 0 likes en el momento de la consulta implican ausencia de evidencia externa sobre su calidad o estabilidad.
- Fecha de creación futura en los metadatos (2026-12-05): conviene tratar los metadatos con cautela y verificar la integridad del repositorio antes de confiar en él.
- Compatibilidad multimodal no verificada: la presencia de `mmproj` sugiere visión, pero no se documenta qué tipos de imagen ni qué resolución admite.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/theminji/Liquid-Terminal-0.8B
- Unsloth (herramienta de conversión citada): https://github.com/unslothai/unsloth
- llama.cpp (runtime de inferencia): https://github.com/ggml-org/llama.cpp
