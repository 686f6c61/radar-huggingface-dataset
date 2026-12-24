# qualcomm/Whisper-Small-Quantized

## Resumen

Whisper-Small-Quantized es una version optimizada para dispositivos Qualcomm del modelo Whisper Small de reconocimiento automatico del habla (ASR), publicada en Hugging Face por la organizacion qualcomm. El modelo original de OpenAI transcribe voz en texto y aqui ha sido adaptado para inferencia en el borde (edge) mediante cuantizacion w8a16 y transformaciones estructurales especificas para aceleradores Qualcomm.

La optimizacion sustituye la atencion multi-cabeza (MHA) por atencion de una sola cabeza (SHA) y reemplaza capas lineales por capas convolucionales, con el objetivo de reducir latencia y consumo en chipsets moviles y de PC. El modelo mantiene la capacidad de transcribir fragmentos de audio de hasta 30 segundos y esta disenado para funcionar en entornos ruidosos reales.

Es relevante ahora porque Qualcomm distribuye artefactos precompilados en formato QNN ONNX para una amplia gama de chipsets (Snapdragon 8 Elite, Snapdragon X Elite, Dragonwing QCS6490, entre otros) y es compatible con el Qualcomm Voice AI SDK, lo que permite desplegar ASR en dispositivo sin depender de la nube. El repositorio ocupa 22,6 GB y fue actualizado en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Whisper) optimizado: atencion de una sola cabeza (SHA) en lugar de MHA y capas lineales reemplazadas por convolucionales |
| Parametros totales | No disponible en la informacion proporcionada (corresponde a la variante Small de Whisper) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Audio de hasta 30 segundos por fragmento (longitud maxima de decodificacion no disponible) |
| Tipos de cuantizacion | w8a16 (pesos de 8 bits, activaciones de 16 bits) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch; artefactos precompilados QNN ONNX (PRECOMPILED_QNN_ONNX) |

## Arquitectura y entrenamiento

El modelo parte de Whisper Small, un sistema ASR basado en arquitectura transformer con un encoder y un decoder. Para la version de Qualcomm se aplica cuantizacion w8a16 y se realizan modificaciones estructurales orientadas a inferencia en el borde: sustitucion de la atencion multi-cabeza por atencion de una sola cabeza y reemplazo de capas lineales por capas convolucionales. Segun la model card, el tiempo hasta el primer token corresponde a la latencia del encoder y el tiempo hasta cada token adicional corresponde a la latencia del decoder.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo se apoya en la implementacion de Whisper en transformers v4.42.3 y se exporta mediante la libreria Qualcomm AI Hub Models (v0.70.0). La evaluacion y el perfilado se realizan con Qualcomm AI Hub Workbench.

## Capacidades

- Reconocimiento automatico del habla: transcripcion de audio hablado a texto.
- Transcripcion de fragmentos de hasta 30 segundos, con soporte para transcripcion de formato largo mediante segmentacion.
- Rendimiento robusto en entornos ruidosos y realistas, segun la model card.
- Inferencia en dispositivo (on-device) sobre chipsets Qualcomm.
- Compatibilidad con el Qualcomm Voice AI SDK para despliegue en dispositivo.
- Exportacion con configuraciones personalizadas mediante Qualcomm AI Hub Models.
- No se mencionan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Transcripcion en movil sin conexion: integracion en aplicaciones Android que necesitan convertir voz en texto localmente usando los artefactos QNN ONNX para Snapdragon 8 Gen 1 o 8 Elite, evitando el envio de audio a la nube.
- Asistentes de voz en PC con Snapdragon X Elite: dictado y comandos por voz en portatiles con los chipsets X Elite, X Plus 8-Core o X2 Elite mediante el Voice AI SDK.
- Notas y subtitulos locales: generacion de subtitulos o actas de reuniones en dispositivos con Dragonwing QCS6490 o QCS8550, procesando fragmentos de hasta 30 segundos de forma secuencial.
- Soluciones de borde para industria y IoT: transcripcion de comandos o registros de voz en placas con Dragonwing IQ-8275, IQ-9075 o Q-6690 en entornos con ruido ambiente.
- Privacidad y cumplimiento normativo: aplicaciones sanitarias o corporativas donde el audio no puede salir del dispositivo, aprovechando la inferencia local cuantizada.
- Evaluacion y prototipado con Qualcomm AI Hub Workbench: perfilado de latencia y rendimiento del modelo en dispositivos hospedados antes de decidir el despliegue en producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks detallados en la informacion disponible. La model card menciona una seccion de "performance summary" y el uso de Qualcomm AI Hub Workbench para compilar, perfilar y evaluar el modelo, pero no se incluyen cifras concretas de WER, latencia o throughput en los datos proporcionados.

## Requisitos de hardware

- Disenado para inferencia en dispositivo sobre chipsets Qualcomm, no para GPU de servidor.
- Artefactos precompilados disponibles para: Snapdragon 8 Elite Gen 5 For Galaxy Mobile, Snapdragon 8 Elite For Galaxy Mobile, Snapdragon X2 Elite, Snapdragon X Elite, Snapdragon X Plus 8-Core, Snapdragon 8 Gen 1 Mobile, Snapdragon 7 Gen 4 Mobile, Dragonwing QCS6490, Dragonwing IQ-8275, Dragonwing QCS8550 (Proxy), Dragonwing Q-6690 e IQ-9075.
- Entorno de ejecucion: QAIRT 2.51 y ONNX Runtime 1.30.0 para los artefactos PRECOMPILED_QNN_ONNX.
- VRAM estimada para GPU convencional: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible; el objetivo del paquete es NPU/hexagon de Qualcomm.
- Opciones de despliegue: Qualcomm Voice AI SDK (via Qualcomm Package Manager), Qualcomm AI Hub Models para exportacion y Qualcomm AI Hub Workbench para perfilado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se proporcionan cifras; la model card indica que el tiempo al primer token es la latencia del encoder y el tiempo a cada token adicional es la latencia del decoder.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (audio) | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qualcomm/Whisper-Small-Quantized | No disponible (variante Small de Whisper) | Hasta 30 s por fragmento | w8a16 | Apache-2.0 | Hugging Face, artefactos QNN ONNX para chipsets Qualcomm |
| Whisper Small original (openai) | Variante Small de Whisper | Hasta 30 s por fragmento | FP32/FP16 (segun repositorio) | MIT (segun el modelo original) | Hugging Face, ampliamente soportado |
| Otras variantes cuantizadas de Whisper | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos comparativos de rendimiento entre esta version y el Whisper Small original ni con otras alternativas cuantizadas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; hereda los posibles sesgos del modelo Whisper Small original.
- Riesgo de alucinacion: no se detalla en la model card; en ASR es un riesgo relevante en audio ruidoso o silencioso.
- Limitacion de contexto: el modelo transcribe fragmentos de hasta 30 segundos; audio mas largo requiere segmentacion previa.
- Idiomas: la informacion sobre idiomas soportados no esta disponible, aunque Whisper Small original es multilingue.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de atribucion y aviso correspondientes; revisar terminos del SDK y de los artefactos QNN.
- Restriccion de plataforma: los artefactos precompilados estan orientados a chipsets Qualcomm concretos; no son directamente ejecutables en GPU genericas.
- Entorno de ejecucion acoplado: requiere QAIRT 2.51 y ONNX Runtime 1.30.0 para los binarios PRECOMPILED_QNN_ONNX.
- Tamano del repositorio elevado (22,6 GB), lo que puede dificultar su descarga y almacenamiento en entornos con espacio limitado.
- No se han publicado cifras de benchmarks en la informacion disponible, por lo que el rendimiento real de esta variante cuantizada frente al modelo original debe validarse en el dispositivo objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualcomm/Whisper-Small-Quantized
- Repositorio Qualcomm AI Hub Models (Whisper Small Quantized): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/whisper_small_quantized
- Implementacion de Whisper en transformers v4.42.3: https://github.com/huggingface/transformers/tree/v4.42.3/src/transformers/models/whisper
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Registro en Qualcomm: https://myaccount.qualcomm.com/signup
- Qualcomm Package Manager (Voice AI ASR SDK): https://qpm.qualcomm.com/#/main/tools/details/VoiceAI_ASR
- Sitio de Qualcomm: https://www.qualcomm.com/
- Wikipedia Qualcomm (EN): https://en.wikipedia.org/wiki/Qualcomm
