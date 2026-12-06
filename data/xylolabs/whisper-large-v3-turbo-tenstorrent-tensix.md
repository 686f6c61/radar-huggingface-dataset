# Xylolabs/whisper-large-v3-turbo-Tenstorrent-Tensix

## Resumen

whisper-large-v3-turbo-Tenstorrent-Tensix es una version cuantizada del modelo de reconocimiento automatico del habla openai/whisper-large-v3-turbo, publicada por Xylolabs y optimizada para su ejecucion sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole). El modelo mantiene la arquitectura transformer encoder-decoder original de Whisper, pero sustituye las proyecciones lineales mas costosas por matrices almacenadas en formatos de coma flotante por bloques (block floating point, BFP) propios del hardware Tensix: bfloat4_b y bfloat8_b.

El objetivo es permitir la transcripcion de audio en NPUs de Tenstorrent con un coste de memoria reducido (el repositorio ocupa 2,9 GB, frente a los aproximadamente 3,2 GB del modelo base en FP16) y sin necesidad de GPUs de NVIDIA. Se distribuye en dos carpetas independientes, `bfp4/` y `bfp8/`, con distintos niveles de cuantizacion, y se ejecuta mediante la herramienta tensix-runner del mismo autor.

La relevancia actual radica en que demuestra un flujo completo de cuantizacion post-entrenamiento (GPTQ) adaptado a un formato numerico no convencional (BFP) y a un backend de inferencia especifico (tt-metal/ttnn), validado con comprobaciones de capa sobre simulacion Blackhole. Es un artefacto muy especializado: no esta pensado para uso general en GPU, sino para despliegues sobre hardware Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | no disponible (modelo base: aproximadamente 809 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de audio de 30 segundos (caracteristica de Whisper) |
| Tipos de cuantizacion | bfloat4_b y bfloat8_b (block floating point), resto en bf16 |
| Idiomas soportados | no disponible (deteccion automatica por ventana de 30 s; el modelo base soporta multilingue) |
| Licencia | MIT |
| Formato de pesos | safetensors (carpetas `bfp4/` y `bfp8/`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper large-v3-turbo: un transformer encoder-decoder con atencion completa, entrenado originalmente por OpenAI para transcripcion y traduccion de voz. Este repositorio no reentrena el modelo; aplica cuantizacion post-entrenamiento sobre los pesos del modelo base almacenado en FP16.

La cuantizacion se realiza con GPTQ para la carpeta `bfp4/`. En `bfp4/` se cuantizan a bfloat4_b las proyecciones feed-forward del encoder, mientras que la autoatencion del encoder, la autoatencion, la atencion cruzada y las proyecciones feed-forward del decoder se cuantizan a bfloat8_b; el LM head y el resto de tensores permanecen en bf16. En `bfp8/` todas las proyecciones de atencion y feed-forward (encoder y decoder) se cuantizan a bfloat8_b, y el LM head y el resto quedan en bf16. Las matrices cuantizadas se almacenan como valores bf16 sobre su rejilla BFP4 o BFP8, y el resto de tensores se convierten de FP16 a bf16. La calibracion GPTQ de `bfp4/` utilizo 17 clips del split dev de FLEURS (CC BY 4.0) procedentes de la demo Whisper de tt-metal, fijados por SHA-256 en `quant4.json`.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) sobre audio de entrada en ventanas de 30 segundos.
- Deteccion automatica del idioma por ventana si no se especifica `--language`.
- Transcripcion multilingue heredada del modelo base (idiomas concretos no detallados en la informacion disponible).
- Ejecucion sobre NPUs Tenstorrent Tensix mediante tensix-runner y el stack tt-metal/ttnn.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion por lotes en infraestructura Tenstorrent: procesar ficheros WAV con `tensix-runner transcribe` sobre Blackhole, aprovechando el formato BFP4 para reducir el ancho de banda de memoria en el acelerador.
- Subtitulado multilingue: usar la deteccion automatica de idioma por ventana de 30 segundos para generar subtitulos en entornos donde no se conoce el idioma de antemano.
- Despliegue en entornos sin GPU NVIDIA: al estar orientado a NPUs Tensix, permite transcripcion en hardware alternativo dentro de un centro de datos con tarjetas Tenstorrent.
- Prototipado de pipelines ASR sobre tt-metal: servir como referencia para validar la integracion de modelos Whisper en el stack ttnn/tt-forge antes de escalar a produccion.
- Evaluacion de cuantizacion BFP: comparar las salidas de `bfp4/` y `bfp8/` frente al modelo base en FP16 para medir el impacto de la cuantizacion en la calidad de transcripcion.
- Investigacion en eficiencia numerica: estudiar el comportamiento de GPTQ aplicado a formatos block floating point en una tarea de secuencia a secuencia con atencion cruzada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta validaciones de fidelidad numerica: en `bfp4/`, las capas 0, 15 y 31 del encoder y las capas 0, 1 y 3 del decoder se compararon con el modelo base en CPU sobre Blackhole simulado (ttsim v1.16.0), con un PCC minimo de 0,999901. En `bfp8/` solo se realizo la comprobacion de rejilla. No hay datos de WER, latencia ni throughput.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Blackhole (Tensix). La validacion se hizo sobre Blackhole simulado con ttsim v1.16.0, no sobre silicio real.
- Tamano del repositorio: 2,9 GB; cada carpeta (`bfp4/`, `bfp8/`) ocupa 1547,37 MiB.
- No esta pensado para GPU convencional: requiere el backend tt-metal/ttnn y la herramienta tensix-runner.
- Host: se documentan comprobaciones de rejilla en CPU x86_64; la transcripcion se lanza con `tensix-runner transcribe`.
- Despliegue: descarga con `hf download` incluyendo la carpeta deseada y ejecucion con tensix-runner. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- VRAM, latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/whisper-large-v3-turbo-Tenstorrent-Tensix | aprox. 809 M (base) | ventanas de 30 s | safetensors BFP4/BFP8 | MIT | Tenstorrent Tensix |
| openai/whisper-large-v3-turbo | aprox. 809 M | ventanas de 30 s | safetensors FP16 | MIT | GPU/CPU |
| openai/whisper-large-v3 | aprox. 1550 M | ventanas de 30 s | safetensors FP16 | MIT | GPU/CPU |

La comparativa se limita a la familia Whisper porque no se dispone de datos de rendimiento de este artefacto frente a otras alternativas cuantizadas.

## Limitaciones y advertencias

- Es un artefacto de cuantizacion especifico para hardware Tenstorrent; no es utilizable directamente en GPU o CPU sin el stack tt-metal/ttnn y tensix-runner.
- La validacion de capas de `bfp4/` se realizo sobre Blackhole simulado (ttsim), no sobre silicio real; el comportamiento en produccion puede diferir.
- `bfp8/` solo paso la comprobacion de rejilla, sin verificacion de capas frente al modelo base.
- No se han publicado metricas de calidad (WER) ni de rendimiento; el impacto de la cuantizacion BFP4 en la precision de transcripcion no esta cuantificado.
- El modelo base Whisper puede alucinar texto en silencios o audio ruidoso; la cuantizacion puede agravar este comportamiento.
- Sesgos: heredados del modelo base; no se documentan analisis especificos.
- Licencia MIT, igual que el modelo base, sin restricciones adicionales conocidas para uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-large-v3-turbo-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Codigo de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq/tree/7c3ff1b
- Runner de inferencia (tensix-runner): https://github.com/XylolabsInc/tensix-runner
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
