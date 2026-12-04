# pranil00/ONIX-Qwen2.5-1.5B-Instruct-GGUF

## Resumen

ONIX-Qwen2.5-1.5B-Instruct-GGUF es una cuantización en formato GGUF (concretamente Q5_K_M) del modelo Qwen2.5-1.5B-Instruct desarrollado por Alibaba Qwen, publicada por el usuario pranil00 bajo la etiqueta "ONIX Community". El modelo base es un transformer decoder-only de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) entrenado por Qwen para instrucciones y conversación, con una ventana de contexto nativa de 32.768 tokens en su versión original.

La relevancia de esta publicación radica en su empaquetado: convierte el modelo original en un fichero GGUF de 1,05 GB que puede ejecutarse en CPU o GPU de consumo mediante llama.cpp u Ollama, lo que permite desplegar un modelo conversacional multilingüe de tamaño pequeño en hardware modesto. La model card indica que la conversión de tensores fue verificada con llama.cpp sobre Apple Silicon Metal, aunque no aporta detalles adicionales sobre el proceso de cuantización más allá del formato Q5_K_M.

Se trata, por tanto, de una ficha de distribución más que de un modelo nuevo: no hay entrenamiento propio, ni fine-tuning, ni datos de evaluación específicos. La licencia Apache 2.0 del modelo base se mantiene, lo que facilita su uso comercial con las condiciones habituales de atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parámetros totales | 1.543.714.304 (~1,5 B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens) |
| Tipos de cuantización | Q5_K_M (único publicado en este repo) |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero Qwen2.5-1.5B-Instruct-Q5_K_M.gguf, 1,05 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-1.5B-Instruct, un transformer decoder-only de la familia Qwen2.5 con atención causal estándar, normalización RMSNorm, activación SwiGLU y embeddings de tokens compartidos con la cabeza de salida. Al tratarse de una cuantización, esta publicación no aporta información sobre el entrenamiento: no se detallan el número de tokens, la composición del dataset, ni si hubo RLHF, DPO o cualquier otra etapa de alineación. Esos datos corresponden a la model card original de Qwen, no a este repositorio.

La única innovación técnica atribuible a esta publicación es el proceso de conversión a GGUF y la cuantización Q5_K_M, que reduce el peso a 1,05 GB manteniendo una precisión razonable para inferencia en CPU. La model card afirma que la conversión de tensores fue verificada con llama.cpp, pero no se documenta la metodología de validación numérica (por ejemplo, comparación de perplejidad frente al modelo original).

## Capacidades

- Generación de texto conversacional multi-turno en formato chat, heredado de Qwen2.5-1.5B-Instruct.
- Razonamiento básico y resolución de problemas de complejidad baja o media, limitado por el tamaño del modelo.
- Generación de código y respuesta a preguntas técnicas sencillas.
- Aritmética y matemáticas elementales, con fiabilidad decreciente en problemas de varios pasos.
- Soporte de tool calling y function calling según el formato de plantilla de chat de Qwen2.5 (no verificado específicamente en esta cuantización).
- Capacidades multilingües heredadas del modelo base (el repositorio no declara idiomas concretos).
- No incluye visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistente conversacional local en portátiles: con 1,05 GB en Q5_K_M, el modelo cabe en RAM de cualquier equipo moderno y puede ejecutarse con Ollama o llama.cpp sin GPU dedicada, lo que lo hace adecuado para prototipos de chatbot de escritorio.
- Clasificación y extracción de información en texto: tareas de etiquetado, resumen corto o extracción de entidades en pipelines por lotes donde el coste por token importa más que la precisión máxima.
- Generación de código asistida en entornos con recursos limitados: autocompletado y explicación de fragmentos en editores o scripts, aceptable para lenguajes comunes y funciones cortas.
- Enrutamiento y preprocesamiento en sistemas RAG: uso como modelo barato para reformular consultas, decidir si se necesita recuperación o generar respuestas de fallback antes de escalar a un modelo mayor.
- Educación y demostraciones: despliegue en talleres o cursos para ilustrar cuantización GGUF, inferencia en CPU y comparación de calidad frente al modelo original en fp16.
- Prototipado de agentes simples: con soporte de tool calling según la plantilla de Qwen2.5, puede encadenar una o dos llamadas a herramientas en flujos de automatización doméstica o de oficina.
- Filtrado y moderación preliminar: primera pasada de clasificación de contenido en servidores modestos antes de derivar a modelos más grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones de perplejidad frente al modelo original en fp16 o frente a otras cuantizaciones.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: en torno a 1,2-1,5 GB para el fichero Q5_K_M más el contexto y el estado de la KV cache; con 4.096 tokens de contexto, el consumo total ronda los 2 GB.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre (GTX 1650, RTX 3050, RTX 4060, etc.); también funciona en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (`ollama run pranil00/ONIX-Qwen2.5-1.5B-Instruct-GGUF`), y servidores compatibles con la API de OpenAI mediante llama-server. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que no son la vía recomendada.
- Latencia y throughput: no disponibles en la información proporcionada. En CPU moderna se puede esperar decodificación interactiva para un modelo de este tamaño, pero no hay cifras publicadas en el repositorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ONIX-Qwen2.5-1.5B-Instruct-GGUF (Q5_K_M) | ~1,5 B | no disponible (base: 32.768) | GGUF | Apache 2.0 | Hugging Face, Ollama |
| Qwen/Qwen2.5-1.5B-Instruct (original) | ~1,5 B | 32.768 | safetensors | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct-GGUF (oficial) | ~1,5 B | 32.768 | GGUF (varias cuantizaciones) | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct | ~1,2 B | 128.000 | safetensors, GGUF | Llama 3.2 Community License | Hugging Face, Ollama |

La diferencia principal frente a la cuantización oficial de Qwen es la variedad de formatos (el repo oficial ofrece Q2 a Q8 y fp16) y el soporte; frente a Llama 3.2 1B, la licencia Apache 2.0 de Qwen es más permisiva para uso comercial sin restricciones adicionales.

## Limitaciones y advertencias

- Alucinación: con 1,5 B de parámetros, la tasa de afirmaciones inventadas es alta en preguntas factuales y en tareas de varios pasos; no es apto para dominios donde la exactitud sea crítica sin verificación externa.
- Sesgos: hereda los sesgos de los datos de entrenamiento de Qwen2.5, no documentados en este repositorio.
- Contexto: la model card no declara la longitud de contexto efectiva de esta cuantización; conviene verificar el valor de `n_ctx` configurado en llama.cpp u Ollama, ya que por defecto suele ser menor que los 32.768 tokens del modelo base.
- Idiomas: no se especifican idiomas soportados en el repositorio; el rendimiento en castellano dependerá de la cobertura del modelo base y no está validado aquí.
- Licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y la atribución correspondiente al modelo base Qwen.
- Procedencia: la publicación la firma un usuario individual bajo la etiqueta "ONIX Community"; no hay verificación independiente de la integridad de los tensores más allá de la afirmación de la model card, por lo que en producción conviene validar la salida frente al modelo original.
- Cuantización única: solo se ofrece Q5_K_M, sin alternativas Q4 o Q8 para ajustar el equilibrio calidad/tamaño.
- Sin datos de evaluación: no hay benchmarks ni comparación de perplejidad que permitan cuantificar la pérdida de calidad respecto al modelo en fp16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-Qwen2.5-1.5B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio oficial GGUF de Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
