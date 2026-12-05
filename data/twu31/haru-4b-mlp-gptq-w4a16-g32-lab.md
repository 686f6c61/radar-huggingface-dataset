# Twu31/Haru-4B-MLP-GPTQ-W4A16-G32-Lab

## Resumen

Haru-4B MLP GPTQ W4A16 (G32) es una cuantización de 4 bits del modelo Haru-4B de higurashi-ai, un sistema de voz full-duplex (speech-to-speech) que mantiene la escucha activa mientras genera audio. El autor de esta build es Twu31, que ha aplicado GPTQ simétrico W4A16 con group size 32 exclusivamente a las 96 proyecciones MLP del backbone, dejando intactos los 926 tensores restantes (proyecciones de audio, cabeza MeanFlow, códec VibeVoice, atención, Gated DeltaNet y embeddings de texto atados), verificados byte a byte contra el checkpoint BF16.

El objetivo declarado es liberar VRAM en agentes de voz y robots que comparten GPU con otros modelos: el payload de pesos pasa de 10,54 GB en BF16 a 7,28 GB, y el pico de memoria muestreado baja de 12,57 GiB a 9,56 GiB en una RTX 6000 Ada con una sesión activa. El modelo procesa audio duplex a 7,5 Hz y se sirve mediante la integración nativa de vLLM-Omni, con un protocolo de cliente realtime sobre `/v1/realtime?duplex=1`.

El modelo base tiene 5.270.000.897 parámetros reales según safetensors y está especializado en mandarín (zh), calibrado sobre reuniones del corpus AISHELL-4. La licencia es Apache 2.0 y el repo ocupa 7,3 GB en formato safetensors con tensores empaquetados INT4 en `compressed-tensors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated DeltaNet, proyecciones de audio, cabeza MeanFlow y códec VibeVoice (audio-to-audio full-duplex) |
| Parametros totales | 5.270.000.897 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ W4A16 simétrico, group size 32, formato `compressed-tensors`; Marlin en el piloto Ada |
| Idiomas soportados | zh (mandarín) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con INT4 empaquetado (`compressed-tensors`) |

## Arquitectura y entrenamiento

El modelo base Haru-4B combina capas de atención con Gated DeltaNet, un mecanismo de estado recurrente lineal, junto con proyecciones específicas de audio, una cabeza de generación MeanFlow y el códec neuronal VibeVoice para síntesis de voz. El pipeline es audio-a-audio full-duplex: el modelo recibe PCM de entrada y emite PCM de salida de forma concurrente, con una tasa de tramas duplex de 7,5 Hz. La cuantización de esta build afecta solo a las 96 proyecciones MLP del backbone; el resto de tensores se conserva en BF16 y fue verificado byte a byte contra la revisión `8d6e83bcd3701a76fc27a764965665da1df7da78` del checkpoint original.

La calibración de GPTQ se realizó sobre ocho sesiones duplex reales: el Haru BF16 escuchó habla de reuniones en mandarín y generó su propio audio durante la reproducción, recogiendo 3.474 posiciones de entrada MLP tras el prefill de prompt y referencia de voz, cubriendo unos 7,1 minutos de audio con silencios. Se aplicó un damping del 5 %. El dataset de calibración es AISHELL-4 (CC BY-SA 4.0). No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de voz full-duplex: escucha y habla simultáneamente, con detección de interrupciones y turn-taking.
- Speech-to-speech en mandarín con salida PCM16 y deltas de transcripción.
- Protocolo realtime con tramas de 3.200 muestras de PCM float32 LE a 24 kHz mono por `input_audio_buffer.append`.
- Configuración de sesión mediante `session.update` en el endpoint `/v1/realtime?duplex=1`.
- Integración con vLLM-Omni (versiones 0.33.0 y 0.34.0 con parches específicos).
- No se documentan capacidades de tool calling, function calling, agentes multi-step, visión ni matemáticas en la información disponible.

## Casos de uso

- Agentes de voz en producción con restricción de VRAM: el ahorro de 3,02 GiB de pico frente a BF16 permite co-alojar el modelo con otros servicios en la misma GPU, manteniendo latencias de frame p95 de 16,74 ms en loopback.
- Robots conversacionales con interrupción: la detección de habla del usuario mientras el modelo emite audio (3/3 disparos válidos en el piloto GPTQ) habilita diálogos naturales donde el robot cede el turno al detectar pausa acústica (267 ms medianos).
- Atención al cliente en mandarín: el modelo mantiene sesiones duplex con transcripción incremental, adecuado para centralitas que necesitan respuesta hablada de baja latencia (50,46 ms medianos al primer frame de audio en loopback).
- Reuniones y actas en tiempo real: calibrado sobre AISHELL-4, puede procesar habla de reuniones y emitir transcripción junto con audio, útil para asistentes de sala.
- Despliegue en GPUs de 12 GB: aunque las pruebas físicas en GPU de 12 GB están pendientes según el autor, el payload de 7,28 GB y el pico de 9,56 GiB en Ada sugieren viabilidad en consumer GPU de gama alta con KV de 512 MiB para una sesión.
- Prototipado en ZeroGPU: el Space `haru-gptq-zerogpu-lab` permite probar ambos lados del flujo de audio en navegador sin infraestructura propia.
- Investigación en turn-taking: el perfil de despliegue y los parches publicados permiten reproducir los experimentos de interrupción y latencia sobre grabaciones propias.

## Benchmarks y rendimiento

Datos del piloto del autor en una RTX 6000 Ada con una sesión y KV de 512 MiB:

| Metrica | BF16 | GPTQ W4A16 |
|---|---:|---:|
| Peso de los pesos | 10,54 GB | 7,28 GB |
| Pico de memoria de dispositivo muestreado | 12,57 GiB | 9,56 GiB |
| p95 mediano por llamada, loopback de frames | 20,11 ms | 16,76 ms |
| Tiempo mediano de fin de habla a audio del modelo | 533 ms | 933 ms |
| Ensayos de interrupción con disparo válido | 2/3 | 3/3 |
| Tiempo mediano hasta pausa acústica (válidos) | 267 ms | 267 ms |

| Metrica adicional (RTX 6000 Ada) | BF16 | GPTQ |
|---|---:|---:|
| Incremento de pico de memoria muestreado | 12.910 MiB | 9.820 MiB |
| RTT mediano al primer frame de audio | 52,89 ms | 50,46 ms |
| p95 mediano por llamada | 19,83 ms | 16,74 ms |
| Disparos de interrupción válidos | 2/3 | 2/3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras de latencia son loopback y los resultados de interrupción se limitan a dos grabaciones y tres semillas.

## Requisitos de hardware

- VRAM estimada: 9,56 GiB de pico muestreado con una sesión y KV de 512 MiB en RTX 6000 Ada; el payload de pesos es de 7,28 GB.
- GPU probada: RTX 6000 Ada (48 GB). Las pruebas en GPU física de 12 GB están pendientes según el autor.
- GPU recomendadas: RTX 6000 Ada para el piloto; el perfil upstream de Haru referencia H200 en la receta de vLLM-Omni.
- Consumer GPU: no confirmado; el pico de 9,56 GiB sugiere que una GPU de 12 GB podría alojar una sesión, pero no está validado físicamente.
- Despliegue: vLLM 0.33.0 con vLLM-Omni (commit `8f6c0073`) o vLLM 0.34.0 con vLLM-Omni (commit `be17481f`), aplicando `haru-ada.patch` y `haru.yaml`. Requiere `websockets>=14` y, en la variante 0.34, Python 3.12 con `uv` y backend `cu130`.
- Latencia: primer frame de audio en 50,46 ms medianos (loopback); p95 por llamada de 16,74 ms; tiempo de fin de habla a audio de 933 ms en GPTQ frente a 533 ms en BF16.
- El perfil `haru.yaml` reserva 512 MiB de KV para una sesión, usa planificación síncrona y desactiva la reutilización de prefijos por token-ID porque los embeddings de audio varían entre sesiones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Haru-4B MLP GPTQ W4A16 (esta build) | 5,27 B | no disponible | safetensors INT4 | Apache 2.0 | Full-duplex zh, 7,28 GB, vLLM-Omni |
| higurashi-ai/Haru-4B (BF16) | 5,27 B | no disponible | safetensors BF16 | Apache 2.0 | 10,54 GB, mismo pipeline, mayor pico de VRAM |
| Modelos speech-to-speech comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la información proporcionada |

## Limitaciones y advertencias

- Solo soporta mandarín (zh); no se documenta cobertura multilingüe.
- La evaluación de turn-taking se limita a dos grabaciones y tres semillas; el autor reconoce que los resultados no son concluyentes.
- El tiempo de fin de habla a audio del modelo empeora de 533 ms a 933 ms con GPTQ en el piloto, un coste de 400 ms que puede ser crítico en aplicaciones conversacionales.
- Las pruebas en GPU física de 12 GB están pendientes; el despliegue en consumer GPU no está validado.
- Requiere parches específicos de vLLM-Omni y versiones fijadas de vLLM; la integración upstream puede romperse con actualizaciones.
- La reutilización de prefijos por token-ID está desactivada, lo que limita optimizaciones de caché entre sesiones.
- Riesgo de alucinación en transcripción y respuestas no cuantificado en la información disponible.
- Sesgos conocidos no documentados; la calibración con AISHELL-4 puede introducir sesgos de dominio hacia habla de reuniones.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el códec VibeVoice deben verificarse por separado si se redistribuyen.

## Enlaces

- Hugging Face: https://huggingface.co/Twu31/Haru-4B-MLP-GPTQ-W4A16-G32-Lab
- Modelo base: https://huggingface.co/higurashi-ai/Haru-4B
- Revisión del checkpoint base: https://huggingface.co/higurashi-ai/Haru-4B/tree/8d6e83bcd3701a76fc27a764965665da1df7da78
- Demo ZeroGPU: https://huggingface.co/spaces/Twu31/haru-gptq-zerogpu-lab
- Integración nativa Haru en vLLM-Omni: https://github.com/vllm-project/vllm-omni/pull/10301
- Fix duplex Model Runner V2: https://github.com/vllm-project/vllm-omni/pull/11069
- Release vLLM-Omni 0.34.0: https://github.com/vllm-project/vllm-omni/releases/tag/v0.34.0
- Perfil de despliegue upstream: https://github.com/vllm-project/vllm-omni/blob/v0.34.0/vllm_omni/deploy/haru.yaml
- Receta Haru-4B-H200: https://github.com/vllm-project/vllm-omni/blob/8f6c00733081d9bbfb50810621de048da3fc540d/recipes/higurashi-ai/Haru-4B-H200.md#supported-model-contract
- Dataset AISHELL-4: https://www.openslr.org/111/
