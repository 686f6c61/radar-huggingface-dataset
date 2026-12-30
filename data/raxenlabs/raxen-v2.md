# raxenlabs/Raxen-v2

## Resumen

Raxen-v2 (anteriormente JaneGPT-v2) es un clasificador de intenciones en inglés de 7,87 millones de parámetros desarrollado por Raxen Labs (Ravindu Senanayake, Sri Lanka) como núcleo de comprensión de comandos de JANE, un asistente de voz totalmente offline y centrado en la privacidad. El modelo resuelve un problema concreto: enrutar comandos hablados cortos hacia una de 22 acciones posibles con baja latencia, evitando los 10-22 segundos de retraso que introducía un Llama 3 8B en comandos simples como "turn up the volume".

Se trata de un transformer decoder-only con cabeza de clasificación, dimensión de embedding de 256, 8 capas, 8 cabezas de atención con GQA (4 cabezas KV), FFN de 672 y longitud máxima de secuencia de 256 tokens. El checkpoint ocupa unos 30 MB, lo que lo hace apto para despliegue en dispositivos con recursos limitados y en GPU de consumo.

Es relevante ahora por su enfoque de "un modelo, una tarea": frente a la tendencia de usar LLM generales para todo, Raxen-v2 demuestra que un clasificador pequeño entrenado desde cero (arquitectura, tokenizador BPE propio y pipeline de entrenamiento) puede alcanzar un 88,6 % de accuracy de validación con unos 17 ms de inferencia en GPU. La licencia MIT y el formato compacto facilitan su integración en productos de voz y automatización del hogar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only + cabeza de clasificación (GQA, RoPE, SwiGLU, RMSNorm) |
| Parametros totales | 7,87 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (checkpoint de ~30 MB) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | no disponible en la información proporcionada (checkpoint de ~30 MB; el repo pesa 0,1 GB) |

Datos adicionales de arquitectura: dimensión de embedding 256, 8 cabezas de atención, 4 cabezas KV (GQA), 8 capas, dimensión oculta de FFN 672, vocabulario de 8.192 tokens, tokenizador BPE propio. Accuracy de entrenamiento ~96,7 %; accuracy de validación 88,6 %. 22 clases de intención.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 8 capas con una cabeza de clasificación que mapea la representación final a 22 etiquetas de intención. Las decisiones de diseño documentadas por el autor son: GQA con 4 cabezas KV frente a 8 cabezas de atención para reducir memoria sin perder expresividad; codificación posicional RoPE para mejor generalización en longitud; activación SwiGLU por gradientes más suaves que ReLU a este tamaño; RMSNorm en lugar de LayerNorm por simplicidad y velocidad; y un tokenizador BPE propio optimizado para comandos hablados cortos (1-15 palabras).

El entrenamiento se realizó en una NVIDIA RTX 3050 Ti (4 GB de VRAM), CPU AMD Ryzen 9 5900HX y 16 GB de RAM, con ejecuciones extendidas en Google Colab, usando PyTorch 2.0+. Los datos de entrenamiento son privados y no se han publicado; no se especifica el número de tokens ni la composición del dataset, ni si se empleó RLHF, DPO o algún otro método de ajuste. No hay innovaciones de decodificación especulativa ni atención lineal documentadas; el énfasis está en la eficiencia del clasificador y en la adaptación al dominio de comandos de asistente.

## Capacidades

- Clasificación de intenciones en inglés sobre 22 clases: volumen (`volume_up`, `volume_down`, `volume_set`, `volume_mute`), brillo (`brightness_up`, `brightness_down`, `brightness_set`), multimedia (`media_play`, `media_pause`, `media_next`, `media_previous`), aplicaciones (`app_launch`, `app_close`, `app_switch`), navegador (`browser_search`), productividad (`set_reminder`, `screenshot`), pantalla (`read_screen`, `explain_screen`), control (`undo`, `quit_jane`) y conversación (`chat`).
- Devolución de etiqueta de intención con puntuación de confianza (por ejemplo, "open chrome" → `app_launch`, 98,10 %).
- Predicciones top-k (`predict_top_k`) para desambiguación con varias candidatas.
- Clasificación con contexto conversacional opcional (`context={"last_intent": ...}`), que permite resolver comandos elípticos como "not enough" tras un `volume_up` (79,00 % de confianza).
- Inferencia muy rápida (~17 ms en GPU) adecuada para bucles de interacción por voz.
- No realiza generación de texto, extracción de entidades, tool calling, razonamiento multi-paso ni visión. Los comandos fuera del conjunto de 22 clases se clasifican como `chat`.

## Casos de uso

- Enrutamiento de comandos en asistentes de voz offline: el modelo recibe la transcripción ASR de un comando corto y devuelve la intención con confianza; con ~17 ms de inferencia en GPU se integra en el bucle de respuesta sin añadir latencia perceptible al usuario.
- Automatización del hogar: mapear comandos de volumen, brillo y multimedia a acciones sobre dispositivos; la confianza devuelta permite fijar un umbral y pedir confirmación cuando baja.
- Control de escritorio por voz: `app_launch`, `app_close`, `app_switch`, `screenshot`, `undo` y `quit_jane` cubren un conjunto acotado de operaciones de sistema operativo que pueden despacharse directamente.
- Atención al cliente y chatbots de dominio cerrado: usar las 22 clases como taxonomía de intenciones en un flujo de diálogo, con `chat` como clase de desvío para consultas fuera de dominio.
- Despliegue en dispositivos edge y embebidos: el checkpoint de ~30 MB y los 7,87 M de parámetros permiten ejecutarlo en hardware con pocos recursos, sin dependencia de nube y manteniendo los datos del usuario en local.
- Interacción por voz con búsqueda web: `browser_search` detecta la intención y el sistema downstream extrae los términos de búsqueda a partir del texto original.
- Recordatorios y productividad: `set_reminder` enrutado al gestor de recordatorios del asistente, con el texto original pasado al componente de extracción de entidades, que el modelo no cubre.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy de entrenamiento | ~96,7 % |
| Accuracy de validación | 88,6 % |
| Latencia de inferencia (GPU) | ~17 ms |

Ejemplos de predicción publicados por el autor:

| Entrada | Intencion predicha | Confianza |
|---|---|---|
| "increase the volume" | volume_up | 86 % |
| "make it louder" | volume_up | 90 % |
| "turn down the brightness" | brightness_down | 80 % |
| "open chrome" | app_launch | 98 % |
| "play some music" | media_play | 96 % |
| "search for cats on youtube" | browser_search | 94 % |
| "set a reminder for 5 minutes" | set_reminder | 96 % |
| "take a screenshot" | screenshot | 88 % |
| "undo that" | undo | 92 % |
| "hello" | chat | 97 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparativas cuantitativas con modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,2 GB con pesos en precisión nativa (checkpoint de ~30 MB), más overhead de activaciones y runtime; apto para cualquier GPU con 1 GB o más.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3050 Ti, RTX 3060, RTX 4090) o incluso GPU integrada; el propio autor entrenó en una RTX 3050 Ti de 4 GB.
- Cabe en GPU de consumo y en CPU: por tamaño, es viable en Raspberry Pi o dispositivos embebidos, aunque no se publican cifras de latencia en CPU.
- Opciones de despliegue: el repositorio incluye código PyTorch (`model/classifier.py`, clase `JaneGPTClassifier`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI. La integración se hace clonando el repo e instalando `requirements.txt`.
- Latencia y throughput estimados: ~17 ms por inferencia en GPU (dato del autor); no se publica throughput en lotes ni latencia en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Raxen-v2 | 7,87 M | 256 tokens | Clasificación de intenciones (22 clases) | MIT | Hugging Face (raxenlabs/Raxen-v2) |
| Raxen-v2-Janus | no disponible | no disponible | Modelo consciente de contexto, misma familia | no disponible en la información | Hugging Face (raxenlabs/Raxen-v2-Janus) |
| Raxen-v3 | no disponible | no disponible | Comprensión de frases completas con hasta cuatro acciones | no disponible en la información | Hugging Face (raxenlabs/Raxen-v3) |
| Llama 3 8B | ~8.000 M | no disponible en la información | LLM general con generación de texto | no disponible en la información | Uso habitual; el autor lo cita como alternativa con 10-22 s de latencia para comandos simples |

No se dispone de comparativas cuantitativas con clasificadores de intenciones convencionales (BERT-based o modelos de NLP clásicos) en la información proporcionada. La comparación con Llama 3 8B es cualitativa: Raxen-v2 no genera texto, pero enrutamiento de comandos con ~17 ms frente a 10-22 s.

## Limitaciones y advertencias

- Solo clasificación de intenciones: no genera texto ni extrae entidades; devuelve únicamente la etiqueta y la confianza.
- Conjunto cerrado de 22 clases: cualquier comando fuera de ese conjunto se clasifica como `chat`, lo que puede ocultar errores en producción si no se monitoriza la clase de desvío.
- Solo inglés; no hay soporte multilingüe.
- Optimizado para entradas cortas (1-15 palabras); rendimiento en frases largas no documentado.
- Separación entre accuracy de entrenamiento (~96,7 %) y validación (88,6 %) de casi 8 puntos, indicio de posible sobreajuste; conviene validar en datos propios.
- Los datos de entrenamiento son privados y no se publica su composición, por lo que no es posible evaluar sesgos ni cobertura del dominio.
- Riesgo de alucinación no aplicable en sentido estricto (no genera texto), pero sí de clasificación errónea con confianza alta en comandos ambiguos.
- Licencia MIT: permite uso comercial y modificación; conservar el aviso de copyright.
- No se documentan formatos de pesos ni métodos de cuantización, lo que limita el despliegue con runtimes estándar (GGUF, ONNX) sin conversión propia.

## Enlaces

- Hugging Face: https://huggingface.co/raxenlabs/Raxen-v2
- Familia Raxen-v2-Janus: https://huggingface.co/raxenlabs/Raxen-v2-Janus
- Familia Raxen-v3: https://huggingface.co/raxenlabs/Raxen-v3
- Organización en Hugging Face: https://huggingface.co/raxenlabs
- Proyecto JANE AI Assistant: https://github.com/Ravindu-S/JANE-AI-Assistant
- Código original JaneGPT-v2: https://github.com/Ravindu-S/JaneGPT-v2
