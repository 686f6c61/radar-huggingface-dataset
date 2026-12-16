# Xylolabs/whisper-tiny-Tenstorrent-Tensix

## Resumen

Whisper-tiny para Tenstorrent Tensix es una cuantizacion de `openai/whisper-tiny` (39 millones de parametros) empaquetada en tiles Tensix para NPUs Tenstorrent Blackhole. La publica Xylolabs como proyecto comunitario independiente, sin afiliacion con Tenstorrent Inc., y su objetivo es ejecutar reconocimiento automatico del habla (ASR) sobre hardware Tensix con pesos en formato block floating point (`bfloat8_b`) en las proyecciones lineales del encoder y decoder, manteniendo embeddings, convoluciones y normalizaciones en `bf16`.

El modelo resuelve un problema de despliegue: llevar un ASR ligero a aceleradores Tensix con un formato de pesos nativo de la NPU y kernels trazados para `tt-metal`/`ttnn`, en lugar de depender de un runtime generico de GPU. Es relevante porque demuestra un flujo completo de cuantizacion BFP8 + empaquetado Tensix sobre un modelo pequeno, con metricas de rendimiento y calidad publicadas: RTF de 0,0136 en 40 clips de LibriSpeech test-clean y un WER del 5,50 % en ingles.

El repositorio ocupa 0,1 GB y el paquete `bfp8-packed/` pesa 64,5 MB. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper tiny), pesos empaquetados en tiles Tensix |
| Parametros totales | 39 M (modelo base `openai/whisper-tiny`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper: 30 s por fragmento) |
| Tipos de cuantizacion | Block floating point `bfloat8_b` en lineales de encoder y decoder; `bf16` en embeddings, convoluciones y normalizaciones |
| Idiomas soportados | no disponible en la model card; la evaluacion publicada usa ingles (`--language en`) |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp8-packed/`) |

## Arquitectura y entrenamiento

Se trata de una cuantizacion post-entrenamiento del Whisper tiny original de OpenAI, no de un entrenamiento nuevo. La arquitectura subyacente es el encoder-decoder transformer de Whisper, con entrada de audio convertida a espectrograma mel y salida de tokens de texto. Xylolabs aplica cuantizacion de tipo block floating point (`bfloat8_b`) a las proyecciones lineales del encoder y del decoder, y conserva en `bf16` los embeddings de tokens (con pesos atados), las convoluciones y las capas de normalizacion.

Los pesos se empaquetan como tiles Tensix para ejecutarse sobre NPUs Blackhole mediante `tt-metal`/`ttnn`. La model card indica que la inferencia trazada con `--kernels` produce coincidencia exacta de tokens entre ejecucion eager y trazada en una ventana caliente de 30 s (0,234 s, 96 tokens). No se detallan datos de entrenamiento, composicion del dataset ni procesos de RLHF/DPO, ya que el modelo deriva directamente del checkpoint base de OpenAI.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles segun la evaluacion publicada, con decodificacion greedy.
- Transcripcion de audio de hasta 30 s por fragmento, segun la ventana estandar de Whisper.
- Ejecucion sobre NPU Tenstorrent Blackhole (probado en un chip p300c con limite de placa de 180 W).
- Soporte de inferencia trazada con kernels Tensix (`tensix-runner` + `tensix-kernels`).
- No se documentan capacidades de traduccion, deteccion de idioma, tool calling, agentes, vision ni audio mas alla de ASR en la informacion disponible.

## Casos de uso

- Transcripcion de audio en el borde sobre NPU Tenstorrent: el paquete `bfp8-packed/` de 64,5 MB permite desplegar ASR en un chip Blackhole con un consumo medido de 38 W, adecuado para entornos con restricciones termicas o de potencia.
- Procesamiento por lotes de LibriSpeech o corpus similares: con un RTF de 0,0136 en 40 clips (362 s de audio en 4,93 s de tiempo total), el modelo sirve para transcribir grandes volumenes de audio en ingles de forma rapida.
- Evaluacion de pipelines de cuantizacion BFP8: util como referencia para validar el impacto de `bfloat8_b` frente a `bf16` en calidad (WER 5,50 %) y rendimiento antes de aplicar la misma receta a modelos mayores.
- Integracion en demos de hardware Tensix: el flujo con `tensix-runner transcribe` y kernels trazados facilita prototipos de ASR sobre TT-QuietBox 2.
- Transcripcion en tiempo casi real de fragmentos cortos: el RTF calido de 0,0078 en ventana de 30 s indica margen para streaming por segmentos en aplicaciones de dictado o notas de voz.
- Benchmarking de kernels Tensix: la coincidencia exacta de tokens entre eager y trazado permite usar el modelo como caso de prueba de regresion para kernels de `ttnn`.

## Benchmarks y rendimiento

Datos publicados en la model card para `bfp8-packed/` en un chip Blackhole p300c (limite de placa 180 W), con `tensix-runner` `b4c11bd`, `tensix-kernels` `02d7470` y TT-NN 0.83.0:

| Metrica | Valor |
|---|---|
| Chips | 1 |
| RTF en ventana caliente de 30 s | 0,0078 (0,234 s, 96 tokens) |
| RTF en 40 clips de LibriSpeech test-clean | 0,0136 (362,0 s de audio en 4,93 s) |
| WER en LibriSpeech test-clean | 5,50 % |
| Potencia | 38,0 W |
| Coincidencia eager vs trazado | exacta en tokens |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Blackhole; probado en un chip p300c con limite de placa de 180 W y mencionado para TT-QuietBox 2.
- VRAM: no aplica en el sentido de GPU; el paquete `bfp8-packed/` ocupa 64,5 MB en disco y el repo completo 0,1 GB.
- GPU consumer: no disponible; el modelo esta empaquetado para Tensix, no para CUDA.
- Despliegue: `tensix-runner` con `tensix-kernels` y TT-NN 0.83.0; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,234 s para 30 s de audio en ventana calida (RTF 0,0078) y 4,93 s para 362 s de audio en 40 clips (RTF 0,0136), con 38 W de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs whisper-tiny-Tenstorrent-Tensix | 39 M | no disponible (30 s por fragmento) | WER 5,50 % en LibriSpeech test-clean (ingles, greedy) | MIT | Hugging Face, pesos Tensix `bfp8-packed/` |
| openai/whisper-tiny | 39 M | no disponible (30 s por fragmento) | no disponible en esta ficha | MIT | Hugging Face, safetensors |
| Otros Whisper tiny cuantizados (p. ej. GGUF) | 39 M | no disponible | no disponible en esta ficha | MIT (heredada) | Hugging Face, GGUF |

La comparativa se limita al modelo base y a cuantizaciones genericas porque no se dispone de datos de rendimiento de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se ha evaluado en ingles (`--language en`, decodificacion greedy); el soporte multilingue de Whisper tiny no esta verificado en este paquete.
- El WER de 5,50 % corresponde a LibriSpeech test-clean, un corpus limpio; el rendimiento en audio ruidoso, con acentos o en dominios especializados no esta documentado.
- La cuantizacion `bfloat8_b` en lineales puede introducir degradacion adicional frente al modelo base en `bf16`/`fp32`; no se publica comparativa de WER contra el original.
- El modelo esta empaquetado exclusivamente para NPUs Tensix Blackhole; no es ejecutable directamente en CUDA, CPU ni otros aceleradores sin reconversion.
- Requiere versiones concretas de software (`tensix-runner` `b4c11bd`, `tensix-kernels` `02d7470`, TT-NN 0.83.0); cambios de version pueden romper la compatibilidad de pesos y kernels.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Riesgo de alucinacion tipico de modelos ASR pequenos en audio ambiguo o silencioso; no se documentan mecanismos de mitigacion.
- Licencia MIT permite uso comercial, pero las modificaciones deben reflejarse en `NOTICE` segun la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-tiny-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
