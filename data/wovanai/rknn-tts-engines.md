# wOvANAI/rknn-tts-engines

## Resumen

`wOvANAI/rknn-tts-engines` no es un modelo de lenguaje, sino un repositorio de motores de inferencia `.rknn` precompilados para la NPU del SoC Rockchip RK3588. Los binarios corresponden a las rutas de síntesis de voz (TTS) del proyecto audio.cpp y cubren cuatro familias: Piper TTS, Kokoro-82M, Qwen3-TTS-12Hz y OmniVoice. Cada `.rknn` ha sido compilado con rknn-toolkit2 2.3.2 en x86_64 con `do_quantization=False` (almacenamiento de pesos en fp16) y validado ejecutando las sesiones correspondientes de audio.cpp sobre una placa RK3588 real.

El interés del repositorio es práctico: evita al desarrollador tener que compilar desde ONNX para cada SoC y ofrece nombres de fichero idénticos a los de producción en placa, de modo que un `exec_plan` de audio.cpp puede apuntar directamente a la copia descargada. El tamaño del repo (16,9 GB) refleja la acumulación de escaleras de apertura (secuencias de 256 a 1024 tokens) para OmniVoice y los distintos chunks de Qwen3-TTS.

La portabilidad es nula entre chips: todo está compilado con `target_platform="RK3588"` y no funciona en otras NPU Rockchip. Las licencias de los motores heredan las de los pesos originales, e incluyen al menos dos restricciones no comerciales (Lessac Blizzard 2013 y OmniVoice CC-BY-NC).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo único: motores NPU compilados (`.rknn`) para Piper TTS, Kokoro-82M (iSTFTNet), Qwen3-TTS-12Hz y OmniVoice (diffusion-LM) |
| Parametros totales | No disponible (depende del modelo fuente; Kokoro-82M son 82 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos TTS); ventanas fijas de 93, 512, 16/64 y 256-1024 frames según motor |
| Tipos de cuantizacion | Pesos en fp16 (`do_quantization=False`); el front shard de OmniVoice devuelve hidden fp32 procesados en host |
| Idiomas soportados | No disponible en el repo; Piper `en_US-lessac-medium` es inglés; Kokoro y Qwen3-TTS multilingües según modelo fuente |
| Licencia | No disponible como repo; por motor: Kokoro Apache-2.0, Qwen3-TTS Apache-2.0, Piper Lessac solo uso no comercial, OmniVoice CC-BY-NC |
| Formato de pesos | `.rknn` (RKNPU2), más `SHA256SUMS` |
| Plataforma objetivo | Rockchip RK3588 (`target_platform="RK3588"`) |
| Toolkit de compilación | rknn-toolkit2 2.3.2, compilado en x86_64 |
| Tamaño del repo | 16,9 GB |

## Arquitectura y entrenamiento

El repositorio no entrena modelos: empaqueta grafos ya entrenados y convertidos a ONNX, recompilados a `.rknn` mediante los scripts de `tools/rknn/` de audio.cpp (`prepare_piper_tts_rknn_vocoder.py` y los preparadores de Kokoro y Qwen3-TTS). Los motores incluidos son: el decodificador streaming de Piper `en_US-lessac-medium` con ventana de 93 slices (grafo `z [1,192,93]` + `y_mask [1,1,93]`, 19,6 MB); el generador iSTFTNet de Kokoro-82M con ventana de 512 frames (93,5 MB); el decodificador de habla stateful de Qwen3-TTS-12Hz en chunks de 16 y 64 (244,9 MB y 259,7 MB); y la escalera de OmniVoice, un diffusion-LM con 28 capas backbone, en dos variantes: grafo completo con cabezas de audio en fp16 dentro del grafo (1317-1372 MB) y front shard que devuelve hidden `[2,S,1024]` y deja la normalización final, las cabezas y la combinación CFG en fp32 en host (1300-1355 MB).

La innovación técnica relevante es la separación entre grafo completo y front shard en OmniVoice: el grafo completo no admite `--guidance-scale` porque las cabezas fp16 embebidas hacen ruidoso el branch incondicional, mientras que el front shard permite CFG en vivo (validado a 2.0). La reproducibilidad está garantizada por `SHA256SUMS` y por la compilación determinista del grafo (los hashes del contenedor difieren por la ruta de build embebida, pero el grafo compilado se reproduce bit a bit en el simulador).

## Capacidades

- Síntesis de voz (TTS) en la NPU del RK3588 para cuatro familias: Piper, Kokoro, Qwen3-TTS y OmniVoice.
- Piper: decodificador streaming con ventana deslizante de 93 slices, apto para síntesis incremental de baja latencia.
- Kokoro-82M: generación con iSTFTNet en ventanas de 512 frames.
- Qwen3-TTS-12Hz: decodificador de habla stateful con chunks configurables (16 o 64), pensado para streaming continuo.
- OmniVoice: muestreo por pasos de diffusion-LM con escalera de aperturas (256, 384, 512, 768, 1024 tokens) y soporte opcional de classifier-free guidance en la variante front shard.
- Integración directa con audio.cpp mediante `exec_plan` y nombres de fichero idénticos a producción.
- No incluye tool calling, agentes, visión ni audio de entrada; son motores acústicos, no modelos conversacionales.

## Casos de uso

- Síntesis de voz embebida en dispositivos RK3588: el motor Piper de 19,6 MB permite generar habla en local sin GPU dedicada, con ventana de 93 slices para streaming de baja latencia.
- Asistentes de voz offline en placas SBC: Kokoro-82M con generador de 93,5 MB ofrece calidad superior a Piper manteniendo el consumo dentro de la NPU del RK3588.
- Lectura de textos largos en kioscos o paneles: el decodificador stateful de Qwen3-TTS con chunk 64 reduce el número de invocaciones por segundo de audio generado, adecuado para narración continua.
- Síntesis expresiva con control de guidance: la variante front shard de OmniVoice permite ajustar `--guidance-scale` en vivo (validado a 2.0) para modular la fidelidad al texto frente a la naturalidad.
- Prototipado de pipelines TTS en audio.cpp: los nombres de fichero coinciden con los de producción, de modo que se puede validar un `exec_plan` en placa sin renombrar binarios.
- Evaluación comparativa de motores TTS en hardware Rockchip: el repositorio reúne cuatro familias en un solo paquete, lo que simplifica la comparación de latencia y calidad en el mismo SoC.
- Integración en productos de domótica o wearables con RK3588: al residir los motores en NPU, se libera la CPU para el resto del pipeline (ASR, lógica de diálogo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo documenta la validación funcional de cada motor ejecutando las sesiones de audio.cpp en una placa RK3588, sin métricas de latencia, RTF ni MOS.

## Requisitos de hardware

- SoC objetivo: Rockchip RK3588 exclusivamente (`target_platform="RK3588"`); los binarios no son portables a otros chips.
- Memoria residente reportada por el driver (`RKNN_QUERY_MEM_SIZE`): el par de Qwen3-TTS ocupa 263 MiB y 331 MiB en RK3588, por encima de sus tamaños de fichero (245 MB y 260 MB).
- Piper: fichero de 19,6 MB; residencia no documentada, pero muy inferior a la de los demás motores.
- Kokoro: fichero de 93,5 MB; residencia no documentada.
- OmniVoice: ficheros de 1300-1372 MB por rung; requiere placa con suficiente memoria compartida para la NPU, no confirmada en la información disponible.
- No aplica VRAM de GPU dedicada: la inferencia ocurre en la NPU integrada del RK3588.
- Despliegue: runtime RKNN de audio.cpp; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este formato).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Motor | Familia | Ventana / chunk | Tamaño del motor | Licencia | Guidance en vivo |
|---|---|---|---|---|---|
| Piper `en_US-lessac-medium` | Piper TTS | 93 slices | 19,6 MB | Lessac Blizzard 2013 (solo no comercial) | No |
| Kokoro-82M | iSTFTNet | 512 frames | 93,5 MB | Apache-2.0 | No |
| Qwen3-TTS-12Hz | Decoder stateful | chunk 16 / 64 | 244,9 / 259,7 MB | Apache-2.0 | No |
| OmniVoice (full) | Diffusion-LM | 256-1024 tokens | 1317-1372 MB | CC-BY-NC | No (validado a 0.0) |
| OmniVoice (front shard) | Diffusion-LM | 256-1024 tokens | 1300-1355 MB | CC-BY-NC | Sí (validado a 2.0) |

No se dispone de comparación con modelos fuera de este repositorio (por ejemplo, otros motores TTS compilados para RK3588) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona ni soporta tool calling; es un conjunto de motores acústicos.
- Portabilidad nula: cada `.rknn` está compilado para RK3588 y no funciona en otros SoC Rockchip ni en GPU/CPU genéricas.
- Licencias heterogéneas y restrictivas: Piper Lessac es solo no comercial; OmniVoice es CC-BY-NC; solo Kokoro y Qwen3-TTS son Apache-2.0. Un producto comercial debe excluir los motores no permisivos.
- El grafo completo de OmniVoice no admite `--guidance-scale` por el ruido introducido por las cabezas fp16 del branch incondicional; para CFG hay que usar el front shard.
- La residencia real en NPU supera el tamaño de fichero (hasta un 27 % en Qwen3-TTS chunk 64), lo que puede provocar fallos de asignación en placas con poca memoria compartida.
- El repositorio no incluye la escalera CosyVoice3 `flow_estimator_seq*`; hay que compilarla por cuenta propia con `tools/rknn/prepare_cosyvoice3_rknn_flow.py`.
- No hay métricas de calidad (MOS), latencia ni RTF publicadas; la validación es solo funcional.
- El tamaño del repo (16,9 GB) y la ausencia de cuantización int8 implican un coste de descarga y almacenamiento elevado.
- Riesgo de alucinación no aplica en el sentido de LLM, pero sí de artefactos acústicos o pronunciación incorrecta según el modelo fuente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wOvANAI/rknn-tts-engines
- audio.cpp (proyecto base): https://github.com/0xShug0/audio.cpp
- Piper voices (`rhasspy/piper-voices`): https://huggingface.co/rhasspy/piper-voices
- Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Qwen3-TTS-12Hz: no disponible en la información proporcionada
- OmniVoice (`k2-fsa/OmniVoice`): https://huggingface.co/k2-fsa/OmniVoice
- rknn-toolkit2: no disponible en la información proporcionada
