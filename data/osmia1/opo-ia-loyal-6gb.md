# OSMIA1/OPO-IA-loyal-6gb

## Resumen

OPO-IA-loyal-6gb es una re-subida (espejo) del modelo Loyal 6GB publicado por Loyal AI, un modelo de 26,9 mil millones de parámetros con pesos ternarios (valores -1, 0 y +1) construido sobre Qwen3.8-27B. Su propuesta principal es reducir el peso en disco a 6,16 GB en un único archivo GGUF, unas 8,7 veces menos que la misma arquitectura en 16 bits (53,8 GB), manteniendo la ventana de contexto completa de 262.144 tokens. Está orientado a asistentes personales locales que se ejecutan en el propio equipo del usuario.

El modelo conserva el modo de razonamiento (etiquetas think) y el soporte de llamadas a herramientas en el mismo formato que Loyal, y está afinado específicamente para seguir instrucciones, invocar herramientas correctamente y completar tareas multi-paso. La ficha del repositorio indica que se trata del primer checkpoint y que el entrenamiento continúa, por lo que los resultados deben considerarse provisionales.

La relevancia actual reside en la combinación de tamaño efectivo (cabe en un portátil junto al resto de aplicaciones) con una ventana de contexto muy grande y capacidades de agente, algo poco habitual en modelos ternarios de esta escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.8-27B con atención híbrida (atención lineal + atención completa) |
| Parametros totales | 26.895.998.464 (26,90 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Pesos ternarios (TQ1_0) en el decodificador, Q3_K en la cabeza de salida, Q2_K en los embeddings de tokens |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único `loyal-6gb.gguf`, 6.163.839.520 bytes) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, una arquitectura híbrida que combina capas de atención lineal con capas de atención completa, lo que permite sostener una ventana de 262.144 tokens con un coste de KV cache menor que una atención completa pura. Sobre esa base se aplica una cuantización ternaria: casi todos los pesos del decodificador se almacenan como -1, 0 o +1 (formato TQ1_0, 5,13 GB), mientras que la cabeza de salida usa Q3_K (0,55 GB) y los embeddings Q2_K (0,42 GB).

Un detalle técnico relevante es que los pesos ternarios se guardan en una base rotada, por lo que el archivo requiere una compilación de llama.cpp que aplique la transformación correspondiente en tiempo de carga: el repositorio incluye `runtime/llama-cpp-base-commit.txt` y el parche `runtime/llama-cpp-explicit-post.patch`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; la ficha solo indica que es el primer checkpoint de un entrenamiento en curso.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de 262.144 tokens.
- Modo de razonamiento activado por defecto (etiquetas think), desactivable mediante `chat_template_kwargs` con `enable_thinking: false`.
- Llamada a herramientas (tool calling / function calling) en formato compatible con la API de OpenAI, con soporte de plantilla Jinja.
- Razonamiento multi-paso y ejecución de tareas orientadas a agente (evaluado en τ²-bench y τ³-bench).
- Memoria y gestión de estado entre llamadas a herramientas (evaluado en BFCL v4, subconjunto Memory).
- Detección de irrelevancia en llamadas a herramientas (subconjunto Irrelevance detection de BFCL v4).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente personal local: el modelo cabe en 6,16 GB de pesos y puede ejecutarse en un portátil con llama.cpp, de modo que las consultas del usuario no salen del equipo. La ventana de 262.144 tokens permite mantener historiales largos de conversación sin truncar.
- Automatización de atención al cliente con herramientas: con tool calling en formato OpenAI y una puntuación de 82,4 en τ²-bench, puede gestionar conversaciones multi-turno en las que debe consultar pedidos, modificar reservas o escalar incidencias mediante funciones expuestas por la API.
- Agentes de automatización de tareas de escritorio: la puntuación de 84,2 en τ³-bench indica capacidad para encadenar varios pasos y herramientas hasta completar un objetivo, adecuado para asistentes que ejecutan flujos locales (gestión de archivos, correo, calendario).
- Integración en pipelines de desarrollo con API compatible con OpenAI: el servidor `llama-server` expone `/v1/chat/completions`, por lo que puede sustituir a un endpoint remoto en prototipos y pruebas internas sin coste de API.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite resumir, extraer datos o responder preguntas sobre contratos, informes o bases de código extensas en una sola pasada, siempre que la KV cache quepa en memoria.
- Evaluación e investigación sobre cuantización ternaria: al ser un GGUF ternario de 27B con benchmarks publicados frente al modelo base en 16 bits y frente a otro ternario (Bonsai 2.5 27B), sirve como referencia para estudiar la degradación por cuantización extrema en tareas de agente.

## Benchmarks y rendimiento

Datos publicados en la model card del modelo original (LoyalAI/loyal-6gb):

| Capacidad | Benchmark | Qwen 3.8 27B | Bonsai 2.5 27B | Loyal 6GB |
|---|---|---:|---:|---:|
| Seguimiento de instrucciones | IFEval | 91,3 | 90,8 | 91,8 |
| Seguimiento de instrucciones (reglas nuevas) | IFBench | 71,0 | 71,0 | 75,9 |
| Resolución de problemas del usuario | τ²-bench | 80,6 | 82,0 | 82,4 |
| Llamada a herramientas | BFCL v3 | 71,2 | 72,6 | 76,2 |
| Herramientas y memoria | BFCL v4 | 70,8 | 67,2 | 75,0 |
| Finalización de tareas | τ³-bench | 72,8 | 73,9 | 84,2 |

Desglose de BFCL v4 para Loyal 6GB:

| Test | Loyal 6GB |
|---|---:|
| Non-live AST | 84,4 |
| Live | 78,2 |
| Irrelevance detection | 77,9 |
| Multi-turn | 53,0 |
| Memory | 69,3 |

Nota: la ejecución de τ²-bench se realizó con los pesos ternarios expandidos a BF16 y con una penalización de presencia de 1,5.

## Requisitos de hardware

- Pesos en disco y en memoria: 6,16 GB para el archivo GGUF completo; el decodificador ternario ocupa 5,13 GB, la cabeza de salida 0,55 GB y los embeddings 0,42 GB.
- VRAM estimada: unos 6,2 GB solo para pesos; hay que sumar la KV cache, que crece con la longitud de contexto. Con `--ctx-size 262144` la KV cache puede requerir bastante más memoria, por lo que la propia ficha recomienda reducir el contexto si no cabe.
- GPU recomendadas: cualquier GPU con 8 GB de VRAM o más para contexto corto (RTX 3060 Ti, RTX 4060 Ti, RTX 4070). Para contexto largo conviene una GPU de 24 GB o superior (RTX 4090, RTX 3090, A6000) o varias GPU. En A100/H100 de 80 GB cabe con contexto amplio.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más con contexto moderado; en CPU también es viable con `--gpu-layers 0`.
- Opciones de despliegue: llama.cpp (obligatorio, con el parche incluido en el repositorio) mediante `llama-server`, que expone una API compatible con OpenAI. No se menciona soporte de vLLM, TGI, Ollama ni otros motores en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / tamaño | Rendimiento destacado |
|---|---|---|---|---|---|
| Loyal 6GB (este modelo) | 26,90 B | 262.144 | Apache 2.0 | GGUF ternario, 6,16 GB | IFEval 91,8; τ³-bench 84,2; BFCL v4 75,0 |
| Qwen 3.8 27B (base, 16 bits) | 27 B (aprox.) | no disponible | Apache 2.0 | 16 bits, 53,8 GB | IFEval 91,3; τ³-bench 72,8; BFCL v4 70,8 |
| Bonsai 2.5 27B (ternario) | 27 B (aprox.) | no disponible | no disponible | ternario | IFEval 90,8; τ³-bench 73,9; BFCL v4 67,2 |

## Limitaciones y advertencias

- Es el primer checkpoint de un entrenamiento en curso; el rendimiento y el comportamiento pueden cambiar en versiones posteriores.
- Requiere una compilación específica de llama.cpp con el parche `llama-cpp-explicit-post.patch`; sin ella, los pesos en base rotada no se cargan correctamente.
- El repositorio es una re-subida de terceros (OSMIA1) de LoyalAI/loyal-6gb; conviene verificar la integridad con el SHA-256 publicado (`fd6c4ab8bad7bd626b70c14fe139818b2501c54ced96130672afc01aed8ec079`).
- La cuantización ternaria puede degradar tareas sensibles a precisión numérica o a copia exacta de identificadores; la propia ficha advierte de que la penalización de presencia de 1,5 puede alterar nombres, IDs o código que el modelo deba repetir, y recomienda bajarla hacia 0 en esos casos.
- El subconjunto Multi-turn de BFCL v4 obtiene 53,0, notablemente inferior al resto de métricas, lo que indica debilidad en conversaciones con múltiples llamadas encadenadas.
- Riesgo de alucinación: no se han publicado métricas específicas de fidelidad factual; como cualquier modelo de 27 B cuantizado, puede generar contenido plausible pero incorrecto.
- Idiomas soportados: no disponibles; no hay confirmación de cobertura multilingüe más allá del inglés de los benchmarks.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; el modelo base Qwen3.8-27B también es Apache 2.0.
- La ventana de 262.144 tokens es nominal; en la práctica está limitada por la memoria disponible para la KV cache.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OSMIA1/OPO-IA-loyal-6gb
- Repositorio original: https://huggingface.co/LoyalAI/loyal-6gb
- Página del modelo en Loyal AI: https://loyal.ai/6gb
- Descarga directa del GGUF: https://huggingface.co/LoyalAI/loyal-6gb/resolve/main/loyal-6gb.gguf
- Licencia: https://huggingface.co/LoyalAI/loyal-6gb/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
- τ²-bench: https://github.com/sierra-research/tau2-bench/tree/v0.2.0
- τ³-bench: https://github.com/sierra-research/tau2-bench/tree/v1.0.1
- Discord del autor de la re-subida: https://discord.gg/hKrYsatX9X
