# qualcomm/Wav2Vec2-Conformer-Large-960h

## Resumen

Wav2Vec2-Conformer-Large-960h es un modelo de reconocimiento automatico del habla (ASR) en ingles desarrollado originalmente por Meta (Facebook AI) y reempaquetado por Qualcomm para su despliegue optimizado en dispositivos con aceleradores Snapdragon y Dragonwing. El modelo parte del checkpoint `facebook/wav2vec2-conformer-rel-pos-large-960h-ft`, un encoder Conformer de 24 capas con atencion de posicion relativa (1024 dimensiones ocultas, 16 cabezas) y una cabeza CTC para decodificacion, afinado sobre las 960 horas de LibriSpeech.

El repositorio de Qualcomm no contiene los pesos en formato PyTorch convencional, sino artefactos precompilados en QNN ONNX listos para ejecutarse sobre el Qualcomm AI Engine Direct (QAIRT) en chipsets concretos: Snapdragon 8 Elite, 8 Gen 3, 8 Gen 1, Snapdragon X Elite, X2 Elite, X Plus 8-Core, Dragonwing IQ-8275, IQ-9075 y QCS8550. Se ofrecen variantes en precision float y cuantizadas w8a16 (pesos 8 bits, activaciones 16 bits).

Su relevancia actual reside en que permite ejecutar ASR de calidad LibriSpeech de forma local y de baja latencia en moviles, portatiles ARM y plataformas IoT, sin depender de la nube. La licencia Apache 2.0 facilita la integracion comercial, aunque el modelo solo transcribe ingles y su pipeline de exportacion esta ligado al ecosistema Qualcomm AI Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer encoder (24 capas, atencion de posicion relativa, 1024 dim oculta, 16 cabezas) + cabeza CTC |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz; ventana efectiva limitada por el encoder) |
| Tipos de cuantizacion | float y w8a16 (pesos 8 bits, activaciones 16 bits) en QNN ONNX |
| Idiomas soportados | ingles (entrenado y evaluado en LibriSpeech) |
| Licencia | Apache 2.0 |
| Formato de pesos | QNN ONNX precompilado para chipsets Qualcomm; exportable mediante Qualcomm AI Hub Models |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Conformer, que combina bloques de autoatencion con convoluciones y modulos feed-forward, lo que captura dependencias locales y globales del audio. La variante `rel-pos-large-960h-ft` utiliza atencion de posicion relativa en lugar de embeddings posicionales absolutos, lo que mejora la generalizacion a secuencias de distinta duracion. La entrada es audio crudo muestreado a 16 kHz y la salida se obtiene mediante decodificacion greedy CTC, sin necesidad de un modelo de lenguaje externo.

El entrenamiento original de Meta consistio en preentrenamiento autosupervisado sobre audio sin etiquetar seguido de fine-tuning supervisado sobre las 960 horas de LibriSpeech (aproximadamente 281 horas de train-clean-100, 5.5 de dev-clean y 2.6 de test-clean, ademas de las particiones clean y other de 360 y 500 horas). El reempaquetado de Qualcomm no reentrena el modelo: exporta el checkpoint a ONNX, lo compila con QAIRT y lo perfila en dispositivos reales mediante el Workbench de Qualcomm AI Hub. La innovacion practica es la compilacion AOT para el NPU Hexagon, que reduce el consumo energetico y la latencia frente a la inferencia en CPU.

## Capacidades

- Transcripcion de voz a texto en ingles a partir de audio PCM de 16 kHz.
- Decodificacion CTC greedy sin modelo de lenguaje, lo que simplifica el despliegue.
- Ejecucion en tiempo real sobre NPU Hexagon de chipsets Snapdragon y Dragonwing.
- Funcionamiento offline, sin conexion a servicios en la nube.
- Soporte de precision float y cuantizacion w8a16 para reducir huella de memoria.
- Integracion con el SDK Qualcomm AI Hub Workbench para compilar y perfilar en dispositivo.
- No soporta tool calling, function calling, agentes, vision ni audio multimodal.
- No dispone de modo thinking ni capacidades de razonamiento generativo.

## Casos de uso

- Subtitulado en directo en aplicaciones moviles: el modelo transcribe audio de microfono a 16 kHz en el propio dispositivo, eliminando la latencia de red y protegiendo la privacidad del usuario.
- Notas de voz transcritas en apps de productividad para Android: al ejecutarse sobre el NPU, el consumo de bateria es menor que con inferencia en CPU y permite transcripciones largas sin calentar el terminal.
- Asistentes de voz embebidos en vehiculos: la inferencia local en plataformas Dragonwing IQ-8275 o QCS8550 permite comandos y dictado sin cobertura movil.
- Transcripcion de reuniones en portatiles ARM con Snapdragon X Elite: el modelo puede procesar audio pregrabado por lotes con la variante float para maxima precision.
- Accesibilidad para personas con discapacidad auditiva: generacion de subtitulos en tiempo real en moviles Snapdragon 8 Gen 3 o superiores.
- Procesamiento de call centers en el borde: transcripcion previa a la subida a la nube para reducir ancho de banda y cumplir requisitos de residencia de datos.
- Kioscos y dispositivos IoT con Dragonwing IQ-9075: reconocimiento de comandos de voz en ingles sin dependencia de conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia una seccion de rendimiento por dispositivo en Qualcomm AI Hub, pero los valores numericos de WER, latencia o throughput no se incluyen en el extracto proporcionado.

## Requisitos de hardware

- VRAM/RAM: no disponible de forma explicita; el modelo grande (24 capas, 1024 dim) requiere varios cientos de MB en float y aproximadamente la mitad en w8a16, aunque la cifra exacta no se detalla.
- GPU/acceleradores recomendados: NPU Hexagon de Snapdragon 8 Elite, 8 Elite Gen 5, 8 Elite Gen 6, 8 Gen 3, 8 Gen 1, Snapdragon X Elite, X2 Elite, X Plus 8-Core, Dragonwing IQ-8275, IQ-9075 y QCS8550.
- Cabe en dispositivos moviles y portatiles consumer con los chipsets listados; no esta pensado para GPU de escritorio NVIDIA.
- Despliegue: QNN ONNX con QAIRT 2.50/2.51 y ONNX Runtime 1.30.0; exportacion personalizada mediante la libreria `qualcomm/ai-hub-models` (v0.68.0).
- Latencia y throughput: no disponibles en la informacion proporcionada; deben consultarse en el Workbench de Qualcomm AI Hub.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| Wav2Vec2-Conformer-Large-960h (Qualcomm) | no disponible (Conformer large) | audio 16 kHz | ingles | Apache 2.0 | QNN ONNX en Snapdragon/Dragonwing |
| facebook/wav2vec2-conformer-rel-pos-large-960h-ft | mismo backbone | audio 16 kHz | ingles | Apache 2.0 | PyTorch, CPU/GPU |
| Whisper large-v3 (OpenAI) | ~1.55B | audio 30 s por ventana | multilingue | MIT | PyTorch, CTranslate2, whisper.cpp |
| Wav2Vec2-Large-960h (Meta) | ~317M | audio 16 kHz | ingles | Apache 2.0 | PyTorch, ONNX |

Frente a Whisper, el modelo de Qualcomm es monolingue y no ofrece traduccion ni marcas de tiempo, pero su compilacion para NPU permite un consumo energetico menor en moviles. Frente al checkpoint original de Meta, la version de Qualcomm no cambia la precision matematica del modelo, solo el formato y la ruta de ejecucion.

## Limitaciones y advertencias

- Solo transcribe ingles; no soporta otros idiomas ni code-switching.
- Entrenado exclusivamente con LibriSpeech (audiolibros en ingles), por lo que puede degradarse con acentos no nativos, ruido de fondo o audio telefónico de banda estrecha.
- Sin modelo de lenguaje en la decodificacion CTC, la puntuacion y el formato del texto son limitados.
- Riesgo de alucinacion bajo: el CTC no genera texto libre, pero puede producir transcripciones incorrectas en segmentos de silencio o ruido.
- Los artefactos precompilados estan ligados a versiones concretas de QAIRT y ONNX Runtime y a chipsets especificos; no son portables a otras plataformas sin reexportacion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base hereda las condiciones de Meta; conviene revisar la model card original.
- No incluye deteccion de hablante, diarizacion ni marcas de tiempo por palabra.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Wav2Vec2-Conformer-Large-960h
- Modelo base: https://huggingface.co/facebook/wav2vec2-conformer-rel-pos-large-960h-ft
- Libreria de exportacion: https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/wav2vec2_conformer
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Paper Conformer (arXiv:2005.08100): https://arxiv.org/abs/2005.08100
- Paper wav2vec 2.0 (arXiv:2006.11477): https://arxiv.org/abs/2006.11477
- Qualcomm: https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
