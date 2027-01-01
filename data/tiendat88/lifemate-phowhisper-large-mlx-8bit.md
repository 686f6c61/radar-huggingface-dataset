# Tiendat88/LifeMate-PhoWhisper-large-mlx-8bit

## Resumen

LifeMate-PhoWhisper-large-mlx-8bit es una cuantizacion de 8 bits en formato MLX del modelo InterstellaB/LifeMate-PhoWhisper-large, un sistema de reconocimiento automatico del habla (ASR) especializado en vietnamita. El modelo original deriva de la familia Whisper large y fue ajustado de forma fina por InterstellaB para la Zalo AI Challenge 2026, orientada a comandos de voz. Esta version ha sido convertida por la comunidad (Tiendat88) para su ejecucion en Apple Silicon mediante la libreria mlx-whisper.

El paquete pesa 1,64 GB (frente a los 3,08 GB de la version MLX en 16 bits) y reduce el pico de memoria a 2,5 GB, lo que permite transcribir audio en portatiles y equipos de escritorio con chip Apple. La cuantizacion apenas degrada la precision: el WER en FLEURS vietnamita pasa de 16,11 % (16 bits) a 16,16 % (8 bits), una diferencia dentro del intervalo de confianza del 95 % (-0,10 a +0,21).

Es relevante como ejemplo de un modelo pequeno y ligero para transcripcion offline en local, aunque con una advertencia importante: al estar ajustado para comandos de voz, su rendimiento en habla general es notablemente peor que el de PhoWhisper-large 8-bit (WER 16,2 % frente a 9,2 % en FLEURS).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large (transformer encoder-decoder), cuantizado en MLX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (capas Linear y Embedding, group_size=64; resto en 16 bits) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | BSD-3-Clause |
| Formato de pesos | MLX (libreria mlx-whisper) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura estandar de Whisper large: un encoder y un decoder basados en transformer disenados para tareas de reconocimiento del habla y traduccion. Esta version concreta no reentrena el modelo, sino que aplica cuantizacion de 8 bits en MLX sobre las capas Linear y Embedding (con group_size=64), manteniendo el resto de componentes en 16 bits.

El modelo base, LifeMate-PhoWhisper-large, fue ajustado de forma fina por InterstellaB a partir de la familia PhoWhisper para la Zalo AI Challenge 2026 (comandos de voz). El ajuste incorpora la generacion de mayusculas y puntuacion en la salida. La tarjeta del modelo no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO; para esos datos remite a la model card del modelo base.

## Capacidades

- Reconocimiento automatico del habla (ASR) en vietnamita.
- Transcripcion sin marcas de tiempo (`without_timestamps=True` en los ejemplos de uso).
- Generacion de mayusculas y puntuacion en la salida (herencia del ajuste fino del modelo original).
- Ejecucion local en Apple Silicon mediante `mlx-whisper` y `ffmpeg`.
- No se documentan capacidades de tool calling, agentes, vision, audio multilingue ni modo de razonamiento; el modelo esta especializado exclusivamente en ASR vietnamita.

## Casos de uso

- Dictado y comandos de voz en aplicaciones macOS: el modelo se ejecuta en local con 2,5 GB de pico de memoria, adecuado para dictado en tiempo real en equipos Apple Silicon.
- Transcripcion offline de notas de voz: permite procesar audios grabados sin conexion y sin enviar datos a servicios externos, gracias a la cuantizacion de 8 bits que reduce el paquete a 1,64 GB.
- Automatizacion de flujos de comandos hablados: es el proposito de entrenamiento (Zalo AI Challenge 2026), por lo que encaja en asistentes con vocabulario controlado.
- Prototipado de pipelines de ASR en portatiles Mac: con `mlx-whisper` y `ffmpeg` se integra en scripts Python de pocas lineas para experimentacion rapida.
- Transcripcion con puntuacion y mayusculas: a diferencia de versiones base de Whisper, este ajuste genera texto mas presentable sin postprocesado adicional.
- Evaluacion comparativa en investigacion: sirve como referencia para medir el impacto de la cuantizacion de 8 bits frente a 16 bits y 4 bits en modelos Whisper grandes (datos de WER y memoria publicados).

## Benchmarks y rendimiento

WER (%) en vietnamita; cuanto menor, mejor. Evaluacion con 300 clips aleatorios por conjunto, decodificacion voraz (`temperature=0`), `language="vi"`, `without_timestamps=True`, sin puntuacion y unificando la posicion de marcas de tono.

| Variante | Tamano | FLEURS vi | Common Voice 17 vi | Pico de memoria |
|---|---|---|---|---|
| Original (PyTorch) | no disponible | 16,22 | 20,22 | no disponible |
| 16 bits (MLX sin cuantizar) | 3,08 GB | 16,11 | 21,48 | 4,0 GB |
| 8 bits (este modelo) | 1,64 GB | 16,16 | 21,30 | 2,5 GB |
| 4 bits (no publicado) | 877 MB | 17,53 | 22,61 | 1,8 GB |

Diferencias de WER frente a 16 bits (intervalo de confianza del 95 %, bootstrap emparejado):

| Cuantizacion | FLEURS vi | Common Voice 17 vi |
|---|---|---|
| 8 bits | -0,10 a +0,21 | -0,49 a +0,05 |
| 4 bits | +0,83 a +2,05 | -0,14 a +2,37 |

Comparativa publicada en la tarjeta entre el modelo y PhoWhisper-large 8-bit en habla general: WER 16,2 % frente a 9,2 % en FLEURS, y 21,3 % frente a 8,2 % en Common Voice.

## Requisitos de hardware

- Pico de memoria de 2,5 GB para inferencia en 8 bits (4,0 GB en la variante de 16 bits).
- Disenado para Apple Silicon (M1, M2, M3, M4 y sucesores) mediante `mlx-whisper`; no se documenta compatibilidad con GPU NVIDIA ni CUDA.
- Paquete de pesos de 1,64 GB en disco.
- Opciones de despliegue: `mlx-whisper` (libreria oficial del formato) y `ffmpeg` como dependencia para leer audio; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | FLEURS vi (WER) | CV17 vi (WER) | Licencia | Plataforma |
|---|---|---|---|---|---|
| Este modelo (LifeMate-PhoWhisper-large MLX 8 bits) | 1,64 GB | 16,16 | 21,30 | BSD-3-Clause | Apple Silicon (MLX) |
| LifeMate-PhoWhisper-large 16 bits (MLX) | 3,08 GB | 16,11 | 21,48 | BSD-3-Clause | Apple Silicon (MLX) |
| LifeMate-PhoWhisper-large original (PyTorch) | no disponible | 16,22 | 20,22 | BSD-3-Clause | PyTorch |
| PhoWhisper-large MLX 8 bits | no disponible | ~9,2 | ~8,2 | BSD-3-Clause | Apple Silicon (MLX) |

## Limitaciones y advertencias

- El modelo original fue ajustado para comandos de voz (Zalo AI Challenge 2026); en habla general comete muchos mas errores que PhoWhisper-large 8-bit (WER 16,2 % frente a 9,2 % en FLEURS; 21,3 % frente a 8,2 % en Common Voice). Para transcripcion general de vietnamita se recomienda usar PhoWhisper-large.
- No se ha evaluado con audios largos, ruidosos, con hablantes solapados ni con audio telefonico.
- La conversion es comunitaria (Tiendat88), no esta afiliada a InterstellaB ni al equipo original.
- Las diferencias de formato numerico (digeros frente a cifras) cuentan como errores en la evaluacion; el WER publicado no refleja normalizacion de numeros.
- Solo soporta vietnamita; no se documenta comportamiento multilinguingue.
- Riesgo de alucinacion y sesgos: no se reportan analisis especificos en la informacion disponible.
- Licencia BSD-3-Clause, permisiva para uso comercial; deben mantenerse los avisos de copyright y la clausula de no endoso.
- La cuantizacion 8-bit mantiene el WER dentro del intervalo de confianza respecto a 16 bits; la variante 4-bit, no publicada, degrada notablemente FLEURS.

## Enlaces

- Hugging Face: https://huggingface.co/Tiendat88/LifeMate-PhoWhisper-large-mlx-8bit
- Modelo base: https://huggingface.co/InterstellaB/LifeMate-PhoWhisper-large
- PhoWhisper-large MLX 8 bits (recomendado para transcripcion general): https://huggingface.co/Tiendat88/PhoWhisper-large-mlx-8bit
- Libreria mlx-whisper: https://pypi.org/project/mlx-whisper/
