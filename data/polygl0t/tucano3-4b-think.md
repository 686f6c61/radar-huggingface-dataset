# Polygl0t/Tucano3-4B-Think

## Resumen

Tucano3-4B-Think es un modelo de razonamiento de 3.765.198.336 parámetros desarrollado por Polygl0t (Universidad de Bonn), derivado de Tucano3-4B-Base mediante ajuste fino supervisado (SFT) sobre datos de razonamiento y posterior optimización de preferencias con APO. Está orientado al portugués como idioma principal, con soporte de inglés y código, y emplea una arquitectura transformer decoder-only (`Qwen3ForCausalLM`) con atención completa en las 36 capas.

Su rasgo diferencial es que el razonamiento se genera en portugués: antes de responder, el modelo escribe una traza entre etiquetas think y, a continuación, la respuesta final. El razonamiento está activado por defecto y no existe un interruptor para desactivarlo. Además, incorpora un tokenizador diseñado específicamente para portugués (51.440 tokens) y una ventana de contexto de 32.768 tokens, lo que lo hace relevante para aplicaciones en portugués que exigen cadenas de razonamiento largas y multi-paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Qwen3ForCausalLM`), atención completa en todas las capas |
| Parametros totales | 3.765.198.336 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (RoPE linear scaling, factor 4, `rope_theta` = 1.000.000) |
| Tipos de cuantizacion | BF16 (pesos originales); FP8 (repositorio Think-FP8); GGUF BF16, Q8_0 y Q4_K_M (repositorio Think-GGUF) |
| Idiomas soportados | Portugués (principal), inglés, código |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |
| Capas / hidden size / MLP size | 36 / 2.560 / 9.728 |
| Atención | 32 cabezas de consulta, 8 cabezas KV (GQA), head dim 128 |
| Vocabulario | 51.440 tokens (tokenizador Tucano), embeddings de entrada/salida atados |
| Precisión de entrenamiento | BF16 en precisión mixta con matmuls TF32 |
| Librerías probadas | `transformers>=5.14.0`, `vllm>=0.28.0` |
| Plantilla de chat | Estilo ChatML (`<\|im_start\|>role` ... `<\|im_end\|>`) |
| Tokens especiales | `<\|im_start\|>` (BOS, id 1), `<\|im_end\|>` (EOS, id 2), `<\|pad\|>` (id 49109), `<\|unk\|>` (id 0) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3, con 36 capas, dimensión oculta de 2.560 y tamaño MLP de 9.728. La atención usa Grouped Query Attention (GQA) con 32 cabezas de consulta y 8 cabezas KV, con dimensión de cabeza de 128 y atención completa en todas las capas. El contexto se extiende hasta 32.768 tokens mediante escalado lineal de RoPE con factor 4 y `rope_theta` de 1.000.000. El tokenizador Tucano, de 51.440 tokens, está optimizado para portugués y comparte embeddings de entrada y salida.

El entrenamiento parte de Tucano3-4B-Base y se divide en dos fases: SFT sobre aproximadamente 3,1 millones de conversaciones de razonamiento (dataset `Polygl0t/gigaverbo-v3-sft`) y optimización de preferencias con APO sobre aproximadamente 339.000 pares (`Polygl0t/gigaverbo-v3-preferences`). El prompt de generación termina con `<\|im_start\|>assistant\n` seguido de la etiqueta de apertura de razonamiento, de modo que la traza se inicia automáticamente. Los registros de entrenamiento y validación por paso están publicados en el directorio `logs/` del repositorio.

## Capacidades

- Generación de texto en portugués e inglés, con razonamiento multi-paso explícito.
- Traza de razonamiento en portugués entre etiquetas think, activada por defecto y sin opción de desactivación.
- Seguimiento de instrucciones y conversación multi-turno mediante plantilla ChatML.
- Razonamiento matemático y de sentido común dentro de la traza de razonamiento.
- Generación de código (el modelo declara soporte de código entre sus idiomas).
- Tokenización eficiente de portugués gracias al tokenizador Tucano.
- Contexto largo de hasta 32.768 tokens para conversaciones y documentos extensos.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Atención al cliente en portugués: el modelo gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto, manteniendo el historial completo de la interacción y respondiendo en portugués con trazas de razonamiento que ayudan a depurar respuestas complejas.
- Asistencia educativa y tutoría: para preguntas de matemáticas o razonamiento lógico en portugués, la traza intermedia permite mostrar al estudiante el proceso de resolución, no solo la respuesta final.
- Generación y revisión de código en proyectos lusófonos: el modelo puede integrarse en pipelines de revisión o generación de código con comentarios y documentación en portugués, aprovechando su tokenizador optimizado para ese idioma.
- Análisis de documentos largos en portugués: con 32.768 tokens de contexto, es adecuado para resumir contratos, informes o artículos extensos y responder preguntas sobre ellos.
- Chatbot de soporte técnico interno: su formato ChatML y su compatibilidad con vLLM y TGI facilitan el despliegue como endpoint compatible con la API de OpenAI.
- Evaluación de razonamiento en investigación: al publicar registros de entrenamiento por paso y trazas en portugués, el modelo sirve como base para estudiar el razonamiento en lenguas distintas del inglés.
- Despliegue en entornos con recursos limitados: las versiones GGUF Q4_K_M y Q8_0 permiten ejecutar el modelo en GPU de consumo mediante llama.cpp u Ollama.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluación en BF16 sobre nueve benchmarks en portugués para la familia Tucano3 think. Los datos disponibles en la información proporcionada están parcialmente truncados; se muestran las filas completas disponibles:

| Benchmark | 0.5B | 1.5B | 4B (Tucano3-4B-Think) | 35B-A3B |
|---|---|---|---|---|
| BlueX | 29,35 | 45,62 | 64,81 | 81,08 |
| ENEM | no disponible | no disponible | no disponible | no disponible |

El resto de filas de la tabla no está disponible en la información proporcionada. La media ("Average") es la media simple de los nueve benchmarks, pero su valor no aparece en los datos disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 7,5 GB solo para pesos, más KV cache; con 32.768 tokens de contexto y GQA (8 cabezas KV, head dim 128, 36 capas) el KV cache añade varios GB adicionales.
- VRAM estimada en GGUF Q4_K_M: alrededor de 2,5-3 GB para pesos, apto para GPU de consumo de 8 GB o superiores según longitud de contexto.
- VRAM estimada en GGUF Q8_0: alrededor de 4-5 GB para pesos.
- GPU recomendadas: A100, H100 o L40S para BF16 con contexto largo y serving de alto throughput; RTX 4090 (24 GB) para BF16 con contexto moderado; RTX 3090/4080 para cuantizaciones GGUF.
- Cabe en GPU de consumo: sí, en formato GGUF Q4_K_M o Q8_0 en tarjetas de 8-16 GB; en BF16 requiere al menos 16 GB de VRAM para contexto corto.
- Opciones de despliegue: Transformers (>=5.14.0), vLLM (>=0.28.0), llama.cpp y aplicaciones compatibles con GGUF (Ollama, LM Studio), TGI (el repositorio incluye la etiqueta text-generation-inference).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tucano3-4B-Think | 3,77B | 32.768 | Apache 2.0 | Hugging Face (BF16, FP8, GGUF) |
| Tucano3-4B-Base | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Tucano3-1.5B-Think | ~1,5B (según tabla de benchmarks) | no disponible | no disponible | Hugging Face (familia Tucano3) |
| Tucano3-35B-A3B-Think | ~35B totales, ~3B activos (MoE, según nomenclatura) | no disponible | no disponible | Hugging Face (familia Tucano3) |

Los datos de parámetros, contexto y licencia de los modelos comparables de la familia Tucano3 no están disponibles en la información proporcionada, salvo la nomenclatura de tamaño. No se dispone de comparación con modelos de otras familias en la documentación consultada.

## Limitaciones y advertencias

- El razonamiento está activado por defecto y no puede desactivarse: todas las respuestas incluyen una traza en portugués, lo que incrementa el consumo de tokens y la latencia.
- La traza de razonamiento se genera siempre en portugués, incluso cuando la pregunta está en inglés, lo que puede resultar inadecuado para flujos en inglés.
- Idiomas soportados limitados a portugués, inglés y código; no se declara soporte multilingüe amplio.
- Riesgo de alucinación no cuantificado en la información disponible; no se han publicado evaluaciones de seguridad o de sesgos.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que requieran llamadas a herramientas.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el modelo se distribuye sin garantías.
- El modelo es reciente (creado en diciembre de 2026) y cuenta con 0 descargas y 0 likes en el Hub, por lo que la validación por parte de la comunidad es aún escasa.
- La tabla de benchmarks está parcialmente incompleta en la información disponible; no deben extrapolarse resultados de las filas ausentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Polygl0t/Tucano3-4B-Think
- Modelo base: https://huggingface.co/Polygl0t/Tucano3-4B-Base
- Versión FP8: https://huggingface.co/Polygl0t/Tucano3-4B-Think-FP8
- Versión GGUF: https://huggingface.co/Polygl0t/Tucano3-4B-Think-GGUF
- Dataset SFT: https://huggingface.co/datasets/Polygl0t/gigaverbo-v3-sft
- Dataset de preferencias: https://huggingface.co/datasets/Polygl0t/gigaverbo-v3-preferences
- Paper (arXiv): https://arxiv.org/abs/2603.03543
- Registros de entrenamiento: directorio `logs/` del repositorio en Hugging Face
