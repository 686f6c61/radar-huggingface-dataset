# Shadoq/Triq-27B-A3B-v1

## Resumen

Triq-27B-A3B-v1 es un modelo de lenguaje ternario (estilo BitNet b1.58) desarrollado por Shadoq, publicado como vista previa de investigación. Se construye sobre la arquitectura de Qwen/Qwen3.6-35B-A3B y aplica una conversión ternaria a la práctica totalidad de sus capas lineales: cada peso de las proyecciones de atención y de los expertos enrutados toma valores -1, 0 o +1 multiplicados por una escala absmean por grupo de 64 pesos. El resultado es un modelo de 27.553.625.216 parámetros (27,6B), de los cuales aproximadamente el 87 % son ternarios, lo que reduce el peso en BF16 de 55,1 GB a un GGUF de 13 GB.

El modelo emplea una arquitectura híbrida basada en el diseño Qwen4 (`qwen4_exp`): 40 capas organizadas en bloques de tres capas de atención lineal (Gated DeltaNet) y una capa de atención dispersa (Qwen Sparse Attention), cada una seguida de una mezcla de expertos con 180 expertos y 8 activos por token. Incorpora además innovaciones de Qwen3.8-Flash-Next como flujos residuales con compuertas (gated residual streams, derivados de Hyper-Connections) y una tabla de embeddings n-grama. El modelo se entrenó mediante conversión capa por capa seguida de siete etapas de ajuste con aproximadamente 40M de tokens en dos máquinas DGX Spark.

Su relevancia radica en demostrar que es posible llevar un MoE de gran tamaño a precisión ternaria manteniendo un rendimiento razonable en predicción de siguiente token (bits por byte de 0,869 frente a 0,767 del modelo completo en BF16) y logrando velocidades de generación de unos 74 tokens por segundo en una DGX Spark con Ollama, el doble que Qwen3.8 27B en cuantización de 4 bits. No obstante, el propio autor lo describe como un modelo de investigación, no como un asistente de propósito general terminado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE basado en Qwen4 (`qwen4_exp`): 40 capas en bloques de 3 de atención lineal (Gated DeltaNet) + 1 de atención dispersa (QSA), con flujos residuales con compuertas y embeddings n-grama |
| Parametros totales | 27.553.625.216 (27,6B) |
| Parametros activos | 8 de 180 expertos por token (número exacto de parámetros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos ternarios nativos (-1, 0, +1 con escala absmean por grupo de 64); GGUF de 13 GB; BF16 del modelo original (55,1 GB); activaciones redondeadas a 8 bits por token |
| Idiomas soportados | no disponibles (el entrenamiento incluye inglés y polaco según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La arquitectura combina atención lineal recurrente (Gated DeltaNet, con estado recurrente y memoria constante por token) con atención dispersa Qwen Sparse Attention, que usa un indexador ligero para seleccionar bloques relevantes del contexto. Cada capa va seguida de una mezcla de expertos con 180 expertos enrutados más un experto compartido, enrutamiento top-8 y una pérdida de equilibrio de carga. Los flujos residuales se ensanchan en 4 ramas con lecturas y escrituras controladas por compuertas dinámicas, y se añade una tabla de embeddings n-grama consultada desde el contexto local. Las proyecciones de atención (q, k, v, o y entrada/salida de atención lineal) y los 180 expertos enrutados por capa son ternarios; el experto compartido, los routers, las hiperconexiones, la memoria n-grama, los embeddings y la capa de salida permanecen en precisión completa. Las entradas a las matrices ternarias se rotan mediante una transformada de Hadamard (estilo QuaRot) y se redondean a 8 bits por token.

El entrenamiento se realizó en siete etapas sobre dos máquinas DGX Spark, con un total de aproximadamente 40M de tokens. La etapa 0 consistió en una conversión capa por capa: cada una de las 40 capas recibió pesos ternarios y se entrenó aislada durante 100 pasos para reproducir la salida de la capa en precisión completa, con escalas por grupo de 128 pesos. Las etapas 1 a 5 entrenaron grupos de capas y luego el modelo completo con actualizaciones de bajo rango en los expertos, y finalmente solo las escalas (regrupadas de 128 a 64 pesos). Las etapas 6 y 7 se centraron en conversación, código, matemáticas y llamadas a herramientas, con destilación desde el modelo en precisión completa (top-32 logits, peso de destilación 0,7). Los datos incluyen FineWeb-Edu, FineWeb2-HQ, FineWeb-2 (polaco), smoltalk2, tulu-3, OpenCoder, Dolci (polaco), Hermes function calling y GSM8K.

## Capacidades

- Generación de texto conversacional en inglés y polaco, con plantilla de chat y modo de pensamiento desactivado durante el entrenamiento de chat.
- Razonamiento de múltiples pasos y matemáticas, con datos de GSM8K en el entrenamiento.
- Generación de código, con el corpus OpenCoder y codeparrot en el mezclado de datos.
- Llamada a funciones y herramientas (tool calling), gracias al dataset Hermes function calling.
- Capacidad multilingüe limitada: el autor solo documenta inglés y polaco.
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito en la información disponible.
- No se especifica soporte de agentes autónomos más allá del tool calling.

## Casos de uso

- Investigación en cuantización ternaria: el modelo sirve como banco de pruebas para estudiar el impacto de BitNet b1.58 en arquitecturas MoE híbridas, comparando bits por byte y calidad frente al modelo base en BF16.
- Despliegue en hardware de bajo consumo: con un GGUF de 13 GB y unos 74 tokens/s en una DGX Spark con Ollama, es adecuado para prototipos en estaciones de trabajo con recursos limitados.
- Generación de texto en inglés y polaco: útil para tareas de redacción y resumen en esos dos idiomas, dado el mezclado de FineWeb-2 y Dolci en el entrenamiento.
- Asistencia conversacional experimental: la etapa 6 se entrenó con plantilla de chat, por lo que puede emplearse en demos de diálogo multi-turno, aunque el autor advierte que no es un asistente terminado.
- Integración con pipelines de tool calling: el entrenamiento con Hermes function calling permite probar flujos de llamadas a funciones en entornos de investigación.
- Evaluación comparativa de arquitecturas híbridas: sirve para medir el rendimiento de la combinación Gated DeltaNet + QSA + MoE frente a transformers densos en tareas de código y matemáticas.
- Docencia y experimentación con destilación: el esquema de conversión capa por capa y destilación con top-32 logits es replicable como caso de estudio.

## Benchmarks y rendimiento

La model card solo proporciona la métrica de bits por byte (T8) en predicción de siguiente token sobre texto reservado, donde menor es mejor. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

| Metrica | Triq-27B-A3B-v1 | Modelo base en BF16 |
|---|---|---|
| Bits por byte (T8, texto reservado) | 0,869 (tras etapa 7) | 0,767 |
| Bits por byte tras etapa 0 (conversión) | 1,061 | — |
| Bits por byte tras etapa 5 (escalas) | 0,842 | — |
| Velocidad en DGX Spark con Ollama | ~74 tokens/s | Qwen3.8 27B en 4 bits: ~37 tokens/s (la mitad) |

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF ocupa 13 GB, por lo que se necesita al menos 14-16 GB de VRAM para cargarlo completo en GPU; el modelo en BF16 requiere 55,1 GB.
- GPU recomendadas: DGX Spark (medición oficial del autor), A100 40/80 GB, H100 para el formato BF16; RTX 4090 (24 GB) puede alojar el GGUF de 13 GB.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 (24 GB) y tarjetas con 16 GB o más para el GGUF.
- Opciones de despliegue: Ollama (medido por el autor), llama.cpp para GGUF, transformers para safetensors; no se confirma soporte de vLLM ni TGI en la información disponible.
- Latencia y throughput: aproximadamente 74 tokens/s en una DGX Spark con Ollama, el doble que Qwen3.8 27B en cuantización de 4 bits por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Triq-27B-A3B-v1 | 27,6B (8/180 expertos) | no disponible | Ternaria (1,58 bits) + escalas | Apache 2.0 | Hugging Face, GGUF |
| Qwen/Qwen3.6-35B-A3B (base) | 35B (MoE) | no disponible | BF16 | no disponible | Hugging Face |
| Qwen3.8 27B | 27B | no disponible | 4 bits en Ollama | no disponible | Ollama |

La comparación cuantitativa con alternativas ternarias como BitNet b1.58 no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo de vista previa de investigación: el autor indica explícitamente que no es un asistente de propósito general terminado.
- Degradación medible frente al modelo base: el bits por byte empeora de 0,767 (BF16) a 0,869 tras el entrenamiento ternario, lo que refleja pérdida de calidad en la predicción.
- Idiomas limitados: solo se documentan inglés y polaco; no hay datos sobre otros idiomas.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de seguridad.
- Sesgos: no se documentan análisis de sesgos; los datos de entrenamiento (FineWeb, tulu-3, smoltalk2) pueden introducir sesgos propios de corpus web.
- Contexto: la longitud de contexto no está especificada, lo que impide planificar despliegues con ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3.6-35B-A3B conviene verificar las condiciones del modelo base.
- Tool calling y agentes: aunque se entrenó con datos de llamadas a funciones, no hay evaluación publicada de fiabilidad en producción.
- Solo 264 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shadoq/Triq-27B-A3B-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio QwenLM/Qwen4: https://github.com/QwenLM/Qwen4
- BitNet b1.58 (paper): https://arxiv.org/abs/2402.17764
- Gated Delta Networks (paper): https://arxiv.org/abs/2412.06464
- Hyper-Connections (paper): https://arxiv.org/abs/2409.19606
- Engram (paper): https://arxiv.org/abs/2601.07372
- Switch Transformers (paper): https://arxiv.org/abs/2101.03961
- QuaRot (paper): https://arxiv.org/abs/2404.00456
- Resumen de arquitectura Qwen4-35B-A3B: https://sebastianraschka.com/llm-architecture-gallery/models/qwen4-35b-a3b/
