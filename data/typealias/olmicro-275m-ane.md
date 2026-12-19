# typealias/olmicro-275m-ane

## Resumen

olmicro-275m-ane es una conversión a Core ML del modelo de lenguaje allenai/olmicro-275m-base, publicada por el usuario typealias. El modelo original lo desarrolla el Allen Institute for AI (AI2) y es un transformer decoder-only de 275 millones de parámetros con un vocabulario de 100.352 tokens y una dimensión de embedding de 640. Esta versión está empaquetada como un programa ML multifunción cuantizado a int8 y diseñada para ejecutarse íntegramente en la Apple Neural Engine (ANE) de dispositivos con iOS 18 o macOS 15 o posterior.

La relevancia de esta ficha radica en que permite ejecutar inferencia de un LLM de 275M en hardware Apple sin GPU ni servidor, con un paquete de 217 MB más una tabla de embeddings de 61 MB. El modelo base es un modelo de lenguaje generalista; la conversión añade ventanas de atención de 256, 1024 y 4096 tokens con estado compartido, lo que habilita despliegues on-device en teclados predictivos, autocompletado y asistentes locales con requisitos de memoria reducidos.

Es una conversión no oficial, con licencia Apache 2.0 heredada del modelo original, y con un tamaño de repositorio de 0,4 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: allenai/olmicro-275m-base) |
| Parámetros totales | 275 millones (según el nombre del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (ventanas de atención de 256, 1024 y 4096; build de teclado limitado a 1024) |
| Tipos de cuantización | int8 para pesos y embeddings |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage, programa ML multifunción de 217 MB) + embeddings int8 en .npz (61 MB) |
| Librería | coreml |
| Requisitos de sistema | iOS 18 / macOS 15 o posterior |
| Vocabulario | 100.352 tokens |
| Dimensión de embedding | 640 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de 275 millones de parámetros, con dimensión de embedding de 640 y vocabulario de 100.352 tokens. La conversión a Core ML expone nueve funciones que comparten pesos y un único estado: `decode_W`, `prefill16_W` y `prefill64_W` para W igual a 256, 1024 o 4096. El estado (`make_state()`) almacena todo el contexto y permite cambiar de ventana de atención a mitad de secuencia, con un límite de contexto de 4096 tokens.

La entrada de embeddings se resuelve en el host mediante una tabla cuantizada int8 (`q` de forma [100352, 640], `s` fp16 de forma [100352, 1], `c` fp16 de 640), y la fila del token t se reconstruye como `e = q[t] · s[t] / c`. La atención usa máscaras causales explícitas (`mask` con -10000 en posiciones futuras) y un mecanismo de posiciones (`place` y `keep`) que permite prefill incremental.

No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens, la composición del corpus ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones de decodificación especulativa ni atención lineal en la información proporcionada.

## Capacidades

- Generación de texto autoregresiva con decodificación token a token (`decode_W`) y prefill por lotes de 16 o 64 tokens.
- Contexto de hasta 4096 tokens con ventanas de atención seleccionables (256, 1024, 4096) para equilibrar memoria y alcance.
- Ejecución íntegra en Apple Neural Engine, sin GPU ni servidor, con pesos int8.
- Build específico para extensiones de teclado de iOS con contexto de 1024 tokens y activos mapeables en memoria (`neural_embed_q.i8`, `neural_embed_s.f16`, `neural_embed_c.f16`, `neural_bpe.bin`, `neural_words.bin`).
- Tokenizador BPE incluido (`tokenizer.json`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Teclado predictivo en iOS: el build `keyboard/` con contexto de 1024 tokens y activos mapeables en memoria está pensado para extensiones de teclado con límites estrictos de memoria; el modelo puede sugerir la siguiente palabra o completar frases cortas en el dispositivo sin conexión.
- Autocompletado en aplicaciones de notas y correo: usando `prefill64_W` con W=1024, el modelo procesa el texto ya escrito en bloques de 64 tokens y genera continuaciones coherentes con el contexto inmediato.
- Asistentes locales sin conexión: con la ventana de 4096 tokens, el modelo puede mantener conversaciones multi-turno breves en macOS 15 o iOS 18 sin enviar datos a la nube.
- Generación de texto en dispositivos con recursos limitados: el paquete de 217 MB más 61 MB de embeddings permite integrar generación de texto en apps donde no cabe un modelo de miles de millones de parámetros.
- Prototipado de pipelines on-device: el runner de referencia (`run_olmicro.py`) con coremltools, tokenizers y numpy permite validar la integración antes de portar a Swift o Objective-C.
- Filtrado y etiquetado de texto en el dispositivo: el modelo puede puntuar o clasificar fragmentos cortos mediante los logits de salida (100.352 clases) sin salir del dispositivo, útil en flujos de privacidad por diseño.
- Generación de texto en entornos de desarrollo con Apple Silicon: usando el mismo `.mlpackage` en macOS 15, se puede ejecutar como alternativa ligera a modelos mayores para tareas de generación corta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo se ejecuta en la Apple Neural Engine. El paquete Core ML ocupa 217 MB y la tabla de embeddings 61 MB, con un repositorio total de 0,4 GB.
- GPU recomendadas: no aplica; requiere Apple Neural Engine (dispositivos Apple con iOS 18 o macOS 15 o posterior). No se especifican chips concretos (M1, M2, M3, A17, A18) en la información disponible.
- Cabe en dispositivos consumer Apple: sí, siempre que cumplan iOS 18 / macOS 15 y dispongan de Neural Engine; el build de teclado reduce el contexto a 1024 tokens para procesos con memoria limitada.
- Opciones de despliegue: Core ML (coremltools), con runner de referencia en Python (`run_olmicro.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La primera carga compila el modelo para la Neural Engine y tarda varios minutos; las cargas posteriores son rápidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| olmicro-275m-ane | 275M | 4096 (1024 en build de teclado) | Core ML int8 | Apache 2.0 | Hugging Face (90 descargas) |
| allenai/olmicro-275m-base | 275M | no disponible | safetensors (modelo base) | Apache 2.0 | Hugging Face |
| Alternativas on-device de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otros modelos on-device de la misma categoría no está disponible en la información proporcionada. El único comparable directo documentado es el modelo base allenai/olmicro-275m-base, del que esta ficha es una conversión no oficial a Core ML con cuantización int8.

## Limitaciones y advertencias

- Es una conversión no oficial: el autor declara explícitamente que no es un lanzamiento de AI2, por lo que no hay garantías de soporte ni de paridad exacta con el modelo base.
- Tamaño de 275M parámetros: capacidad limitada de razonamiento, conocimiento factual y seguimiento de instrucciones complejas en comparación con modelos de miles de millones de parámetros.
- Riesgo de alucinación inherente a un modelo de lenguaje de este tamaño; no se documentan técnicas de mitigación.
- Idiomas soportados no disponibles: no se puede asumir un buen rendimiento multilingüe.
- Restricción de plataforma: requiere iOS 18 / macOS 15 o posterior y Apple Neural Engine; no es desplegable en Linux, Windows ni GPUs NVIDIA.
- La primera carga implica compilación para la Neural Engine y tarda varios minutos, lo que afecta a la experiencia de arranque en producción.
- El contexto máximo es de 4096 tokens; el build de teclado lo reduce a 1024, lo que limita tareas de contexto largo en extensiones.
- Licencia Apache 2.0: permite uso comercial, pero al ser una conversión no oficial conviene verificar el cumplimiento de la licencia del modelo base.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/typealias/olmicro-275m-ane
- Modelo base: https://huggingface.co/allenai/olmicro-275m-base
