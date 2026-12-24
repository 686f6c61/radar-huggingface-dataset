# qualcomm/Wav2Vec2-Conformer-Large-960h

## Resumen

Wav2Vec2-Conformer-Large-960h es un modelo de reconocimiento automático del habla (ASR) en inglés, originalmente desarrollado por Meta (Facebook) y redistribuido por Qualcomm en una versión optimizada para dispositivos con chips Snapdragon y Dragonwing. El modelo toma audio crudo a 16 kHz y produce transcripciones de texto mediante decodificación CTC greedy, sin necesidad de un módulo de lenguaje externo.

Arquitecturalmente se trata de un encoder Conformer con atención de posición relativa (24 capas, dimensión oculta de 1024 y 16 cabezas de atención) seguido de una cabeza CTC. Fue entrenado sobre las 960 horas de LibriSpeech, lo que lo convierte en una referencia consolidada para ASR en inglés en entornos de investigación.

La relevancia de este repositorio concreto radica en que Qualcomm distribuye artefactos pre-exportados y precompilados (QNN ONNX y context binaries en precisión w8a16) para más de una decena de chipsets, lo que permite ejecutar el modelo en movilidad y en PC con NPU de forma directa mediante Qualcomm AI Hub Workbench, sin pasar por el proceso de exportación manual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder) + cabeza CTC con atención de posición relativa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de entrada de audio a 16 kHz; longitud máxima exacta no indicada) |
| Tipos de cuantizacion | w8a16 (precompilados QNN); exportación personalizable mediante ai-hub-models |
| Idiomas soportados | inglés (fine-tuned sobre LibriSpeech 960h) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (librería `pytorch`), artefactos PRECOMPILED_QNN_ONNX y QNN_CONTEXT_BINARY |

## Arquitectura y entrenamiento

El modelo es un Wav2Vec2-Conformer: un encoder de tipo Conformer que combina bloques de atención multi-cabeza con módulos convolucionales, y que sustituye la codificación posicional absoluta por atención de posición relativa. La configuración concreta tiene 24 capas, dimensión oculta de 1024 y 16 cabezas de atención. La salida se decodifica con una cabeza CTC y decodificación greedy, sin LM externo en el pipeline descrito.

El modelo base corresponde a `facebook/wav2vec2-conformer-rel-pos-large-960h-ft`, fine-tuned sobre las 960 horas del corpus LibriSpeech (inglés). La información disponible no detalla el número de tokens de audio ni composición adicional del dataset, ni si se aplicó RLHF o DPO (no procede en un modelo ASR con decodificación CTC si no se indica lo contrario). La innovación principal del repositorio de Qualcomm no está en el entrenamiento, sino en el pipeline de compilación y optimización para NPU Hexagon: precompilación con QAIRT 2.51 y ONNX Runtime 1.30.0 en precisión w8a16 para chipsets específicos.

## Capacidades

- Reconocimiento automático del habla en inglés sobre audio crudo a 16 kHz.
- Decodificación CTC greedy que produce texto directamente, sin LM adicional.
- Inferencia en tiempo real orientada a dispositivos móviles y edge (tag `real_time`).
- Ejecución optimizada en NPU de chipsets Qualcomm Snapdragon y Dragonwing (tag `android`).
- Compatible con exportación personalizada mediante la librería `ai-hub-models` de Qualcomm.
- No incluye capacidades de visión, tool calling, agentes, razonamiento multi-paso ni multilingüismo más allá del inglés.

## Casos de uso

- Dictado y notas de voz en aplicaciones Android: el modelo acepta audio a 16 kHz y devuelve texto con CTC greedy, con artefactos w8a16 precompilados para Snapdragon 7 Gen 4, 8 Elite y 8 Elite Gen 5/6, lo que reduce la dependencia de la nube en dispositivos móviles.
- Subtitulado o transcripción offline en PC con NPU (Snapdragon X Elite, X2 Elite, X Plus 8-Core): al disponer de context binaries QNN, se puede integrar en aplicaciones de escritorio sin GPU dedicada.
- Transcripción de reuniones y llamadas en edge: la inferencia en NPU libera CPU y GPU y reduce el consumo energético en dispositivos portátiles.
- Asistentes por voz en dispositivos industriales o IoT con Dragonwing IQ-8275, IQ-9075 o QCS8550: los precompilados permiten desplegar ASR local sin conectividad.
- Pipelines de accesibilidad en sistemas embebidos: generación de texto a partir de audio en tiempo real para personas con discapacidad auditiva, con la ventaja de que el modelo es Apache 2.0 y permiten uso comercial.
- Benchmarking de NPU y validación de toolchains: al incluir versiones específicas por chipset (QAIRT 2.51, ONNX Runtime 1.30.0), sirve para comparar latencia y consumo entre SoCs en Qualcomm AI Hub Workbench.
- Prototipado rápido de ASR en investigación: el modelo base en PyTorch (vía `facebook/wav2vec2-conformer-rel-pos-large-960h-ft`) se usa para experimentos de fine-tuning en inglés con una base ampliamente validada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card menciona una sección de "performance summary" por dispositivo, pero los datos concretos de latencia o throughput por chipset no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explícita. El tamaño del modelo (Conformer Large, 24 capas, 1024 ocultos) implica un número de parámetros en el orden de cientos de millones, pero el dato exacto no aparece en la información.
- GPUs recomendadas: el repositorio está optimizado para NPU Hexagon de chipsets Qualcomm (Snapdragon 8 Elite, 8 Elite Gen 5/6, 8 Elite Extreme Gen 6, 7 Gen 4, X Elite, X2 Elite, X Plus 8-Core; Dragonwing IQ-8275, IQ-9075, QCS8550, Q-6690). Para uso en GPU convencional, solo se indica la disponibilidad de pesos PyTorch, sin recomendaciones específicas.
- Cabe en consumer GPU: no hay recomendaciones específicas en la información; el modelo base en PyTorch puede ejecutarse en GPU de consumo, pero se desconoce la VRAM necesaria exacta.
- Opciones de despliegue: Qualcomm AI Hub Workbench / `ai-hub-models` (v0.70.0), artefactos PRECOMPILED_QNN_ONNX y QNN_CONTEXT_BINARY con QAIRT 2.51 y ONNX Runtime 1.30.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a ASR).
- Latencia y throughput: no disponibles; la model card remite a una tabla de rendimiento por dispositivo que no se incluye en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto audio | Entrenamiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| qualcomm/Wav2Vec2-Conformer-Large-960h | Conformer + CTC | no disponible | audio 16 kHz | LibriSpeech 960h (inglés) | Apache 2.0 | Repositorio HF con precompilados QNN por chipset |
| facebook/wav2vec2-conformer-rel-pos-large-960h-ft | Conformer + CTC | no disponible | audio 16 kHz | LibriSpeech 960h (inglés) | Apache 2.0 (según repo original) | HF, pesos PyTorch |
| whisper-large-v3 (referencia habitual de ASR multilingüe) | Encoder-decoder transformer | no disponible en la información | ventana de 30 s | corpus multilingüe | Apache 2.0 (según el proyecto) | HF y múltiples runtimes |
| Wav2Vec2-Large-960h (no Conformer) | Transformer + CTC | no disponible | audio 16 kHz | LibriSpeech 960h (inglés) | Apache 2.0 (según repo original) | HF |

Los datos concretos de parámetros, contexto y benchmarks de los modelos comparados no están disponibles en la información proporcionada; la tabla recoge únicamente características estructurales y de licencia verificables a partir de los nombres y tags.

## Limitaciones y advertencias

- Solo inglés: el modelo está fine-tuned únicamente sobre LibriSpeech (inglés). No es adecuado para otros idiomas sin reentrenamiento.
- Riesgo de alucinación y errores CTC: la decodificación greedy sin LM externo puede producir transcripciones incoherentes en audio ruidoso o con acentos no presentes en el corpus de entrenamiento.
- Sesgos de dominio: LibriSpeech es audio de lectura en inglés; el rendimiento en conversación espontánea, jerga o audio telefónico puede degradarse.
- Dependencia de hardware: los artefactos precompilados QNN solo funcionan en chipsets Qualcomm enumerados y requieren las versiones de QAIRT y ONNX Runtime indicadas; en других plataformas hay que usar los pesos PyTorch o re-exportar.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original de Meta si se redistribuye.
- La información no especifica requisitos de memoria, latencia ni parámetros exactos, lo que limita la planificación de capacidad de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; la naturaleza "precompilada por chipset" implica artefactos grandes y específicos por dispositivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qualcomm/Wav2Vec2-Conformer-Large-960h
- Repositorio base: https://huggingface.co/facebook/wav2vec2-conformer-rel-pos-large-960h-ft
- Librería Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/wav2vec2_conformer
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Paper de referencia (arXiv 2006.11477): https://arxiv.org/abs/2006.11477
- Qualcomm: https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
