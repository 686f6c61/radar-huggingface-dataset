# rhasspy/qwen3-asr-0.6b-onnx-int4-merged

## Resumen

qwen3-asr-0.6b-onnx-int4-merged es una reexportacion optimizada del modelo de reconocimiento automatico del habla Qwen/Qwen3-ASR-0.6B-hf, publicada por el usuario rhasspy (autor del ecosistema Rhasspy/Wyoming para asistentes de voz). El modelo original lo desarrolla el equipo Qwen de Alibaba. Esta version convierte los pesos a formato ONNX con cuantizacion int4 y fusiona los dos grafos de decodificador del export original (`decoder_init` y `decoder_step`) en un unico grafo que acepta cache KV y longitud de secuencia dinamica.

La motivacion principal es el sesgo de contexto (context biasing): Qwen3-ASR acepta texto libre en el turno de sistema de la plantilla de chat para orientar la decodificacion hacia grafias concretas (nombres propios, marcas, terminos tecnicos). El prompt se situa antes del audio, por lo que su estado de atencion solo depende de los tokens del prompt y no cambia entre locuciones. El export dividido original no podia explotar esa invariante; este export calcula el estado del prompt una vez y lo reutiliza, reduciendo latencia y memoria.

El paquete pesa 785 MB en disco (frente a 1407 MB del export dividido) y esta pensado para despliegue en CPU, incluidos dispositivos de bajos recursos como una Raspberry Pi 5. La licencia es Apache 2.0 y la arquitectura subyacente es la de Qwen3-ASR de 0.6 mil millones de parametros, con soporte multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Qwen3-ASR) exportado a ONNX; decodificador con cache KV y GroupQueryAttention en el grafo `decoder_gqa` |
| Parametros totales | 0.6 mil millones (modelo base Qwen/Qwen3-ASR-0.6B-hf) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (pesos); grafos ONNX con datos en `*.onnx.data` |
| Idiomas soportados | multilingue (la model card cita comandos de Home Assistant en 9 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (onnxruntime), con `embed_tokens.bin` externo |
| Tamano en disco | 785 MB (repo 0.8 GB) |
| Runtime requerido | onnxruntime; `decoder_gqa` requiere 1.20 o superior (1.18 y 1.19 dan resultados incorrectos con varios tokens sobre cache) |
| Modelo base | Qwen/Qwen3-ASR-0.6B-hf |

## Arquitectura y entrenamiento

El modelo base es Qwen3-ASR, un sistema de reconocimiento automatico del habla de 0.6 mil millones de parametros que procesa audio y genera transcripciones mediante un decodificador autorregresivo integrado en una plantilla de chat. Acepta un prompt de sistema en texto libre que sesga la decodificacion hacia determinadas grafias, lo que permite adaptar el reconocimiento a vocabularios cerrados sin reentrenar.

Esta publicacion no entrena el modelo: es una reexportacion con edicion de grafo. El export original separaba `decoder_init` (sin cache KV) y `decoder_step` (fijado a un unico token). El export fusionado (`decoder_merged.int4.onnx`) acepta cache KV y longitud de secuencia dinamica, y como toma embeddings como entrada en lugar de hacer la busqueda internamente, elimina la tabla de embeddings del grafo: los pesos compartidos del decodificador pasan de 962 MB a 340 MB. En diciembre de 2026 se anadieron dos ediciones solo de grafo (pesos sin cambios, byte a byte identicos a la revision `9ea8c26`): una entrada opcional `num_logits_to_keep` (int64 `[1]`, por defecto 0 = todas las posiciones) que permite ejecutar el `lm_head` de 151936 filas solo sobre las filas que el llamante lee, mas una salida `next_tokens` (ArgMax de los logits); y un segundo grafo `decoder_gqa.int4.onnx` que sustituye la atencion de cada capa por el `GroupQueryAttention` fusionado de onnxruntime, manteniendo la cache KV en un unico buffer que cada pasada anade in situ. El `GroupQueryAttention` de CUDA en onnxruntime solo acepta float16, por lo que en GPU se sigue usando `decoder_merged`.

## Capacidades

- Reconocimiento automatico del habla (ASR) multilingue sobre audio en formato libre.
- Sesgo de contexto mediante prompt de sistema en texto libre: permite indicar grafias concretas (por ejemplo, "Ecobee") para mejorar la transcripcion de nombres propios y terminos de dominio.
- Reutilizacion barata del prompt: el estado de atencion del prompt se calcula una vez y se reutiliza entre locuciones, lo que abarata vocabularios de decenas de nombres.
- Ejecucion en CPU: el grafo `decoder_gqa` mantiene la cache KV en memoria con actualizacion in situ, adecuado para dispositivos sin GPU.
- Salida de tokens siguiente (`next_tokens`) y control de filas de `lm_head` (`num_logits_to_keep`) para prefill eficiente.
- Streaming: la model card reporta latencias de fin de audio a transcripcion en modo tiempo real.
- No se documentan capacidades de vision, audio generativo, tool calling ni razonamiento multi-paso; el modelo es exclusivamente ASR.

## Casos de uso

- Asistentes de voz domestico (Home Assistant, Rhasspy/Wyoming): el modelo se integra mediante wyoming-faster-whisper y transcribe comandos cortos en varios idiomas; el sesgo de contexto permite fijar los nombres de entidades del hogar (dispositivos, habitaciones) para reducir errores en comandos de una o dos palabras.
- Reconocimiento de vocabulario cerrado en dominio especifico: en entornos con nombres de producto, farmacos o toponimos recurrentes, se inyecta un prompt de hasta 50 nombres (~180 tokens) y se reutiliza su cache KV entre locuciones, manteniendo la latencia baja.
- Despliegue en dispositivos de borde: con 785 MB en disco y 1.55 GB de RSS pico en Raspberry Pi 5, cabe en hardware de bajos recursos para transcripcion local sin conexion.
- Subtitulado y transcripcion de audio largo: para clips de 30 s el modelo mantiene la precision del export dividido con menor memoria (4.16 GB a 2.87 GB en el caso medido); util para transcripcion por lotes en CPU.
- Dictado y notas de voz en aplicaciones de escritorio: el paquete ONNX int4 se ejecuta en CPU x86 con onnxruntime, sin necesidad de GPU, lo que simplifica la distribucion en aplicaciones de usuario final.
- Pipeline de evaluacion y prototipado ASR: al ser una reexportacion con pesos identicos al export dividido en 20/20 comprobaciones en x86, sirve como sustituto directo en pruebas comparativas de WER y latencia sin cambiar el modelo subyacente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (WER, MMLU, etc.) en la informacion disponible. La model card incluye mediciones de latencia y memoria del propio export, no evaluaciones de calidad ASR:

| Medicion | Split | Merged |
|---|---|---|
| Latencia, comando de 3.2 s con prompt de 50 nombres (Raspberry Pi 5, 4 hilos) | 3.42 s | 2.20 s |
| RSS pico (Raspberry Pi 5) | 2.25 GB | 1.55 GB |
| Tamano en disco | 1407 MB | 785 MB |
| Memoria en clip de 30 s | 4.16 GB | 2.87 GB |
| Ganancia de latencia en clip de 30 s | — | ~1.04x |

Mediciones de las ediciones de grafo de diciembre de 2026 (Ryzen 9 5950X, 4 nucleos, onnxruntime 1.32, comparacion pareada en 5 rondas):

| Medicion | Grafos y codigo previos | Grafos nuevos con PR #156 |
|---|---|---|
| 38 transcripciones | 28.2 s | 23.9 s (−15%) |
| Comando de 3.1 s con prompt de 50 nombres | 1.50 s | 1.33 s (−11%, CPU −26%) |
| 19.5 s de audio | 2.78 s | 2.29 s (−18%) |
| 19.5 s en streaming, fin de audio a transcripcion | 3.11 s | 2.24 s (−28%) |
| RSS pico (procesos separados) | 2.29 GB | 1.82 GB (−21%) |

En un Ryzen 7 5700X inactivo, el PR #156 midio 0.747 a 0.473 s para el comando con 50 nombres y 2.85 a 1.76 s para 19.5 s de audio. La model card advierte explicitamente que no es una evaluacion de WER: la comparacion de transcripciones dio identicas en 20/20 comprobaciones en x86 y 39/40 en Raspberry Pi 5 (10 clips cortos en ingles por 4 tamanos de prompt), con las tres discrepancias explicadas por variantes ortograficas ("13 percent" frente a "thirteen percent") y dos grafias de un nombre que ambos exports fallan sin prompt.

## Requisitos de hardware

- VRAM: no aplica para el grafo `decoder_gqa`, disenado para CPU. En GPU se usa `decoder_merged`; la model card no publica cifras de VRAM.
- Memoria RAM: RSS pico de 1.55 GB en Raspberry Pi 5 con comando de 3.2 s y prompt de 50 nombres; 2.87 GB para un clip de 30 s; 1.82 GB en la medicion de diciembre de 2026 en x86.
- GPU recomendadas: no documentadas; el `GroupQueryAttention` de CUDA en onnxruntime solo acepta float16, por lo que los llamantes de GPU deben usar `decoder_merged`.
- CPU: validado en Raspberry Pi 5 (4 hilos), Ryzen 9 5950X (4 nucleos) y Ryzen 7 5700X; cabe en hardware de bajo consumo.
- GPU de consumo: no se documenta soporte; el foco del paquete es CPU.
- Opciones de despliegue: onnxruntime (1.20 o superior para `decoder_gqa`), integracion via wyoming-faster-whisper; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2.20 s para comando de 3.2 s en Raspberry Pi 5; 1.33 s para comando de 3.1 s con prompt de 50 nombres en Ryzen 9 5950X; 2.24 s de fin de audio a transcripcion para 19.5 s en streaming.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| rhasspy/qwen3-asr-0.6b-onnx-int4-merged | 0.6 B | no disponible | Apache 2.0 | ONNX int4, CPU | Decodificador fusionado con cache KV reutilizable; 785 MB en disco |
| rhasspy/qwen3-asr-0.6b-onnx-int4 (split) | 0.6 B | no disponible | Apache 2.0 | ONNX int4, CPU | Export dividido previo; 1407 MB, 3.42 s frente a 2.20 s en el mismo caso |
| craigandrews/qwen3-asr-0.6b-onnx-int4-merged | 0.6 B | no disponible | Apache 2.0 | ONNX int4, CPU | Origen de las ediciones de grafo de diciembre de 2026; pesos identicos |
| Qwen/Qwen3-ASR-0.6B-hf | 0.6 B | no disponible | Apache 2.0 | safetensors (Hugging Face) | Modelo base sin cuantizar; referencia de calidad |

No se dispone de datos de benchmarks comparativos con otros modelos ASR (Whisper, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte explicitamente que la comprobacion de precision no es una evaluacion de WER: la cuantizacion int4 junto con un grafo reestructurado puede invertir tokens casi empatados, por lo que el WER medido en el export dividido debe tratarse como indicativo, no transferido.
- El paquete requiere un runtime que soporte el diseno fusionado: los nombres de grafo y la firma de entradas difieren del export dividido (`decoder_merged.int4.onnx` con entrada `attention_mask`; no hay `decoder_init` ni `decoder_step`).
- `decoder_gqa` necesita onnxruntime 1.20 o superior; las versiones 1.18 y 1.19 producen resultados incorrectos al alimentar varios tokens sobre una cache.
- La entrada `num_logits_to_keep` tiene valor por defecto, por lo que onnxruntime la lista en `get_overridable_initializers()` y emite un aviso al cargar la sesion.
- El beneficio de latencia depende de la proporcion del prompt: es maximo en comandos cortos y minimo en audio largo (solo ~1.04x en un clip de 30 s); el ahorro de memoria, en cambio, crece con la longitud.
- El sesgo de contexto no corrige grafias que el modelo desconoce: en la evaluacion, dos grafias de un nombre fallaban en ambos exports cuando no se daba prompt.
- No se documentan sesgos demograficos ni linguisticos especificos, ni limites de contexto o cobertura de idiomas mas alla de "multilingue" y los 9 idiomas de los comandos de prueba.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia y atribucion; el modelo base es de Alibaba (Qwen).
- La fecha de creacion del repo (2026-08-13) y las mediciones de diciembre de 2026 deben tomarse como referencia de la revision publicada; verificar la revision concreta antes de desplegar en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rhasspy/qwen3-asr-0.6b-onnx-int4-merged
- Export dividido previo: https://huggingface.co/rhasspy/qwen3-asr-0.6b-onnx-int4
- Repo de craigandrews con las ediciones de grafo: https://huggingface.co/craigandrews/qwen3-asr-0.6b-onnx-int4-merged
- Pull request OHF-Voice/wyoming-faster-whisper#156: https://github.com/OHF-Voice/wyoming-faster-whisper/pull/156
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B-hf
