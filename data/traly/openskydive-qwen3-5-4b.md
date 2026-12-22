# Traly/OpenSkydive-Qwen3.5-4B

## Resumen

OpenSkydive-Qwen3.5-4B es un ajuste fino de Qwen/Qwen3.5-4B desarrollado por Traly que implementa un modelo nativo de streaming visual full-duplex y uso de ordenador en tiempo real. A diferencia de los agentes basados en polling de capturas de pantalla o en harnesses externos, las capacidades de streaming y control se entrenan directamente en los pesos del modelo, con un encoder visual congelado de Qwen3.5-4B fusionado de forma bit-exacta.

El modelo parte de Qwen3.5-4B (4.539.265.536 parámetros en los metadatos del Hub) y añade ocho tokens especiales de control de streaming (`<|say|>`, `<|/say|>`, `<|act|>`, `<|/act|>`, `<note>`, `</note>`, `<|wait|>`, `<|sleep|>`) mapeados sobre slots especiales sin usar del vocabulario original (248077..248084), sin expandir el vocabulario. El runtime completo con actualizaciones visuales M-RoPE 3D sparse 1×4, Dual-Key Visual Change Gate, compactación proactiva de KV en 5 secciones y Fresh-Frame Guard de +16,7 ms se distribuye en el repositorio `lose4578/skyduplex` bajo licencia MIT.

Es relevante porque propone una vía distinta a los agentes GUI convencionales: en lugar de orquestar capturas y llamadas a un LLM genérico, integra la decisión de hablar, actuar, esperar o dormir en el propio modelo, con convención de coordenadas normalizada 0–1000 y redimensionado alineado a 128×32 sin letterboxing ni recorte.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-4B) con encoder visual congelado y tokens de control full-duplex |
| Parámetros totales | 4.539.265.536 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la compactación de KV mencionada opera en 16K) |
| Tipos de cuantización | GGUF (repositorio companero Traly/OpenSkydive-Qwen3.5-4B-GGUF); safetensors en precisión completa |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (pesos); MIT (código del runtime) |
| Formato de pesos | safetensors (723 tensores en 2 shards), GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen3.5-4B en el que el LM full-duplex entrenado se fusiona con el encoder visual congelado y bit-exacto del modelo base, sin claves faltantes. No se expande el vocabulario: los ocho tokens de control de streaming se asignan a slots especiales ya existentes y sin usar (248077..248084), lo que preserva la plantilla nativa `chat_template.jinja` de Qwen3.5-4B, incluido el formato nativo de `enable_thinking` y sin cabeceras no nativas como `reasoning_effort`.

El runtime nativo implementa actualizaciones visuales M-RoPE 3D sparse 1×4, un Dual-Key Visual Change Gate para decidir cuándo procesar cambios visuales, compactación proactiva de KV en cinco secciones y un Fresh-Frame Guard de +16,7 ms para verificar acciones con un fotograma fresco. La convención de coordenadas es normalizada 0–1000 en orden `xy`, con redimensionado alineado a 128×32 sin letterboxing ni recorte. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional con plantilla nativa de Qwen3.5, incluido el modo de razonamiento nativo (`enable_thinking`).
- Comprensión de imagen y vídeo en streaming (pipeline image-text-to-text).
- Control de interfaces gráficas: acciones GUI con coordenadas normalizadas 0–1000.
- Streaming full-duplex nativo: el modelo decide entre hablar, actuar, esperar o dormir mediante tokens de control dedicados.
- Monitorización proactiva de vídeo: emisión de eventos cuando se detecta una condición en un flujo de vídeo.
- Sesiones con estado y verificación de acciones con fotograma fresco (Fresh-Frame Guard).
- Ejecución local en Apple Silicon mediante GGUF con `llama.cpp` / Ollama en modo compatible de un solo turno o streaming no sparse.
- Despliegue cliente-servidor: servidor WebSocket/SGLang en GPU y cliente macOS sin PyTorch.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Automatización de escritorio con agente GUI: el modelo recibe capturas de pantalla y emite acciones con coordenadas normalizadas 0–1000; la verificación con fotograma fresco a +16,7 ms reduce clics sobre estados obsoletos de la interfaz.
- Monitorización de vídeo en tiempo real: con `watch_video` a 2 fps el modelo emite eventos de texto cuando detecta la condición solicitada, útil para vigilancia de procesos o alertas sobre flujos de cámara.
- Asistencia en formularios y checkouts: sesiones con estado y compactación de KV en 16K permiten mantener el objetivo a lo largo de interacciones multi-paso sin reiniciar el contexto.
- Control remoto desde portátiles sin GPU: el servidor WebSocket en GPU ejecuta el modelo y un cliente macOS sin PyTorch despacha clics y teclado, adecuado para equipos de desarrollo ligeros.
- Evaluación y benchmarking de agentes GUI: el CLI `skyduplex bench --ticks 100` permite medir el comportamiento del modelo sobre ticks de streaming de forma reproducible.
- Prototipado de agentes computer-use en investigación: al estar los tokens de control integrados en los pesos y el código bajo MIT, es una base para estudiar políticas full-duplex sin depender de harnesses propietarios.
- Inferencia local en Apple Silicon: la variante GGUF permite ejecutar el modelo con `llama-server` Metal u Ollama en modo de streaming compatible con reutilización de KV (`id_slot=0`, `cache_prompt=true`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio de pesos ocupa 9,1 GB en safetensors, por lo que la inferencia en precisión completa requiere del orden de 10–12 GB de VRAM considerando pesos y overhead, y la variante GGUF reduce este requisito según la cuantización elegida.
- GPU recomendadas: no disponibles en la información proporcionada; el runtime nativo está orientado a GPU y el repositorio menciona SGLang como motor de servicio.
- Consumer GPU: no se indica compatibilidad explícita; la existencia de pesos GGUF sugiere viabilidad en GPUs de consumo y en Apple Silicon, aunque no se detallan modelos concretos.
- Opciones de despliegue: `skyduplex serve` con motor `transformers` o `sglang` (gateway WebSocket en el puerto 8765), `llama.cpp` (`llama-server` con Metal) y Ollama para la variante GGUF, y cliente macOS con backend WebSocket.
- Latencia y throughput: no disponibles; el único dato temporal es el Fresh-Frame Guard de +16,7 ms.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSkydive-Qwen3.5-4B | 4.539.265.536 | No disponible (compactación en 16K) | Full-duplex visual y computer-use nativo | Apache-2.0 (pesos), MIT (código) | Hugging Face y GitHub |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | LLM multimodal generalista | Apache-2.0 | Hugging Face |
| Agentes GUI basados en polling de capturas | Depende del LLM subyacente | Depende del LLM | Orquestación externa de capturas y acciones | Variable | Variable |

La comparación con otros modelos específicos de computer-use full-duplex no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al heredar el modelo base Qwen3.5-4B, es previsible que arrastre sus sesgos, pero no se documentan.
- Riesgo de alucinación: no se documenta; en tareas GUI, las acciones pueden ejecutarse sobre elementos inexistentes si el modelo interpreta mal la captura.
- Limitaciones de contexto o idioma: los idiomas soportados no están disponibles; la compactación de KV opera en 16K, pero la longitud máxima de contexto del modelo no se especifica.
- Restricciones de licencia: los pesos son Apache-2.0 y el código del runtime MIT, ambos permisivos para uso comercial; conviene verificar las condiciones del modelo base Qwen3.5-4B.
- El modo GGUF en `llama.cpp` u Ollama opera en modo compatible de un solo turno o streaming no sparse, por lo que no reproduce las actualizaciones M-RoPE sparse 1×4, el Dual-Key Visual Change Gate ni el Fresh-Frame Guard del runtime nativo.
- El cliente macOS es dry-run por defecto; es necesario añadir `--execute` para despachar clics y teclado reales.
- La rama `main` se actualiza in place a medida que avanza el entrenamiento; para reproducibilidad debe fijarse una revisión etiquetada como `v0.1`.
- El modelo tiene 0 descargas y 1 like en el Hub en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Traly/OpenSkydive-Qwen3.5-4B
- Pesos GGUF: https://huggingface.co/Traly/OpenSkydive-Qwen3.5-4B-GGUF
- Espejo oficial: https://huggingface.co/Traly/SkyDuplex-Qwen3.5-4B
- Repositorio GitHub (código, SDK, CLI, servidor WebSocket/SGLang y cliente macOS): https://github.com/lose4578/skyduplex
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
