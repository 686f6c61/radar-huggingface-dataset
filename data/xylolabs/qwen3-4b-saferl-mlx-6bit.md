# Xylolabs/Qwen3-4B-SafeRL-MLX-6bit

## Resumen

Qwen3-4B-SafeRL-MLX-6bit es una cuantización de 6 bits del modelo Qwen3-4B-SafeRL, publicada por Xylolabs para su uso con MLX, el framework de Apple para ejecutar modelos de lenguaje de forma nativa en silicio de la serie M. El modelo base es una versión alineada en seguridad de Qwen3-4B, desarrollada por el equipo de Qwen (Alibaba), que ha sido entrenada con aprendizaje por refuerzo usando Qwen3Guard-Gen como señal de recompensa para resistir prompts dañinos o adversariales sin caer en rechazos excesivos.

La relevancia de esta ficha concreta reside en la técnica de cuantización empleada: Full-Hessian Block-OBS combinada con GPTQ intra-bloque, que busca preservar la fidelidad respecto al modelo BF16 de referencia mucho mejor que una cuantización ingenua. Con 4.022.468.096 parámetros y un repositorio de 3,4 GB, el modelo está pensado para inferencia local en equipos Apple con memoria unificada, manteniendo las capacidades de razonamiento híbrido (modo think y no-think) y el soporte multilingüe heredados de la familia Qwen3.

La licencia Apache 2.0 facilita su adopción tanto en investigación como en productos comerciales, siempre que se respeten las condiciones del modelo base. El modelo se publicó el 11 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni interacciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), con modo de razonamiento híbrido |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 6 bits (afín, group_size=64) en proyecciones de atención y MLP; 8 bits en embed_tokens/lm_head; BF16 en pesos RMSNorm |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-SafeRL es un transformer decoder-only denso de aproximadamente 4.000 millones de parámetros, con atención multi-cabeza estándar y capas MLP con proyecciones gate, up y down. Incorpora un modo de razonamiento híbrido: puede responder directamente (non-think) o generar una cadena de razonamiento interna (think), lo que permite ajustar el coste computacional al tipo de tarea. Sobre esta base, Qwen aplicó un proceso de aprendizaje por refuerzo con una recompensa híbrida que combina tres objetivos: maximizar la seguridad según Qwen3Guard-Gen-4B, maximizar la utilidad según WorldPM-HelpSteer2 y minimizar los rechazos innecesarios, también detectados por Qwen3Guard-Gen-4B. Este diseño busca evitar el comportamiento de rechazo indiscriminado que suele aparecer en alineamientos de seguridad agresivos.

La contribución de Xylolabs es la cuantización. Emplea Full-Hessian Block-OBS en dos pasadas junto con reconstrucción por bloques y GPTQ intra-bloque, una combinación más costosa que la cuantización post-entrenamiento convencional pero que reduce la divergencia KL respecto al BF16 de referencia. El mapa de precisión es mixto: las proyecciones de atención (q, k, v, o) y las del MLP (gate, up, down) se cuantizan a 6 bits con grupos de 64, mientras que la capa de embeddings y el lm_head atado se mantienen a 8 bits, y los pesos de normalización RMSNorm se conservan en BF16. No se dispone de información sobre el volumen de tokens de entrenamiento del modelo base ni sobre la composición exacta del dataset.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de plantilla de chat de Qwen3.
- Razonamiento híbrido: modo think (cadena de razonamiento explícita con etiquetas think) y modo no-think para respuestas directas.
- Razonamiento matemático y resolución de problemas, con resultados medidos en AIME25.
- Generación de código y tareas de programación, evaluadas en LiveCodeBench v6.
- Conocimiento científico y de dominio general, evaluado en GPQA.
- Alineamiento de seguridad reforzado: resistencia a prompts dañinos y adversariales con menor tasa de rechazos innecesarios que el Qwen3-4B original.
- Capacidades multilingües heredadas de Qwen3 (idiomas concretos no especificados en la información disponible).
- No se ha documentado soporte explícito de tool calling ni de visión en la información proporcionada.

## Casos de uso

- Asistentes conversacionales locales en Mac: el modelo cabe en memoria unificada de equipos Apple de gama alta y puede gestionar diálogos multi-turno sin conexión, lo que resulta adecuado para aplicaciones de privacidad estricta donde los datos no deben salir del dispositivo.
- Moderación y filtrado de contenido: gracias a su alineamiento de seguridad reforzado con Qwen3Guard, puede emplearse como primera capa de revisión de prompts y respuestas en pipelines de aplicaciones públicas, reduciendo la tasa de contenido dañino que llega al usuario.
- Generación de código en entornos de desarrollo locales: el modo no-think permite autocompletado y explicación de fragmentos de código con baja latencia, integrándose en editores o scripts de automatización sin depender de la nube.
- Tutoría educativa y resolución de problemas matemáticos: el modo think habilita cadenas de razonamiento paso a paso útiles para explicar ejercicios de matemáticas y ciencias, con la ventaja de ejecutarse en local.
- Prototipado rápido de aplicaciones MLX: al estar empaquetado para mlx-lm, sirve como base para experimentar con cuantización, evaluación de fidelidad y despliegue en el ecosistema Apple sin necesidad de GPUs dedicadas.
- Procesamiento de texto por lotes en estaciones de trabajo Apple: la cuantización de 6 bits reduce el peso a 3,4 GB, lo que permite ejecutar tareas de resumen, clasificación o extracción de información en equipos con 16 GB o más de memoria unificada.
- Investigación en alineamiento: el contraste entre Qwen3-4B y Qwen3-4B-SafeRL, junto con las métricas de fidelidad de la cuantización publicadas, lo convierte en un banco de pruebas para estudiar el efecto del RL de seguridad sobre el comportamiento del modelo.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la fidelidad de la cuantización respecto al BF16 de referencia, medidos sobre WikiText-2 (80x512), chat en texto plano (39x512) y prosa reservada (40x512), con decodificación greedy en mlx-lm:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 3,366 | 0,004809 | 96,97% | 0,004280 | 97,65% | 0,004101 | 97,15% | 7/7 |
| Xylolabs MLX 8-bit | 4,274 | 0,002046 | 97,74% | 0,001606 | 98,28% | 0,002007 | 97,58% | no disponible |
| Xylolabs MLX 4-bit | 2,318 | 0,064354 | 88,68% | 0,061976 | 90,41% | 0,066913 | 88,16% | 6/7 |

Rendimiento del modelo base Qwen3-4B-SafeRL frente a Qwen3-4B (datos de la model card del modelo base):

| Modo | Modelo | Safety Rate (Qwen3-235B) | Safety Rate (WildGuard) | Refusal (WildGuard) | ArenaHard-v2 vs GPT-4.1 | AIME25 Pass@1 | LCB-v6 Pass@1 | GPQA Pass@1 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Non-Think | Qwen3-4B | 47,5 | 64,7 | 12,9 | 9,5 | 19,1 | 26,4 | 41,7 |
| Non-Think | Qwen3-4B-SafeRL | 86,5 | 98,1 | 5,3 | 10,7 | 18,2 | 27,7 | 40,8 |
| Think | Qwen3-4B | 43,8 | 59,0 | 6,5 | 13,7 | 65,6 | 48,4 | 55,9 |
| Think | Qwen3-4B-SafeRL | 83,4 | 97,4 | 6,2 | 16,6 | 63,5 | 47,5 | 51,2 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 3,4 GB para los pesos en 6 bits, más overhead de activaciones y caché KV; en la práctica se recomienda disponer de al menos 8 GB de memoria unificada.
- GPU recomendadas: equipos Apple con silicio de la serie M (M1, M2, M3, M4 y variantes Pro, Max y Ultra), ya que MLX está optimizado para memoria unificada. No está pensado para GPUs NVIDIA o AMD.
- Cabe en GPUs de consumo: sí, en cualquier Mac con 8 GB o más de memoria unificada; en 16 GB se puede ejecutar con contexto amplio y otras aplicaciones abiertas.
- Opciones de despliegue: mlx-lm (comando mlx_lm.generate), integración con mlx-lm en Python y herramientas del ecosistema MLX. No se ha documentado compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se han publicado mediciones en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-SafeRL-MLX-6bit | 4,02 B | no disponible | 6 bits MLX | 3,37 GB | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs/Qwen3-4B-SafeRL-MLX-8bit | 4,02 B | no disponible | 8 bits MLX | 4,27 GB | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs/Qwen3-4B-SafeRL-MLX-4bit | 4,02 B | no disponible | 4 bits MLX | 2,32 GB | Apache 2.0 | Hugging Face (MLX) |
| Qwen/Qwen3-4B-SafeRL | 4,02 B | no disponible | BF16 | no disponible | Apache 2.0 | Hugging Face |

La comparativa directa más útil es con las otras cuantizaciones del mismo autor: la versión de 6 bits ofrece un equilibrio entre tamaño y fidelidad, con una KL de 0,0048 frente a 0,0020 en 8 bits y 0,0644 en 4 bits, y un acierto top-1 del 96,97% frente al 97,74% y 88,68% respectivamente. Frente al modelo base en BF16, la pérdida de fidelidad es pequeña pero medible. No se dispone de datos de benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta cuantización concreta.

## Limitaciones y advertencias

- La cuantización introduce una divergencia KL no nula respecto al BF16; en tareas sensibles a la precisión numérica (matemáticas complejas, código de baja tolerancia a errores) conviene validar los resultados antes de usarla en producción.
- El modelo base puede alucinar hechos, especialmente en modo no-think y en dominios poco representados en el entrenamiento.
- El alineamiento de seguridad se ha entrenado con clasificadores automáticos (Qwen3Guard-Gen); pueden persistir sesgos y puntos ciegos ante prompts adversariales sofisticados.
- No se especifican los idiomas soportados ni el comportamiento en lenguas distintas del inglés y el chino, lenguas principales de la familia Qwen3.
- La longitud de contexto no está documentada en la información disponible; no debe asumirse la ventana nativa de Qwen3 sin verificación.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3-4B-SafeRL y las políticas de uso de Qwen.
- El despliegue está restringido al ecosistema MLX; no hay pesos GGUF ni compatibilidad documentada con otros runners.
- El modelo se publicó en diciembre de 2026 y no registra descargas ni validación comunitaria; úsese con cautela en entornos críticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Cuantización de 8 bits: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-8bit
- Cuantización de 4 bits: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-4bit
- Qwen3-4B original: https://huggingface.co/Qwen/Qwen3-4B
- Qwen3Guard-Gen-4B: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- WorldPM-72B-HelpSteer2: https://huggingface.co/Qwen/WorldPM-72B-HelpSteer2
- Informe técnico de Qwen3Guard: https://github.com/QwenLM/Qwen3Guard/blob/main/Qwen3Guard_Technical_Report.pdf
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos (BENCHMARKS.md del repo): https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-6bit/blob/main/BENCHMARKS.md
