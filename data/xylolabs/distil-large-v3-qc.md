# Xylolabs/distil-large-v3-QC

## Resumen

distil-large-v3-QC es una cuantización en formato QNN context binary del modelo de reconocimiento automático del habla distil-whisper/distil-large-v3, publicada por Xylolabs para su ejecución en la NPU Hexagon de Qualcomm. Se trata de un modelo Whisper destilado con un encoder de 32 capas y un decoder de 2 capas, orientado a transcripción de audio en inglés con ventanas de mel de 30 segundos.

La relevancia de esta ficha radica en que empaqueta los pesos en binarios QNN (W8A16) listos para el runtime onnxruntime-qnn, lo que permite desplegar ASR sobre hardware Qualcomm (por ejemplo, QCS6490 DragonWing con Hexagon HTP v68) sin necesidad de recompilar el grafo. El repositorio ocupa 1,3 GB e incluye un script de ejecución (run_whisper_qc.py) y documentación de benchmarks.

Al ser una cuantización derivada de un modelo base ampliamente conocido, su interés es principalmente de despliegue en el borde (edge) más que de investigación en arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper destilado (encoder de 32 capas, decoder de 2 capas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s (mel); longitud de contexto textual no disponible |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) en binarios QNN |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | QNN context binaries (ONNX Runtime QNN), tamano de repo 1,3 GB |

## Arquitectura y entrenamiento

El modelo subyacente es distil-whisper/distil-large-v3, una destilación de Whisper large-v3 que reduce el decoder a 2 capas manteniendo un encoder de 32 capas. Esta versión concreta no reentrena el modelo: aplica una cuantización W8A16 y la compila a binarios QNN para el Hexagon NPU de Qualcomm, ejecutables mediante onnxruntime-qnn. El modelo base fue entrenado por el equipo de distil-whisper (Hugging Face) sobre datos de audio en inglés, aunque los detalles exactos de tokens y composición del dataset no se especifican en la información disponible.

La innovación técnica de esta publicación es el empaquetado para NPU: se proporcionan binarios QNN específicos (HTP v68) y un script de inferencia que gestiona la carga de audio, la extracción de features mel y la decodificación. El modelo base emplea la conocida arquitectura encoder-decoder de Whisper con atención estándar; no se reportan innovaciones adicionales como decodificación especulativa o atención lineal en esta ficha.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés sobre ventanas de audio de 30 segundos.
- Transcripción de audio a texto con el pipeline automatic-speech-recognition.
- Ejecución en NPU Hexagon de Qualcomm mediante onnxruntime-qnn (runtime específico para QNN).
- Inferencia con cuantización W8A16, orientada a reducir huella de memoria y latencia en hardware de borde.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.
- Soporte multilingüe limitado al inglés según la model card.

## Casos de uso

- Transcripción en dispositivos de borde con NPU Qualcomm: el modelo está empaquetado como binarios QNN para Hexagon HTP v68, por lo que puede ejecutarse en SoCs como QCS6490 DragonWing sin GPU dedicada, con un factor de tiempo real de 0,5966 medido en ese hardware.
- Subtitulado y actas de reuniones en inglés: con ventanas de 30 s y una velocidad de decodificación de 46,33 tokens por segundo en QCS6490, es adecuado para transcripción casi en tiempo real de audio en inglés en dispositivos integrados.
- Asistentes de voz locales en kioscos o terminales industriales: al no requerir conexión a la nube y caber en 1,3 GB de repositorio, permite desplegar ASR en equipos con NPU Qualcomm y presupuesto de memoria reducido.
- Pipelines de accesibilidad en tiempo real: integración en aplicaciones de subtitulado en vivo para personas con discapacidad auditiva en entornos donde el hardware objetivo es un SoC Qualcomm.
- Procesamiento por lotes de grabaciones en inglés en edge gateways: el script run_whisper_qc.py permite automatizar la transcripción de ficheros WAV con un flujo reproducible (descarga con hf download, ejecución con python3).
- Prototipado de ASR sobre NPU para evaluación de latencia: los benchmarks publicados (5294,8 ms de encoder y 46,33 tokens/s de decoder en QCS6490) sirven como referencia para dimensionar despliegues en hardware similar.

## Benchmarks y rendimiento

| Componente | Hardware | Precision | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder + Decoder (30 s) | QCS6490 DragonWing | W8A16 | 1,11 GB | 5294,8 ms enc / 46,33 tokens por segundo dec | factor de tiempo real 0,5966 |

Los datos provienen de la model card y se midieron en QCS6490 DragonWing (Hexagon HTP v68, modo burst). No se han publicado resultados de benchmarks adicionales (WER, MMLU u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el binario encoder+decoder W8A16 ocupa 1,11 GB; el repositorio completo ocupa 1,3 GB. No se especifica el consumo de memoria en tiempo de ejecución más allá del tamaño del binario.
- GPU recomendadas: no aplica; el modelo está orientado a NPU Hexagon de Qualcomm (HTP v68). No se documentan requisitos para GPU NVIDIA/AMD.
- Cabe en hardware de borde: sí, en SoCs Qualcomm con Hexagon NPU, como QCS6490 DragonWing. No se indica compatibilidad con GPUs de consumo.
- Opciones de despliegue: onnxruntime con onnxruntime-qnn (runtime QNN). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput: 5294,8 ms para el encoder y 46,33 tokens/s para el decoder en QCS6490 DragonWing, con factor de tiempo real de 0,5966.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| distil-large-v3-QC (este) | no disponible | Ventana de 30 s | RTF 0,5966 en QCS6490 (W8A16) | MIT | Hugging Face, formato QNN |
| distil-whisper/distil-large-v3 | no disponible | Ventana de 30 s | no disponible en esta ficha | MIT | Hugging Face, safetensors |
| Whisper large-v3 | no disponible | Ventana de 30 s | no disponible en esta ficha | MIT | Hugging Face, safetensors |

La comparativa se limita a señalar que esta versión es una cuantización QNN del modelo base; no se dispone de datos de rendimiento de las alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta multilingüismo.
- Al ser una cuantización W8A16, puede haber una degradación de precisión (WER) respecto al modelo base en fp32/fp16; no se reportan métricas de paridad de calidad, solo de latencia.
- El formato QNN está atado a hardware Qualcomm Hexagon (HTP v68); no es portable a GPU o CPU genéricas sin reconversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria publicada.
- Riesgo de alucinación típico de Whisper en audio con ruido o silencios; no se documentan mitigaciones específicas.
- La licencia MIT proviene del modelo base; debe revisarse el fichero NOTICE para condiciones adicionales.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/distil-large-v3-QC
- Modelo base: https://huggingface.co/distil-whisper/distil-large-v3/tree/8d451f7dd78e428d06b6b2f4ee2b2b43f24932f5
- Repositorio de assets referenciado en la model card: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, sin URL directa en la información disponible)
- Licencia y avisos: NOTICE (referenciado en la model card, sin URL directa en la información disponible)
