# Xylolabs/distil-large-v3.5-QC

## Resumen

Xylolabs/distil-large-v3.5-QC es una versión cuantizada del modelo de reconocimiento automático del habla distil-whisper/distil-large-v3.5, publicada por Xylolabs. Consiste en binarios de contexto QNN compilados para la NPU Hexagon de Qualcomm, empaquetados con la librería onnxruntime, con cuantización W8A16 tanto en el codificador como en el decodificador. El objetivo es ejecutar la inferencia de Whisper destilado directamente sobre aceleradores Hexagon (HTP) en dispositivos con SoC de Qualcomm, en lugar de hacerlo sobre CPU o GPU genéricas.

El modelo mantiene la arquitectura del distil-whisper large-v3.5 (codificador de 32 capas y decodificador de 2 capas) pero reemplaza los pesos en punto flotante por binarios QNN específicos de la plataforma. La ficha del autor reporta una medición sobre QCS6490 DragonWing con un RTF de 0,211 para una ventana de log-mel de 30 segundos, lo que indica un procesado en tiempo real holgado en ese hardware concreto.

Su relevancia radica en que es una de las pocas distribuciones públicas que combinan un modelo ASR destilado de Whisper con soporte nativo de NPU Hexagon mediante onnxruntime-qnn. Está pensado para desarrolladores de dispositivos embebidos, IoT, laptops ARM con Snapdragon y aplicaciones de borde en las que el consumo energético y el coste de CPU importan. El repositorio es pequeño (1,3 GB), con apenas 59 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper destilado (transformer encoder-decoder): 32 capas en el codificador y 2 capas en el decodificador |
| Parametros totales | No disponible (el modelo base distil-large-v3.5 tiene 756 M; cifra no confirmada en la información del autor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio (ventana log-mel de entrada); contexto de texto equivalente al del modelo base, no disponible |
| Tipos de cuantizacion | W8A16 (pesos de 8 bits, activaciones de 16 bits) en codificador y decodificador, en binarios QNN |
| Idiomas soportados | Inglés (en); el modelo base distil-large-v3.5 cubre más idiomas, pero esta tarjeta solo declara inglés |
| Licencia | MIT |
| Formato de pesos | Binarios QNN (contexto compilado para Hexagon) ejecutados con onnxruntime-qnn; el repo es onnxruntime |

## Arquitectura y entrenamiento

Este repositorio no entrena un modelo nuevo: distribuye una cuantización del distil-whisper/distil-large-v3.5 (commit 728a7691f3ff) para la NPU Hexagon. La arquitectura subyacente es un ensamblaje encoder-decoder de tipo transformer, con 32 capas en el codificador y 2 capas en el decodificador, coherente con un modelo destilado de Whisper large-v3.5 de la familia distil-whisper.

La conversión aplica cuantización W8A16 a ambas partes del modelo y compila los grafos a binarios de contexto QNN específicos para HTP. El tamaño del binario es de 1.134,9 MB. Los detalles de entrenamiento, composición del dataset, número de tokens de audio vistos, uso de RLHF/DPO o técnicas como decodificación especulativa no están descritos en la información disponible y remiten al modelo base.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés sobre ventanas de audio de 30 segundos en formato log-mel.
- Inferencia puntual trail-to-text ejecutada en NPU Hexagon con el runtime onnxruntime-qnn.
- Ejecución local en dispositivos con capacidades QNN/HTP, sin necesidad de servidores remotos.
- Compatibilidad con el flujo de trabajo estándar de Whisper para tareas de transcripción simple (según el script de ejemplo incluido en la tarjeta).
- No dice soportar tool calling, function calling, razonamiento multi-paso, visión, audio multimodal, ni modo "thinking".

## Casos de uso

- Transcripción de voz en dispositivos de borde con SoC Snapdragon o similar: el modelo se ejecuta en la NPU Hexagon, liberando la CPU del dispositivo y consumiendo menos energía que una inferencia CPU equivalente. Es adecuado porque los binarios QNN están precompilados para HTP v68 o superior y requieren onnxruntime-qnn.
- Aplicaciones de accesibilidad en tiempo real en hardware móvil: subtitulado de conversaciones o contenido de audio local con latencia razonable; según el benchmark del autor, el RTF de 0,211 en QCS6490 deja margen sobrado para transcripción continua.
- Asistentes de voz en laptops ARM con NPU (por ejemplo, plataformas Snapdragon): transcripción de dictado o procesamiento de audio para comandos de voz offline, sin enviar audio a la nube.
- Procesamiento por lotes en el borde: clasificación y archivado de grabaciones de 30 segundos con etiquetado de texto, aprovechando el throughput del decodificador (31,62 tokens/s con AR=1 en QCS6490).
- Integración en pipelines de datos mediante onnxruntime: carga con `onnxruntime` y `onnxruntime-qnn`, disponible para entornos Python; útil para equipos que quieran integrar ASR local en flujos de procesamiento automático.
- Investigación sobre cuantización para NPU: este repo sirve como referencia para medir el impacto de W8A16 en un encoder-decoder ASR sobre Hexagon, comparando con el modelo base en CPU/GPU.
- Aplicaciones en vehículos o dispositivos industriales con limitación de conectividad: transcripción offline de audio en inglés en hardware con NPU compatibles con QNN.

## Benchmarks y rendimiento

Los resultados publicados por el autor sobre QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, ventana log-mel de 30 s):

| Hardware | Precision | Binary | Encoder (30 s) | Decoder (`AR=1`, tokens/s) | 30 s RTF | RSS / Temp |
|---|---|---:|---:|---:|---:|---|
| QCS6490 DragonWing | W8A16 | 1.134,9 MB | 5.275 ms | 31,62 | 0,211 | 171 MB / 48,5 °C |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar de texto, que además no aplican a una tarea ASR.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon (HTP v68 o compatible, según el benchmark sobre QCS6490 DragonWing con HTP v68).
- El modelo se ejecuta en la NPU Hexagon, no en GPU; no aplican estimaciones de VRAM para A100, H100 o RTX 4090. El runtime es onnxruntime-qnn.
- En el benchmark del autor, el uso de memoria residente es de 171 MB y la temperatura alcanzada es de 48,5 °C en QCS6490.
- No se indica una versión mínima de HTP para otros SoC, ni si es posible ejecutarlo sobre CPU (al no haber binarios estándar ONNX descritos).
- Opciones de despliegue: onnxruntime con onnxruntime-qnn y el script `run_whisper_qc.py` incluido en el repo. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un ASR empaquetado para NPU).
- Latencia y throughput declarados: codificador de 5.275 ms para 30 s de audio, 31,62 tokens/s en decodificador con AR=1 y RTF de 0,211.

## Comparativa con modelos similares

| Modelo | Tipo / Arquitectura | Tamaño | Soporte NPU | Benchmark RTF | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/distil-large-v3.5-QC | Whisper destilado, encoder 32 capas / decoder 2 capas, W8A16 QNN | 1.134,9 MB (binario QNN) | Hexagon HTP v68 (QNN) | 0,211 en QCS6490 (30 s) | MIT | Hugging Face (59 descargas) |
| distil-whisper/distil-large-v3.5 (base) | Whisper destilado | No disponible en la información | No (se distribuye para PyTorch/ONNX genérico) | No aplicable | MIT | Hugging Face |
| whisper-large-v3.5 (original) | Whisper | ~1.550 M | No disponible para QNN por defecto | No disponible | MIT | Hugging Face |

La comparativa se limita al modelo base y a la variante grande de Whisper; los datos de RTF y disponibilidad para NPU corresponden únicamente al repositorio QC, y no se dispone de comparaciones equivalentes para los modelos base en QCS6490.

## Limitaciones y advertencias

- El modelo solo declara inglés. Aunque el base distil-large-v3.5 cubre más idiomas, esta tarjeta no garantiza salida multilingüe.
- Al ser un modelo destilado de Whisper, la precisión puede degradarse en comparación con el modelo grande original en audio ruidoso, acentos marcados o vocabulario técnico.
- La cuantización W8A16 introduce una pérdida de calidad no cuantificada en la tarjeta; no se publican WER del binario QNN frente al modelo base.
- Los binarios QNN son específicos de la plataforma Hexagon HTP v68. No hay garantía de que funcionen en otros SoC o versiones de HTP, y no se describe compatibilidad con CPU.
- La licencia es MIT, lo que permite uso comercial, siempre respetando los términos de los modelos base y del runtime QNN/onnxruntime.
- Es un proyecto comunitario sin afiliación con Qualcomm (el propio autor lo declara en la tarjeta); no hay respaldo oficial de Qualcomm.
- Los datos de rendimiento provienen de una única medición en QCS6490 DragonWing; no hay benchmarks independientes que validen el número.
- Repositorio con muy poca tracción (59 descargas, 0 likes): el soporte de la comunidad y de los mantenedores puede ser limitado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/distil-large-v3.5-QC
- Guía de uso en Model Zoo: https://modelzoo.xylolabs.com/m/distil-large-v3.5-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Modelo base distil-whisper/distil-large-v3.5: https://huggingface.co/distil-whisper/distil-large-v3.5/tree/728a7691f3ff1d3d971528d3203a6e9559165d41
- Repositorio con assets y referencia de tensix-bfp-gptq: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
