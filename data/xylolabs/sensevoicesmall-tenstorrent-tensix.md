# Xylolabs/SenseVoiceSmall-Tenstorrent-Tensix

## Resumen

SenseVoiceSmall-Tenstorrent-Tensix es una exportación de pesos del modelo de reconocimiento automático del habla SenseVoiceSmall (de FunAudioLLM, Alibaba Group), preparada por Xylolabs para su ejecución en NPUs Tenstorrent Tensix (Wormhole y Blackhole). No es un modelo nuevo: se trata de un repositorio de componentes de proyección y cabeza CTC alternativos, cuantizados en formatos BFP4, BFP8 y BF16, pensados para integrarse en el stack de inferencia de Tenstorrent.

El modelo base es un encoder de reconocimiento de voz con arquitectura SAN-M (Self-Attention with Memory) y cabeza CTC, con 70 capas en la variante BFP8. El repositorio se organiza en dos carpetas: `encoder-bfp4-bfp8-bf16/` (1,37 GB, 280 proyecciones BFP4, 281 operandos BFP8 y 281 alternativas BF16) y `encoder-bfp8/` (0,52 GB, 70 capas SAN-M y cabeza CTC). El tamaño total del repo es de 1,9 GB.

Es relevante para desarrolladores que quieran desplegar ASR sobre hardware Tenstorrent sin depender de GPUs NVIDIA, aunque requiere integración manual de arquitectura, preprocesado y decodificación de tokens, ya que el repositorio solo contiene componentes de pesos y un loader.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAN-M (Self-Attention with Memory) con cabeza CTC; 70 capas |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4, BFP8, BF16 |
| Idiomas soportados | ko (coreano) |
| Licencia | funasr-model-license-1.1 (pesos); Apache 2.0 solo para el loader de Xylolabs |
| Formato de pesos | safetensors (componentes separados por carpeta) |

## Arquitectura y entrenamiento

El modelo base SenseVoiceSmall emplea una arquitectura SAN-M (Self-Attention with Memory) orientada a reconocimiento de voz, con una cabeza CTC para decodificación de transcripciones. Esta exportación no reentrena el modelo: redistribuye proyecciones del encoder y de la cabeza CTC en precisión reducida (BFP4, BFP8) junto con alternativas en BF16, adaptadas a los formatos numéricos que soportan las NPUs Tensix de Tenstorrent.

No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si el modelo base utilizó RLHF o DPO. La model card indica que se requiere integración de arquitectura, operandos compartidos compatibles, preprocesado y decodificación de tokens, y que para conservar el perfil BFP4 guardado debe usarse la cabeza CTC BFP8 incluida.

## Capacidades

- Reconocimiento automático del habla (ASR) en coreano, según el tag de idioma del repositorio.
- Decodificación CTC mediante la cabeza incluida en la carpeta `encoder-bfp8/`.
- Ejecución en NPUs Tenstorrent Tensix (Wormhole, Blackhole) con formatos BFP4/BFP8/BF16.
- Carga por componentes individuales mediante `load_components.py` y `iter_component`.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.
- No se documenta soporte multilingüe más allá del coreano en esta exportación.

## Casos de uso

- Transcripción de audio en coreano sobre hardware Tenstorrent: el modelo puede desplegarse en NPUs Wormhole o Blackhole para transcribir flujos de audio sin GPU NVIDIA, usando la carpeta `encoder-bfp8/` como punto de partida.
- Evaluación de cuantización BFP4/BFP8 en producción: útil para medir la degradación de precisión del encoder y la cabeza CTC al pasar de BF16 a BFP8 y BFP4 en un caso real de ASR.
- Integración en pipelines de inferencia edge con NPU: al reducir el peso a 1,9 GB totales y ofrecer variantes BFP4, encaja en dispositivos con memoria limitada que usen aceleradores Tensix.
- Benchmarking de ASR en coreano: permite comparar la calidad de transcripción del modelo base frente a las variantes cuantizadas en el mismo hardware.
- Investigación sobre formatos numéricos de bloques (BFP): el repositorio separa proyecciones y operandos por precisión, lo que facilita estudios de sensibilidad por capa.
- Prototipado de ASR con sherpa-onnx: la model card cita la exportación de sherpa-onnx como referencia para decodificación y preprocesado, reutilizable en pipelines propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio completo ocupa 1,9 GB; la carpeta `encoder-bfp8/` ocupa 0,52 GB y `encoder-bfp4-bfp8-bf16/` 1,37 GB. La memoria de inferencia real no está documentada.
- GPU recomendadas: no aplica; el destino son NPUs Tenstorrent Tensix (Wormhole, Blackhole). No se documenta ejecución en GPU NVIDIA o AMD.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga manual con PyTorch y safetensors mediante `load_components.py`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| SenseVoiceSmall-Tenstorrent-Tensix | no disponible | no disponible | ko | funasr-model-license-1.1 | Tenstorrent Tensix |
| FunAudioLLM/SenseVoiceSmall (base) | no disponible | no disponible | zh, en, ja, ko, yue | funasr-model-license-1.1 | GPU/CPU genéricos |
| csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17 | no disponible | no disponible | zh, en, ja, ko, yue | funasr-model-license-1.1 | ONNX Runtime |

No se dispone de datos de parámetros ni de rendimiento para completar una comparativa cuantitativa.

## Limitaciones y advertencias

- El repositorio contiene solo componentes de pesos y un loader; no es un modelo ejecutable de forma autónoma. Requiere integración de arquitectura, preprocesado y decodificación de tokens.
- El tag de idioma es únicamente `ko`; el modelo base soporta más idiomas, pero esta exportación no los declara.
- La licencia FunASR Model Open Source License Agreement v1.1 exige atribución de fuente y autor, retención del nombre del modelo y mantiene cláusulas de uso de referencia/aprendizaje, conducta comunitaria, terminación y revisión. Solo el loader de Xylolabs es Apache 2.0.
- Riesgo de alucinación en transcripciones no cuantificado: no hay benchmarks publicados para las variantes BFP4/BFP8.
- La cuantización BFP4 puede degradar la precisión respecto a BF16; la model card recomienda usar la cabeza CTC BFP8 para conservar el perfil BFP4.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Sin descargas ni likes registrados en el momento de la consulta; madurez y soporte de la comunidad no verificables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/SenseVoiceSmall-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Exportación sherpa-onnx: https://huggingface.co/csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17
- Repositorio de assets y loader: https://github.com/XylolabsInc/tensix-bfp-gptq
