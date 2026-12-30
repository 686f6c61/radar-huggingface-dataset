# VixoStudio/WinLLM-Pulse-2.0-GGUF

## Resumen

WinLLM Pulse 2.0 es un modelo de lenguaje de 3,1 mil millones de parámetros, distribuido en formato GGUF y afinado por VixoStudio mediante QLoRA sobre la base abliterada `huihui-ai/Qwen2.5-3B-Instruct-abliterated-SFT`, perteneciente a la familia Qwen2.5. Está pensado como asistente conversacional local y privado, con respuestas en el idioma del usuario y sin rechazos plantillados, orientado a consultas de matemáticas, física, química, idiomas, historia y programación.

Su relevancia práctica radica en que ocupa un espacio muy contenido (1,80 GiB en cuantización Q4_K_M) y puede ejecutarse en CPU o en GPU de consumo mediante llama.cpp y servidores compatibles con la API de OpenAI. El modelo admite ruso e inglés como idiomas declarados, emplea el formato de prompt ChatML y está publicado bajo licencia Apache 2.0.

Es un modelo recién publicado (30 de diciembre de 2026) con cero descargas y cero likes en el Hub, sin resultados de benchmarks publicados; cualquier evaluación de calidad debe realizarse por cuenta del usuario antes de llevarlo a producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2.5, no disponible el detalle exacto de capas y cabezas) |
| Parámetros totales | 3.085.938.688 (3,1B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantización | GGUF Q4_K_M (cuantizaciones adicionales no disponibles) |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

El modelo parte de `huihui-ai/Qwen2.5-3B-Instruct-abliterated-SFT`, una versión abliterada (con las direcciones de rechazo eliminadas) de Qwen2.5-3B-Instruct. Sobre esa base, VixoStudio aplicó un pipeline descrito como QLoRA, fusión de adaptadores y cuantización a GGUF, con 5474 ejemplos de entrenamiento, 857 pasos y 1,25 épocas, alcanzando un `eval_loss` de 0,8167. No se detalla la composición del dataset ni si hubo fases de RLHF o DPO adicionales.

El formato de prompt recomendado es ChatML, con soporte de plantilla Jinja (`--jinja`) en llama.cpp cuando el GGUF no incluye el *chat template*. La model card menciona un ajuste de estilo `qwen3_nothink` para modelos Qwen3 que use un bloque de razonamiento; para este modelo no se especifica modo de razonamiento explícito ni decodificación especulativa.

## Capacidades

- Generación de texto conversacional multirrondo en ruso e inglés.
- Resolución de problemas paso a paso en matemáticas, física y química.
- Explicaciones de conceptos de historia, idiomas y temas generales.
- Generación y ayuda con código de programación.
- Responde en el idioma del usuario según la model card.
- Perfil "sin rechazos plantillados" derivado de la base abliterada.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento dedicado.

## Casos de uso

- Asistente local de escritorio: con 1,80 GiB en Q4_K_M se integra en una aplicación de escritorio (la propia WinLLM) como asistente privado sin conexión, útil para usuarios que no quieren enviar consultas a la nube.
- Tutor de ciencias en ruso: el modelo resuelve problemas de física, química y matemáticas paso a paso, y puede servir en aplicaciones de refuerzo educativo para hablantes de ruso.
- Soporte a estudiantes de programación: genera fragmentos de código y explica conceptos en inglés o ruso, ejecutándose en un portátil sin GPU dedicada.
- Chat de atención en inglés y ruso: con una ventana de 4096 tokens permite conversaciones multiturno moderadas; su tamaño reducido facilita despliegues en servidores sin acelerador.
- Generación de borradores y resúmenes: útil como motor de autocompletado o reescritura en herramientas de escritura de sobremesa, donde prima el coste cero en API.
- Entornos con restricciones de privacidad: al ejecutarse en local con llama.cpp, es apto para prototipos o demos internas en las que no se permite sacar datos a servicios externos.
- Base para experimentación de ajuste fino: licencia Apache 2.0 y tamaño pequeño lo convierten en candidato para pruebas rápidas de QLoRA sobre datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la métrica de entrenamiento (`eval_loss` de 0,8167, 857 pasos, 1,25 épocas, 5474 ejemplos) y no incluye comparativas con MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- Memoria recomendada por el autor: 6–8 GB de RAM para la cuantización Q4_K_M (1,80 GiB de fichero).
- GPU de consumo: cabe con holgura en tarjetas de 6–8 GB de VRAM o más (RTX 3060 6/12 GB, RTX 4060, RTX 4070, RTX 4090); también funcional en CPU.
- GPU de centro de datos: A100, H100 y similares son innecesarios para este tamaño, aunque pueden usarse con `-ngl auto`.
- Despliegue: llama.cpp (`llama-cli`, `llama-server` con API HTTP compatible con OpenAI), GGUF y runners compatibles con llama.cpp. No se documenta compatibilidad con vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles; dependen del hardware y del número de capas descargadas a la GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| WinLLM Pulse 2.0 | 3,1B | 4096 | Apache 2.0 | GGUF Q4_K_M | Publicado, sin benchmark ni descargas |
| Qwen2.5-3B-Instruct | 3,1B | 32 768 habituales en la familia (no disponible en la ficha de este repo) | Apache 2.0 | Safetensors, GGUF | Base de referencia de la familia |
| huihui-ai/Qwen2.5-3B-Instruct-abliterated-SFT | 3,1B | No disponible en la información | No disponible | Safetensors (modelo base) | Base directa de WinLLM Pulse 2.0 |

Los datos de rendimiento comparado no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: el propio autor advierte de posibles invenciones de hechos y citas, especialmente en temas científicos abiertos.
- Limitaciones típicas de modelos pequeños y de la cuantización Q4_K_M: repeticiones, pérdida de precisión en cadenas largas de razonamiento e inestabilidad en idiomas o temas poco frecuentes.
- Ventana de contexto reducida (4096 tokens) en comparación con las versiones originales de Qwen2.5, lo que limita tareas de documentos extensos.
- Idiomas: solo se declaran ruso e inglés; el castellano no está soportado formalmente y puede degradar su calidad.
- La base abliterada no garantiza la ausencia de contenido inapropiado o inexacto; la responsabilidad de filtrar las respuestas recae en el usuario.
- Sin prompt de sistema, puede identificarse como la Qwen base en lugar de WinLLM; la aplicación del autor inyecta un prompt de sistema propio.
- No es un sustituto de asesoramiento jurídico, médico ni financiero.
- Licencia Apache 2.0: obliga a conservar los avisos de copyright y la copia de la licencia; la base original mantiene su propia licencia.
- Repositorio recién creado (30 de diciembre de 2026) con cero descargas y sin verificadores independientes; su fiabilidad en producción no está contrastada.
- No se documenta soporte de tool calling ni de agentes, por lo que integrarlo en pipelines agénticos requeriría implementación por parte del desarrollador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VixoStudio/WinLLM-Pulse-2.0-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Qwen2.5-3B-Instruct-abliterated-SFT
- Family Qwen2.5: repositorio oficial de Qwen, en https://huggingface.co/Qwen (no disponible un enlace específico en la información proporcionada)
- llama.cpp: https://github.com/ggml-org/llama.cpp (information general, no referenciado explícitamente)
- SHA-256 del archivo principal: `fef73a3f7b72dd9fae07f09cc8bae72fbe4a123ba5a3c484600feea2e1a0f264`
