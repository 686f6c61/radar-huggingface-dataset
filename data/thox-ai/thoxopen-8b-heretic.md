# Thox-ai/ThoxOpen-8B-Heretic

## Resumen

ThoxOpen-8B-Heretic es una versión modificada de Qwen/Qwen3-8B publicada por Thox-ai (THOX.ai), en la que se ha aplicado una técnica de "abliteration" con la herramienta Heretic sobre los pesos originales de Qwen3-8B. El objetivo declarado es reducir los rechazos del modelo (minimal-refusal) manteniendo el resto de capacidades del modelo base. No se trata de un modelo entrenado desde cero: son pesos derivados de Qwen3-8B modificados en casa por THOX, por lo que heredan la arquitectura, el tokenizador y el conocimiento del modelo original.

El modelo tiene 8.190.735.360 parámetros (aproximadamente 8B) y se distribuye tanto en safetensors (4 shards, 16,38 GB en total) como en tres cuantizaciones GGUF producidas con llama.cpp (Q8_0, Q5_K_M y Q4_K_M). La licencia es Apache 2.0 y el acceso es público y sin gating. El repositorio incluye los registros de evaluación, los hashes SHA-256 de cada fichero y la configuración de Heretic utilizada, lo que permite reproducir y verificar el proceso.

Es relevante para quienes necesitan un modelo de 8B ejecutable en portátil o GPU de consumo, con menor tasa de rechazos que el modelo base, y que prioriza el despliegue local (etiquetas "local-first", "laptop", "ollama", "llama-cpp"). El idioma declarado en la model card es únicamente inglés.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | safetensors (BF16/FP16 original), GGUF Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards) y GGUF |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-8B, un transformer decoder-only denso de aproximadamente 8B parámetros. THOX no ha entrenado el modelo: ha partido de los pesos originales de Qwen/Qwen3-8B y les ha aplicado la herramienta Heretic (versión fijada en el apartado de procedencia del repositorio) para realizar una abliteration in-house. Por tanto, no hay datos propios de preentrenamiento, SFT, RLHF o DPO aportados por THOX; toda la capacidad lingüística y de razonamiento proviene del modelo base de Qwen.

La innovación técnica del repositorio no está en la arquitectura sino en el proceso de modificación y en la trazabilidad del build: se publican los hashes SHA-256 de cada shard y de cada GGUF, el registro de conversión (`build/conversion/results.json`), los logs de evaluación (`eval_log.txt`, `capability_log.txt`) y la configuración exacta de Heretic (`heretic_config.toml`). Las conversiones GGUF se realizaron con llama.cpp en un commit concreto y en jobs de Hugging Face, con puertas de calidad por cuantización antes de publicar (por ejemplo, el gate del Q8_0 documentado en `run-q8-20261102/host_gate.json`).

## Capacidades

- Generación de texto conversacional en inglés, heredada de Qwen3-8B.
- Razonamiento y matemáticas básicas propias de un modelo de 8B (sin datos de benchmark publicados en la información disponible).
- Generación de código, en la medida en que lo soporte el modelo base Qwen3-8B.
- Modo de rechazo mínimo (minimal-refusal): responde a peticiones que el modelo base rechazaría por defecto.
- Compatible con endpoints y con el ecosistema de despliegue local (Ollama, llama.cpp, Transformers).
- Capacidades multilingües: limitadas al inglés según la model card.
- Tool calling / function calling: no documentado explícitamente en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente local en portátil: con la cuantización Q4_K_M (5,03 GB) el modelo cabe en equipos con 8 GB de RAM/VRAM unificada, lo que permite ejecutar un asistente conversacional sin conexión mediante Ollama o llama.cpp.
- Prototipado de aplicaciones con rechazos reducidos: útil para probar flujos creativos o de escritura donde el modelo base rechazaría peticiones legítimas por sobrerrechazo, sin necesidad de reentrenar.
- Generación de texto creativo y ficción: la reducción de rechazos permite explorar narrativas con temas sensibles dentro de los límites legales, algo que el modelo base bloquearía con frecuencia.
- Evaluación comparativa de abliteration: investigadores pueden usar los registros de evaluación y los hashes publicados para reproducir el proceso y medir el coste de la abliteration sobre las capacidades del modelo base.
- Despliegue en pipelines de CI/CD de bajo coste: al ser Apache 2.0 y caber en GPU de consumo, puede integrarse como generador de texto en herramientas internas sin coste de API.
- Fine-tuning posterior sobre pesos modificados: al distribuirse en safetensors con licencia Apache 2.0, sirve como punto de partida para ajustes específicos de dominio en inglés.
- Inferencia en CPU con llama.cpp: las versiones GGUF Q5_K_M y Q4_K_M permiten ejecución en CPU con requisitos de memoria moderados para tareas de generación por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye ficheros de evaluación (`results.json`, `eval_log.txt`, `capability_log.txt`) y puertas de calidad por cuantización, pero sus valores numéricos no se han proporcionado en la información recibida.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16 (safetensors): en torno a 16-17 GB solo para pesos, más overhead de contexto; requiere GPU de 24 GB o superior.
- GGUF Q8_0 (8,71 GB): viable en GPU de 12-16 GB o en CPU con 10-12 GB de RAM.
- GGUF Q5_K_M (5,85 GB): viable en GPU de 8-10 GB o en CPU con 8 GB de RAM.
- GGUF Q4_K_M (5,03 GB): viable en GPU de consumo de 8 GB (RTX 3060/4060) y en portátiles con memoria unificada de 8-16 GB.
- GPU recomendadas: RTX 4090 o A100/H100 para BF16 con contexto largo; RTX 3060/4060 o Apple Silicon para cuantizaciones GGUF.
- Opciones de despliegue: Transformers (safetensors), llama.cpp, Ollama y cualquier runtime compatible con GGUF; la model card menciona compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ThoxOpen-8B-Heretic | 8,19B | no disponible | Apache 2.0 | Derivado abliterado de Qwen3-8B, solo inglés |
| Qwen/Qwen3-8B | ~8B | no disponible en la información | Apache 2.0 | Modelo base original, con rechazos estándar |
| Otros modelos abliterados de 8B | ~8B | variable | variable | No disponibles en la información proporcionada |

## Limitaciones y advertencias

- La abliteration puede degradar capacidades del modelo base (razonamiento, coherencia, seguimiento de instrucciones); no hay benchmarks publicados que cuantifiquen esa pérdida.
- El modelo está declarado únicamente en inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- La reducción de rechazos implica mayor riesgo de generar contenido inapropiado, sesgado o dañino; requiere filtros y moderación en producción.
- Riesgo de alucinación propio de un modelo de 8B, sin datos de evaluación que lo acoten.
- Aunque la licencia es Apache 2.0, el uso comercial debe respetar la licencia del modelo base Qwen3-8B y la legislación aplicable; la model card indica que los límites son los términos upstream o la ley.
- Los pesos no son idénticos a Qwen3-8B; no deben tratarse como el modelo original en auditorías o comparativas sin tener en cuenta la modificación.
- La longitud de contexto no se especifica en la información disponible; conviene verificarla en la configuración del repositorio antes de desplegar con contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxOpen-8B-Heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
