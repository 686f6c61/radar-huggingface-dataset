# SrDarkX/Fenix-226M-Chat

## Resumen

Fénix-226M-Chat es un modelo de lenguaje experimental de 226,2 millones de parámetros desarrollado por SrDarkX, presentado como el primer miembro de la familia Fénix: una línea de modelos entrenados íntegramente desde cero en español, sin partir de pesos preentrenados en inglés. Emplea una arquitectura Llama (`LlamaForCausalLM`) con tokenizador BPE byte-level propio de 32 768 tokens, dimensionado para español (unas 4,05 caracteres por token), y un preentrenamiento desde inicialización aleatoria sobre 3,77 mil millones de tokens procedentes de FineWeb-2 (spa_Latn), Wikipedia en español y código abierto.

Sobre esa base se aplicó un ajuste supervisado conversacional (SFT) combinando un dataset propio en español latinoamericano con conversaciones en español de OpenAssistant oasst1 y oasst2. El resultado es un modelo pequeño, con contexto de 2048 tokens, pensado como prueba de concepto de entrenamiento completo desde cero en castellano y como base ligera para fine-tuning en tareas acotadas, no como asistente de propósito general.

Su relevancia actual es doble: por un lado, demuestra que es viable entrenar un modelo de lenguaje completo en español con recursos modestos y publicarlo con licencia Apache 2.0; por otro, ofrece un artefacto reproducible (pesos safetensors y GGUF Q8_0 de unos 230 MB) que cabe en cualquier equipo y sirve para experimentar con tokenizadores, pipelines de SFT y despliegue en CPU. No obstante, el propio autor advierte de que su conocimiento del mundo, razonamiento y generación de código son muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (`LlamaForCausalLM`): RoPE, SwiGLU, RMSNorm, GQA |
| Parametros totales | 226 201 472 (226,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | GGUF Q8_0 publicado; safetensors en fp16/fp32 para transformers (otras cuantizaciones no documentadas) |
| Idiomas soportados | es (español) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF (Q8_0) |
| Dimensiones internas | hidden_size 896, 20 capas, 14 cabezas de atencion (2 KV), intermediate_size 2432 |
| Tokenizador | BPE byte-level propio, 32 768 tokens |
| Preentrenamiento | 3,77 B tokens desde pesos aleatorios |
| Datos de preentrenamiento | FineWeb-2 (spa_Latn), Wikipedia (es), codeparrot-clean |
| Post-entrenamiento | SFT conversacional (dataset-es-latam-v1 + OpenAssistant oasst1/oasst2) |
| Formato de chat | ChatML con etiquetas im_start/im_end y system prompt por defecto |
| Tamano del repo | 2,3 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura decoder-only de Llama en su variante compacta: 20 capas transformer con atención de múltiples cabezas agrupadas (GQA, 14 cabezas de consulta y 2 de clave/valor), embeddings rotatorios (RoPE), activación SwiGLU y normalización RMSNorm. Con `hidden_size=896` e `intermediate_size=2432`, y con `tie_word_embeddings=False` (embeddings de entrada y salida separados), el recuento total asciende a 226,2 M de parámetros. El tokenizador es un BPE byte-level entrenado específicamente para español, con un vocabulario de 32 768 tokens y una ratio aproximada de 4,05 caracteres por token.

El preentrenamiento se realizó desde inicialización aleatoria sobre 3,77 mil millones de tokens, una cantidad muy inferior a los presupuestos habituales (decenas o cientos de miles de millones de tokens) para modelos de este tamaño según las leyes de escalado. La mezcla combina texto web en español latinoamericano (FineWeb-2 spa_Latn), Wikipedia en español y código limpio (codeparrot-clean). Posteriormente se aplicó un ajuste supervisado conversacional en español con el dataset propio es-latam-v1 y las porciones en español de OpenAssistant oasst1 y oasst2. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa; el autor recomienda parámetros de muestreo conservadores (temperatura 0,3-0,4, top_p 0,9, repetition_penalty 1,15-1,18) para mitigar bucles de repetición.

## Capacidades

- Generación de texto en español gramaticalmente fluido en interacciones cortas y saludos.
- Conversación multi-turno básica mediante plantilla ChatML con mensaje de sistema por defecto.
- Respuesta con latencia muy baja: el GGUF Q8_0 ocupa unos 230 MB y supera los 100 tokens/s en CPU de escritorio convencional según el autor.
- Punto de partida para fine-tuning en tareas acotadas (clasificación, extracción simple, pruebas locales).
- Capacidad multilingüe: únicamente español; no se declaran otros idiomas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Visión, audio o modo de razonamiento explícito (thinking): no disponible.

## Casos de uso

- Prueba de concepto de entrenamiento desde cero en español: sirve para reproducir y estudiar el pipeline completo (tokenizador BPE propio, preentrenamiento de 3,77 B tokens y SFT) en un equipo de gama alta de consumo, dado su tamaño de 226 M de parámetros.
- Generación de texto corto con latencia mínima en CPU: con el GGUF Q8_0 (~230 MB) puede embeberse en aplicaciones de escritorio o servidores modestos para autocompletar frases o generar respuestas breves a más de 100 tokens/s.
- Base para fine-tuning de clasificación o extracción simple: al ser un modelo pequeño y con licencia Apache 2.0, es adecuado para adaptarlo con datos propios a tareas estrechas (etiquetado de textos, extracción de entidades sencillas) sin grandes requisitos de GPU.
- Prototipado de interfaces conversacionales: permite validar plantillas ChatML, flujos de mensajes de sistema y parámetros de muestreo antes de migrar a modelos mayores.
- Evaluación de tokenizadores en español: su vocabulario de 32 768 tokens y ratio de 4,05 caracteres/token lo convierten en banco de pruebas para comparar eficiencia de tokenización frente a tokenizadores multilingües.
- Docencia y experimentación académica: al estar entrenado desde cero y documentado, es útil para ilustrar el efecto del presupuesto de tokens y del tamaño en las capacidades emergentes de un modelo.
- Despliegue local en entornos sin GPU: mediante llama.cpp o llama-server (`llama-server -m Fenix-226M-Chat-Q8_0.gguf -c 2048 --jinja`) en portátiles y mini-PC.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp16 para los pesos safetensors (226 M de parámetros), más memoria para el contexto de 2048 tokens; en GGUF Q8_0 unos 230 MB de RAM.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no se requiere A100 ni H100. Una RTX 4090 o una GPU de gama media ejecutan el modelo con holgura.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU con memoria compartida.
- Opciones de despliegue: transformers (con `LlamaForCausalLM`), llama.cpp / llama-server con el GGUF Q8_0, y por los tags del repo también text-generation-inference y endpoints compatibles.
- Latencia y throughput: el autor reporta más de 100 tokens/s en CPU de escritorio convencional con Q8_0; no se documentan cifras en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Fenix-226M-Chat | 226,2 M | 2048 | Apache 2.0 | Hugging Face (safetensors + GGUF Q8_0) | Entrenado desde cero en español; capacidades limitadas segun el autor |
| Fenix-500M | ~497 M | no disponible | no disponible | En entrenamiento (no publicado) | Misma familia, mayor escala y presupuesto de tokens |
| SmolLM2-135M | 135 M | 8192 | Apache 2.0 | Hugging Face | Modelo pequeño multilingüe de referencia; comparación de tamano y contexto, sin datos de rendimiento comparables en la informacion disponible |
| Qwen2.5-0.5B | ~494 M | 32 768 | Apache 2.0 | Hugging Face | Alternativa de escala superior con contexto mucho mayor; no se dispone de comparación de rendimiento en la informacion proporcionada |

## Limitaciones y advertencias

- No es un asistente de propósito general: con 226 M de parámetros y 3,77 B tokens de preentrenamiento, su conocimiento del mundo es muy limitado y alucina con frecuencia ante preguntas abiertas o técnicas.
- Falla en aritmética, lógica y programación real; no debe confiarse en sus respuestas factuales ni en el código que genere.
- Inestabilidad en conversaciones largas: tras varios turnos puede entrar en bucles de repetición o perder el hilo; se recomienda temperatura 0,3-0,4 y repetition_penalty >= 1,15.
- Contexto reducido (2048 tokens), lo que limita el uso con documentos largos o historiales extensos.
- Solo soporta español; no se declaran capacidades multilingües.
- No está diseñado para uso en producción ni para consultas médicas, legales o financieras.
- Riesgo de sesgos heredados de los datos de preentrenamiento (web en español latinoamericano, Wikipedia y código) y del dataset conversacional; no se documenta ninguna evaluación de sesgos.
- La licencia Apache 2.0 permite uso comercial, pero las limitaciones técnicas hacen desaconsejable su despliegue en producción sin fine-tuning específico y evaluación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SrDarkX/Fenix-226M-Chat
- Dataset propio: https://huggingface.co/datasets/SrDarkX/dataset-es-latam-v1
- OpenAssistant oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
- OpenAssistant oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
- FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- codeparrot-clean: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Papers, blogs y demos adicionales: no disponible
