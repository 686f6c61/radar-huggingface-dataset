# VisualInference/DR-Tulu2-4B-MLX-4bit

## Resumen

DR-Tulu2-4B-MLX-4bit es una compilación cuantizada a 4 bits del modelo allenai/DR-Tulu2-4B, un agente de investigación profunda (deep research) de 4.200 millones de parámetros desarrollado por el Allen Institute for AI (Ai2). El modelo base se entrenó mediante aprendizaje por refuerzo a partir de Qwen3.5-4B y está diseñado para responder preguntas realizando búsquedas, leyendo fuentes y razonando a lo largo de múltiples turnos. Esta versión, publicada por VisualInference, convierte los pesos al formato mlx-lm para ejecución nativa en Apple Silicon, reduciendo el espacio en disco de 8,4 GiB a 2,24 GiB y el pico de memoria de 8,0 GiB a 2,5 GiB.

La relevancia de esta build radica en que permite ejecutar un agente de investigación con capacidad de razonamiento multi-turno en cualquier Mac con Apple Silicon, incluidos equipos con 8 GB de memoria unificada. La cuantización a 4 bits con grupos de 64 mantiene el tokenizador, la plantilla de chat y la configuración de generación originales de Ai2 sin modificaciones, lo que facilita la integración con el bucle de agente publicado por Ai2.

El modelo conserva el modo de razonamiento (thinking) activado por defecto, con cadenas de pensamiento que oscilan entre 2.000 y 4.000 tokens en preguntas cortas, por lo que requiere configurar al menos 4.096 tokens de salida por turno o desactivar el thinking explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5-4B), con torre de visión Qwen3.5 no incluida en esta build |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit affine, grupos de 64, round to nearest (4,50 bits por peso) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato mlx-lm (2,24 GiB) |

## Arquitectura y entrenamiento

El modelo base DR-Tulu2-4B parte de Qwen3.5-4B, un transformer denso de 4.200 millones de parámetros, y se entrena mediante aprendizaje por refuerzo para actuar como agente de investigación profunda. El entrenamiento está orientado a un bucle de agente en el que el modelo formula consultas de búsqueda, lee los resultados y razona sobre ellos a lo largo de varios turnos antes de emitir una respuesta. Ai2 publica el código del bucle de agente (herramientas de búsqueda y web) en su repositorio de GitHub.

Esta compilación concreta no modifica la arquitectura ni el entrenamiento: aplica cuantización de 4 bits affine con grupos de 64 a todas las capas lineales del modelo de lenguaje mediante `mlx_lm.convert`, con redondeo al vecino más cercano. La torre de visión de Qwen3.5 que porta el checkpoint original no se incluye porque Ai2 no la utiliza (el modelo solo acepta texto) y mlx-lm no la carga. La build se generó a partir de la revisión upstream `bde87918a225`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO más allá de la mención al aprendizaje por refuerzo.

## Capacidades

- Generación de texto y razonamiento multi-turno con modo thinking activado por defecto.
- Investigación profunda: búsqueda, lectura y síntesis de información a lo largo de múltiples turnos mediante herramientas externas.
- Razonamiento aritmético básico (validado con un problema de palabra sobre tiempo de viaje de un tren, respuesta correcta: 185 minutos).
- Generación de código (validado con una función para fusionar intervalos solapados, resultado correcto).
- Traducción (validada a español y chino, ambas correctas).
- Soporte de tool calling y function calling a través del bucle de agente de Ai2.
- Capacidad de agentes y razonamiento multi-paso orientado a tareas de búsqueda.
- Multilingüe limitado: solo inglés declarado oficialmente, aunque en pruebas puntuales tradujo a español y chino.
- Modo thinking desactivable mediante `--chat-template-config '{"enable_thinking": false}'`.

## Casos de uso

- Investigación profunda automatizada: el modelo se integra con el bucle de agente de Ai2 para formular consultas de búsqueda, leer fuentes y sintetizar respuestas multi-turno, aprovechando su entrenamiento específico con RL para esta tarea.
- Asistente de documentación técnica en Mac: con 2,5 GiB de pico de memoria, se puede desplegar localmente en un Mac de 8 GB para responder preguntas consultando documentación web mediante herramientas.
- Prototipado de agentes en Apple Silicon: sirve como banco de pruebas para desarrolladores que quieran validar bucles de agente con tool calling antes de migrar a modelos mayores, gracias a sus 89 tok/s de decodificación en M4 Pro.
- Servidor compatible con OpenAI en local: mediante `mlx_lm.server` se expone una API compatible con OpenAI en `127.0.0.1:8080`, útil para integrar el agente en aplicaciones existentes sin infraestructura cloud.
- Traducción asistida con razonamiento: aunque el modelo está orientado a inglés, las pruebas de validación muestran traducciones correctas a español y chino, lo que permite usarlo en tareas puntuales de traducción con verificación humana.
- Generación de código en entornos con recursos limitados: la validación con la función de fusión de intervalos demuestra capacidad para tareas de código acotadas, adecuada para asistentes de edición locales en Mac.
- Educación e investigación académica: investigadores que necesiten reproducir experimentos de agentes de deep research en hardware de consumo pueden usar esta build sin acceso a GPUs dedicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card indica explícitamente que las evaluaciones de pérdida en held-out, conjuntos de tareas y comprobaciones de tool calling están pendientes. Los únicos datos de rendimiento publicados son de velocidad y memoria:

| Metrica | Original (bf16) | 4bit (esta build) | 8bit |
|---|---|---|---|
| Pesos | 8,4 GiB | 2,24 GiB | 4,19 GiB |
| Bits por peso | 16 | 4,50 | 8,50 |
| Velocidad de decodificación | 28 tok/s | 89 tok/s | 51 tok/s |
| Pico de memoria | 8,0 GiB | 2,5 GiB | 4,4 GiB |

Medido en un Mac mini (M4 Pro, 48 GB), mlx 0.32.5, decodificación greedy, pregunta de 23 tokens con thinking desactivado y límite de 256 tokens.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 2,5 GiB de pico durante la inferencia con la build de 4 bits; 8,0 GiB con el original en bf16.
- GPU recomendadas: Apple Silicon en general; probado en Mac mini con M4 Pro y 48 GB. Cabe en Macs con 8 GB de memoria unificada según la model card.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon, incluidos modelos de 8 GB. No está pensado para GPUs NVIDIA/AMD, ya que el formato es mlx-lm.
- Opciones de despliegue: `mlx_lm.generate` (CLI), `mlx_lm` (Python), `mlx_lm.server` (servidor compatible con OpenAI). No compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: 89 tok/s de decodificación en M4 Pro con greedy decoding y thinking desactivado; el modo thinking por defecto genera entre 2.000 y 4.000 tokens de razonamiento por turno, lo que incrementa la latencia percibida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DR-Tulu2-4B-MLX-4bit (esta build) | 4,2 B | No disponible | mlx-lm 4-bit | Apache 2.0 | Hugging Face (VisualInference) |
| allenai/DR-Tulu2-4B (original) | 4,2 B | No disponible | safetensors bf16 | Apache 2.0 | Hugging Face (Ai2) |
| DR-Tulu2-4B MLX 8bit | 4,2 B | No disponible | mlx-lm 8-bit | Apache 2.0 | No publicada aún según la model card |

No se dispone de información sobre otros modelos comparables de la misma categoría (agentes de deep research de ~4B) en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado para usarse como agente de deep research con herramientas de búsqueda, no para programación abierta ni para responder únicamente desde su conocimiento interno.
- Solo inglés declarado oficialmente; el rendimiento en otros idiomas no está garantizado pese a las pruebas puntuales de traducción.
- Riesgo de alucinación inherente a modelos de 4B y al modo de razonamiento largo; las respuestas deben verificarse cuando se usen sin herramientas de búsqueda.
- El modo thinking está activado por defecto y consume entre 2.000 y 4.000 tokens por turno en preguntas cortas, lo que puede agotar el límite de salida si no se configura adecuadamente.
- No se han medido pérdida en held-out, conjuntos de tareas estándar ni comprobaciones de tool calling; el rendimiento cuantitativo frente al original es desconocido.
- Validación realizada en una sola máquina (M4 Pro, 48 GB); el comportamiento en otros chips Apple Silicon no está verificado.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda consultar las Responsible Use Guidelines de Ai2.
- La torre de visión del checkpoint original no está incluida; el modelo es solo texto.
- El formato mlx-lm limita el despliegue a Apple Silicon; no es portable a GPUs NVIDIA ni a entornos cloud estándar sin reconversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VisualInference/DR-Tulu2-4B-MLX-4bit
- Modelo base en Hugging Face: https://huggingface.co/allenai/DR-Tulu2-4B
- Repositorio del bucle de agente de Ai2: https://github.com/allenai/dr-tulu2
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Responsible Use Guidelines de Ai2: https://allenai.org/responsible-use
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
