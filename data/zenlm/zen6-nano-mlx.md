# zenlm/zen6-nano-mlx

## Resumen

Zen 6 Nano 0.8B es un modelo de lenguaje de pesos abiertos de tipo edge, con 0,8 mil millones de parámetros en arquitectura transformer densa, desarrollado conjuntamente por Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation, y publicado en zenlm.io bajo licencia Apache-2.0. Su propósito es ofrecer inferencia de texto y conversación en entornos con recursos muy limitados, incluido hardware de consumo, manteniendo una huella de memoria mínima.

La versión `zenlm/zen6-nano-mlx` es una cuantización a 4 bits (group size 64) del modelo canónico en BF16 de 16 bits, empaquetada en formato MLX para ejecución en Apple Silicon. El repositorio ocupa 5,3 GB e incluye recibos de verificación de integridad (`SHA256SUMS`, `eval_receipts/`) generados con el gatekeeper en Rust `hanzo-gate 0.2.0` y `hanzo-packager`.

Es relevante ahora como opción de despliegue local para tareas de generación de texto y conversación en portátiles y dispositivos Apple con presupuesto de memoria reducido, con una licencia permisiva que no restringe el uso comercial ni la redistribución.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso |
| Parametros totales | 0,8 B (según la model card; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (group size 64), cuantización MLX; referencia canónica en BF16 de 16 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repositorio MLX), tamaño del repo 5,3 GB |

## Arquitectura y entrenamiento

Se trata de un transformer denso de 0,8 B de parámetros con una alineación canónica en BF16 de 16 bits descrita por el autor como "KL-locked alignment", posteriormente recuantizada a 4 bits mediante el pipeline de MLX con tamaño de grupo 64. La etiqueta `qwen3_5` del repositorio apunta a que la familia base deriva de la arquitectura Qwen 3.5, aunque la model card no detalla capas, dimensión de atención ni estrategia de RoPE.

El autor no publica el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF, DPO o ajuste por preferencias. La verificación de integridad se realizó con herramientas propias en Rust (`hanzo-gate 0.2.0`, `hanzo-packager`) y quedan recibos en `eval_receipts/`.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento básico y generación de código, en línea con la familia Qwen 3.5 de la que procede la arquitectura, aunque la model card no lo detalla explícitamente.
- Ejecución nativa en Apple Silicon mediante MLX.
- Cuantización 4-bit orientada a reducir huella de memoria.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Autocompletado y redacción asistida en portátiles Apple Silicon: el modelo en 4 bits MLX se ejecuta localmente sin conexión a la red, útil para editores y herramientas de escritura con requisitos de privacidad.
- Chatbot de soporte en local con conversación multi-turno: la etiqueta `conversational` y el pipeline `text-generation` permiten integrarlo en una API local sin enviar datos a terceros.
- Clasificación y resumen de documentos cortos en pipelines internos: con 0,8 B de parámetros el coste por inferencia es bajo, apto para procesar lotes de tickets, correos o notas.
- Prototipado rápido de aplicaciones de IA en escritorio: permite probar prompts y flujos antes de migrar a modelos mayores, usando la misma interfaz MLX.
- Generación de texto en dispositivos con memoria restringida: la cuantización a 4 bits con group size 64 reduce la huella frente al BF16 canónico, haciendo viable la ejecución en GPU integrada o memoria unificada.
- Filtrado y moderación en primera línea: un modelo pequeño puede descartar o marcar contenido antes de pasar por un modelo mayor, reduciendo el coste de inferencia del modelo grande.
- Evaluación reproducible y verificación de artefactos: los recibos `eval_receipts/` y `SHA256SUMS` permiten auditar la integridad del paquete en entornos regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para inferencia; el repositorio MLX ocupa 5,3 GB en disco.
- GPU recomendadas: no disponible; MLX está orientado a Apple Silicon (series M de Apple).
- Cabe en GPU de consumo: no disponible de forma explícita; la naturaleza de edge model de 0,8 B en 4 bits indica que sí, pero no se aporta medición.
- Opciones de despliegue: MLX (librería declarada), compatible con entornos MLX de Apple; vLLM, llama.cpp, Ollama o TGI no están indicados en la información.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de comparaciones publicadas por el autor para modelos equivalentes.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 6 Nano 0.8B (zenlm/zen6-nano-mlx) | 0,8 B | No disponible | safetensors / MLX 4-bit | Apache-2.0 | Hugging Face |
| Alternativas de 1 B o menos | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que no hay evidencia cuantitativa de calidad en tareas estándar (MMLU, HumanEval, GSM8K).
- La longitud de contexto no está documentada, lo que complica el diseño de pipelines con ventanas largas.
- El repertorio de idiomas no está documentado; no se puede asumir un rendimiento fiable en castellano ni en otros idiomas distintos de los usados implícitamente en entrenamiento.
- El recuento de parámetros (0,8 B) es el declarado en la model card y el propio repositorio indica que el recuento no está verificado.
- Al estar cuantizado a 4 bits, la calidad puede degradarse respecto al modelo canónico en BF16, especialmente en tareas de razonamiento y matemáticas.
- Riesgo de alucinación intrínseco a un modelo de 0,8 B; no se aportan datos de mitigación.
- La model card no menciona mitigaciones de sesgo ni auditoría de contenido.
- Aunque la licencia Apache-2.0 permite uso comercial y redistribución, se recomienda revisar `LICENSE` y `NOTICE` del repositorio por requisitos de atribución.
- La versión publicada está optimizada para MLX; en plataformas no Apple se requeriría otra conversión del modelo canónico.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen6-nano-mlx
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- ZenLM: https://zenlm.io
- LinkedIn Antje Worring (CEO): https://www.linkedin.com/in/antje-worring/
- LinkedIn Zach Kelling (Founding CTO): https://www.linkedin.com/in/zeekay/
