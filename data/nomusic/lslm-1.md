# NoMusic/LSLM-1

## Resumen

LSLM 1 (Logical Small Language Model) es un modelo de lenguaje de 253 millones de parámetros desarrollado por NoMusic, entrenado desde cero con un objetivo poco habitual: no memorizar hechos en los pesos, sino aprender únicamente lenguaje, lógica y uso de herramientas, dejando el conocimiento factual en paquetes de conocimiento externos (knowledge packs) que son índices SQLite de texto completo almacenados en disco. El modelo busca en esos paquetes, responde solo a partir de los pasajes recuperados y cita la fuente; si no encuentra nada, lo dice en lugar de inventar.

Arquitectónicamente es un transformer decoder-only con RMSNorm, RoPE, atención GQA (16 cabezas de consulta y 8 de clave/valor) y activación SwiGLU, con embeddings atados, vocabulario propio de 32.000 tokens (SentencePiece BPE) y una ventana de contexto de 2.048 tokens (3.072 en la aplicación del autor). Se distribuye bajo licencia Apache 2.0 en formato safetensors y GGUF, y es compatible con llama.cpp, Ollama y LM Studio.

Su relevancia actual reside en la separación limpia entre habilidades (en los pesos) y conocimiento (en los paquetes): cambiar el paquete cambia lo que el modelo sabe sin reentrenar, lo que reduce requisitos de RAM/VRAM y evita la obsolescencia del conocimiento. Es la primera versión entrenada desde cero de la familia LSLM, que sustituye a la anterior LSLM-beta, un ajuste fino de Granite 4.2 3B.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con RMSNorm, RoPE, GQA (16 cabezas / 8 KV) y SwiGLU |
| Parámetros totales | 253.010.944 (embeddings atados) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (3.072 en la aplicación del autor) |
| Tipos de cuantización | GGUF (disponible para llama.cpp, Ollama y LM Studio); variantes concretas no disponibles |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 253 millones de parámetros con embeddings atados, normalización RMSNorm, codificación posicional rotatoria (RoPE), atención con query grouping (16 cabezas de consulta y 8 de clave/valor) y SwiGLU en las capas feed-forward. El tokenizador es un SentencePiece BPE propio con un vocabulario de 32.000 tokens. La ventana de contexto nativa es de 2.048 tokens, aunque la aplicación del autor lo ejecuta a 3.072.

El entrenamiento se orienta explícitamente a que el modelo busque primero, responda solo con los pasajes recuperados y cite la fuente, de modo que el paquete de conocimiento prevalezca sobre cualquier memoria residual. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La innovación principal no es arquitectónica sino de diseño: el conocimiento se externaliza en índices SQLite de texto completo intercambiables, lo que permite que los pesos permanezcan pequeños mientras las habilidades lingüísticas y de razonamiento escalan por separado.

## Capacidades

- Generación de texto conversacional en inglés.
- Recuperación y respuesta fundamentada: búsqueda en paquetes de conocimiento, respuesta restringida a los pasajes recuperados y citación de la fuente.
- Abstención explícita: ante un tema inventado o ausente en los paquetes, responde "not found" en lugar de alucinar.
- Prioridad del paquete sobre la memoria: cuando un hecho del paquete contradice un valor memorizado, reporta el del paquete.
- Uso de herramientas (tool calling), en particular la herramienta de búsqueda de su entorno.
- Integración con búsqueda web en vivo dentro de su entorno (modo web).
- Conocimiento intercambiable sin reentrenamiento: distintos paquetes aportan distintos dominios (enciclopedia, corpus privado, documentación técnica, etc.).
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Atención al cliente sobre documentación corporativa: se construye un paquete con políticas, manuales y FAQ; el modelo responde citando el pasaje exacto y se actualiza el paquete cuando cambian las políticas, sin reentrenar.
- Asistente de documentación técnica interna: indexar el corpus de ingeniería en un paquete SQLite y desplegar el modelo en local para consultas con trazabilidad de la fuente.
- Base de conocimiento personal: convertir notas propias en un paquete y usar los mismos pesos como asistente sobre ellas, con la ventaja de que los datos no salen del dispositivo.
- Sustitución de conocimiento sin reentrenamiento en entornos regulados: cuando un snapshot de datos queda obsoleto (normativa, precios, catálogo), se reemplaza el paquete y el modelo sigue siendo el mismo.
- Despliegue en hardware modesto: con ~253M de parámetros y pesos GGUF, cabe en equipos de consumo y en portátiles, lo que permite asistentes locales con conocimiento actualizable.
- Verificación de respuestas en pipelines RAG: usar la abstención ("not found") como señal para derivar a un humano o a una fuente adicional cuando el paquete no cubre la consulta.
- Prototipado rápido de asistentes de dominio: al separar habilidades y conocimiento, un mismo modelo sirve para múltiples dominios cambiando solo el paquete.

## Benchmarks y rendimiento

Evaluación sobre 298 preguntas en siete conjuntos y tres modos (closed: modelo solo; env: con prompt, herramienta de búsqueda y paquetes; web: env más búsqueda web en vivo).

| Modelo | closed | env | web |
|---|---|---|---|
| lfm3-1.7b (1,7B) | 48% | 94% | 97% |
| LSLM 1 (253M) | 0% | 70% | 53% |
| baguettotron (321M) | 34% | 56% | 100% |
| Baguettotron-600M (600M) | 38% | 1% | 0% |

Resultados por conjunto en modo entorno (LSLM 1):

| Conjunto | Acierto |
|---|---|
| Hechos de artículos no vistos | 92% |
| El valor del paquete prevalece sobre la memoria | 90% |
| Sujeto inventado → "not found" | 87% |
| Hechos muy conocidos | 79% |
| Dos paquetes en desacuerdo → reportar ambos | 6% |
| Aritmética | 0% |

Según el autor, el modelo rinde a ~360 tokens/s en su aplicación, unas 4 veces más rápido que una línea base de 1,7B.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 253M de parámetros, los pesos en fp16 ocupan ~0,5 GB y en cuantizaciones de 4 bits del orden de 0,15-0,2 GB, más el overhead de contexto (2.048-3.072 tokens).
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer reciente es suficiente y también es viable en CPU.
- Cabe en GPU de consumo: sí, con amplio margen; también en portátiles y equipos sin GPU dedicada mediante llama.cpp.
- Opciones de despliegue: transformers (safetensors), llama.cpp, Ollama y LM Studio con pesos GGUF; la aplicación del autor incluye interfaz web local e instalador para macOS, Windows y Linux.
- Latencia y throughput: ~360 tokens/s en la aplicación del autor; no se detallan las condiciones de medición (hardware, cuantización).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resultado en entorno | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LSLM 1 | 253M | 2.048 (3.072 en app) | 70% | Apache 2.0 | safetensors y GGUF |
| lfm3-1.7b | 1,7B | no disponible | 94% | no disponible | no disponible en la información |
| baguettotron | 321M | no disponible | 56% | no disponible | no disponible en la información |
| Baguettotron-600M | 600M | no disponible | 1% | no disponible | no disponible en la información |

La comparación relevante es que LSLM 1 (253M) con sus paquetes alcanza el 70%, por encima del 48% de lfm3-1.7b sin paquetes, pese a ser 6,7 veces más pequeño; sin embargo, lfm3-1.7b con su entorno llega al 94%.

## Limitaciones y advertencias

- Aritmética prácticamente nula (0% en el conjunto de evaluación): no lee fórmulas de los paquetes ni sustituye valores; el autor lo señala como habilidad pendiente.
- Manejo de conflictos entre paquetes muy débil (6% al reportar ambas versiones cuando dos paquetes discrepan).
- Sin paquetes ni herramientas, el modelo acierta el 0% de las preguntas factuales: no debe usarse como fuente de conocimiento por sí solo.
- La búsqueda web dentro de su entorno solo alcanza el 53%, por debajo del modo entorno con paquetes.
- Solo inglés; no hay soporte multilingüe declarado.
- Contexto corto (2.048 tokens nativos), lo que limita conversaciones largas y pasajes recuperados extensos.
- Riesgo de alucinación reducido por diseño pero no eliminado, especialmente fuera del entorno de recuperación o con paquetes incompletos.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de los paquetes de conocimiento que se añadan, que son responsabilidad del usuario.
- No se han publicado detalles sobre sesgos, composición del dataset de entrenamiento ni procesos de alineación (RLHF/DPO), lo que dificulta evaluar riesgos de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NoMusic/LSLM-1
- Paper (PDF alojado en el repo): https://huggingface.co/NoMusic/LSLM-1/blob/main/paper.pdf
- Referencias arXiv citadas en los tags: arxiv:2504.18225 y arxiv:2607.12831
- Aplicación completa (interfaz web local, búsqueda en paquetes, instalador): repositorio Git enlazado desde la model card; URL exacta no disponible en la información proporcionada.
