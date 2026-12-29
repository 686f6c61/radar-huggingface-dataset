# timo893131/fun-asr-nano-2512-onnx-int8-web

## Resumen

`timo893131/fun-asr-nano-2512-onnx-int8-web` es una conversión no oficial del modelo de reconocimiento automático del habla Fun-ASR-Nano-2512 (de FunAudioLLM) a formato ONNX con cuantización int8, pensada para ejecutarse íntegramente en el navegador mediante `onnxruntime-web`. El modelo base combina un codificador de audio con un adaptador y un modelo de lenguaje Qwen3-0.6B como decodificador, de modo que la inferencia se reparte en tres grafos ONNX independientes.

El problema que resuelve es la transcripción de voz en cliente sin depender de servidores ni de GPUs: al estar cuantizado a int8 y dividido en partes, el repo ocupa aproximadamente 0,9 GB y puede cargarse en páginas web o aplicaciones Electron con WebAssembly o WebGPU. Es relevante para desarrolladores que necesitan ASR offline y con privacidad de datos en entornos con recursos limitados.

Los idiomas declarados son chino (`zh`) e inglés (`en`) y la licencia es Apache-2.0, heredada del modelo original. No es un ajuste fino: los pesos provienen del modelo base sin entrenamiento adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio + adaptador + LLM Qwen3-0.6B como decodificador (conversión ONNX en tres grafos: encoder, body y head) |
| Parametros totales | No disponible en la model card; incluye un Qwen3-0.6B (600 millones) en el decodificador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (pesos cuantizados y divididos en partes) |
| Idiomas soportados | Chino, inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (con tokenizador en `vocab.json` y `merges.json`) |

## Arquitectura y entrenamiento

La model card describe la descomposición del modelo base en tres archivos ONNX: `encoder.onnx` contiene el codificador de voz y el adaptador en int8, tomados sin cambios de la exportación comunitaria `Wasser1462/FunASR-nano-onnx`; `body.onnx` es el modelo de lenguaje Qwen3-0.6B sin capas de embeddings ni de salida, que recibe `inputs_embeds` y una caché clave/valor creciente y devuelve `hidden_states`; y `head.onnx` contiene la capa de salida y el argmax, cuyos pesos int8 son compartidos con los embeddings de palabras. El tokenizador se entrega como `vocab.json` y `merges.json` (formato BPE).

No se han publicado en la información disponible detalles sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO. El autor indica explícitamente que la conversión no está ajustada finamente y que solo se han modificado los pesos (cuantización a int8 y división en partes).

## Capacidades

- Reconocimiento automático del habla (ASR) en chino e inglés.
- Inferencia en navegador mediante `onnxruntime-web`, con soporte de WebAssembly y presumiblemente WebGPU (no detallado en la model card).
- Ejecución en tres etapas independientes: codificación de audio, decodificación mediante LLM con caché KV y capa de salida con argmax.
- Transcripción en streaming parcial, gracias a la exposición de una caché clave/valor creciente en `body.onnx`.
- No dispone de soporte documentado de tool calling, function calling, agentes, visión, audio de salida ni modo de razonamiento extendido.
- El tokenizador BPE en JSON permite integrar la lógica de decodificación directamente en JavaScript.

## Casos de uso

- Transcripción dictada en una aplicación web: el modelo puede cargarse desde una página con `onnxruntime-web` y transcribir audio del micrófono sin enviar datos a un servidor, apropiado para aplicaciones de privacidad estricta y entornos sin conexión.
- Subtitulado en tiempo real de vídeos en el navegador: la caché KV creciente de `body.onnx` permite procesar audio en bloques y emitir texto incremental, útil para reproductores y herramientas de accesibilidad.
- Atención al cliente con reconocimiento de voz en clientes ligeros: la integración como módulo local permite dictar incidencias o transcribir llamadas grabadas sin añadir infraestructura de servidor.
- Aplicaciones de toma de notas en Electron o PWA: el repo de 0,9 GB puede empaquetarse en una aplicación de escritorio que transcribe reuniones o clases en chino e inglés sin GPU dedicada.
- Transcripción de archivos en herramientas de edición de audio: una estación de trabajo web puede limpiar, segmentar y etiquetar audios cargando el modelo una sola vez en la sesión.
- Pruebas de accesibilidad y QA: al ser un modelo pequeño y cuantizado, encaja en pipelines de test que verifican la transcripción de audios de referencia en entornos de navegador automatizado.
- Prototipado de investigación con ASR en cliente: permite reproducir experimentos de transcripción sin provisionar GPUs, comparando latencias en WebAssembly y WebGPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible exactamente; con cuantización int8 el repo ocupa aproximadamente 0,9 GB, por lo que se espera un pico de memoria del orden de 1 a 2 GB, incluyendo buffers intermedios y caché KV.
- GPUs recomendadas: no disponible. En navegador puede ejecutarse sobre WebGPU si el navegador lo soporta; con WebAssembly usa CPU.
- Cabe en GPU de consumo: sí, probablemente en cualquier tarjeta con más de 2-4 GB de VRAM, aunque no hay datos publicados.
- Opciones de despliegue: `onnxruntime-web` (JavaScript en navegador); también es posible ejecutarlo con `onnxruntime` en Python o con otras herramientas compatibles con ONNX. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponibles; dependen del runtime de navegador y del hardware del cliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| `timo893131/fun-asr-nano-2512-onnx-int8-web` | No disponible (decodificador Qwen3-0.6B) | No disponible | zh, en | Apache-2.0 | ONNX int8 | En Hugging Face |
| `FunAudioLLM/Fun-ASR-Nano-2512` (base) | No disponible en la información | No disponible | zh, en | Apache-2.0 | Original (no especificado) | En Hugging Face |
| `Wasser1462/FunASR-nano-onnx` | No disponible | No disponible | zh, en | No disponible | ONNX | Repositorio comunitario |

No se dispone de datos adicionales de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no está validada por FunAudioLLM y puede contener diferencias de precisión respecto al modelo original por la cuantización int8.
- Solo chino e inglés según la model card; no se garantiza el rendimiento en otros idiomas.
- No se han publicado benchmarks de precisión ni de latencia; debe evaluarse antes de usarlo en producción.
- Al ser un modelo de reconocimiento del habla, puede cometer errores de transcripción en audio ruidoso, con acentos fuertes o en dominios especializados.
- La cuantización int8 a menudo degrada ligeramente la precisión frente a punto flotante, aunque no hay mediciones publicadas.
- El repo tiene descargas y likes a cero y fue creado el 2026-12-29, por lo que no existe historial de uso ni validación comunitaria.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar también la licencia y condiciones del modelo base `FunAudioLLM/Fun-ASR-Nano-2512` (también Apache-2.0) y del export `Wasser1462/FunASR-nano-onnx`.
- No hay documentación de los límites de longitud de audio que puede procesar la caché KV.

## Enlaces

- Hugging Face: https://huggingface.co/timo893131/fun-asr-nano-2512-onnx-int8-web
- Modelo base: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512
- Exportación comunitaria ONNX: https://github.com/Wasser1462/FunASR-nano-onnx
