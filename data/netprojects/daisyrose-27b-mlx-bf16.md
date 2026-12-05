# netprojects/DaisyRose-27B-MLX-bf16

## Resumen

DaisyRose-27B es un modelo de lenguaje y visión de 27.781 millones de parámetros desarrollado por RadixArk como una versión refinada mediante aprendizaje por refuerzo de Qwen3.8-27B. A diferencia de los pipelines habituales de ajuste supervisado más RLHF, RadixArk entrenó DaisyRose exclusivamente con RL sobre aproximadamente 1.200 tareas de agentes de horizonte largo, sin SFT ni destilación, conservando la arquitectura, el tokenizador, la plantilla de chat y la comprensión de imágenes del modelo base, así como su ventana de contexto de 256K tokens.

La versión aquí descrita, publicada por el usuario netprojects, es una conversión a formato MLX en bfloat16 pensada para Apple Silicon. Incluye el codificador visual y la capa propia de predicción multi-token (MTP) de DaisyRose, lo que permite decodificación especulativa integrada. El repositorio ocupa 55,6 GB y requiere un Mac con 96 GB de memoria unificada o más para ejecutarse en bf16.

El interés actual del modelo reside en su perfil de agente autónomo: mejora de forma notable al base en tareas de terminal y de ingeniería de software, mantiene un modo de razonamiento activado por defecto y ofrece control explícito del esfuerzo de razonamiento mediante la plantilla de chat. La licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con capa MTP (predicción multi-token); base Qwen3.8-27B, incluye codificador visual |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | bf16 (esta build); el autor publica además builds MLX de 8, 6, 4, 3 y 2.5 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, bfloat16), con `model-mtp.safetensors` separado |

## Arquitectura y entrenamiento

DaisyRose-27B mantiene la arquitectura del Qwen3.8-27B: un transformer denso de 27.781 millones de parámetros con tokenizador y plantilla de chat idénticos, a los que se añade un codificador visual para entrada image-text-to-text. La innovación de RadixArk no está en la arquitectura sino en el entrenamiento: el modelo se obtuvo aplicando únicamente aprendizaje por refuerzo sobre unas 1.200 tareas de agentes de horizonte largo, sin fase de ajuste supervisado ni destilación. Según el autor, el config y la lista de tensores son idénticos a los de Qwen3.8-27B.

La conversión a MLX conserva la capa MTP propia del modelo en un fichero aparte en bfloat16, que mlx-vlm puede usar como modelo borrador para decodificación especulativa: cada token propuesto se verifica con el modelo completo, de modo que con decodificación voraz el texto coincide con la decodificación normal salvo en empates cercanos. La plantilla de chat admite los parámetros `reasoning_effort` (valores `xhigh` por defecto, `medium` y `low`) y `enable_thinking=False` para responder directamente. Las llamadas a herramientas emplean el formato XML de Qwen (`<tool_call><function=...><parameter=...>`), que el servidor de mlx-lm devuelve como `tool_calls` de OpenAI.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activado por defecto (el razonamiento aparece antes de la etiqueta de cierre think).
- Control del esfuerzo de razonamiento mediante `reasoning_effort` (`xhigh`, `medium`, `low`) y desactivación del pensamiento con `enable_thinking=False`.
- Comprensión de imágenes y texto (pipeline image-text-to-text) a través de mlx-vlm.
- Llamada a herramientas y funciones en formato XML de Qwen, expuesta como `tool_calls` estilo OpenAI.
- Ejecución de tareas de agente de horizonte largo, incluyendo uso de terminal e ingeniería de software.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Decodificación especulativa mediante su propia capa MTP.

## Casos de uso

- Automatización de tareas de terminal: el modelo está entrenado específicamente sobre tareas de terminal de horizonte largo y obtiene 75,5 en Terminal Bench 2.1 frente a 73,0 del base, por lo que encaja en agentes que ejecutan comandos, interpretan salidas y corrigen errores de forma iterativa.
- Ingeniería de software asistida: con 94,7 en SWE Bench Pro v2 y 46,2 en DeepSWE v1.1, es adecuado para agentes que localizan fallos, editan repositorios y validan parches en pipelines de CI/CD mediante tool calling.
- Asistente de desarrollo en local sobre Apple Silicon: la build de 6 bits (23,1 GB) corre en Macs de 36 GB o más y permite integrar el modelo en LM Studio o mlx-lm sin depender de la nube.
- Análisis de capturas y documentación técnica: al aceptar image-text-to-text, puede leer capturas de terminal o diagramas y responder preguntas sobre ellos, por ejemplo identificando el error mostrado en una pantalla.
- Razonamiento científico y matemático de alta exigencia: con 90,7 en GPQA Diamond y modo de pensamiento por defecto, sirve para resolver problemas que requieren cadenas de razonamiento largas, reservando `reasoning_effort=xhigh` para los casos difíciles.
- Agentes multi-paso con contexto extenso: la ventana de 256K tokens permite mantener historiales largos de conversación y trazas de herramientas sin truncar, útil en orquestadores que encadenan decenas de pasos.
- Generación de código con baja latencia: la capa MTP como modelo borrador acelera la decodificación en tareas de código con salida determinista, manteniendo la verificación del modelo completo.

## Benchmarks y rendimiento

Resultados publicados por RadixArk para los pesos originales BF16/FP8, comparando con el modelo base:

| Benchmark | DaisyRose-27B | Qwen3.8-27B |
|---|---:|---:|
| Terminal Bench 4.1 | 12,0 | 5,6 |
| Terminal Bench 2.1 | 75,5 | 73,0 |
| DeepSWE v1.1 | 46,2 | 42,2 |
| SWE Bench Pro v2 | 94,7 | 91,3 |
| HLE (solo texto) | 34,3 | 33,9 |
| IFBench | 82,4 | 79,5 |
| GPQA Diamond | 90,7 | 89,2 |

Fidelidad de las builds MLX publicadas por netprojects frente a bf16:

| Build | Tamano | Bits por peso | Mismo siguiente token que bf16 | KL vs bf16 | GSM8K (50 preguntas) | Memoria pico, prompt de 8K | Mac recomendado |
|---|---:|---:|---:|---:|---:|---:|---|
| 6 bits (recomendada) | 23,1 GB | 6,66 | 98,7% | 0,0014 | 44/50 | 23,4 GB | 36 GB+ |
| 8 bits | 29,9 GB | 8,63 | 99,5% | 0,0004 | 45/50 | 29,7 GB | 48 GB+ |
| 4 bits | 16,3 GB | 4,70 | 95,8% | 0,0207 | 45/50 | 17,1 GB | 32 GB+ |
| 3 bits | 13,8 GB | 3,91 | 92,1% | 0,0814 | 43/50 | 14,6 GB | 24 GB+ |
| 2,5 bits | 11,8 GB | 3,65 | 87,6% | 0,2138 | 42/50 | 13,8 GB | 24 GB+ |
| bf16 | 55,6 GB | 16 | referencia | – | – | 53,4 GB | 96 GB+ |

## Requisitos de hardware

- VRAM o memoria unificada: 53,4 GB de pico para esta build bf16 con prompt de 8K tokens; 23,4 GB para la de 6 bits y 17,1 GB para la de 4 bits.
- GPU recomendadas: Apple Silicon exclusivamente (mlx). Medido en un MacBook Pro M5 Max de 128 GB; para bf16 se recomienda un Mac de 96 GB o más.
- GPU de consumo: no aplica a esta build; está pensada para Macs. En Macs de 24 GB caben las builds de 3 y 2,5 bits, y con el límite de memoria GPU elevado (`sudo sysctl iogpu.wired_limit_mb=27000` en un Mac de 32 GB) la de 6 bits funciona en 32 GB y la de 4 bits en 24 GB con contextos cortos.
- Despliegue: mlx-lm (versión 0.32.2 o superior) para texto, con servidor compatible con la API de OpenAI; mlx-vlm (0.7.11 o superior) para imagen y para usar la capa MTP como modelo borrador; LM Studio como opción de interfaz.
- Latencia y throughput: no disponibles de forma numérica; la decodificación especulativa con MTP reduce el tiempo de generación en salidas deterministas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DaisyRose-27B (esta build, MLX bf16) | 27,8B | 256K | Apache 2.0 | Hugging Face, MLX | Entrenado solo con RL sobre tareas de agente; incluye visión y MTP |
| Qwen3.8-27B | 27,8B | 256K | no disponible en la información | Hugging Face | Modelo base; DaisyRose lo supera en todos los benchmarks publicados |
| Builds MLX cuantizadas del mismo modelo | 27,8B | 256K | Apache 2.0 | Hugging Face, MLX | 8, 6, 4, 3 y 2,5 bits; la de 6 bits es la recomendada por el autor |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen3.8-27B hereda los sesgos de su base y de los datos de entrenamiento por RL.
- Riesgo de alucinación: presente como en cualquier modelo de lenguaje; el modo de pensamiento por defecto puede alargar las respuestas y, en problemas difíciles, consumir muchos tokens antes de concluir.
- Idiomas soportados: no documentados; no se garantiza un rendimiento multilingüe homogéneo.
- Contexto: la ventana de 256K exige más memoria que la indicada para prompts de 8K; los requisitos de memoria crecen con la longitud del contexto.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base RadixArk/DaisyRose-27B y de Qwen3.8-27B antes de redistribuir.
- Producción: esta build está atada a Apple Silicon y a las versiones mínimas de mlx-lm y mlx-vlm; en otras plataformas hay que usar los pesos originales. La decodificación con MTP puede divergir ligeramente del texto normal en empates cercanos.
- La build de 2,5 bits pierde la capacidad de visión (solo texto) y su fidelidad baja al 87,6% de coincidencia con bf16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/DaisyRose-27B-MLX-bf16
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Build de 6 bits: https://huggingface.co/netprojects/DaisyRose-27B-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/DaisyRose-27B-MLX-8bit
- Build de 4 bits: https://huggingface.co/netprojects/DaisyRose-27B-MLX-4bit
- Build de 3 bits: https://huggingface.co/netprojects/DaisyRose-27B-MLX-3bit
- Build de 2,5 bits: https://huggingface.co/netprojects/DaisyRose-27B-MLX-2.5bit
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
