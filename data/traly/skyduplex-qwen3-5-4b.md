# Traly/SkyDuplex-Qwen3.5-4B

## Resumen

SkyDuplex-Qwen3.5-4B es un modelo multimodal de tipo image-text-to-text desarrollado por Traly (repositorio de código en lose4578/skyduplex) que implementa un sistema nativo de streaming visual full-duplex orientado a computer-use y agentes GUI. No se trata de un wrapper de polling de capturas de pantalla, sino de un ajuste fino completo sobre los pesos de Qwen/Qwen3.5-4B en el que se ha fusionado el codificador visual congelado del modelo base y se han añadido ocho tokens especiales de control de streaming.

El modelo resuelve el problema de la interacción en tiempo real con interfaces gráficas y flujos de vídeo: permite al modelo emitir acciones (clics, escritura) y mensajes de forma intercalada mientras procesa frames de vídeo, con soporte para sesiones con estado, compactación de KV cache y verificación de acciones sobre frames frescos. Su relevancia actual radica en que ofrece una alternativa abierta (Apache-2.0) a los agentes comerciales de computer-use, con pesos independientes y un runtime full-duplex propio.

El checkpoint tiene 4.539.265.536 parámetros en total, se distribuye en 2 shards de safetensors (723 tensores, tamaño de repo 9,1 GB) y mantiene sin modificar la plantilla de chat nativa de Qwen3.5-4B. La longitud de contexto no está indicada de forma explícita en la información disponible, aunque el runtime menciona compactación de KV a 16K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-4B ajustado) con codificador visual congelado fusionado y tokens especiales de control full-duplex |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el runtime menciona compactacion de KV a 16K) |
| Tipos de cuantizacion | Pesos originales en safetensors; existe version GGUF cuantizada en Traly/SkyDuplex-Qwen3.5-4B-GGUF (niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos); MIT (codigo de entrenamiento, inferencia, servidor WebSocket y cliente macOS) |
| Formato de pesos | safetensors (2 shards, 723 tensores); GGUF en el repo companion |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y aplica un ajuste fino full-duplex: el LM se entrena con capacidad de streaming y se le fusiona un codificador visual congelado bit-exacto del modelo base, sin claves faltantes. La expansión de vocabulario es cero: los ocho tokens de control de streaming (`<|say|>`, `<|/say|>`, `<|act|>`, `<|/act|>`, `<note>`, `</note>`, `<|wait|>`, `<|sleep|>`) se asignan a ranuras especiales ya existentes y no usadas de Qwen3.5 (índices 248077..248084). Se conserva intacta la plantilla `chat_template.jinja` nativa de Qwen3.5-4B, incluido el formato nativo de `enable_thinking`.

La convención de coordenadas es normalizada 0–1000 en orden `xy`, con redimensionado alineado a 128×32 sin letterboxing ni recorte. El runtime full-duplex nativo (repositorio lose4578/skyduplex) implementa actualizaciones visuales 3D M-RoPE dispersas 1×4, una puerta de cambio visual de doble clave, compactación proactiva de KV en cinco secciones y un Fresh-Frame Guard de +16,7 ms. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto multimodal image-text-to-text con entrada de imagen y vídeo.
- Streaming visual full-duplex: el modelo emite mensajes y acciones de forma intercalada mientras consume frames.
- Computer-use y agentes GUI: acciones de clic y escritura con coordenadas normalizadas 0–1000.
- Sesiones con estado (`StatefulSessionRunner`) con compactación de KV y verificación de acciones contra un frame fresco.
- Monitorización proactiva de vídeo con eventos disparados por condiciones del prompt.
- Modo thinking nativo heredado de Qwen3.5 (etiquetas think).
- Soporte de modo compatible single-turn y streaming no disperso en runners GGUF estándar.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible de forma explícita en la información proporcionada.

## Casos de uso

- Automatización de escritorio con agentes GUI: el modelo recibe capturas y devuelve acciones de clic o escritura en coordenadas normalizadas, integrándose en un bucle de sesión con estado que verifica cada acción contra un frame fresco antes de confirmarla.
- Soporte remoto asistido: un servidor GPU ejecuta `skyduplex serve` con WebSocket y un cliente macOS ligero (sin PyTorch) despacha clics y teclado, adecuado para asistencia en tiempo real sobre máquinas del usuario.
- Monitorización de vídeo en directo: el modo `watch_video` con FPS configurable dispara mensajes cuando se detecta un evento descrito en el prompt, útil para vigilancia de procesos o control de calidad en líneas de producción.
- Rellenado de formularios y checkouts: las sesiones con goal permiten completar formularios multipaso manteniendo el contexto de la pantalla mediante compactación de KV.
- Benchmarking de agentes de computer-use: el comando `skyduplex bench --ticks 100` permite medir latencia y acierto por tick en entornos controlados.
- Ejecución local en Apple Silicon: la versión GGUF con `llama-server` (Metal) u Ollama permite probar el modelo en modo single-turn con reutilización de KV (`id_slot=0`, `cache_prompt=true`).
- Investigación en streaming multimodal: los tokens de control y el runtime full-duplex sirven como base para experimentos de interacción continua modelo-entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4,54 mil millones de parámetros, en fp16 se sitúa en torno a 9 GB de pesos más overhead de activaciones y KV cache (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponibles en la información proporcionada; el runtime full-duplex nativo está pensado para GPUs y se menciona un servidor GPU con SGLang o backend transformers.
- Cabe en GPU de consumo: no confirmado; el tamaño de pesos en fp16 sugiere que sería necesario cuantizar (GGUF) para GPUs de consumo con menos de 12 GB.
- Opciones de despliegue: `skyduplex serve` con backend transformers o SGLang (gateway WebSocket), cliente macOS ligero, y `llama.cpp` (`llama-server` con Metal) u Ollama mediante la versión GGUF.
- Latencia y throughput: no disponibles; el runtime menciona un Fresh-Frame Guard de +16,7 ms, pero no se publican cifras de throughput ni de latencia por tick.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa:

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SkyDuplex-Qwen3.5-4B | 4,54B | no disponible (compactacion KV a 16K en runtime) | Full-duplex visual y computer-use nativo | Apache-2.0 (pesos) / MIT (codigo) | Hugging Face + GitHub |
| Qwen/Qwen3.5-4B (base) | no disponible | no disponible | LLM multimodal generalista | Apache-2.0 | Hugging Face |
| Alternativas de computer-use | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al heredar el ajuste de Qwen3.5-4B, los sesgos del modelo base pueden persistir.
- Riesgo de alucinación: no evaluado en la información disponible; en tareas de computer-use, una acción mal localizada puede provocar clics erróneos, por lo que se recomienda usar el Fresh-Frame Guard y la verificación de acciones.
- Limitaciones de contexto e idioma: la longitud de contexto no está publicada y los idiomas soportados no se detallan; el runtime aplica compactación de KV a 16K, lo que puede descartar información antigua de la sesión.
- Restricciones de licencia: los pesos son Apache-2.0 (heredada de Qwen3.5-4B) y el código MIT, por lo que el uso comercial está permitido con atribución; conviene revisar los términos del modelo base.
- El modo GGUF en `llama.cpp` u Ollama opera en modo single-turn o streaming no disperso, sin las optimizaciones full-duplex nativas (M-RoPE 1×4 disperso, Gate, Fresh-Frame Guard), por lo que el rendimiento en tiempo real será inferior al del runtime nativo.
- El repositorio `main` se actualiza in place a medida que avanza el entrenamiento; para reproducibilidad conviene fijar una revisión etiquetada (`revision="v0.1"`).
- El modelo tiene muy pocas descargas (50) y cero likes en el momento de la consulta, lo que indica una validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Traly/SkyDuplex-Qwen3.5-4B
- Versión GGUF: https://huggingface.co/Traly/SkyDuplex-Qwen3.5-4B-GGUF
- Alias espejo: https://huggingface.co/Traly/OpenSkydive-Qwen3.5-4B
- Repositorio GitHub: https://github.com/lose4578/skyduplex
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
