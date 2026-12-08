# pupa-880/whisper-large-v3-turbo-ascend310b1

## Resumen
Whisper-large-v3-turbo-ascend310b1 es un paquete de inferencia precompilado del modelo de reconocimiento automatico del habla (ASR) Whisper-large-v3-turbo de OpenAI, adaptado por el usuario pupa-880 para ejecutarse sobre el acelerador Huawei Ascend 310B1 (placa Orange Pi AI Pro) con el toolkit CANN 8.5.0. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribucion de artefactos: el encoder y el decoder de Whisper compilados al formato `.om` propietario de Ascend, junto con los pesos y el tokenizador en formato CTranslate2 para mantener la compatibilidad con la libreria faster-whisper.

El objetivo es permitir ASR multilingue de alta calidad en hardware de borde basado en NPU Ascend, un escenario donde normalmente no hay soporte directo para los kernels de PyTorch ni para los formatos habituales de pesos. El autor reporta una velocidad de 1,69x en tiempo real sobre el 310B1 con beam_size=1, usando encoder y decoder sobre NPU y una cache KV estatica.

La relevancia es acotada pero clara: cubre un nicho de despliegue en placas Ascend de bajo consumo donde las alternativas (CPU, GPU dedicada) no son viables por coste o disponibilidad. El repo ocupa 4,3 GB y esta publicado bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper-large-v3-turbo de OpenAI), compilado a formato `.om` para Ascend 310B1 |
| Parametros totales | no disponible en la informacion proporcionada (base: whisper-large-v3-turbo, ~809M segun el modelo original de OpenAI) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible; la compilacion usa `force_fp16` |
| Idiomas soportados | multilingual, chino (zh), japones (ja), ingles (en) |
| Licencia | MIT |
| Formato de pesos | `.om` (encoder y decoder para Ascend) + CTranslate2 (tokenizer/config/weights para faster-whisper) |

## Arquitectura y entrenamiento
El modelo subyacente es Whisper-large-v3-turbo de OpenAI, un transformer encoder-decoder orientado a ASR y traduccion de voz, con una ventana de audio de 30 segundos y entrenamiento multilingue a gran escala. Esta ficha no aporta detalles sobre el numero exacto de tokens de entrenamiento ni sobre la composicion del dataset; esos datos corresponden a la model card original de OpenAI, no a esta redistribucion.

La innovacion de este paquete es de despliegue, no de modelado: el autor compila el encoder y el decoder a binarios `.om` para `soc_version=Ascend310B1` con CANN 8.5.0, aplica `force_fp16` y desactiva la reutilizacion de memoria (`--disable_reuse_memory=1`). El decoder se descompone en varios artefactos (cross_kv, prefill_b1_s256, decoder_step_b1, decoder_step_b5, cache_reorder_b5) para gestionar una cache KV estatica y soportar lotes de tamano 1 y 5. Se incluye ademas un checkpoint CTranslate2 para compatibilidad con faster-whisper y para el fallback de marcas de tiempo a nivel de palabra en CPU.

## Capacidades
- Reconocimiento automatico del habla multilingue (zh, ja, en y otros idiomas cubiertos por Whisper-large-v3-turbo).
- Transcripcion con marcas de tiempo a nivel de palabra mediante el checkpoint CTranslate2 y faster-whisper.
- Decodificacion con beam search configurable (`beam_size=1` reportado como caso optimizado).
- Ejecucion de encoder y decoder sobre NPU Ascend 310B1 con cache KV estatica.
- Compatibilidad con el ecosistema faster-whisper a traves del adaptador Ascend del autor.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla del propio ASR.

## Casos de uso
- Transcripcion en dispositivos de borde: desplegar ASR multilingue en una Orange Pi AI Pro con NPU Ascend 310B1 sin GPU dedicada, usando los binarios `.om` precompilados.
- Subtitulado automatico de video en local: generar transcripciones con marcas de tiempo por palabra mediante el checkpoint CTranslate2 y faster-whisper, sin enviar audio a la nube.
- Asistentes de voz embebidos: integrar el modelo en un pipeline de captura de audio y transcripcion en tiempo real (1,69x en tiempo real reportado) para comandos o dictado.
- Actas y notas de reunion: procesar grabaciones de 30 s por ventana con el encoder en NPU y decodificar por lotes (b1 o b5) para reducir coste por minuto.
- Investigacion en hardware Ascend: usar el paquete como referencia reproducible (repo GitHub del autor) para portar otros modelos Whisper a chips Ascend.
- Filtrado y moderacion de audio en produccion: transcripcion local de llamadas o mensajes de voz para clasificacion posterior, manteniendo los datos en el dispositivo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de precision (WER, MMLU u otros) en la informacion disponible. El unico dato de rendimiento reportado por el autor es la velocidad de inferencia sobre Ascend 310B1: 1,69x en tiempo real con `beam_size=1`, encoder y decoder en NPU y cache KV estatica.

| Metrica | Valor reportado |
|---|---|
| Velocidad en Ascend 310B1 | 1,69x tiempo real (`beam_size=1`) |
| Precision (WER) | no disponible |
| Comparativa con otros modelos | no disponible |

## Requisitos de hardware
- NPU objetivo: Huawei Ascend 310B1 con CANN 8.5.0 (los binarios `.om` estan compilados para `soc_version=Ascend310B1`).
- Placa de referencia: Orange Pi AI Pro.
- Para otros chips Ascend es necesario recompilar con `compile_encoder.sh` y `compile_decoder.sh` del repositorio GitHub del autor.
- VRAM/RAM estimada: el repo completo ocupa 4,3 GB (encoder 1,2 GB, decoder 1,4 GB, CTranslate2 1,6 GB); se requiere espacio equivalente en el dispositivo.
- No cabe en GPU consumer convencionales por formato: los artefactos `.om` son especificos de Ascend; para GPU/CPU habria que usar el modelo base de OpenAI o el checkpoint CTranslate2.
- Opciones de despliegue: adaptador Ascend del autor sobre faster-whisper; fallback CPU con CTranslate2 para marcas de tiempo.
- Latencia/throughput: 1,69x tiempo real en 310B1 segun el autor; no se reportan mas cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-ascend310b1 | no disponible (~809M base) | ventana de 30 s | MIT | Hugging Face + GitHub del autor | Precompilado para Ascend 310B1 |
| openai/whisper-large-v3-turbo | ~809M | ventana de 30 s | MIT | Hugging Face (OpenAI) | Modelo base original, formato PyTorch/safetensors |
| faster-whisper (CTranslate2) | depende del modelo | ventana de 30 s | MIT | GitHub SYSTRAN | Runtime optimizado para CPU/GPU, no para NPU Ascend |
| whisper-large-v3 | ~1550M | ventana de 30 s | MIT | Hugging Face (OpenAI) | Mayor precision a costa de mas computo |

## Limitaciones y advertencias
- Es una redistribucion de artefactos, no un modelo entrenado por el autor; los sesgos y errores de Whisper-large-v3-turbo se heredan sin cambios.
- Riesgo de alucinacion tipico de Whisper en audio con ruido, silencios largos o dominios muy especificos (jerga, acentos marcados).
- Los binarios `.om` solo funcionan en Ascend 310B1 con CANN 8.5.0; en otro hardware hay que recompilar.
- La model card solo declara soporte explicito para zh, ja y en; el resto de idiomas de Whisper no se valida en esta distribucion.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion por terceros.
- La licencia MIT del paquete no exime de revisar las condiciones del modelo base de OpenAI y de las herramientas CANN/CTranslate2 empleadas.
- No se documentan pruebas de WER ni de robustez; validar antes de usar en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/pupa-880/whisper-large-v3-turbo-ascend310b1
- Repositorio GitHub del autor: https://github.com/pupa880/orangepi-ascend310b-asr/tree/main/whisper-large-v3-turbo
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
