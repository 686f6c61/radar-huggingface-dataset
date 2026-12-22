# phequals/qwen35-2b-muesli-cleanup-v12-gguf

## Resumen

qwen35-2b-muesli-cleanup-v12-gguf es un modelo de limpieza de transcripciones de voz (dictation cleanup) desarrollado por el usuario phequals para Muesli, una aplicación de dictado para macOS. Se trata de un ajuste fino (LoRA) del modelo base Qwen/Qwen3.5-2B, convertido a formato GGUF para su uso con llama.cpp. Su función es recibir la salida cruda de un sistema de reconocimiento de voz (speech-to-text) y devolver el texto corregido: elimina muletillas, aplica autocorrecciones dictadas ("no, espera", "scratch that"), formatea listas y ajusta la puntuación al estilo de la aplicación de destino.

El modelo tiene 1.881.825.088 parámetros (aproximadamente 1,88 mil millones) y está entrenado exclusivamente en inglés. Su relevancia radica en que ejecuta la limpieza íntegramente en el dispositivo (on-device), sin necesidad de enviar el audio o la transcripción a servidores externos, y con latencias del orden de medio segundo en hardware Apple. Se distribuye en dos cuantizaciones GGUF (Q4_K_M y Q8_0) bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-2B; capa MTP eliminada en la conversion a GGUF) |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de aproximadamente 1,88 mil millones de parámetros. El ajuste se realizó con LoRA de rango 16 mediante Unsloth, durante 1 época, con la función de pérdida calculada únicamente sobre la respuesta (loss on the answer only), y posteriormente se fusionó en los pesos base. La conversión a GGUF se hizo con `convert_hf_to_gguf.py --no-mtp` (commit `7fe450e19`), que elimina la capa MTP de Qwen3.5 para mantener compatibilidad con versiones antiguas de llama.cpp; el resultado tiene 24 bloques, con el mismo layout que el GGUF anterior de Muesli basado en Qwen3.5.

El conjunto de entrenamiento (blend-v12) consta de 155.081 pares de limpieza que cubren correo electrónico, chat, documentos, prompts de agentes de IA, código, hojas de cálculo y presentaciones, cajas de búsqueda y dictados largos. Aproximadamente el 20 % de las filas incluyen contexto de pantalla. Los pares fueron generados por modelos abiertos alojados en Fireworks y filtrados por un modelo juez. El prompt de inferencia debe coincidir exactamente con el de entrenamiento: un único turno de usuario, sin mensaje de sistema, decodificación greedy (temperatura 0, `top_k=1`, sin penalización de repetición), máximo 1.024 tokens nuevos y parada en `<|im_end|>`.

## Capacidades

- Limpieza de transcripciones de voz: corrige errores claros de reconocimiento, elimina muletillas ("um", "uh", "like"), aplica autocorrecciones dictadas ("scratch that") y formatea listas numeradas o con viñetas cuando se dictan.
- Uso de contexto de pantalla: acepta un bloque `<APP-CONTEXT>` con aplicación enfocada, documento, URL, texto seleccionado u OCR de pantalla para resolver errores obvios, nombres, siglas e intención de formato.
- Preservación del texto correcto: si la entrada ya es correcta, devuelve el texto sin cambios.
- Ajuste al estilo de puntuación de la aplicación de destino.
- Generación de texto conversacional (pipeline text-generation).
- No es un reconocedor de voz: no transcribe audio, solo limpia texto ya transcrito.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Dictado en macOS con Muesli: el modelo recibe la salida cruda del motor speech-to-text y devuelve el texto limpio listo para pegar en la aplicación activa, con latencia mediana de 0,56 s (Q4_K_M) en un Apple M5.
- Corrección de transcripciones de correo electrónico: usando el contexto de aplicación y documento, resuelve nombres propios y siglas mal reconocidos y aplica la puntuación adecuada al cliente de correo.
- Limpieza de notas y documentos largos: formatea listas dictadas y elimina muletillas en dictados extensos, manteniendo la fraseología original del hablante.
- Procesamiento de prompts para agentes de IA: limpia instrucciones dictadas antes de enviarlas a un agente, corrigiendo errores de reconocimiento en términos técnicos y nombres de herramientas.
- Dictado de código y hojas de cálculo: con contexto de pantalla (OCR del editor), corrige identificadores y términos técnicos mal transcritos sin parafrasear.
- Cajas de búsqueda y chat: limpia consultas cortas dictadas, donde la precisión del texto es crítica para obtener resultados relevantes.
- Pipeline de post-procesado de ASR en producción: integrable vía llama.cpp en un flujo que recibe transcripciones de cualquier motor speech-to-text y aplica limpieza local antes de mostrarlas al usuario.

## Benchmarks y rendimiento

Word error rate frente a la limpieza de referencia (%, menor es mejor), una petición a la vez:

| Build | Screen-context held-out (400) | Plain dictation (512) | New categories A (309) | New categories B (284) |
|---|---|---|---|---|
| Q4_K_M | 8,37 | 1,09 | 2,51 | 2,32 |
| Q8_0 | 8,42 | 1,09 | 2,27 | 2,25 |
| Full precision (referencia) | 8,89 | 1,10 | 2,38 | 2,24 |
| Limpieza previa de Muesli con Qwen3.5-0.8B (referencia) | 37,52 | 2,26 | – | – |

Los conjuntos de test están separados del entrenamiento. Las filas fueron escritas por modelos abiertos (DeepSeek/GLM para el conjunto A, ember-1 para el conjunto B) y filtradas por un modelo juez; no son dictados reales de usuarios y no se ha realizado todavía una prueba ciega sobre dictados reales.

Rendimiento en un Apple M5 con ~550 tokens de prompt y ~17 tokens de salida (mediana de 60 prompts), llama.cpp (build 11146 de Homebrew, Metal, `-ngl 99`): Q4_K_M mediana 0,56 s, p90 1,11 s, prefill 1.822 tok/s, decode 68 tok/s; Q8_0 mediana 0,57 s, prefill 2.084 tok/s, decode 52 tok/s. Verificado con LLM.swift revisión `f1e1e119`: mediana 1,00 s en los mismos 60 prompts, con salidas idénticas al build puntuado (80/80 comprobados).

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,27 GB con Q4_K_M y ~2,01 GB con Q8_0 (tamaño de los ficheros GGUF).
- GPU recomendadas: no se especifican; el modelo está pensado para ejecución on-device. Se ha medido en Apple M5 con Metal.
- Cabe en GPU de consumo: sí, por tamaño; cualquier GPU con al menos ~2 GB de VRAM libre puede cargar Q8_0, y ~1,3 GB para Q4_K_M.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), LLM.swift (verificado con revisión `f1e1e119`). vLLM, Ollama y TGI no están mencionados en la información disponible.
- Latencia y throughput: en Apple M5 con llama.cpp, Q4_K_M: mediana 0,56 s, p90 1,11 s, prefill 1.822 tok/s, decode 68 tok/s; Q8_0: mediana 0,57 s, prefill 2.084 tok/s, decode 52 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (WER plain dictation) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen35-2b-muesli-cleanup-v12 (Q4_K_M) | ~1,88 B | No disponible | 1,09 | Apache 2.0 | GGUF en Hugging Face |
| qwen35-2b-muesli-cleanup-v12 (Q8_0) | ~1,88 B | No disponible | 1,09 | Apache 2.0 | GGUF en Hugging Face |
| Limpieza previa de Muesli con Qwen3.5-0.8B | ~0,8 B (base) | No disponible | 2,26 | No disponible | Uso interno de Muesli |
| Qwen/Qwen3.5-2B (modelo base) | ~1,88 B | No disponible | No aplica (no es de limpieza) | No disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de limpieza de transcripciones en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas.
- Solo limpieza: no es un reconocedor de voz; no transcribe audio.
- El prompt debe coincidir exactamente con el de entrenamiento (un turno de usuario, sin mensaje de sistema, decodificación greedy, parada en `<|im_end|>`); usar un motor de plantillas de chat puede degradar los resultados.
- El campo "Document context" debe contener el nombre del campo enfocado, no su contenido; las aplicaciones que envíen el contenido pueden obtener resultados peores.
- Los conjuntos de evaluación no son dictados reales de usuarios y no se ha hecho prueba ciega sobre dictados reales.
- Riesgo de alucinación: no se documenta explícitamente, pero el modelo puede reformular si se le da un prompt fuera de distribución; el autor recomienda una guarda en la aplicación: si la salida está vacía o es más de 3 veces más larga que la entrada, pegar la transcripción cruda.
- La capa MTP de Qwen3.5 se eliminó en la conversión a GGUF (24 bloques), lo que puede afectar a funcionalidades que dependan de esa capa.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe verificarse.
- No se han publicado datos de sesgos conocidos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/phequals/qwen35-2b-muesli-cleanup-v12-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
