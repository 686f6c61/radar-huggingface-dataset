# Xylolabs/whisper-large-v3-turbo-QCS6490

## Resumen

Whisper large-v3-turbo-QCS6490 es una version cuantizada de `openai/whisper-large-v3-turbo` preparada por Xylolabs para su ejecucion en la NPU Hexagon (HTP v68) del SoC Qualcomm QCS6490 mediante ONNX Runtime QNN. El modelo conserva la arquitectura encoder-decoder de Whisper (32 capas de encoder y 4 capas de decoder) y se distribuye como binarios de contexto QNN, con cuantizacion W8A16 tanto en encoder como en decoder.

El objetivo es claro: llevar reconocimiento automatico del habla (ASR) multilingue a placas embebidas con aceleracion NPU, sin necesidad de GPU. Sobre el QCS6490 DragonWing el encoder procesa una ventana log-mel de 30 segundos en 1.480 ms y el decoder genera 27,24 tokens/s con un RTF de 0,105, con un consumo de memoria RSS de 256 MB y temperatura de 56,2 °C. El repo ocupa 1,2 GB y la precision se mantiene practicamente identica a FP32: WER del 2,39 % frente a 2,28 % en ingles y CER del 3,12 % frente a 3,06 % en coreano.

Es relevante ahora porque es una receta completa (pesos, script de ejecucion y benchmarks reproducibles) para desplegar ASR de calidad near-production en hardware edge con NPU, un escenario cada vez mas comun en dispositivos industriales, automocion, IoT y portatiles Windows on ARM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder; 32 capas de encoder, 4 de decoder) |
| Parametros totales | Modelo base whisper-large-v3-turbo (~809 M); el repo pesa 1,2 GB en formato QNN |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s por chunk (ventana log-mel); contexto de texto derivado del decoder de Whisper, no disponible como numero aislado |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) en encoder y decoder |
| Idiomas soportados | Multilingue; verificado explicitamente en ingles y coreano (tags: en, ko) |
| Licencia | MIT (heredada de openai/whisper-large-v3-turbo) |
| Formato de pesos | Binarios de contexto QNN (Qualcomm), cargados mediante onnxruntime-qnn; artefacto binario de 1.090,9 MB en el caso medido |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper large-v3-turbo de OpenAI, un transformer encoder-decoder de 32 capas en el encoder y 4 en el decoder, disenado para ASR y traduccion de voz a texto a partir de espectrogramas log-mel de 30 segundos. Xylolabs no reentrena el modelo: parte del checkpoint `41f01f3fe87f` de OpenAI y genera binarios de contexto QNN cuantizados en W8A16 para la Hexagon NPU.

Lo especifico de esta version es la implementacion sobre QNN: el encoder ejecuta LayerNorm y GELU como operaciones nativas de la NPU, lo que reduce la fragmentacion y sobrecarga de ejecucion. Los artefactos incluyen un script `run_whisper_qc.py` que gestiona la carga de pesos, la inferencia del encoder y la generacion autorregresiva del decoder (AR=1). La revision de pesos no ha cambiado desde la creacion del repo; el 2026-12-29 se reemplazo el script por otro que termina con error si la NPU rechaza un fichero de pesos (la version anterior podia bloquear la placa).

No se documenta proceso de RLHF/DPO ni datos adicionales de entrenamiento para esta version cuantizada.

## Capacidades

- Reconocimiento automatico del habla (ASR) multilingue en chunks de 30 segundos.
- Transcripcion en ingles y coreano con errores medidos casi idénticos a FP32.
- Ventana log-mel de 30 s con soporte para streaming por chunks mediante el script `run_whisper_qc.py`.
- Ejecucion en NPU Hexagon (HTP v68) del QCS6490 mediante ONNX Runtime QNN.
- Decodificacion autorregresiva (AR=1) con 27,24 tokens/s medidos.
- Seleccion explicita de idioma (`--language en`) en la linea de comandos.
- No documenta tool calling, capacidades de vision, audio a audio, agentes ni modo thinking.

## Casos de uso

- **Transcripcion embebida en placas industriales QCS6490**: integrar el script en un servicio local que escuche grabaciones de microfono y emita texto en tiempo real o por lotes, aprovechando el RTF de 0,105 para mas de 6x tiempo real en la NPU sin GPU.
- **Subtitulado de reuniones o clases en dispositivos edge**: procesar audio en chunks de 30 s con el encoder y el decoder del mismo repo, generando transcripciones en ingles o coreano sin enviar audio a la nube.
- **Kioscos de voz para atencion al cliente**: usar el modelo como front-end ASR sobre el dispositivo (RSS 256 MB, temperatura 56 °C) y enviar solo texto al backend, reduciendo ancho de banda y cumpliendo requisitos de privacidad.
- **Aplicaciones de accesibilidad en hardware de bajo consumo**: dictado o transcripcion local en dispositivos con QCS6490 o NPU Hexagon equivalente, con latencia de 1,48 s para 30 s de audio en el encoder.
- **Pipelines de telemetria y monitorizacion con audio**: clasificacion o busqueda posterior sobre transcripciones generadas localmente en flotas de dispositivos edge, usando el repo como componente deterministico del despliegue.
- **Prototipos de ASR para Windows on ARM y dispositivos Snapdragon**: reutilizar el pipeline ONNX Runtime QNN en otros SoC con Hexagon como punto de partida para medir rendimiento con el mismo script y la misma cuantizacion W8A16.
- **Evaluacion de calidad en dominios especificos**: usar el WER/CER cercano a FP32 para generar transcripciones de referencia en entornos sin GPU y comparar frente a modelos mas grandes en servidor.

## Benchmarks y rendimiento

Rendimiento medido por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, ventana log-mel de 30 s):

| Hardware | Precision | Binario | Encoder (30 s) | Decoder (`AR=1`, tokens/s) | RTF 30 s | RSS / Temp |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| QCS6490 DragonWing | W8A16 | 1.090,9 MB | 1.480 ms | 27,24 | 0,105 | 256 MB / 56,2 °C |

Calidad frente a FP32:

| Metrica | Estos ficheros | FP32 |
| --- | ---: | ---: |
| WER en ingles (207 clips de LibriSpeech) | 2,39 % | 2,28 % |
| CER en coreano (100 clips de FLEURS) | 3,12 % | 3,06 % |

No se han publicado en la informacion disponible resultados de benchmarks comparativos con otros modelos (MMLU, etc. no aplican a ASR).

## Requisitos de hardware

- **NPU requerida**: Qualcomm Hexagon HTP v68 (QCS6490 DragonWing) como plataforma de referencia; el repo no documenta resultados en otras NPU o GPU.
- **Memoria**: RSS de 256 MB en la ejecucion medida; el binario cuantizado pesa 1.090,9 MB y el repo completo 1,2 GB.
- **GPU**: no aplica en la ruta documentada (ONNX Runtime QNN). No hay mediciones en RTX 4090, A100, H100 u otras GPU.
- **Consumer GPU**: no disponible; el modelo esta empaquetado como contexto QNN para NPU, no como pesos GGUF/safetensors listos para llama.cpp u Ollama.
- **Opciones de despliegue**: ONNX Runtime con el proveedor QNN (`onnxruntime-qnn`), ejecutando `run_whisper_qc.py` sobre la placa; el modelo base en formato original podria ejecutarse con transformers, pero no es el uso previsto por este repo.
- **Latencia y throughput**: encoder 1.480 ms por ventana de 30 s; decoder 27,24 tokens/s; RTF 0,105 (aproximadamente 6x mas rapido que tiempo real en el QCS6490 medido).
- **Consumo termico**: 56,2 °C en la ejecucion de 30 s documentada.

## Comparativa con modelos similares

No hay informacion de benchmarks comparativos en la documentacion del repo. Como referencia estructural:

| Modelo | Parametros | Contexto de audio | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-QCS6490 (este) | ~809 M (W8A16) | 30 s por chunk | QNN (binarios) | MIT | Hugging Face, 183 descargas |
| openai/whisper-large-v3-turbo (FP32) | ~809 M | 30 s por chunk | safetensors | MIT | Hugging Face |
| whisper-large-v3 (estandar) | ~1,55 B | 30 s por chunk | safetensors | MIT | Hugging Face |
| whisper-small / base (familia OpenAI) | 244 M / 74 M | 30 s por chunk | safetensors | MIT | Hugging Face |

La diferencia clave de esta version frente a los checkpoints originales es el formato: QNN cuantizado W8A16 con precisions medidas sobre NPU Hexagon, frente a pesos FP16/FP32 para GPU/servidor. No se documentan comparativas frente a otros modelos ASR (por ejemplo, variantes de Conformer o de ASR multilingue consolidado) en la informacion disponible.

## Limitaciones y advertencias

- **Plataforma muy especifica**: los binarios QNN estan pensados para Hexagon HTP v68 y Qualcomm QCS6490; el comportamiento en otras NPU o en GPU no esta documentado ni probablemente garantizado.
- **Idiomas verificados**: solo se reportan benchmarks para ingles y coreano; aunque el modelo base es multilingue, no hay evidencia de calidad en otros idiomas en esta cuantizacion.
- **Cuantizacion**: W8A16 introduce una perdida minima (0,11 puntos de WER en ingles y 0,06 de CER en coreano), pero conviene validar en el dominio de uso concreto antes de produccion.
- **Chunks de 30 s**: como todo Whisper, el modelo procesa ventanas de 30 s; audios mas largos requieren chunking y gestion de solapamientos y marcas temporales.
- **Riesgo de alucinacion**: caracteristico de modelos ASR en segmentos ruidosos o silenciosos; se recomienda aplicar comprobaciones de VAD o post-procesado en produccion.
- **Script de inferencia**: la revision del 2026-12-29 corrige un fallo del script anterior que podia bloquear la placa si la NPU rechazaba un fichero de pesos; usar siempre la version actual de `run_whisper_qc.py`.
- **Licencia**: MIT heredada de OpenAI; no restringe uso comercial, pero debe mantenerse el aviso de licencia y el fichero NOTICE.
- **Marcas**: proyecto comunitario no afiliado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas de Qualcomm.
- **Ecosistema**: solo 183 descargas y 0 likes; soporte y madurez del repo son limitados, y las dependencias principales (`onnxruntime-qnn`, `tokenizers<1`) pueden requerir versiones concretas para funcionar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/whisper-large-v3-turbo-QCS6490
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/whisper-large-v3-turbo-qc/
- Repositorio de benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Revision del checkpoint base citada en la model card: https://huggingface.co/openai/whisper-large-v3-turbo/tree/41f01f3fe87f28c78e2fbf8b568835947dd65ed9
- Licencia MIT: https://huggingface.co/Xylolabs/whisper-large-v3-turbo-QCS6490/blob/main/LICENSE
- Fichero NOTICE: https://huggingface.co/Xylolabs/whisper-large-v3-turbo-QCS6490/blob/main/NOTICE
- BENCHMARKS.md: https://huggingface.co/Xylolabs/whisper-large-v3-turbo-QCS6490/blob/main/BENCHMARKS.md
