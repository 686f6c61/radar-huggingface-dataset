# qualcomm/Distil-Whisper

## Resumen

Distil-Whisper es una versión destilada de Whisper Small, un modelo de reconocimiento automático del habla (ASR) desarrollado originalmente por OpenAI y destilado por el equipo de Hugging Face. Qualcomm publica en este repositorio una exportación optimizada específicamente para sus dispositivos (móviles, PC y plataformas IoT con Snapdragon y Dragonwing), con artefactos ya compilados para ONNX Runtime, QNN (Qualcomm AI Engine Direct) y TFLite.

El modelo está pensado para ejecutar transcripción de audio en el propio dispositivo (on-device), con una ventana de entrada de hasta 30 segundos de audio (resolución 80x3000) y una longitud máxima de secuencia decodificada de 200 tokens. La arquitectura es un transformer encoder-decoder dividido en dos componentes: un encoder de 166 M parámetros (332 MB en float) y un decoder de 211 M parámetros (450 MB en float), lo que da un total aproximado de 377 M parámetros.

Su relevancia actual radica en que permite ASR en inglés con latencias de 5 a 14 ms por paso de decodificación ejecutando en la NPU de chipsets Snapdragon de distintas generaciones, lo que lo hace adecuado para aplicaciones donde no se puede depender de la nube o la privacidad del audio es crítica.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small destilado) |
| Parametros totales | ~377 M (encoder 166 M + decoder 211 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Audio de entrada de 80x3000 (30 s); máxima longitud decodificada de 200 tokens |
| Tipos de cuantizacion | float (ONNX, QNN_DLC, TFLITE) |
| Idiomas soportados | Inglés (variante distil-small.en) |
| Licencia | MIT |
| Formato de pesos | ONNX, QNN_DLC, TFLITE (exportados); checkpoint base distil-whisper/distil-small.en |
| Checkpoint base | distil-whisper/distil-small.en |
| Pipeline | automatic-speech-recognition |
| Librería | pytorch |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper (transformer encoder-decoder con spectrogramas log-Mel como entrada) en su variante Small, posteriormente destilado mediante el método de Distil-Whisper de Hugging Face, que reduce el número de capas del decoder manteniendo el encoder. El checkpoint base es `distil-whisper/distil-small.en`, una versión en inglés del modelo.

Los detalles del entrenamiento original (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. Lo que sí se documenta es la exportación de Qualcomm, orientada a compilar el grafo con Qualcomm AI Hub Workbench para ejecutar el encoder y el decoder como unidades separadas en la NPU de los chipsets soportados, con soporte de formas de entrada personalizadas y pesos ajustados mediante la librería `ai-hub-models`.

## Capacidades

- Reconocimiento automático del habla en inglés sobre clips de hasta 30 segundos.
- Transcripción de audio a texto con ventana de decodificación de hasta 200 tokens.
- Ejecución eficiente en NPU de chipsets Snapdragon y Dragonwing (móvil, PC y plataformas embebidas).
- Exportación a ONNX, QNN_DLC y TFLITE para distintos runtimes de Qualcomm.
- Personalización mediante exportación con formas de entrada y pesos propios (fine-tuning).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitado a inglés en esta variante.
- Capacidades de visión, audio o thinking mode: no disponibles más allá de ASR.

## Casos de uso

- Transcripción on-device en móviles Android: el modelo se ejecuta en la NPU de Snapdragon con latencias de 5–14 ms por paso, permitiendo dictado y transcripción sin enviar audio a la nube.
- Privacidad de datos en salud y finanzas: al procesarse el audio localmente (sin salida a servidores), cumple requisitos de tratamiento de datos sensibles.
- Subtitulado en tiempo real de reuniones o llamadas: clips de 30 segundos encajan con la ventana de entrada y el decoder de 200 tokens cubre transcripciones típicas.
- Asistentes de voz para PC Windows on Snapdragon (X Elite, X2 Elite): con latencias de ~5–11 ms en NPU, es viable la interacción conversacional fluida.
- Sistemas embebidos e IoT (Dragonwing IQ-8275, QCS8550/8450): transcripción en dispositivos con recursos restringidos donde no cabe un modelo Whisper completo.
- Automoción (Qualcomm SA8295P): integración de comandos de voz en cabina con procesamiento local para reducir dependencia de conectividad.
- Pipelines de fine-tuning para dominios específicos: exportando con la librería `ai-hub-models` se pueden ajustar pesos y formas para vocabulario técnico o acentos concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (WER, MMLU, etc.) en la información disponible. La model card sí incluye una tabla de rendimiento de inferencia por dispositivo, con tiempos de decodificación en NPU:

| Runtime | Chipset (ejemplo) | Tiempo inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|
| ONNX | Snapdragon 8 Elite Gen 5 For Galaxy | 5,534 | 16–361 |
| ONNX | Snapdragon 8 Elite For Galaxy | 7,261 | 16–367 |
| ONNX | Snapdragon X2 Elite | 4,996 | 39 |
| ONNX | Snapdragon X Elite | 11,388 | 180 |
| ONNX | Snapdragon 8 Gen 1 Mobile | 13,789 | 50–391 |
| ONNX | Dragonwing IQ-8275 | 12,572 | 10–54 |
| QNN_DLC | Snapdragon 8 Elite Gen 5 For Galaxy | 5,687 | 0–330 |
| QNN_DLC | Snapdragon X2 Elite | 5,649 | no disponible (0) |
| QNN_DLC | Snapdragon 8 Gen 1 Mobile | 13,414 | 0–292 |
| QNN_DLC | SA8295P | 13,696 | 0–196 |
| TFLITE | Snapdragon 8 Elite Gen 5 For Galaxy | 5,813 | 4–386 |
| TFLITE | Snapdragon 8 Elite For Galaxy | 7,155 | 0–363 |

## Requisitos de hardware

- VRAM/RAM estimada en float: ~782 MB en total (encoder 332 MB + decoder 450 MB), más overhead de activaciones (rango de memoria pico reportado: 0–391 MB según dispositivo y runtime).
- GPU recomendadas: incluido para Qualcomm; para inferencia en GPU NVIDIA/AMD se puede usar el checkpoint base `distil-whisper/distil-small.en` con PyTorch, pero no está documentado este caso en la información disponible.
- ¿Cabe en GPU consumer? El modelo base (~377 M parámetros) sí cabría en GPUs consumer; para este repositorio específico no se documenta soporte fuera de NPU Qualcomm.
- Opciones de despliegue: Qualcomm AI Hub Workbench, ONNX Runtime 1.30.0, QAIRT 2.51 (QNN_DLC), TFLite; para el checkpoint base existen integraciones estándar (Transformers, vLLM no documentado aquí, llama.cpp no documentado aquí).
- Latencia estimada: 5–14 ms por paso de decodificación en NPU según dispositivo (ver tabla anterior). Throughput no documentado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto (audio) | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Distil-Whisper Small (este repo) | ~377 M | 30 s; 200 tokens decodificados | Inglés | MIT | ONNX, QNN_DLC, TFLITE (Qualcomm) |
| Whisper Small | 244 M | 30 s | Multilingüe | MIT | PyTorch, GGUF, ONNX |
| Whisper Tiny | 39 M | 30 s | Multilingüe | MIT | PyTorch, GGUF, ONNX |
| Faster-Whisper (CTranslate2) | según variante | 30 s | Multilingüe | MIT | CTranslate2 |

## Limitaciones y advertencias

- Solo soporta inglés (variante `distil-small.en`); no es válido para español ni otros idiomas sin fine-tuning adicional.
- Ventana de entrada limitada a 30 segundos y salida máxima de 200 tokens: audios largos requieren segmentación externa.
- La destilación puede degradar la precisión (mayor WER) respecto al Whisper Small original; no se han publicado métricas de WER en la información disponible.
- Riesgo de alucinación típico de modelos Whisper sobre audio ruidoso o silencioso; conviene aplicar heurísticas de control en producción.
- Licencia MIT permite uso comercial, pero se recomienda revisar los términos del modelo base (`distil-whisper/distil-small.en`) y de los SDK de Qualcomm.
- Los artefactos pre-exportados están orientados a dispositivos Qualcomm; usarlos en otros entornos requiere exportación propia.
- No hay documentación sobre comportamiento en español ni sobre sesgos específicos del modelo en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qualcomm/Distil-Whisper
- Modelo base: https://huggingface.co/distil-whisper/distil-small.en
- Repo Distil-Whisper de Hugging Face: https://github.com/huggingface/distil-whisper
- Qualcomm AI Hub Models (repo): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/distil_whisper
- Página del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/distil_whisper
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Paper Distil-Whisper (arXiv): https://arxiv.org/abs/2311.00430
- Qualcomm (empresa): https://www.qualcomm.com/
