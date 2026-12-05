# sniper1720/nibras

## Resumen

nibras es un modelo de lenguaje y visión (vision-language model) publicado por el usuario sniper1720 en Hugging Face, distribuido exclusivamente en formato GGUF y derivado de la familia Qwen3.5 en su variante de 2B de parámetros. El repositorio contiene los pesos cuantizados listos para su uso con llama.cpp, junto con el proyector multimodal (mmproj) necesario para procesar imágenes. Con 1.942.653.248 parámetros (aproximadamente 1,94 mil millones), se posiciona en la gama de modelos compactos aptos para hardware de consumo.

El modelo llega en un momento en el que la comunidad open source demanda alternativas ligeras con capacidad multimodal que puedan ejecutarse localmente sin GPU de datacenter. Al estar empaquetado como GGUF y ser compatible con llama.cpp y llama-mtmd-cli, nibras se integra directamente en flujos de trabajo de inferencia local, incluyendo el ecosistema de Ollama y cualquier frontend que consuma GGUF.

La información publicada por el autor es mínima: no se detalla la licencia, los idiomas soportados, la composición del dataset de entrenamiento ni resultados de benchmarks. El modelo se presenta como conversacional y con soporte de visión, y su tamaño de repositorio de 4,1 GB es coherente con las tres cuantizaciones ofrecidas (F16, Q4_K_M y Q8_0).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5 (vision-language model) |
| Parámetros totales | 1.942.653.248 (aprox. 1,94B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | F16, Q4_K_M, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (incluye mmproj para visión) |

## Arquitectura y entrenamiento

nibras es un modelo derivado de Qwen3.5 en su variante de 2B, convertido a GGUF mediante las herramientas de Unsloth. La arquitectura subyacente es un transformer de la familia Qwen3.5, y el repositorio incluye un fichero mmproj (proyector multimodal) que habilita el procesamiento de imágenes junto con el modelo de lenguaje, lo que confirma su naturaleza vision-language. El tamaño del checkpoint en safetensors (1,94B parámetros) coincide con la variante de 2B de la familia.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. El autor tampoco documenta innovaciones técnicas específicas más allá de la conversión a GGUF y la inclusión del proyector multimodal. Cualquier detalle sobre la arquitectura interna (número de capas, dimensiones de atención, mecanismos de atención lineal o decodificación especulativa) debe consultarse en la documentación oficial de Qwen3.5, no en este repositorio.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imágenes y razonamiento visual (vision-language model), gracias al proyector multimodal incluido en el repositorio.
- Razonamiento y respuesta a preguntas en formato conversacional.
- Ejecución local mediante llama.cpp y llama-mtmd-cli, con soporte de plantillas de chat vía `--jinja`.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere integración con infraestructuras de despliegue estándar.
- Capacidades multilingües: no disponibles (no documentadas por el autor).
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Modo thinking: no disponible (no documentado).

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar diálogos multi-turno en una máquina de consumo gracias a su tamaño de 1,94B parámetros y a las cuantizaciones Q4_K_M y Q8_0, que reducen los requisitos de memoria.
- Análisis de imágenes en local: mediante llama-mtmd-cli y el fichero mmproj, se puede describir, clasificar o extraer información de imágenes sin enviar datos a servicios en la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Prototipado rápido de aplicaciones multimodales: al ser un GGUF compatible con llama.cpp, se puede integrar en scripts de Python o en frontends como Ollama para validar ideas antes de escalar a modelos mayores.
- Procesamiento de documentos con imágenes: el modelo puede recibir capturas, diagramas o fotografías junto con texto para tareas de extracción o resumen, siempre que el contexto lo permita (longitud no documentada).
- Educación y experimentación: su tamaño compacto lo hace idóneo para aprender a desplegar modelos multimodales en local, experimentar con cuantizaciones y comparar el rendimiento entre F16, Q8_0 y Q4_K_M.
- Inferencia en dispositivos con recursos limitados: la cuantización Q4_K_M permite ejecutar el modelo en GPUs de consumo con 8 GB o menos de VRAM, o incluso en CPU, para tareas de generación de texto y visión de baja latencia.
- Chatbot embebido en aplicaciones de escritorio: al no requerir conexión a internet ni infraestructura de servidor, se puede distribuir como parte de una aplicación local que necesite comprensión de texto e imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (sin visión): aproximadamente 1,2-1,5 GB en Q4_K_M, 2-2,5 GB en Q8_0 y 4-4,5 GB en F16, considerando los 1,94B parámetros y el overhead de la ventana de contexto.
- VRAM adicional para el proyector multimodal: el fichero mmproj añade unos cientos de MB, por lo que conviene reservar margen adicional al procesar imágenes.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090) para las cuantizaciones Q4_K_M y Q8_0; para F16 se recomienda 8 GB o más.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más; en Q4_K_M puede ejecutarse incluso en GPUs de 4-6 GB o en CPU.
- Opciones de despliegue: llama.cpp (llama-cli para texto, llama-mtmd-cli para multimodal), Ollama (importando el GGUF), y cualquier frontend compatible con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con servidores de inferencia estándar.
- Latencia y throughput estimados: no disponibles (no documentados por el autor).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Formato |
|---|---|---|---|---|---|
| nibras (Qwen3.5-2B) | 1,94B | no disponible | Sí (mmproj) | no disponible | GGUF |
| Qwen2.5-VL-3B | 3B | 32K (aprox.) | Sí | Apache 2.0 (Qwen) | safetensors, GGUF |
| Llama 3.2 3B Vision | 3B | 128K | Sí | Llama 3.2 Community License | safetensors, GGUF |
| SmolVLM-2B | 2B | 8K (aprox.) | Sí | Apache 2.0 | safetensors, GGUF |

La comparativa se basa en modelos de la misma categoría (vision-language de 2-3B parámetros). Los datos de contexto y licencia de los modelos alternativos provienen de sus respectivas documentaciones públicas; los de nibras no están disponibles en la información proporcionada. No se dispone de benchmarks comparativos para nibras.

## Limitaciones y advertencias

- Licencia no especificada: el repositorio no indica licencia, lo que impide confirmar si el uso comercial está permitido. Es imprescindible contactar con el autor o consultar la licencia de Qwen3.5 antes de usarlo en producción.
- Idiomas no documentados: no se puede garantizar el rendimiento en castellano ni en otros idiomas distintos del inglés sin evaluación previa.
- Contexto no documentado: se desconoce la longitud máxima de contexto, lo que limita la planificación de aplicaciones que requieran ventanas largas.
- Riesgo de alucinación: como todo modelo de lenguaje de 2B, la tasa de alucinación puede ser elevada en tareas de conocimiento factual; se recomienda verificación externa.
- Sesgos: no se han publicado análisis de sesgos; los modelos pequeños entrenados con datos web suelen heredar sesgos de género, raza y cultura.
- Capacidad multimodal limitada por el tamaño: el proyector multimodal de un modelo de 2B ofrece una comprensión visual básica, no comparable con modelos de 7B o superiores.
- Sin benchmarks: la ausencia de resultados publicados impide comparar objetivamente su calidad con alternativas.
- Repositorio con muy poca tracción (9 descargas, 0 likes): no hay evidencia de validación por parte de la comunidad, lo que aumenta el riesgo de problemas no documentados.
- Fecha de creación futura (2026-11-13): el repositorio presenta metadatos con fechas inconsistentes, lo que sugiere posibles errores de publicación o de indexación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sniper1720/nibras
- Unsloth (herramienta de conversión a GGUF): https://github.com/unslothai/unsloth
- llama.cpp (motor de inferencia): https://github.com/ggml-org/llama.cpp
- Documentación de Qwen3.5 (familia base): no disponible en la información proporcionada.
