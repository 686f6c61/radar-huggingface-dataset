# Xylolabs/DaisyRose-27B-MLX-8bit

## Resumen

DaisyRose-27B MLX 8-bit es una conversión cuantizada a 8 bits del modelo RadixArk/DaisyRose-27B, publicada por Xylolabs para su ejecución en Apple Silicon mediante el framework MLX. El modelo base es un transformer de tipo qwen3_5 con 26.895.993.856 parámetros totales (aproximadamente 27 mil millones), orientado a generación de texto y conversación. La conversión omite explícitamente la torre de visión del modelo original, por lo que esta variante es exclusivamente de texto.

La relevancia de esta ficha radica en que ofrece una ruta práctica para ejecutar un modelo de ~27B en hardware de consumo de Apple (Mac Studio con memoria unificada de 64 GB o superior) manteniendo una fidelidad alta respecto al modelo BF16 original. Según la model card, la cuantización 8-bit alcanza una divergencia KL media de 0.001034 en WikiText-2 y un 97.89% de acuerdo top-1, lo que la sitúa muy cerca del modelo sin cuantizar.

El repositorio ocupa 28.6 GB y se distribuye bajo licencia Apache 2.0. Está pensado para desarrolladores que trabajan en ecosistema macOS y quieren desplegar localmente un modelo conversacional de gran tamano sin depender de GPUs NVIDIA ni de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5) |
| Parametros totales | 26.895.993.856 (~26.9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 256K segun hardware (128K en 36 GB) |
| Tipos de cuantizacion | 8-bit (esta variante); existe variante 4-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx-lm 0.32.2 |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia qwen3_5, lo que implica una arquitectura transformer con las innovaciones propias de esa familia. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; estos datos deben consultarse en la model card del modelo base RadixArk/DaisyRose-27B, que no forma parte de la información proporcionada.

La contribución específica de esta variante es la conversión a MLX y la cuantización a 8 bits realizada por Xylolabs, que además documenta la fidelidad de la cuantización mediante divergencia KL y acuerdo top-1 frente a BF16 en tres conjuntos de evaluación (WikiText-2, chat y texto reservado). La conversión elimina la torre de visión, de modo que el modelo resultante es solo de texto.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y respuesta a instrucciones, heredado del modelo base qwen3_5.
- Capacidad multilingüe: no confirmada en la información disponible.
- Tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Visión: no soportada en esta variante (la conversión omite la torre de visión).
- Modo thinking: no confirmado en la información disponible.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede gestionar diálogos multi-turno con contexto de hasta 256K tokens en equipos con 64 GB o más de memoria unificada, lo que permite mantener conversaciones largas con historial extenso sin salir del equipo.
- Procesamiento de documentos largos: con ventanas de 128K-256K tokens, es adecuado para resumir, extraer información o responder preguntas sobre contratos, informes o bases de código extensas en un Mac Studio.
- Generación y revisión de texto en producción editorial: la alta fidelidad de la cuantización 8-bit (98.54% de acuerdo top-1 en texto reservado) permite usar el modelo para tareas de redacción y corrección donde la degradación respecto a BF16 debe ser mínima.
- Prototipado de aplicaciones de IA sin GPU NVIDIA: desarrolladores que trabajan en ecosistema Apple pueden integrar el modelo vía mlx-lm en sus pipelines locales para pruebas y demos.
- Investigación en cuantización: el repositorio incluye métricas de divergencia KL y top-1 que sirven como referencia para estudiar el impacto de la cuantización 8-bit frente a 4-bit en modelos de ~27B.
- Chatbot de soporte interno con datos sensibles: al ejecutarse localmente, permite desplegar un asistente sin enviar datos a servicios externos, siempre que se valide el comportamiento del modelo base en el dominio concreto.
- Evaluación comparativa de modelos qwen3_5: útil para investigadores que quieran comparar el rendimiento de la familia en hardware Apple frente a otras plataformas.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización (divergencia KL media respecto a BF16 y acuerdo top-1), no benchmarks de tareas estándar como MMLU o HumanEval.

| Metrica | MLX 8-bit | MLX 4-bit |
|---|---:|---:|
| Tamano | 28.58 GB | 15.49 GB |
| WikiText-2 KL | 0.001034 | 0.019141 |
| WikiText-2 top-1 | 97.89% | 93.520% |
| Chat KL | 0.002293 | 0.030330 |
| Chat top-1 | 98.62% | 94.820% |
| Held-out KL | 0.001117 | 0.037781 |
| Held-out top-1 | 98.54% | 93.598% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 28.58 GB para los pesos 8-bit; se recomienda al menos 64 GB de memoria unificada para contexto largo.
- Hardware recomendado según la model card: Mac Studio M5 Max (40-core GPU) con 64 GB, Mac Studio M5 Ultra con 96 GB o superior, hasta 512 GB.
- En 36 GB de memoria unificada (M5 Max, 32-core GPU) el autor recomienda la variante 4-bit (15.49 GB) con contexto de 128K.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) en 8-bit; requeriría la variante 4-bit o cuantizaciones adicionales.
- Despliegue: mlx-lm 0.32.2 (`mlx_lm.generate`, `mlx_lm.chat`). No se documentan opciones para vLLM, llama.cpp, Ollama o TGI en esta variante MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DaisyRose-27B MLX 8-bit (este) | ~26.9B | 128K-256K | MLX safetensors | Apache 2.0 | Hugging Face, 80 descargas |
| DaisyRose-27B MLX 4-bit (mismo autor) | ~26.9B | 128K-256K | MLX safetensors | Apache 2.0 | Hugging Face |
| RadixArk/DaisyRose-27B (base) | ~26.9B | no disponible | safetensors BF16 | no disponible | Hugging Face |

No se dispone de datos de rendimiento en tareas estándar para comparar con modelos de la misma categoría; la comparación se limita a tamano, formato y licencia dentro de la propia familia.

## Limitaciones y advertencias

- Esta variante no incluye visión: la conversión omite la torre de visión del modelo base.
- Solo funciona en ecosistema Apple Silicon mediante MLX; no es portable directamente a CUDA sin reconversión.
- La cuantización 8-bit introduce una degradación pequena pero no nula frente a BF16 (KL de 0.001-0.002 según conjunto).
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas específicas; deben evaluarse a partir del modelo base.
- Aunque la licencia es Apache 2.0, conviene revisar el NOTICE y la licencia del modelo base RadixArk/DaisyRose-27B antes de uso comercial.
- El contexto máximo de 256K depende de la memoria disponible; en configuraciones de 36 GB se limita a 128K.
- Modelo con pocas descargas (80) y sin likes: ecosistema de validación limitado, conviene probar exhaustivamente antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/DaisyRose-27B-MLX-8bit
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Variante 4-bit: https://huggingface.co/Xylolabs/DaisyRose-27B-MLX-4bit
- BENCHMARKS.md: https://huggingface.co/Xylolabs/DaisyRose-27B-MLX-8bit/blob/main/BENCHMARKS.md
- MLX: https://github.com/ml-explore/mlx
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
