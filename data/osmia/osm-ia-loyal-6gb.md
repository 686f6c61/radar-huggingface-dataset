# OSMIA/OSM-IA-loyal-6gb

## Resumen

OSM-IA-loyal-6gb es una redistribución (re-upload) del modelo Loyal 6GB del autor Loyal AI, publicada por el usuario OSMIA en Hugging Face. Se trata de un modelo de lenguaje de 26,90 mil millones de parámetros derivado de Qwen/Qwen3.8-27B, cuantizado con pesos ternarios (valores -1, 0 y +1) en formato GGUF, lo que reduce el peso total del archivo a 6,16 GB, unas 8,7 veces menos que la versión original en 16 bits (53,8 GB).

El modelo está diseñado para asistentes personales locales: sigue instrucciones, invoca herramientas (tool calling) y completa tareas de varios pasos, manteniendo la ventana de contexto completa de 262.144 tokens del modelo base. Incluye modo de razonamiento (etiquetas think) activado por defecto y una plantilla de chat compatible con la API de OpenAI a través de llama-server.

Es relevante porque demuestra que un modelo de 27B puede ejecutarse en un portátil con 6 GB de pesos, manteniendo capacidades de agente y tool calling competitivas con el modelo original en 16 bits. Según la model card, se trata del primer checkpoint de una serie que el autor sigue entrenando.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.8-27B (atención híbrida: lineal y completa) |
| Parametros totales | 26.895.998.464 (26,90B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Pesos ternarios TQ1_0 (decoder, 5,13 GB), Q3_K (cabeza de salida, 0,55 GB), Q2_K (embeddings, 0,42 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único de 6.163.839.520 bytes) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer con atención híbrida que combina capas de atención lineal y atención completa. Sobre esa base se aplica una cuantización ternaria en la que casi todos los pesos del decoder se almacenan como -1, 0 o +1 (formato TQ1_0), mientras que la cabeza de salida y los embeddings se mantienen en Q3_K y Q2_K respectivamente. Los pesos ternarios se guardan en una base rotada, por lo que requieren una compilación de llama.cpp con un parche específico que aplique la transformación correspondiente en tiempo de carga.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card indica que este es el primer checkpoint y que el entrenamiento continúa. El modelo conserva la ventana de contexto completa de 262.144 tokens y soporta modo de razonamiento con etiquetas think, activado por defecto y desactivable mediante `chat_template_kwargs`.

## Capacidades

- Generación de texto conversacional con contexto largo (hasta 262.144 tokens).
- Modo de razonamiento (thinking) activado por defecto, desactivable por petición.
- Tool calling y function calling en formato compatible con la API de OpenAI.
- Razonamiento multi-paso y ejecución de tareas de agente (benchmarks τ²-bench y τ³-bench).
- Seguimiento de instrucciones, incluidas reglas nuevas (IFEval, IFBench).
- Gestión de memoria y herramientas (BFCL v4).
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente personal local: el modelo cabe en 6,16 GB de pesos y puede ejecutarse en un portátil junto al resto de aplicaciones, manteniendo las conversaciones en la máquina del usuario sin enviar datos a la nube.
- Automatización de atención al cliente con tool calling: gracias a su ventana de 262.144 tokens y a su rendimiento en BFCL v3 (76,2) y τ²-bench (82,4), puede gestionar conversaciones multi-turno e invocar funciones como consulta de pedidos o gestión de tickets.
- Agentes de varios pasos: su puntuación de 84,2 en τ³-bench lo hace adecuado para flujos donde el modelo debe encadenar llamadas a herramientas y completar una tarea de principio a fin.
- Asistente de escritorio con memoria: BFCL v4 (75,0) incluye pruebas de memoria (69,3), útil para asistentes que deben recordar información entre interacciones.
- Despliegue en entornos con GPU de consumo: al ocupar 6,16 GB, puede servirse con llama-server en GPUs de 8-12 GB de VRAM, con `--gpu-layers 99` y flash attention.
- Integración en pipelines con API compatible OpenAI: llama-server expone `/v1/chat/completions`, lo que permite sustituir llamadas a APIs en la nube por inferencia local en prototipos y herramientas internas.
- Análisis de documentos largos: la ventana de 262.144 tokens permite procesar documentos extensos en una sola pasada, siempre que la caché KV quepa en memoria.

## Benchmarks y rendimiento

Datos publicados en la model card (comparativa con Qwen 3.8 27B en 16 bits y Bonsai 2.5 27B, otro modelo ternario de 27B):

| Capacidad | Benchmark | Qwen 3.8 27B | Bonsai 2.5 27B | Loyal 6GB |
|---|---|---:|---:|---:|
| Seguimiento de instrucciones | IFEval | 91,3 | 90,8 | 91,8 |
| Seguimiento de instrucciones (reglas nuevas) | IFBench | 71,0 | 71,0 | 75,9 |
| Resolución de problemas del usuario | τ²-bench | 80,6 | 82,0 | 82,4 |
| Tool calling | BFCL v3 | 71,2 | 72,6 | 76,2 |
| Herramientas y memoria | BFCL v4 | 70,8 | 67,2 | 75,0 |
| Completado de tareas | τ³-bench | 72,8 | 73,9 | 84,2 |

Desglose de BFCL v4 para Loyal 6GB:

| Prueba | Loyal 6GB |
|---|---:|
| Non-live AST | 84,4 |
| Live | 78,2 |
| Detección de irrelevancia | 77,9 |
| Multi-turno | 53,0 |
| Memoria | 69,3 |

No se han publicado resultados de benchmarks de conocimiento general (MMLU, GSM8K, HumanEval) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 6,16 GB solo para los pesos; hay que sumar la caché KV para el contexto configurado (la model card advierte de reducir `--ctx-size` si la caché no cabe).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para contexto moderado; para contexto completo de 262.144 tokens se necesita bastante más memoria para la caché KV.
- Cabe en GPU de consumo: sí, en GPUs de 8-12 GB (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) con `--gpu-layers 99` y `--flash-attn on`.
- Opciones de despliegue: llama.cpp con el parche específico (`runtime/llama-cpp-explicit-post.patch`) y la compilación en el commit indicado en `runtime/llama-cpp-base-commit.txt`; llama-server con API compatible OpenAI; también es posible compilación solo CPU (`--gpu-layers 0`).
- Latencia y throughput: no disponibles en la información proporcionada.
- Ajustes de muestreo recomendados: temperatura 1,0, top-p 0,95, top-k 20, min-p 0 y presence penalty 1,5 para conversaciones con tool calls (bajar hacia 0 si el modelo altera nombres, IDs o código que debe repetir).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Loyal 6GB (OSM-IA-loyal-6gb) | 26,90B (ternario) | 262.144 | Apache 2.0 | GGUF (6,16 GB) | Base: Qwen3.8-27B; tool calling y modo thinking |
| Qwen 3.8 27B | 27B (16 bits) | no disponible | Apache 2.0 | no disponible | Modelo base; 53,8 GB en 16 bits |
| Bonsai 2.5 27B | 27B (ternario) | no disponible | no disponible | no disponible | Otro modelo ternario de 27B; comparado en la model card |

En los benchmarks publicados, Loyal 6GB supera a Qwen 3.8 27B y a Bonsai 2.5 27B en las seis métricas de la tabla, con la mayor diferencia en τ³-bench (84,2 frente a 72,8 y 73,9).

## Limitaciones y advertencias

- Es el primer checkpoint de una serie en entrenamiento; el autor advierte explícitamente de que el modelo sigue en desarrollo.
- Requiere una compilación específica de llama.cpp con un parche para aplicar la transformación de base rotada de los pesos ternarios; no funciona con builds estándar sin ese parche.
- El presence penalty recomendado (1,5) puede degradar la repetición exacta de nombres, IDs o código; hay que bajarlo hacia 0 en esos casos.
- La puntuación de BFCL v4 en multi-turno es baja (53,0) en comparación con el resto de pruebas de tool calling.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de factualidad en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; la model card no detalla cobertura multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.8-27B, también Apache 2.0.
- La ventana de 262.144 tokens exige una caché KV considerable; en GPUs de consumo habrá que reducir el contexto o aceptar un rendimiento menor.
- La ficha corresponde a una redistribución de terceros (OSMIA) del modelo original de LoyalAI; conviene verificar la integridad del archivo con el SHA-256 publicado (`fd6c4ab8bad7bd626b70c14fe139818b2501c54ced96130672afc01aed8ec079`).

## Enlaces

- Hugging Face (redistribución): https://huggingface.co/OSMIA/OSM-IA-loyal-6gb
- Hugging Face (modelo original): https://huggingface.co/LoyalAI/loyal-6gb
- Descarga directa del GGUF: https://huggingface.co/LoyalAI/loyal-6gb/resolve/main/loyal-6gb.gguf
- Model overview: https://loyal.ai/6gb
- Sitio de Loyal AI: https://loyal.ai/
- Discord: https://discord.gg/hKrYsatX9X
- Licencia: https://huggingface.co/LoyalAI/loyal-6gb/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
- τ²-bench: https://github.com/sierra-research/tau2-bench/tree/v0.2.0
- τ³-bench: https://github.com/sierra-research/tau2-bench/tree/v1.0.1
