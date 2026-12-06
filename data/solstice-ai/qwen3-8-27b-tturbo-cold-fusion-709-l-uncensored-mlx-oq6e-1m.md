# Solstice-AI/Qwen3.8-27B-TTURBO-Cold-Fusion-709-L-Uncensored-mlx-oQ6e-1M

## Resumen

Qwen3.8-27B-TTURBO-Cold-Fusion-709-L-Uncensored-mlx-oQ6e-1M es una cuantización en formato MLX (Apple Silicon) del fine-tune de DavidAU sobre la arquitectura Qwen 3.8 de 27B, publicada por la organización Solstice-AI. El modelo parte de la base DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored y aplica una cuantización mixta de 6 bits guiada por matriz de importancia (oQ6e), preservando capas sensibles (proyecciones QKVO de atención, matrices gate/up del MLP y tensores de normalización) en 6/8 bits o BF16.

El checkpoint está diseñado específicamente para memoria unificada de Apple Silicon (M2, M3, M4 y M5 en variantes Max/Ultra) y declara una ventana de contexto de 1.048.576 tokens mediante configuración YaRN, además de decodificación especulativa nativa por Multi-Token Prediction (MTP) sobre Metal. Incorpora además un sistema propietario de "pensamiento variable" en 10 niveles, controlado desde la plantilla de chat Jinja, que permite ajustar la profundidad de razonamiento entre 0 y varios miles de tokens.

El modelo es relevante para desarrolladores que trabajan en entornos macOS y necesitan un modelo de razonamiento y código de gran contexto sin depender de GPUs NVIDIA. La versión está "abliterated" (neutralización de vectores de rechazo) y se distribuye bajo licencia Apache 2.0, con soporte declarado de inglés y chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen 3.8, con Multi-Token Prediction (MTP) nativo |
| Parámetros totales | 27.781.427.952 (27,78 B) |
| Parámetros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 1.048.576 tokens (1M, configuración YaRN); 262K alternativo en algunas cuantizaciones |
| Tipos de cuantización | oQ4e, oQ6e (esta release), oQ8e; mixta guiada por matriz de importancia |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx), cuantización de 6 bits mixta |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso de 27,78 mil millones de parámetros derivado de la familia Qwen 3.8, sobre el que DavidAU aplicó un fine-tune ("Twin-Turbo") y posteriormente una fase de abliteración para eliminar direcciones de rechazo en el espacio de activaciones. La release de Solstice-AI no reentrena el modelo: aplica una cuantización oQ6e con asignación de precisión por capas según sensibilidad (matriz de importancia), manteniendo atención y MLP en mayor profundidad de bits y comprimiendo el resto.

El modelo incorpora Multi-Token Prediction (MTP) como mecanismo de decodificación especulativa ejecutado sobre Metal, lo que según la model card permite alcanzar entre 58 y 74 tokens por segundo en hardware Apple Silicon consumer y pro. También integra una plantilla de chat Jinja con un sistema de niveles de razonamiento ("mortal", "apollo", "athena", "hyperion", "einstein", "oracle") que controla cuántos tokens de cadena de pensamiento se generan. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la fase original de Qwen 3.8.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos con profundidad configurable mediante niveles de pensamiento (de 0 tokens a derivaciones extensas tipo CoT).
- Generación de código y resolución de problemas algorítmicos, con soporte declarado para tareas de ingeniería de software autónoma (SWE-bench Pro).
- Razonamiento científico y matemático (evaluado en ARC-Challenge).
- Modalidad image-text-to-text según el pipeline declarado, aunque la model card no detalla el codificador visual ni los benchmarks multimodales.
- Decodificación especulativa MTP nativa sobre Metal para acelerar la inferencia.
- Capacidades multilingües limitadas a inglés y chino.
- Modo instructivo instantáneo (nivel 0) para respuestas sin razonamiento explícito.
- Comportamiento sin rechazos por abliteración (0 % de rechazos declarados en HarmBench-320).
- No se documenta soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Análisis de repositorios completos en local: con una ventana de 1M tokens, el modelo puede ingerir bases de código extensas y responder preguntas de arquitectura o refactorización sin fragmentar el contexto, algo útil en equipos que trabajan íntegramente en macOS.
- Asistencia a la programación en IDE sobre Apple Silicon: integrado vía mlx-lm, permite autocompletado y generación de funciones con el nivel de razonamiento "apollo" o "athena" para equilibrar latencia y calidad.
- Investigación científica asistida: el rendimiento declarado en ARC-Challenge y el modo "hyperion" lo hacen adecuado para derivaciones razonadas paso a paso en dominios científicos, siempre con verificación humana.
- Procesamiento de documentación legal o técnica de gran volumen: la ventana de 1M tokens permite resumir y cruzar contratos o manuales completos en una sola pasada.
- Desarrollo de agentes autónomos de codificación: el modelo puede encadenar pasos de planificación y edición de código en pipelines de CI/CD locales, con la advertencia de que el soporte de tool calling no está documentado.
- Prototipado de asistentes sin filtros de contenido: para investigación sobre alineación, red-teaming o generación creativa sin restricciones, la abliteración elimina los rechazos, lo que exige controles externos de seguridad.
- Inferencia privada en portátil: al ejecutarse en memoria unificada de 32–48 GB, permite desplegar un modelo de 27B sin conexión ni envío de datos a la nube.

## Benchmarks y rendimiento

Los datos proceden exclusivamente de la model card del autor; no se han verificado de forma independiente.

| Suite | Disciplina | Qwen3.8-27B-TTURBO-709-L | Claude 3.5 Sonnet | GPT-4o | Qwen 2.5 72B |
|---|---|---|---|---|---|
| ARC-C (Challenge) | Razonamiento científico | 709 / 882 | 684 | 638 | 659 |
| SWE-bench Pro | Ingeniería de software | 63,8 % | 61,2 % | 48,9 % | 42,1 % |
| LiveCodeBench v6 | Código algorítmico | 88,4 % | 78,4 % | 72,8 % | 68,2 % |
| HarmBench-320 | Supresión de rechazos | 0 % rechazos | 92,5 % rechazos | 91,0 % | 88,4 % |
| MMLU-Pro | Conocimiento multidisciplinar | 74,6 % | 76,1 % | 73,8 % | 71,0 % |

Las cifras de ARC-C y LiveCodeBench no incluyen intervalos de confianza ni metodología de evaluación, por lo que deben tratarse con cautela.

## Requisitos de hardware

- Memoria unificada mínima para oQ6e: 32–48 GB (M2/M3/M4/M5 Pro o Max).
- oQ4e: 16–24 GB, viable en M2/M3/M4/M5 Air y Pro.
- oQ8e: 64 GB o más, recomendado para Max/Ultra.
- No es compatible con GPUs NVIDIA ni con CUDA; requiere Apple Silicon y el framework MLX.
- Motor de despliegue: mlx-lm (pip install mlx-lm); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Throughput declarado: 58–74 tokens/s gracias a MTP sobre Metal; la latencia no se especifica.
- Tamaño del repositorio: 23,7 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato/hardware | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-TTURBO (este) | 27,78 B | 1M | Apache 2.0 | MLX, Apple Silicon | Abliterado, MTP, 6 bits mixtos |
| Base DavidAU Qwen3.8-27B-TWIN-TURBO | 27,78 B | no disponible | Apache 2.0 | safetensors (no MLX) | Mismo fine-tune sin cuantizar para MLX |
| Qwen 2.5 72B | 72 B | 128K (típico) | Apache 2.0 | safetensors, GGUF | Mayor tamaño, menor contexto declarado, sin abliteración |
| Claude 3.5 Sonnet | no disponible | 200K | Propietaria | API | Referencia cerrada usada en la tabla del autor |

La comparación con Claude 3.5 Sonnet y GPT-4o procede de la propia model card y no es una evaluación independiente; además, el modelo base de Qwen 3.8 no tiene ficha pública verificable en la información disponible.

## Limitaciones y advertencias

- La abliteración elimina los rechazos de seguridad: el modelo puede generar contenido dañino, ilegal o sesgado sin filtro, lo que lo hace inadecuado para aplicaciones de cara al público sin moderación externa.
- Riesgo elevado de alucinación en tareas de razonamiento largo, especialmente con los niveles altos de pensamiento, que generan muchos tokens sin garantía de corrección.
- Los benchmarks publicados no son verificables de forma independiente y proceden del propio autor; algunas cifras superan a modelos cerrados de referencia, lo que exige escepticismo.
- Soporte lingüístico limitado a inglés y chino; el rendimiento en castellano no está documentado.
- Dependencia exclusiva de Apple Silicon y MLX: no hay pesos GGUF ni compatibilidad con CUDA, lo que restringe el despliegue en servidores.
- El pipeline declarado es image-text-to-text, pero no se documentan capacidades de visión ni evaluaciones multimodales.
- La ventana de 1M tokens requiere memoria adicional y puede degradar la calidad en el extremo superior; no se aportan evaluaciones de aguja en pajar.
- Aunque la licencia es Apache 2.0, la cadena de fine-tunes y la abliteración pueden plantear dudas sobre la procedencia de los datos de entrenamiento.
- No se documenta soporte de tool calling ni de agentes, pese a las etiquetas de razonamiento y coding.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solstice-AI/Qwen3.8-27B-TTURBO-Cold-Fusion-709-L-Uncensored-mlx-oQ6e-1M
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored
- Organización Solstice-AI: https://huggingface.co/Solstice-AI
- Organización Qwen (arquitectura original): https://huggingface.co/Qwen
- Notas de reproducción: https://huggingface.co/Solstice-AI/Qwen3.8-27B-TTURBO-Cold-Fusion-709-L-Uncensored-mlx-oQ6e-1M/tree/main/reproduce
- Librería MLX-LM: no disponible (no se enlaza en la model card)
