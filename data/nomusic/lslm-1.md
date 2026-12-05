# NoMusic/LSLM-1

## Resumen

LSLM 1 (Logical Small Language Model) es un modelo de lenguaje de 253 millones de parámetros desarrollado por NoMusic, entrenado desde cero como un transformer decoder-only. Su propuesta es radical: en lugar de almacenar conocimiento factual en sus pesos, el modelo aprende únicamente lenguaje, lógica y uso de herramientas, y obtiene los hechos de "knowledge packs" externos en disco (índices full-text SQLite) que se pueden intercambiar. Cada respuesta factual se apoya en pasajes recuperados y se cita con un marcador `[n]`.

La arquitectura emplea RMSNorm, RoPE, atención con GQA (16 cabezas de consulta y 8 de clave/valor), SwiGLU y embeddings atados, con un vocabulario de 32.000 tokens construido con SentencePiece BPE. El contexto nativo es de 2.048 tokens, aunque la aplicación de referencia lo ejecuta a 3.072. Se entrenó con aproximadamente 3.800 millones de tokens (unas 15 veces el número de parámetros) en una única GPU H100.

Su relevancia reside en el diseño "honesto por construcción": cuando un hecho se modifica en el pack, el modelo reporta el valor del pack el 90% de las veces y casi nunca recurre al valor memorizado. Esto lo hace interesante para despliegues donde la trazabilidad y la actualización del conocimiento sin reentrenamiento son prioritarias, aunque sus capacidades de razonamiento autónomo son deliberadamente limitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con RMSNorm, RoPE, GQA (16 cabezas / 8 KV) y SwiGLU |
| Parametros totales | 253.010.944 (embeddings atados; la model card indica 252.968.960) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens nativo; 3.072 en la aplicación de referencia |
| Tipos de cuantizacion | GGUF (compatible con llama.cpp, Ollama y LM Studio); niveles concretos no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 253 millones de parámetros con embeddings atados, normalización RMSNorm, codificación posicional rotatoria (RoPE), atención con grouped-query attention (16 cabezas de consulta y 8 de clave/valor) y activación SwiGLU. El vocabulario personalizado de 32.000 tokens se construyó con SentencePiece BPE. No se trata de un modelo MoE ni híbrido: toda la capacidad del modelo se activa en cada token generado.

El entrenamiento se realizó desde cero sobre aproximadamente 3.800 millones de tokens (cerca de 15 tokens por parámetro) en una sola H100, seguido de un ajuste fino específico sobre ejemplos de conflicto entre packs y de búsqueda web. La innovación principal no es arquitectónica sino de diseño de objetivos: el modelo se entrena para que el contenido recuperado prevalezca sobre la memoria paramétrica, citar fuentes y responder "no encontrado" cuando los packs no contienen la información. La model card no detalla la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés con respuestas apoyadas en recuperación documental.
- Búsqueda en knowledge packs externos (índices SQLite full-text) y citación de fuentes con marcadores `[n]`.
- Tool calling: el modelo invoca la herramienta de búsqueda como parte de su flujo de respuesta.
- Razonamiento multi-paso limitado: buscar, leer pasajes, sintetizar y citar.
- Abstención explícita: responde "no encontrado" ante temas inventados el 87% de las veces en las pruebas del autor.
- Priorización de la evidencia recuperada sobre el conocimiento memorizado (90% en el test de override).
- Capacidad multilingüe: no disponible (solo inglés).
- Modo thinking, visión y audio: no disponibles.

## Casos de uso

- Atención al cliente sobre documentación corporativa: el modelo consulta un pack con manuales y políticas internas y responde citando el pasaje exacto, lo que permite auditar cada afirmación. Su ventana de 2.048 tokens es suficiente porque el contexto relevante llega vía recuperación, no vía prompt largo.
- Asistente de soporte técnico con base de conocimiento versionada: al actualizar el pack con una nueva versión del producto, las respuestas cambian sin reentrenar ni redesplegar los pesos, reduciendo el ciclo de actualización a minutos.
- Despliegue en hardware modesto o en el borde: con 253 millones de parámetros y pesos GGUF, cabe en equipos de consumo y puede ejecutarse con llama.cpp u Ollama en macOS, Windows y Linux, útil para aplicaciones de escritorio con conocimiento privado local.
- Cumplimiento normativo y consulta de políticas: el requisito de citar fuente y la abstención ante información ausente encajan en flujos donde una respuesta sin respaldo es peor que un "no lo sé".
- Búsqueda documental con trazabilidad en entornos de investigación: el modelo puede actuar como capa de síntesis sobre corpus privados, devolviendo pasajes citados que el usuario puede verificar.
- Prototipado rápido de asistentes RAG con presupuesto de cómputo mínimo: su velocidad reportada de unos 360 tokens/s en la aplicación de referencia (unas 4 veces más rápido que una línea base de 1.700 millones de parámetros) permite iterar sobre prompts y packs con coste bajo.
- Sustitución de conocimiento multilingüe o de dominio mediante packs: aunque el modelo solo habla inglés, el autor plantea packs en otros idiomas como objetivo de versiones futuras; en la versión actual el uso práctico se limita al inglés.

## Benchmarks y rendimiento

Evaluación del autor sobre 298 preguntas en siete conjuntos, en tres modos: cerrado (sin packs ni herramientas), entorno (prompt del sistema, herramienta de búsqueda y packs) y web (entorno más búsqueda web en vivo).

| Modelo | Cerrado | Entorno | Web |
|---|---|---|---|
| lfm3-1.7b (1.7B) | 48% | 94% | 97% |
| LSLM 1 (253M) | 0% | 70% | 53% |
| baguettotron (321M) | 34% | 56% | 100% |
| bag-600m (600M) | 38% | 1% | 0% |

Resultados por conjunto dentro del entorno (LSLM 1):

| Conjunto | Acierto |
|---|---|
| Hechos de artículos no vistos | 92% |
| El valor del pack prevalece sobre la memoria | 90% |
| Sujeto inventado, respuesta "no encontrado" | 87% |
| Hechos ampliamente conocidos | 79% |
| Dos packs en conflicto, reportar ambos | 6% |
| Aritmética | 0% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores proceden exclusivamente de la evaluación interna del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, unos 0,5 GB de pesos más overhead de activaciones y KV cache; en cuantización de 4 bits, del orden de 0,15-0,2 GB de pesos. Cifras orientativas calculadas a partir del número de parámetros, no publicadas por el autor.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; el entrenamiento se realizó en una H100, pero la inferencia no requiere hardware de datacenter.
- GPU de consumo: cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 y en GPUs integradas con suficiente memoria compartida; también es viable en CPU.
- Opciones de despliegue: transformers (safetensors), llama.cpp, Ollama y LM Studio con los pesos GGUF; la aplicación completa con interfaz web e instalador está en el repositorio de GitHub del autor.
- Latencia y throughput: el autor reporta unos 360 tokens/s en su aplicación de referencia, aproximadamente 4 veces más rápido que una línea base de 1.700 millones de parámetros. No se especifican las condiciones exactas de hardware de esa medición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entorno (evaluación del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LSLM 1 | 253M | 2.048 (3.072 en app) | 70% | Apache 2.0 | Hugging Face y GitHub |
| lfm3-1.7b | 1.7B | No disponible | 94% | No disponible | No disponible |
| baguettotron | 321M | No disponible | 56% | No disponible | No disponible |
| bag-600m | 600M | No disponible | 1% | No disponible | No disponible |

La comparativa se limita a los modelos incluidos por el autor en su evaluación; no se dispone de datos independientes sobre ellos en la información proporcionada. Frente a modelos pequeños convencionales de tamaño similar, la diferencia clave es que LSLM 1 obtiene 0% en modo cerrado por diseño, mientras que su rendimiento depende por completo de la calidad de los packs y del entorno de recuperación.

## Limitaciones y advertencias

- Aritmética prácticamente nula (0% en las pruebas del autor); hay una herramienta de calculadora planificada pero no incluida.
- Manejo deficiente de conflictos entre packs: solo reporta ambas versiones el 6% de las veces.
- Sin conocimiento memorizado: fuera de su entorno de recuperación, el modelo no responde correctamente a preguntas factuales (0% en modo cerrado). No es adecuado como modelo de chat generalista.
- Solo inglés; no hay soporte multilingüe en esta versión.
- Contexto corto (2.048 tokens nativos), lo que limita casos que requieran prompts largos sin recuperación.
- Riesgo de alucinación mitigado pero no eliminado: la abstención ante temas inventados es del 87%, no del 100%, y la citación depende de que los pasajes recuperados sean correctos.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible; al entrenarse sin corpus factual masivo, los sesgos de conocimiento son menores, pero persisten los del corpus lingüístico de entrenamiento.
- Licencia Apache 2.0, permisiva para uso comercial, pero el autor no ofrece garantías sobre exactitud factual ni sobre el rendimiento en dominios ajenos a su evaluación.
- Modelo con 0 descargas y 0 likes en el momento de la consulta, publicado en diciembre de 2026; madurez y soporte comunitario aún no contrastados.
- Los benchmarks proceden únicamente del autor y no han sido replicados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NoMusic/LSLM-1
- Repositorio de la aplicación y código de entrenamiento: https://github.com/andrewtab4-commits/LSLM
