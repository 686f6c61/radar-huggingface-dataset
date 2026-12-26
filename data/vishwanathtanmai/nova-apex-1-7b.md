# vishwanathtanmai/nova-apex-1.7b

## Resumen

Nova Apex 1.7B es un modelo de lenguaje causal de 1.720.574.976 parámetros derivado de Qwen/Qwen3-1.7B y publicado por el usuario vishwanathtanmai en Hugging Face. Se distribuye bajo licencia Apache-2.0 en formato transformers, con pesos en safetensors y copias ONNX, y está orientado exclusivamente a inglés.

El modelo se presenta como una adaptación mediante el procedimiento propietario nova-llm v0.7.2 ECAL (Energy-Constrained Adaptive Learning), con ajuste LoRA "suave" y condicionamiento para respuestas largas. Su propuesta principal es la profundidad adaptativa a la consulta: responde de forma concisa ante preguntas directas, genera explicaciones Markdown estructuradas en una sola pasada para preguntas estándar y, mediante el módulo auxiliar `nova_longform.py`, puede escalar hasta aproximadamente 10 páginas (4.500-6.500 palabras) en capítulos técnicos.

Es relevante ahora por dos motivos: propone un caso de uso poco habitual en modelos de 1,7B (documentos largos coherentes y consultas con formato estricto) y porque su model card reporta métricas internas muy altas frente al checkpoint base. No obstante, el modelo tiene una adopción muy limitada (196 descargas y 0 likes en el momento de la ficha) y no se han publicado evaluaciones independientes ni benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (adaptado de Qwen3-1.7B, estructura interna no detallada) |
| Parametros totales | 1.720.574.976 (~1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (existen pesos ONNX y safetensors; no se detallan cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors, ONNX |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen3-1.7B |
| Tamano del repositorio | 9,4 GB |

## Arquitectura y entrenamiento

Nova Apex 1.7B parte de Qwen/Qwen3-1.7B, un transformer causal de ~1,7B parámetros, y se obtiene mediante el sistema nova-llm v0.7.2 ECAL (Energy-Constrained Adaptive Learning), descrito por el autor como un ajuste LoRA suave orientado a preservar la generalización. El autor indica que el proceso utilizó 26 tareas procedimentales y de formato largo, con 2 rondas de "reparación suave".

La model card no documenta el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineamiento como RLHF o DPO. Tampoco se detalla la innovación concreta de ECAL ni la configuración de LoRA (rango, módulos, hiperparámetros). Se menciona un componente auxiliar, `nova_longform.py` (función `generate_adaptive`), responsable del escalado a documentos largos, pero sin especificación técnica de cómo opera (probablemente orquestación de prompts y decodificación).

## Capacidades

- Generación de texto en inglés con formato Markdown estructurado (secciones, encabezados, listas).
- Respuestas de profundidad adaptativa a la consulta: directa para preguntas breves y extensa con código y matemáticas para peticiones explicativas.
- Generación de documentos largos de hasta ~10 páginas (4.500-6.500 palabras) mediante el módulo `nova_longform.py`.
- Cumplimiento de formatos estrictos (JSON, CSV, SQL, directivas concisas) según la model card.
- Redacción de explicaciones técnicas multi-dominio con ejemplos de código.
- No se documenta soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (no se mencionan etiquetas think).
- Multilingüe: solo inglés declarado; no consta soporte de castellano pese a ser un caso de uso natural de Qwen3.

## Casos de uso

- Generación de documentación técnica: el modelo puede producir guías estructuradas en Markdown sobre APIs, contenedores o conceptos de ML, con secciones y ejemplos de código, lo que lo hace útil para borradores de documentación interna.
- Tutoriales y material didáctico extenso: con `nova_longform.py` puede redactar monografías de hasta 10 páginas; encaja en la generación automática de manuales de onboarding o cursos introductorios.
- Salida estructurada para pipelines: la capacidad declarada de respetar JSON, CSV y SQL permite usarlo como generador de payloads en procesos de ETL, generación de queries SQL administrativas o exportaciones tabulares.
- Asistente técnico de consultoría: para responder preguntas puntuales de desarrollo (REST, Docker, conceptos de ML) con explicación correcta y concisa, útil en chatbots de soporte interno en inglés.
- Generación de preguntas y respuestas educativas: su perfil de respuestas detalladas en inglés permite generar bancos de preguntas con explicación ampliada para plataformas de formación.
- Prototipado rápido en entornos con recursos limitados: por tamaño (~1,7B) puede ejecutarse en GPU de consumo y en CPU con ONNX, sirviendo para prototipos de asistentes en inglés sin infraestructura dedicada.
- Resúmenes y capítulos de documentación a partir de requisitos breves: el condicionamiento por consulta permite pasar de una pregunta de una línea a un capítulo estructurado, útil en generadores de contenido técnico.

## Benchmarks y rendimiento

La model card publica métricas internas del autor. No son benchmarks estándar y no hay verificación independiente.

| Metrica (fuente: model card) | Base (Qwen3-1.7B) | Nova Apex 1.7B |
|---|---:|---:|
| Multi-domain & long-form token accuracy | 60,32% | 92,81% |
| Evaluation loss | 2,3522 | 0,2938 |
| Perplexity | 10,51 | 1,34 |
| Live executable verification suite | — | 20/20 (100%) |
| Held-out unseen detailed Q&A suite | — | 4/4 (100%) |
| Multi-page monograph scaling check (hasta 10 páginas) | — | PASS (656 palabras / 2 capítulos) |
| Rondas de reparación suave | — | 2 |

No se han publicado resultados en benchmarks reconocidos (MMLU, HumanEval, GSM8K, ARC, etc.) en la información disponible. La discrepancia entre el tamaño real del test de "monograph scaling" (656 palabras, 2 capítulos) y la promesa de hasta 10 páginas merece cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: ~3,5 GB en BF16/FP16 (1,7B × 2 bytes más overhead), ~1,1-1,2 GB en cuantización de 4 bits (no se ofrecen GGUF oficiales en el repo).
- GPU recomendadas: cualquier GPU con ≥6 GB de VRAM para BF16 (RTX 2060 6GB, RTX 3060, RTX 4060, T4/L4). En cuantización 4 bits cabe en GPUs de 4 GB y en iGPUs modernas.
- Cabe en GPU de consumo: sí, holgadamente; incluso en CPU con ONNX.
- Opciones de despliegue: transformers (soporte oficial), text-generation-inference (etiqueta declarada en el Hub), ONNX Runtime; llama.cpp/Ollama no tienen conversión oficial publicada.
- Latencia y throughput: no disponibles (no publicados por el autor).
- El repositorio ocupa 9,4 GB porque incluye safetensors y ONNX; el checkpoint en un formato concreto es mucho más ligero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento benchmark | Disponibilidad |
|---|---:|---|---|---|---|
| Nova Apex 1.7B | 1,72B | no disponible | Apache-2.0 | solo métricas internas | Hugging Face (196 descargas) |
| Qwen/Qwen3-1.7B (base) | ~1,7B | 32.768 (según Qwen3, no confirmado en la info) | Apache-2.0 | ampliamente evaluado | Hugging Face |
| Llama 3.2 1B | 1,24B | 128K | Llama 3.2 Community License | benchmarks públicos | Hugging Face, amplia adopción |
| SmolLM2 1.7B | 1,7B | 8K | Apache-2.0 | benchmarks públicos | Hugging Face |

Dado que Nova Apex hereda la arquitectura de Qwen3-1.7B, el propio Qwen3-1.7B es el comparador más directo; Nova Apex no reporta mejoras en benchmarks estándar, solo en métricas internas de formato largo. Advertencia: los datos de contexto de los modelos comparables no proceden de la información proporcionada en esta ficha.

## Limitaciones y advertencias

- Solo inglés: no se declara soporte multilingüe; para castellano o cualquier otro idioma no hay garantía de calidad.
- No hay datos de longitud de contexto publicados; el modelo puede degradarse en conversaciones largas o con historial extenso.
- Evaluación no independiente: todas las métricas proceden del autor y no se ha valida externamente. El test de "long-form" reportado solo alcanzó 656 palabras frente a la promesa de hasta 10 páginas.
- Riesgo de alucinación: como cualquier modelo de 1,7B, puede fabricar citas, cifras o detalles. La confianza en "20/20" en pruebas ejecutables no implica ausencia de errores en dominios no cubiertos.
- Sesgos: no hay análisis de sesgos ni documentación de filtrado; no se ha publicado el dataset, lo que impide auditar composición y sesgos.
- Licencia Apache-2.0: permite uso comercial sin restricciones relevantes, con las obligaciones habituales de atribución y sin garantía. El autor reclama la adaptación, pero la autoría del modelo base corresponde a Alibaba/Qwen; el cumplimiento de Apache-2.0 exige conservar avisos de copyright del modelo base.
- Repositorio de 9,4 GB: la descarga completa es innecesaria si solo se quieren safetensors, pero requiere gestión cuidadosa en entornos con espacio limitado.
- Comunidad mínima: 0 likes y 196 descargas en el momento de la ficha. No hay garantía de mantenimiento, correcciones ni soporte.
- No se documenta soporte de tool calling ni agentes; no apto para flujos de herramientas en producción sin evaluación propia.
- Dependencia de `nova_longform.py` para el caso de uso estrella (documentos largos); si el script no se mantiene, esa capacidad queda mermada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vishwanathtanmai/nova-apex-1.7b
- Modelo base Qwen/Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Otros enlaces (paper, blog, repositorio de nova-llm, demo): no disponibles en la información proporcionada.
