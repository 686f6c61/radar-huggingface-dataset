# s2naito/qwen3.5-0.8b-rag-sft-v4k-k1

## Resumen

s2naito/qwen3.5-0.8b-rag-sft-v4k-k1 es un ajuste fino por LoRA del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario s2naito. El modelo está especializado en respuesta corta a preguntas (short-answer QA) sobre recuperación aumentada (RAG) de Wikipedia en japonés, construido sobre un pipeline de recuperación en producción que combina fusión RRF de cuatro vías, un reranker Ruri, expansión de dos saltos basada en reglas y un selector de artículos entrenado específicamente.

Se trata de la cuarta iteración (v4k) de una línea de ajustes continuados: parte del adaptador de qwen3.5-0.8b-rag-sft-v4e y añade 530 preguntas genuinas de dos saltos concatenadas mecánicamente. Con 873 millones de parámetros, es un modelo compacto pensado para despliegue en entornos con recursos limitados, donde la especialización en el dominio japonés y el formato de respuesta breve importan más que la capacidad general.

Su relevancia radica en que demuestra un flujo de trabajo reproducible de ajuste fino orientado a un pipeline RAG concreto, con contextos construidos por el propio selector de artículos del autor. La licencia Apache-2.0 facilita su uso comercial, aunque las restricciones de los datos de entrenamiento (CC BY-SA 4.0) deben tenerse en cuenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), ajuste fino con LoRA sobre todas las capas lineales |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-0.8B) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el modelo base admite cuantizaciones estándar) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3.5 con 873 millones de parámetros. El ajuste se realizó mediante LoRA con `target_modules="all-linear"`, es decir, aplicando adaptadores de bajo rango a todas las capas lineales del modelo base. La versión v4k continúa el entrenamiento desde el adaptador de qwen3.5-0.8b-rag-sft-v4e durante una época adicional con tasa de aprendizaje 5e-05, semilla 42, sobre los datos de SFT v4e más 530 preguntas de dos saltos concatenadas mecánicamente (sin generación de texto, solo emparejamiento por coincidencia de cadenas).

Los datos de entrenamiento combinan JEMHopQA, JSQuAD/JGLUE, NIILC QA y cl-nagoya/auto-wiki-qa, todos ellos bajo licencia CC BY-SA 4.0, con contextos de recuperación extraídos de Distributed Wikipedia Chunks (derivado de Wikipedia japonesa). Los contextos se construyen con el pipeline de producción: RRF de cuatro vías con top-100, reranker Ruri, expansión de dos saltos basada en reglas, selección de artículos mediante el modelo qwen3.5-0.8b-rag-selector-v2 y `rerank_title_tail` con `CONTEXT_TOP_K=5`. No se reporta uso de RLHF ni DPO.

## Capacidades

- Generación de respuestas cortas y concisas a preguntas factuales en japonés, fundamentadas en contextos recuperados.
- Razonamiento de dos saltos: el modelo está entrenado específicamente para preguntas que requieren encadenar información de dos artículos distintos.
- Comprensión de contextos RAG estructurados con selección de artículos y ordenación por relevancia.
- Capacidad multilingüe limitada al japonés como idioma principal de entrenamiento y evaluación.
- No se documenta soporte explícito de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso autónomo más allá de la concatenación de dos saltos.
- No se documenta modo de pensamiento (thinking mode), visión ni audio.

## Casos de uso

- Atención al cliente sobre base de conocimiento en japonés: el modelo responde con precisión a preguntas frecuentes a partir de fragmentos recuperados de una base documental, aprovechando su entrenamiento específico en respuestas breves y fundamentadas.
- Búsqueda interna empresarial en japonés: integrado en un pipeline RAG, genera respuestas concisas a consultas de empleados sobre documentación interna, con contextos seleccionados por el mismo selector de artículos usado en entrenamiento.
- Asistentes de consulta sobre Wikipedia japonesa: responde preguntas de dos saltos (por ejemplo, datos que requieren cruzar dos artículos) con respuestas cortas y verificables.
- Sistemas de preguntas y respuestas educativas: útil en plataformas de estudio en japonés donde se necesita una respuesta directa y breve a preguntas factuales extraídas de material de referencia.
- Despliegue en entornos con recursos limitados: con menos de mil millones de parámetros, puede ejecutarse en GPUs de consumo o incluso en CPU con cuantización, lo que lo hace adecuado para prototipos y servicios de bajo coste.
- Evaluación de pipelines RAG: sirve como componente generador de referencia para medir la calidad de la recuperación (RRF, reranker, selector de artículos) en experimentos de investigación reproducibles.
- Generación de resúmenes factuales de dos saltos: en dominios donde la respuesta requiere combinar dos hechos de fuentes distintas, el modelo produce respuestas cortas y limpias sin formato de lista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GB en precisión completa (FP16/BF16) según el tamaño del repositorio; alrededor de 0,9-1,2 GB en cuantización de 8 bits y 0,5-0,7 GB en 4 bits (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16, como RTX 3060, RTX 4060, RTX 4090, A100 o H100; el modelo es muy ligero y no requiere GPUs de gama alta.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU consumer modernas e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI y transformers con PEFT, siempre que se cargue el adaptador LoRA o se fusionen los pesos.
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo se espera una latencia muy baja en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| s2naito/qwen3.5-0.8b-rag-sft-v4k-k1 | 873 M | no disponible | ja | Apache-2.0 | Especializado en RAG QA japonés de respuesta corta y dos saltos |
| Qwen/Qwen3.5-0.8B | ~0,8 B | no disponible | multilingüe | Apache-2.0 | Modelo base generalista; sin especialización en RAG ni japonés |
| s2naito/qwen3.5-0.8b-rag-sft-v4e | ~0,8 B | no disponible | ja | Apache-2.0 | Iteración anterior de la misma línea; v4k añade 530 preguntas de dos saltos |
| s2naito/qwen3.5-0.8b-rag-selector-v2 | ~0,8 B | no disponible | ja | Apache-2.0 | Componente selector de artículos del pipeline, no un generador de respuestas |

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para japonés; su rendimiento en otros idiomas no está garantizado y probablemente sea deficiente.
- Especializado en respuestas cortas y fundamentadas en contextos recuperados; fuera de ese formato puede degradarse notablemente.
- Riesgo de alucinación cuando el contexto recuperado no contiene la respuesta; el modelo puede generar información plausible pero incorrecta.
- Los datos de entrenamiento están bajo CC BY-SA 4.0 (JEMHopQA, JSQuAD/JGLUE, NIILC QA, auto-wiki-qa, Wikipedia), lo que impone obligaciones de atribución y compartir igual sobre obras derivadas, aunque los pesos se distribuyan como Apache-2.0.
- No se documentan evaluaciones de sesgo ni de seguridad; se desconoce el comportamiento en dominios sensibles.
- El modelo depende del pipeline de recuperación específico del autor (selector de artículos, reranker Ruri, RRF de cuatro vías); su rendimiento puede variar con otros pipelines.
- No hay información sobre la longitud de contexto efectiva ni sobre el soporte de tool calling, lo que limita su uso en agentes complejos.
- El número de descargas (26) y de likes (0) es muy bajo, lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/s2naito/qwen3.5-0.8b-rag-sft-v4k-k1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Iteración anterior: https://huggingface.co/s2naito/qwen3.5-0.8b-rag-sft-v4e
- Selector de artículos: https://huggingface.co/s2naito/qwen3.5-0.8b-rag-selector-v2
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- NIILC QA: https://github.com/mynlp/niilc-qa
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
