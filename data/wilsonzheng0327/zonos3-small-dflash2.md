# wilsonzheng0327/ZONOS3-Small-dflash2

## Resumen

ZONOS3-Small-dflash2 es un modelo borrador (draft) de 569 millones de parámetros diseñado para decodificación especulativa con el algoritmo DFlash sobre el modelo base Zyphra/ZONOS3-Small. Lo publica el usuario wilsonzheng0327 y se sirve mediante la librería sglang-omni, que lo empareja con el modelo objetivo para acelerar la generación de texto codicioso (greedy) en transcripciones ASR y respuestas de chat.

Su función no es generar contenido por sí mismo, sino proponer 7 tokens por ronda que el modelo objetivo verifica, reduciendo el coste por token generado. No acelera la generación de voz: el servidor con borrador solo atiende texto greedy y rechaza peticiones de audio, guidance, texto con guion, `top_logprobs` o temperatura superior a 0.

Es relevante porque demuestra una vía práctica de aceleración de inferencia sobre un modelo de 569M con licencia Apache 2.0, con mejoras medidas de hasta 2,77x en ASR y 1,71x en chat con un solo cliente, sin degradar la precisión (WER 1,24-1,27% frente a 1,24-1,28%; GSM8K 85,6% frente a 85,2%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador DFlash2 con 5 capas de ventana deslizante estilo Qwen3 y selector de candidatos |
| Parametros totales | 569.052.928 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el modelo objetivo asociado usa NVFP4 en sglang-omni) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El borrador lee las entradas del mixer del modelo objetivo en las capas 3, 24 y 43, junto con su estado oculto final, y propone 7 tokens por ronda mediante 5 capas de ventana deslizante estilo Qwen3 más un selector de candidatos. No contiene copia del embedding ni de la cabeza de texto del objetivo: en inferencia se reutilizan las del modelo base Zyphra/ZONOS3-Small (revisión `39209811e793187767dc8cd633aee2314c5b44ae`), con el modelo de lenguaje en NVFP4 que sirve sglang-omni.

Se entrenó desde cero sobre las salidas greedy del propio ZONOS3-Small: 232.250 peticiones y 59,3 millones de posiciones, procedentes de transcripciones de LibriSpeech (CC BY 4.0) y respuestas a 100.000 prompts de UltraChat (MIT). El entrenamiento constó de 6 épocas como borrador DFlash y 2 épocas adicionales como DFlash2 con el selector, ejecutado en una sola H200. Los prompts y clips de evaluación quedaron fuera del entrenamiento.

## Capacidades

- Generación de propuestas de tokens para decodificación especulativa sobre ZONOS3-Small (7 tokens por ronda, aceptación simulada de 2,63 tokens por ronda en chat y 6,17 en ASR).
- Aceleración de transcripción ASR greedy (transcripciones de audio a texto generadas por el objetivo).
- Aceleración de respuestas de chat greedy, incluido razonamiento matemático (GSM8K).
- Integración con sglang-omni mediante el algoritmo DFLASH.
- No soporta: generación de voz o audio, guidance, texto con guion, `top_logprobs` ni temperatura superior a 0 (el servidor con borrador devuelve HTTP 400 en esos casos).
- No es un modelo independiente: no dispone de embedding ni cabeza de texto propios y requiere el modelo objetivo para funcionar.

## Casos de uso

- Transcripción ASR a gran escala: desplegar el servidor con borrador para procesar lotes de audio con ZONOS3-Small, obteniendo hasta 2,77x de throughput con un cliente y 1,94x con 16 clientes (ajuste de 12 peticiones), manteniendo WER de 1,24-1,27% frente a 1,24-1,28% sin borrador.
- Servicio de chat greedy de baja latencia: atender respuestas de chat con temperatura 0 en un servidor dedicado, con 241 tokens/s por cliente frente a la línea base sin borrador (1,71x).
- Evaluación de razonamiento matemático a escala: ejecutar conjuntos como GSM8K (1.319 preguntas) con respuestas greedy aceleradas, con 85,6% de precisión frente a 85,2% sin borrador.
- Investigación en decodificación especulativa: usar este borrador como referencia reproducible de DFlash2 con selector de candidatos sobre un modelo de 569M, comparando tasas de aceptación y throughput.
- Reducción de coste en clústeres H200: configurar `--tts_engine.gpu_memory_fraction 0.91 --tts_engine.engine.max_running_requests 12` para elevar la concurrencia de 4 a 12 peticiones y mejorar el rendimiento con 8 y 16 clientes.
- Benchmarking de infraestructura de inferencia: medir el impacto de la decodificación especulativa en latencia y throughput en cargas ASR y de chat con clientes en bucle cerrado, como en las pruebas publicadas (máximo de 512 tokens).

## Benchmarks y rendimiento

Resultados publicados en una H200, clientes en bucle cerrado tras un pase de calentamiento, `max_tokens` 512, media de una ejecución en cada una de dos GPU. Cada celda indica tokens de salida por segundo con borrador y, entre paréntesis, la aceleración frente a sin borrador. Chat: 100 prompts retenidos de UltraChat. ASR: 200 clips retenidos de LibriSpeech.

| Carga | Ajuste del borrador | 1 cliente | 4 | 8 | 16 |
|---|---|---|---|---|---|
| Chat | 4 peticiones (por defecto) | 241 (1,71x) | 570 (1,48x) | 570 (0,98x) | 575 (0,69x) |
| Chat | 12 peticiones | 240 (1,70x) | 567 (1,48x) | 801 (1,39x) | 1004 (1,20x) |
| ASR | 4 peticiones (por defecto) | 335 (2,74x) | 646 (2,24x) | 683 (1,69x) | 684 (1,22x) |
| ASR | 12 peticiones | 339 (2,77x) | 656 (2,27x) | 884 (2,19x) | 1093 (1,94x) |

Métricas de precisión y aceptación:

| Métrica | Con borrador | Sin borrador |
|---|---|---|
| WER en 200 clips de LibriSpeech | 1,24-1,27% | 1,24-1,28% |
| GSM8K (1.319 preguntas de test) | 85,6% | 85,2% |
| Aceptación simulada offline (tokens por ronda de verificación) | 2,63 en 300 prompts de chat; 6,17 en 300 clips de LibriSpeech | No aplica |
| Respuestas idénticas | 84 de 100 respuestas de chat greedy difieren del servidor sin borrador (1 cliente) | 86 de 100 difieren entre 1 y 4 clientes |

## Requisitos de hardware

- La documentación del modelo no detalla VRAM de inferencia del borrador; con 569M de parámetros y un repo de 1,1 GB, el peso en memoria es reducido frente al modelo objetivo.
- GPU de referencia en las pruebas: una NVIDIA H200. El modelo objetivo se sirve en NVFP4 con sglang-omni.
- Con la configuración por defecto, un servidor con borrador atiende como máximo 4 peticiones simultáneas en una H200; con 16 clientes el chat queda por detrás del servidor sin borrador (0,69x).
- En una H200 dedicada se recomienda añadir `--tts_engine.gpu_memory_fraction 0.91 --tts_engine.engine.max_running_requests 12` para subir a 12 peticiones concurrentes y sostener 1,20x en chat y 1,94x en ASR con 16 clientes.
- Despliegue: exclusivamente sglang-omni, con `--tts_engine.engine.speculative_algorithm DFLASH` y `--tts_engine.engine.speculative_draft_model_path wilsonzheng0327/ZONOS3-Small-dflash2`.
- No cabe en GPU de consumo: el modelo objetivo debe servirse con soporte NVFP4 en sglang-omni, y las pruebas están hechas solo en H200.
- Latencia y throughput: según la tabla de benchmarks, de 240-241 tokens/s con 1 cliente en chat hasta 1004 tokens/s con 16 clientes y 12 peticiones; en ASR, de 335-339 tokens/s con 1 cliente hasta 1093 tokens/s con 16 clientes y 12 peticiones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZONOS3-Small-dflash2 | 569M | No disponible | Borrador de decodificación especulativa DFlash2 | Apache 2.0 | Hugging Face (0 descargas, 0 likes en la fecha de consulta) |
| Zyphra/ZONOS3-Small | No disponible | No disponible | Modelo objetivo (generación de texto ASR y chat) | No disponible en la información proporcionada | Hugging Face |
| Otros borradores de decodificación especulativa de corte similar | No disponible | No disponible | Borradores draft para speculative decoding | No disponible | No disponible |

No se han publicado en la información disponible comparativas directas con otros borradores DFlash2 o de decodificación especulativa de tamaño comparable.

## Limitaciones y advertencias

- El servidor con borrador solo atiende texto greedy: devuelve HTTP 400 ante peticiones de voz o sonido, guidance, texto con guion, `top_logprobs` o temperatura de texto mayor que 0. Las cargas de audio deben servirse desde un servidor aparte sin borrador.
- Las respuestas no son idénticas a las del servidor sin borrador: con un cliente, 84 de 100 respuestas de chat greedy difieren. Sin borrador, 86 de 100 difieren también entre 1 y 4 clientes, lo que apunta a no determinismo inherente al servidor.
- Solo procesa inglés; no hay datos de otros idiomas.
- No acelera la generación de voz, pese a integrarse en un motor de TTS/ASR.
- El rendimiento se degrada en chat con alta concurrencia con la configuración por defecto (0,69x con 16 clientes). Requiere ajustar `max_running_requests` y `gpu_memory_fraction` en GPU dedicada.
- Concurrencia por defecto limitada a 4 peticiones simultáneas en una H200.
- Los datos de rendimiento se han medido únicamente en H200; no hay resultados en otras GPU.
- El modelo se entrenó sobre salidas greedy de ZONOS3-Small, por lo que hereda sus sesgos y errores de alucinación en la medida en que se mantienen en muestreo greedy.
- Licencia Apache 2.0, sin restricciones comerciales conocidas, pero el modelo base ZONOS3-Small debe cumplir su propia licencia, no disponible en la información proporcionada.
- Repositorio con 0 descargas y 0 likes en la fecha de consulta: no hay evidencia de uso en producción ni de validación comunitaria independiente.
- El modelo no tiene embedding ni cabeza de texto propios; no es utilizable de forma autónoma.
- Riesgo de alucinación: el texto en la model card no lo detalla; como borrador, la verificación la realiza el modelo objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/wilsonzheng0327/ZONOS3-Small-dflash2
- Modelo base: https://huggingface.co/Zyphra/ZONOS3-Small
- Dataset LibriSpeech (OpenSLR): https://huggingface.co/datasets/openslr/librispeech_asr
- Dataset UltraChat 200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Librería sglang-omni: no disponible (sin URL en la información proporcionada)
