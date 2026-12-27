# ultimate-1113/OkiAI-Sarashina-3B-MLX-8bit

## Resumen

OkiAI Sarashina 3B MLX 8bit es una cuantización en 8 bits del modelo OkiAI Sarashina 3B, un ajuste fino de `sbintuitions/sarashina2.2-3b-instruct-v0.1` orientado a responder preguntas factuales breves en japonés sobre el contenido de la Wplace 沖ノ鳥島 Wiki, una wiki de contenido ficticio. El modelo está desarrollado por el usuario de Hugging Face `ultimate-1113` y se distribuye exclusivamente en formato MLX (biblioteca `mlx-lm`), pensado para ejecutarse en Apple Silicon.

La arquitectura subyacente es la del modelo Sarashina 2.2 3B instruct de SB Intuitions, un transformer decoder-only tipo Llama con 3.355.609.600 parámetros, mantenido en esta versión mediante cuantización de grupo de tamaño 64 en modo affine, con un tamaño de repositorio de 3,57 GB. La longitud de contexto, los tipos de cuantización alternativos y otras especificaciones técnicas del modelo base no se detallan en la información disponible.

El modelo es relevante como ejemplo de ajuste fino y cuantización de un modelo japonés pequeño para una tarea muy acotada de question answering de un solo turno, con evaluación exhaustiva por coincidencia exacta sobre un conjunto de hechos de la wiki. Su utilidad fuera de ese dominio es limitada, ya que el autor advierte explícitamente que contiene información ficticia y que no es apto para consultar hechos del mundo real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (Sarashina 2.2 3B instruct) |
| Parámetros totales | 3.355.609.600 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8 bits, grupo de tamaño 64, método affine (versiones adicionales en BF16, MLX 4bit y GGUF referenciadas) |
| Idiomas soportados | Japonés (ja) |
| Licencia | MIT |
| Formato de pesos | Safetensors en formato MLX (biblioteca `mlx`) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `sbintuitions/sarashina2.2-3b-instruct-v0.1` en BF16. Sobre esa base se realizó una cuantización a 8 bits con `mlx_lm`, con grupo de tamaño 64 y modo affine, generando un paquete de aproximadamente 3,57 GB para ejecución en Apple Silicon (aunque el autor indica que la verificación se hizo con MLX sobre Linux y que Metal en Mac no se probó).

El ajuste fino se realizó en dos fases sobre el modelo base. Primero, continuación de pretraining sobre el texto de 469 artículos locales de la Wplace 沖ノ鳥島 Wiki (divididos en 963 fragmentos), dos épocas. Después, entrenamiento supervisado tipo QA durante 15 épocas con QLoRA de rango 32 y alpha 64, integrando las actualizaciones de 224 capas de proyección en 32 capas sobre los pesos base congelados. El conjunto QA se generó con Codex GPT-6 a partir de reglas basadas en las tablas y artículos originales, validando que la respuesta fuese un fragmento contiguo del texto fuente; se usaron 17.413 de 18.132 preguntas verificadas. No se realizó revisión humana de todos los ejemplos. El tokenizer incluido es un Unigram de Sarashina, no un BPE de Llama.

## Capacidades

- Respuestas factuales breves de un solo turno sobre entradas concretas (estaciones, fechas de apertura, resultados de carreras) de la Wplace 沖ノ鳥島 Wiki.
- Generación de texto y conversación en japonés básica, heredada del modelo base instruct.
- Cuantización 8 bits con grupo 64 y afinidad con el stack MLX (`mlx-lm`).
- Soporte de chat template mediante `apply_chat_template` del tokenizer incluido.
- No incluye soporte documentado de tool calling, agentes, visión ni audio.
- No se ha documentado modo "thinking" ni capacidades multilingües más allá del japonés.

## Casos de uso

- Consulta de datos concretos de la wiki ficticia: el modelo responde 79/100 en preguntas coloquiales de QA con coincidencia exacta, por lo que puede usarse como capa de consulta rápida para los campos tabulares de la wiki.
- Asistente offline en Mac con Apple Silicon: al ser un paquete MLX de 8 bits de 3,57 GB, se puede ejecutar en local con `mlx-lm` sin GPU dedicada, útil para demonstraciones o prototipos de QA en japonés.
- Validación de formato de respuesta: la evaluación por coincidencia exacta con normalización de anchura y espacios sugiere que el modelo produce salidas muy controladas cuando el prompt pide un dato concreto, útil para pipelines de extracción con formato fijo.
- Pruebas de robustez de cuantización: útil como caso de estudio de cómo una cuantización 8 bits MLX de un modelo japonés de 3B preserva respuestas exactas sobre un dominio cerrado (79/100, 17/20, 227/228 y 16/16 en las cuatro categorías de evaluación).
- Ajuste fino y cuantización reproducibles: el model card documenta íntegramente el proceso (QLoRA rank 32, alpha 64, dos épocas de pretraining y 15 de SFT), sirviendo como plantilla para adaptar Sarashina 2.2 a dominios muy especializados.
- Evaluación de alucinación en dominios ficticios: por diseño, el modelo tiende a responder con seguridad sobre datos inventados, lo que lo convierte en un caso útil para estudiar cómo detectar contaminación de datos ficticios en modelos pequeños.
- Chat template y tokenizer: útil para experimentar con el tokenizer Unigram de Sarashina y comprobar que sustituirlo por un BPE de Llama altera los tokens de entrada, según advierte el autor.

## Benchmarks y rendimiento

Tabla de evaluación del autor, con criterio de coincidencia exacta tras eliminar espacios externos:

| Formato | Preguntas coloquiales | Otra forma de preguntar | Parafraseo no visto | Valores actualizados |
|---|---:|---:|---:|---:|
| MLX 8bit | 79 / 100 | 17 / 20 | 227 / 228 | 16 / 16 |

Evaluación adicional con problemas fijos, respuestas cortas y juez automático Codex GPT-6:

| Tarea | MLX 8bit |
|---|---:|
| Parafraseo de hechos aprendidos | 51 / 60 |
| Artículos solo con cuerpo vista en entrenamiento | 3 / 20 |
| Reconocer datos no determinados como "desconocido" | 11 / 25 |
| Reconocer que no es verificable frente a la realidad | 0 / 9 |

Notas del autor: los 16 valores actualizados incluyen 12 de resultados de carreras de caballos con solapamiento con otros conjuntos; normalizando anchura y espacios, las preguntas coloquiales llegan a 80/100. La longitud máxima fue de 96 tokens para MLX y GGUF y de 256 para BF16 en la evaluación fija. Estas cifras no representan la exactitud sobre la wiki completa.

## Requisitos de hardware

- Tamaño del paquete MLX 8 bits: aproximadamente 3,57 GB (repositorio de 3,6 GB), por lo que cabe en un Mac con Apple Silicon de memoria unificada de 8 GB o superior.
- Diseñado y verificado para MLX (Apple Silicon). El autor advierte que la verificación se hizo en Linux con MLX y que Metal en Mac no está probado.
- No se recomienda su uso en CUDA: no se distribuye en safetensors genéricos ni en GGUF en este repositorio (aunque el autor referencia versiones GGUF, BF16 y MLX 4bit en otros repositorios).
- Opciones de despliegue: `mlx-lm` (con `mlx`, `transformers`, `tokenizers`, `sentencepiece` a versiones fijadas en el model card). No hay instrucciones ni compatibilidad documentada con vLLM, TGI, Ollama o llama.cpp en la información disponible.
- Latencia y throughput: no disponibles. La evaluación se hizo con generación a `temp=0.0` y `max_tokens=96` uno a uno.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| OkiAI Sarashina 3B MLX 8bit | 3,35 B | no disponible | MIT | MLX 8-bit | Cuantizado de OkiAI Sarashina 3B |
| OkiAI Sarashina 3B (base) | 3,35 B | no disponible | MIT | BF16 safetensors | Referenciado en el model card |
| OkiAI Sarashina 3B MLX 4bit | 3,35 B | no disponible | MIT | MLX 4-bit | Referenciado en el model card |
| OkiAI Sarashina 3B GGUF | 3,35 B | no disponible | MIT | GGUF | Referenciado en el model card |
| sbintuitions/sarashina2.2-3b-instruct-v0.1 | 3,35 B | no disponible | MIT | safetensors | Modelo base upstream |

No se dispone de datos comparativos de benchmarks frente a los modelos base o frente a otros modelos japoneses de 3B en la información proporcionada. La única comparación cuantitativa (MLX 8bit frente a otros formatos) emplea el mismo conjunto fijo del autor, con la salvedad de que BF16 se evaluó con un máximo de 256 tokens y MLX/GGUF con 96.

## Limitaciones y advertencias

- El contenido entrenado incluye información ficticia de la Wplace 沖ノ鳥島 Wiki: el modelo puede afirmar con seguridad valores inventados y tiene dificultad para distinguir la wiki de hechos del mundo real.
- El autor advierte explícitamente de que no es apto para consultar hechos o personas reales.
- Riesgo de alucinación: en evaluación, acertó solo 3/20 artículos de cuerpo visto y 0/9 al negarse a afirmar no verificabilidad; tendencia a inventar cuando la respuesta no está en el material de entrenamiento.
- El entrenamiento SFT no pasó por revisión humana completa (18.132 QA generados con Codex GPT-6, 17.413 usados).
- Las actualizaciones de la wiki no se reflejan automáticamente; el material se capturó el 27 de diciembre de 2026.
- No se incluyen el texto original, los QA de entrenamiento ni los registros de evaluación; el modelo puede reproducir expresiones de entrenamiento.
- Soporte de idioma limitado al japonés; no hay información sobre multilingüe, tool calling ni agentes.
- Licencia MIT, compatible con uso comercial, pero los pesos base de Sarashina mantienen su propia licencia MIT, también embebida en el repo.
- No verificado en Metal de Mac según el propio autor; cualquier uso en producción fuera de MLX requeriría conversión a otra biblioteca.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ultimate-1113/OkiAI-Sarashina-3B-MLX-8bit
- Modelo base OkiAI Sarashina 3B (BF16): https://huggingface.co/ultimate-1113/OkiAI-Sarashina-3B
- Versión MLX 4bit: https://huggingface.co/ultimate-1113/OkiAI-Sarashina-3B-MLX-4bit
- Versión GGUF: https://huggingface.co/ultimate-1113/OkiAI-Sarashina-3B-GGUF
- Modelo base upstream en Hugging Face: https://huggingface.co/sbintuitions/sarashina2.2-3b-instruct-v0.1
- Fuente de conocimiento (Wplace 沖ノ鳥島 Wiki): https://tech.wplaceoki.com/product/database/okidev/wiki/okinotorist/overview.md
