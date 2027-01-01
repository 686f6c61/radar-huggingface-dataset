# Xylolabs/whisper-large-v3-QC

## Resumen

whisper-large-v3-QC es una redistribución cuantizada de openai/whisper-large-v3 empaquetada como binarios de contexto QNN para la NPU Hexagon de Qualcomm. La publica Xylolabs como proyecto comunitario independiente, con licencia Apache-2.0 heredada del modelo base. El problema que resuelve es ejecutar el reconocimiento automático de voz de Whisper large-v3 directamente sobre el acelerador NPU Hexagon de SoCs Qualcomm, sin depender de GPU ni de CPU para la mayor parte del cómputo.

El repositorio ocupa 2,1 GB e incluye un encoder de 32 capas dividido en 2 shards (1,15 GB) y un decoder autorregresivo de 32 capas (814,9 MB), ambos en precisión W8A16 (pesos en 8 bits, activaciones en 16 bits) y pensados para ventanas de audio de 30 s con 128 características mel. Se distribuye como ONNX para el backend onnxruntime-qnn, con un script de ejecución (`run_whisper_qc.py`) y dependencias de ejecución como `onnxruntime-qnn`, `numpy` y `fastrpc` en el dispositivo.

Es relevante ahora porque permite desplegar ASR de gran calidad (paridad prácticamente exacta frente a FP32 según el autor) en dispositivos embebidos con NPU Hexagon, como el QCS6490 DragonWing, a un coste de latencia medido y con una integración reproducible mediante un script de arranque rápido. El soporte idiomático declarado se centra en inglés, coreano, chino y japonés, además de la etiqueta multilingüe genérica del modelo base, aunque no se detalla la cobertura completa de idiomas en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de Whisper (32 capas encoder, 32 capas decoder autorregresivo) compilado a binarios QNN para NPU Hexagon |
| Parámetros totales | No disponible (el repo ocupa 2,1 GB; el modelo base whisper-large-v3 es de ~1,55 B, dato no explicitado en la ficha) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s con 128 características mel (contexto de audio fijo de Whisper); longitud de contexto textual no disponible |
| Tipos de cuantización | W8A16 (pesos 8 bits, activaciones 16 bits) en encoder y decoder |
| Idiomas soportados | Inglés, coreano, chino, japonés y etiqueta multilingüe (cobertura completa no detallada) |
| Licencia | Apache-2.0 (heredada de openai/whisper-large-v3) |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime QNN (`.onnx`/context binaries), con script `run_whisper_qc.py` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper large-v3: un encoder de 32 capas que procesa espectrogramas mel de 128 bandas sobre ventanas de 30 s, y un decoder autorregresivo de 32 capas que genera transcripciones y tokens especiales. En esta redistribución, el encoder se divide en 2 shards (1,15 GB en total) y el decoder se ejecuta en modo faseado (`AR=1`), con ambos componentes en formato QNN compilado para la NPU Hexagon (`HTP v68` en la placa donde se midió).

La información disponible no detalla el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO), ya que se trata de una cuantización post-entrenamiento de openai/whisper-large-v3 fijada al commit `06f233fe06e7`. La innovación destacable es el empaquetado para NPU: pesos en W8A16, ejecución por fases del decoder autorregresivo, y un script que asigna a cada fichero de pesos su propio proceso en la NPU (cambio del 2026-12-29 orientado a evitar cuelgues de la placa si la NPU rechaza un peso).

## Capacidades

- Reconocimiento automático de voz (ASR) sobre audio de hasta 30 s por ventana, con 128 características mel.
- Transcripción en inglés, coreano, chino y japonés declarados explícitamente; etiqueta multilingüe heredada del modelo base.
- Segmentación y decodificación autorregresiva con tokens especiales de Whisper (idioma, tareas de transcripción/traducción, marcas de tiempo).
- Ejecución acelerada en NPU Hexagon de Qualcomm mediante ONNX Runtime QNN.
- Paridad declarada frente a FP32: coincidencia carácter a carácter en el encoder y 0,00 % de diferencia de WER en el decoder (medido en QCS6490 DragonWing).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR estándar de Whisper.

## Casos de uso

- Transcripción en dispositivos embebidos con NPU Hexagon: integración en placas QCS6490 u otros SoCs Qualcomm para transcribir audio local sin GPU ni nube, aprovechando los binarios QNN y el script de ejecución incluido.
- Subtitulado automático en tiempo casi real en inglés, coreano, chino y japonés: procesado de ventanas de 30 s con marcas de tiempo generadas por el decoder de Whisper; adecuado para aplicaciones de accesibilidad o edición de vídeo en local.
- Asistentes de voz en kioscos y terminales industriales: transcripción de comandos de voz en el propio dispositivo, reduciendo la latencia de red y manteniendo el audio en local por privacidad.
- Actas y notas de reuniones en IoT o dispositivos de sala: captura y transcripción de audio por bloques de 30 s, con la ventaja de que el modelo cabe en el almacenamiento del dispositivo (repo de 2,1 GB) y se ejecuta en NPU.
- Sistemas de atención telefónica o call centers en el borde: transcripción previa al envío de texto a un servicio de análisis, usando el modelo como filtro local y reduciendo el ancho de banda.
- Investigación en cuantización para NPU: comparación de W8A16 frente a FP32 con las métricas de paridad publicadas (coincidencia carácter a carácter y 0,00 % de diferencia de WER) como base reproducible para estudios de compresión.
- Prototipado con agentes de código: el prompt de arranque rápido del autor permite que un agente descargue el repo y ejecute `run_whisper_qc.py` para validar el pipeline en un dispositivo Qualcomm.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precisión | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder (30 s, 2 shards) | QCS6490 DragonWing | W8A16 | 1,15 GB | 5696,4 ms | Coincidencia carácter a carácter frente a FP32 |
| Decoder (32L, AR=1) | QCS6490 DragonWing | W8A16 | 814,9 MB | 3,74 tokens por segundo (EN, KO) | 0,00 % de diferencia de WER frente a FP32 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WER absoluto en datasets) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon de Qualcomm (medido en QCS6490 DragonWing con HTP v68). No es un modelo para GPU convencional en su formato QNN.
- VRAM/almacenamiento: los pesos suman aproximadamente 1,96 GB (1,15 GB encoder + 814,9 MB decoder) en disco; el uso de memoria en la NPU no está desglosado en la información disponible.
- GPU recomendadas: no aplica para el formato QNN entregado.
- ¿Cabe en GPU de consumo? No en el formato publicado; no se ofrecen variantes GGUF ni safetensors en esta ficha.
- Despliegue: ONNX Runtime con backend QNN (`onnxruntime-qnn`), script `run_whisper_qc.py` y, en la placa, `fastrpc` 1.0.7 y `fastrpc-dev`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: encoder ~5,7 s por ventana de 30 s en QCS6490 DragonWing; decoder 3,74 tokens/s en inglés y coreano.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/whisper-large-v3-QC | No disponible (repo 2,1 GB; base ~1,55 B) | Audio 30 s | ONNX Runtime QNN | Apache-2.0 | Hugging Face (116 descargas) |
| openai/whisper-large-v3 | ~1,55 B (modelo base) | Audio 30 s | safetensors | Apache-2.0 | Hugging Face (modelo de referencia) |
| Alternativas cuantizadas de Whisper para CPU/GPU (p. ej. variantes GGUF) | No disponible | Audio 30 s | GGUF | Apache-2.0 | No disponible en la información proporcionada |

No se han encontrado en la información disponible comparativas de rendimiento frente a otras cuantizaciones de Whisper en NPU o en GPU.

## Limitaciones y advertencias

- Es un proyecto comunitario independiente y no está afiliado, respaldado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Los binarios QNN están compilados para NPU Hexagon (HTP v68 en las mediciones); no son portables a GPU convencional ni a hardware no Qualcomm en su formato actual.
- La ventana de audio está fijada en 30 s por segmento; audios más largos requieren segmentación externa.
- El idioma explícitamente declarado es limitado (inglés, coreano, chino, japonés); el resto de idiomas multilingües no está validado en la información disponible.
- El autor advierte que si la NPU rechaza un fichero de pesos, la versión actual del script termina con error; versiones anteriores podían colgar la placa. Usar la versión del 2026-12-29.
- Dependencias específicas de versión: `fastrpc` 1.0.7 y `fastrpc-dev` en la placa; `tokenizers<1`.
- Riesgo de alucinación inherente a Whisper en audio con ruido o silencios largos; no se aportan métricas de WER absolutas en datasets públicos para esta cuantización.
- No se detallan procesos de entrenamiento ni sesgos del modelo base; las limitaciones de sesgo son las heredadas de openai/whisper-large-v3.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar `NOTICE` por las marcas y avisos heredados del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/whisper-large-v3-QC
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/whisper-large-v3-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq (recursos gráficos y relacionados): https://github.com/XylolabsInc/tensix-bfp-gptq
