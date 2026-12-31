# rezuca/dumbot

## Resumen
Dumbot es un modelo de lenguaje autoregresivo de 5,18 millones de parámetros desarrollado por rezuca, entrenado desde cero con una arquitectura Transformer a nivel de byte. No es un modelo de propósito general: se ha diseñado explícitamente como un generador de texto humorístico con "máxima confianza y cero precisión factual", orientado a chistes, respuestas sarcásticas y conversación informal en inglés, hindi, bengalí, Hinglish, Banglish y emojis.

Su relevancia radica en el extremo de eficiencia: 5,28 MB en cuantización INT8 y 10,51 MB en FP16, ejecutable de forma continua en CPU con una implementación propia en C11 sin dependencias de Python ni PyTorch. El vocabulario es de 256 tokens (bytes UTF-8 crudos), lo que elimina el tokenizador y los tokens desconocidos, a costa de una ventana de contexto muy reducida (256 posiciones).

Se publica bajo licencia Apache 2.0 y su uso previsto es lúdico o experimental, no informativo: el propio autor declara un 0,00 % de precisión factual y la generación de citas decorativas `[1]` sobre afirmaciones inventadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo byte-level |
| Parametros totales | 5.180.672 (5,18M), con embeddings atados |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 posiciones (max_len de RoPE) |
| Tipos de cuantizacion | INT8 (5,28 MB) y FP16 (10,51 MB) |
| Idiomas soportados | Inglés (en), hindi (hi), bengalí (bn); en la práctica también Hinglish, Banglish y emojis |
| Licencia | Apache 2.0 |
| Formato de pesos | `dumbot.bin` (formato propio para la implementación en C11); no disponible en safetensors ni GGUF |

Otros datos técnicos declarados por el autor: 6 capas, `d_model=256`, 4 cabezas de atención, feed-forward SwiGLU con `d_ff=768`, normalización RMSNorm (`eps=1e-5`), RoPE con longitud máxima de 256 y vocabulario de 256 bytes UTF-8 crudos.

## Arquitectura y entrenamiento
Dumbot es un Transformer decoder-only convencional en su estructura (atención con RoPE, RMSNorm pre-normalización, SwiGLU y embeddings atados entre entrada y salida), pero inusual en la entrada: opera directamente sobre bytes UTF-8 en lugar de sobre subpalabras. Eso le permite cubrir inglés, hindi, bengalí y emojis sin tokenizador y sin tokens `<unk>`, y explica que un modelo de solo 5,18M de parámetros pueda generar texto multilingüe, aunque con un contexto de únicamente 256 bytes, insuficiente para documentos o conversaciones largas.

El modelo se ha entrenado desde cero ("from-scratch") y la model card no detalla el volumen de tokens, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO. El autor declara una pérdida de entrenamiento de 0,0000 como broma sobre la memorización de contenido que "no debería memorizarse". Sí se describe un mecanismo defensivo de spam guard: detecta prompts vacíos y repeticiones de caracteres y responde con sarcasmo calibrado en lugar de entrar en bucles degenerativos, un comportamiento que debe haberse moldeado durante el entrenamiento o mediante reglas en la inferencia, sin que la documentación aclare cuál de las dos vías. Se menciona asimismo que el modelo añade citas `[1]` a afirmaciones fabricadas, rasgo deliberado del estilo de salida.

## Capacidades
- Generación de texto breve y conversacional en inglés, hindi, bengalí, Hinglish y Banglish.
- Procesamiento nativo de bytes UTF-8: admite emojis y texto fuera del vocabulario sin tokens desconocidos.
- Estilo humorístico y sarcástico, con respuestas calibradas a prompts vacíos y a repeticiones de teclado (spam guard).
- Generación de citas decorativas `[1]` sobre afirmaciones inventadas, como rasgo de estilo, no como funcionalidad de verificación.
- Ejecución en CPU con una implementación mínima en C11 sin dependencias de Python.
- No disponible: razonamiento matemático, generación de código, tool calling / function calling, capacidades de agente, visión, audio o modo de pensamiento con etiquetas think.

## Casos de uso
- Chatbot lúdico en CPU doméstica: con 5,28 MB en INT8 puede ejecutarse de forma permanente en un portátil o incluso en Termux, respondiendo a prompts cortos con un estilo cómico consistente.
- Generación de respuestas sarcásticas para bots de comunidad: el spam guard evita que usuarios que escriben cadenas de caracteres repetidos provoquen bucles degenerativos, un caso frecuente en chats públicos.
- Demo educativa de arquitecturas Transformer mínimas: al ser de código abierto con implementación en C11, sirve para ilustrar RoPE, SwiGLU, RMSNorm y cuantización INT8 en un modelo de 5,18M de parámetros.
- Pruebas de inferencia de bajo nivel sin Python: la compilación con `clang -O3` y ejecución directa permite validar pipelines embebidos o entornos con restricciones de dependencias.
- Generación de texto multilingüe en inglés, hindi y bengalí para prototipos de chat informal: el vocabulario de bytes cubre guiones y caracteres de esas lenguas sin entrenar un tokenizador específico.
- Generación de microtextos creativos (frases cortas, respuestas a emojis, réplicas de broma) donde el contexto de 256 bytes es suficiente y la calidad factual no es un requisito.
- Banco de pruebas para estudiar alucinación y calibración de confianza: el modelo declara 100 % de confianza y 0 % de precisión, lo que lo convierte en un caso controlado para evaluar métricas de alucinación y estilo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra métrica estándar; las únicas cifras declaradas son de tamaño (5,28 MB INT8, 10,51 MB FP16) y afirmaciones humorísticas de precisión y confianza (0,00 % y 100,00 %).

## Requisitos de hardware
- VRAM estimada: inferior a 1 GB en cualquier configuración; 5,28 MB de pesos en INT8 y 10,51 MB en FP16, más la caché KV correspondiente a 256 posiciones de contexto y `d_model=256`, despreciable.
- GPU recomendadas: no requiere GPU; está diseñado para inferencia en CPU. Cualquier GPU moderna, incluso integrada, lo ejecuta sin esfuerzo.
- Cabe en cualquier GPU de consumo y en microcontroladores o dispositivos con Termux, dado el tamaño de pesos.
- Opciones de despliegue: la vía documentada es la implementación propia en C11 (`dumbot.c` + `dumbot.bin`, compilada con `clang -O3 -lm`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos no es GGUF ni safetensors.
- Latencia y throughput: no disponibles. Dado el tamaño (5,18M de parámetros) y el contexto de 256 bytes, la generación por token en CPU debería ser del orden de milisegundos, pero no hay mediciones publicadas.

## Comparativa con modelos similares
No hay modelos comparables publicados con las mismas características exactas (Transformer byte-level de 5M de parámetros orientado a comedia y ejecución en CPU). Se ofrecen como referencia modelos pequeños de la misma escala, aunque no son funcionalmente equivalentes:

| Modelo | Parámetros | Contexto | Licencia | Orientación | Disponibilidad |
|---|---|---|---|---|---|
| Dumbot (rezuca) | 5,18M | 256 bytes | Apache 2.0 | Generación cómica multilingüe byte-level | Hugging Face, implementación C11 propia |
| SmolLM2-135M | 135M | 8K tokens | Apache 2.0 | Modelo pequeño de propósito general | Hugging Face, transformers/llama.cpp |
| Qwen2.5-0.5B | 494M | 32K tokens | Apache 2.0 | Modelo pequeño multilingüe general | Hugging Face, transformers/vLLM |
| TinyStories (variantes ~1-10M) | ~1-10M | variable | Variable | Generación de narrativas simples en inglés | Repositorios de investigación |

Los modelos de la tabla son de 3 a 100 veces más grandes que Dumbot y no están pensados para humor ni para inferencia en C11 sin dependencias; la comparación debe interpretarse solo como referencia de escala y contexto.

## Limitaciones y advertencias
- Precisión factual del 0,00 % declarada por el autor: no debe usarse para responder preguntas informativas, médicas, legales o técnicas.
- Alucinación intencional: añade citas `[1]` a afirmaciones fabricadas, lo que puede resultar engañoso si el texto se descontextualiza.
- Contexto de solo 256 bytes: insuficiente para diálogos multi-turno, documentos o instrucciones largas; el modelo olvida el prompt previo con rapidez.
- Sin datos de entrenamiento publicados: no se conoce la composición del dataset, el número de tokens ni si hubo alineación (RLHF/DPO), lo que dificulta evaluar sesgos.
- Sesgos potenciales: el estilo sarcástico y el entrenamiento en Hinglish/Banglish pueden producir respuestas ofensivas o culturalmente sensibles; no hay filtro de seguridad documentado.
- Licencia Apache 2.0: permite uso comercial y modificación, pero sin garantías; la ausencia de benchmarks impide justificar su uso en producción para tareas serias.
- Formato de pesos propietario (`dumbot.bin`): no es directamente cargable por transformers, llama.cpp ni vLLM; la única vía documentada es la implementación en C11.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta y tamaño de repo de 0,0 GB reportado: la disponibilidad y el soporte de la comunidad son mínimos.

## Enlaces
- Hugging Face: https://huggingface.co/rezuca/dumbot
- Implementación en C11 (archivo del repo): https://huggingface.co/rezuca/dumbot/resolve/main/dumbot.c
- Pesos en formato propio: https://huggingface.co/rezuca/dumbot/resolve/main/dumbot.bin
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
