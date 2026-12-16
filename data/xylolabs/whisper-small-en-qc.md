# Xylolabs/whisper-small.en-QC

## Resumen

whisper-small.en-QC es una versión cuantizada y empaquetada para aceleración hardware de openai/whisper-small.en, publicada por Xylolabs. Se distribuye como binarios de contexto QNN (Qualcomm Neural Network) pensados para ejecutarse sobre la NPU Hexagon de Qualcomm mediante el proveedor de ejecución onnxruntime-qnn. El modelo mantiene la arquitectura original de Whisper small.en: un encoder de 12 capas y un decoder de 12 capas, con ventana de mel de 30 segundos y soporte exclusivo para inglés.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino un artefacto de despliegue optimizado para edge computing en plataformas Qualcomm (por ejemplo, el SoC QCS6490 DragonWing con Hexagon HTP v68). El formato de pesos es W8A16 (activaciones de 16 bits, pesos de 8 bits), lo que reduce el tamaño del binario a 335,4 MB y permite inferencia en tiempo real con un factor de tiempo real de 0,3280 en el hardware medido.

Al estar basado en whisper-small.en, hereda sus capacidades de transcripción de voz a texto en inglés, con una licencia Apache-2.0 que facilita su uso comercial. Es un artefacto de nicho, orientado a integradores que despliegan ASR en dispositivos con NPU Hexagon y no en GPU convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), 12 capas encoder + 12 capas decoder |
| Parametros totales | no disponible (modelo base whisper-small.en, ~244 M según el modelo original; no confirmado en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de mel de 30 s (equivalente a 1500 frames de entrada); contexto de texto del decoder no disponible |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN para onnxruntime-qnn (tamaño de repo 0,4 GB; binario encoder+decoder 335,4 MB) |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint openai/whisper-small.en (commit e8727524f962). Whisper es un transformer encoder-decoder entrenado por OpenAI para reconocimiento automático de voz; la variante small.en consta de 12 capas en el encoder y 12 en el decoder, con una ventana de entrada de 30 segundos de espectrograma mel. Esta versión concreta no ha sido reentrenada: se ha convertido a ONNX y empaquetada como binarios de contexto QNN para ejecutarse en la NPU Hexagon de Qualcomm.

La innovación técnica principal es el pipeline de cuantización y compilación: pesos en 8 bits y activaciones en 16 bits (W8A16), con binarios de contexto QNN que aprovechan el Hexagon Tensor Processor (HTP v68 en el hardware de referencia). No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base de OpenAI y no se detallan en la model card proporcionada.

## Capacidades

- Reconocimiento automático de voz (ASR) en inglés, con ventana de audio de 30 segundos por inferencia.
- Transcripción de voz a texto con el pipeline automatic-speech-recognition.
- Ejecución en NPU Hexagon de Qualcomm mediante onnxruntime-qnn.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta modo de razonamiento (thinking), visión, audio generativo ni capacidades multimodales más allá de la entrada de audio.
- Capacidad multilingüe limitada: solo inglés (variante .en).

## Casos de uso

- Transcripción en dispositivos edge con NPU Qualcomm: el modelo está empaquetado como binarios QNN para ejecutarse en la NPU Hexagon, lo que permite ASR local en SoCs como QCS6490 sin depender de GPU ni de la nube.
- Aplicaciones de voz en tiempo real en hardware embebido: con un factor de tiempo real de 0,3280 en QCS6490 DragonWing, el modelo puede transcribir audio por debajo del tiempo real, adecuado para interfaces de voz en dispositivos con recursos limitados.
- Subtitulado y actas de reuniones en inglés en equipos de bajo consumo: la ventana de 30 s y el tamaño reducido (335,4 MB) facilitan el despliegue en dispositivos con almacenamiento y memoria restringidos.
- Integración en pipelines de onnxruntime: al usar onnxruntime-qnn, se puede integrar en aplicaciones Python existentes con el script run_whisper_qc.py proporcionado por el autor.
- Prototipado de ASR en robótica o IoT industrial con SoCs Qualcomm: la ejecución en NPU libera CPU y GPU para otras tareas del sistema.
- Evaluación de cuantización W8A16 para ASR: útil para investigadores que comparan paridad y latencia de binarios QNN frente al modelo original en FP32.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo burst):

| Componente | Hardware | Precision | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder + Decoder (30 s) | QCS6490 DragonWing | W8A16 | 335,4 MB | 1065,4 ms enc / 16,94 tokens por segundo dec | factor de tiempo real 0,3280 |

No se han publicado resultados de benchmarks estándar (WER, MMLU, etc.) en la información disponible. El autor remite a BENCHMARKS.md para el desglose completo de precisión y detalles, pero ese contenido no está incluido en la información proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explícita; el binario encoder+decoder ocupa 335,4 MB en W8A16, por lo que el consumo de memoria del modelo es del orden de cientos de MB, más el overhead de onnxruntime-qnn.
- GPU recomendadas: no aplica; el artefacto está orientado a NPU Hexagon de Qualcomm, no a GPU NVIDIA/AMD.
- Hardware de referencia validado: QCS6490 DragonWing con Hexagon HTP v68 en modo burst.
- Cabe en hardware consumer: no en el sentido de GPU de consumo; está pensado para SoCs Qualcomm con NPU Hexagon.
- Opciones de despliegue: onnxruntime con el proveedor onnxruntime-qnn (paquetes onnxruntime, onnxruntime-qnn, numpy, soundfile, tokenizers, huggingface-hub). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1065,4 ms para el encoder y 16,94 tokens por segundo en el decoder sobre QCS6490 DragonWing (W8A16, modo burst), con factor de tiempo real 0,3280.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/whisper-small.en-QC | no disponible (~244 M en el base) | Ventana mel 30 s | RTF 0,3280 en QCS6490 (W8A16) | Apache-2.0 | Hugging Face, binarios QNN |
| openai/whisper-small.en | ~244 M | Ventana mel 30 s | no disponible en esta ficha | Apache-2.0 | Hugging Face, pesos originales |
| Otras variantes cuantizadas de Whisper small.en | no disponible | Ventana mel 30 s | no disponible | Apache-2.0 (heredada) | no disponible |

La comparativa se limita al modelo base y a variantes cuantizadas genéricas; no se dispone de datos de benchmarks de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no es adecuado para transcripción multilingüe.
- Es un artefacto de despliegue específico para NPU Hexagon de Qualcomm; no funcionará en GPU o CPU convencionales sin reconversión.
- La cuantización W8A16 puede introducir degradación de precisión (WER) frente al modelo original en FP32; no se proporcionan métricas de paridad de calidad en la información disponible.
- Riesgo de alucinación típico de Whisper en audio con ruido, silencios largos o voces no inglesas.
- La licencia Apache-2.0 permite uso comercial, pero se debe respetar el NOTICE del repositorio y las marcas registradas de Qualcomm (el proyecto no está afiliado ni patrocinado por Qualcomm).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.
- No se documentan limitaciones específicas de contexto de texto del decoder ni de longitud máxima de transcripción más allá de la ventana de 30 s por inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-small.en-QC
- Modelo base: https://huggingface.co/openai/whisper-small.en/tree/e8727524f962ee844a7319d92be39ac1bd25655a
- Repositorio de assets del autor: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- BENCHMARKS.md (referenciado en la model card, no incluido en la información proporcionada): no disponible como URL directa en la información proporcionada
- NOTICE (referenciado en la model card): no disponible como URL directa en la información proporcionada
