# Xylolabs/whisper-large-v3-turbo-QCS6490

## Resumen

Xylolabs/whisper-large-v3-turbo-QCS6490 es una distribucion cuantizada del modelo de reconocimiento automatico del habla openai/whisper-large-v3-turbo, empaquetada como binarios de contexto QNN para la NPU Hexagon de Qualcomm. El autor, Xylolabs, publica los pesos cuantizados en formato ONNX (W8A16) para ejecutarse en el acelerador Hexagon HTP v68 del chip QCS6490 DragonWing, con el encoder de 32 capas y el decoder de 4 capas del Whisper original.

El proposito es habilitar transcripcion multilingue de audio en hardware empotrado con NPU Qualcomm sin necesidad de GPU dedicada. El repositorio ocupa 1,2 GB, incluye un script de arranque `run_whisper_qc.py` y esta orientado a despliegue en placa mediante `onnxruntime-qnn`. Frente al modelo original de OpenAI, mantiene tasas de error muy cercanas al FP32 (2,39 % WER en ingles y 3,12 % CER en coreano) con un factor de tiempo real de 0,105 para ventanas de 30 segundos.

La relevancia actual radica en la combinacion de un modelo Whisper grande en un chip de bajo consumo: 256 MB de RSS y 56,2 C medidos en la placa, con ejecucion en modo `burst` del HTP. Esta pensado para desarrolladores que quieren ASR local en dispositivos, no para servidores con GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper): encoder de 32 capas y decoder de 4 capas |
| Parametros totales | no disponible (el binario cuantizado pesa 1.090,9 MB; el modelo base es whisper-large-v3-turbo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s en log-mel) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | multilingue, ingles y coreano (declarados en el repo) |
| Licencia | MIT (heredada de openai/whisper-large-v3-turbo) |
| Formato de pesos | ONNX / QNN context binaries (ONNX Runtime QNN), 1.090,9 MB |

## Arquitectura y entrenamiento

El modelo replica la arquitectura Whisper estándar con encoder de 32 capas y decoder de 4 capas, tomados del checkpoint `41f01f3fe87f` de openai/whisper-large-v3-turbo. La cuantizacion W8A16 se aplica a ambos bloques y los binarios QNN aprovechan operaciones nativas de la NPU Hexagon para LayerNorm y GELU. El encoder procesa ventanas de audio de 30 s en representacion log-mel y el decoder realiza generacion autoregresiva de tokens de texto.

No se proporciona informacion sobre el dataset de entrenamiento propio ni sobre el proceso de ajuste: el autor hereda el modelo base de OpenAI y solo documenta la conversion a QNN y la cuantizacion. Las mediciones indican que la cuantizacion conserva la precision del FP32 con una diferencia de 0,11 puntos en WER ingles (2,39 % frente a 2,28 % en 207 clips de LibriSpeech) y 0,06 puntos en CER coreano (3,12 % frente a 3,06 % en 100 clips de FLEURS).

## Capacidades

- Reconocimiento automatico del habla multilingue con foco en ingles y coreano.
- Transcripcion de ventanas de audio de 30 segundos mediante preprocesado log-mel.
- Decodificacion autoregresiva de tokens de texto con decoder de 4 capas.
- Ejecucion en NPU Qualcomm Hexagon (HTP v68) mediante `onnxruntime-qnn`.
- Incluye script `run_whisper_qc.py` con parametros `--wav` y `--language`.
- Los binarios QNN incluyen operaciones nativas de LayerNorm y GELU en la NPU.
- Soporte de instrucciones rapidas para agentes de codigo (prompt "quickstart with agents").
- No dispone de capacidades de vision, audio bidireccional, tool calling ni agentes.

## Casos de uso

- Transcripcion local en dispositivos empotrados con QCS6490: el modelo se ejecuta en la NPU Hexagon con 256 MB de RSS, por lo que puede integrarse en equipos de campo o IoT que graban y transcriben audio sin conectividad.
- Subtitulado de audio en tiempo casi real: con RTF 0,105 para ventanas de 30 s, una placa puede procesar grabaciones mas rapido que el tiempo real y encadenar segmentos para generar subtitulos en ingles o coreano.
- Asistentes de voz en robotica o automocion ligera: la ejecucion en NPU de baja potencia (56,2 C en placa) permite integrar ASR en sistemas con restricciones termicas y energeticas.
- Procesado de llamadas grabadas en ingles y coreano: util en centros de atencion donde se requiere transcripcion por lotes en hardware local sin enviar audio a la nube.
- Pipelines de investigacion con ONNX Runtime: al estar en formato ONNX/QNN, se puede integrar en flujos de evaluacion de modelos ASR en dispositivos Qualcomm y comparar contra ejecuciones FP32.
- Prototipos de accesibilidad: transcripcion de notas de voz para personas con discapacidad auditiva en dispositivos portatiles con NPU Qualcomm.
- Validacion de calidad de cuantizacion: el repositorio incluye mediciones WER/CER frente a FP32 y scripts de benchmark, adecuado para estudiar el impacto de W8A16 en ASR.

## Benchmarks y rendimiento

Mediciones en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, ventana log-mel de 30 s):

| Hardware | Precision | Binario | Encoder (30 s) | Decoder (AR=1, tokens/s) | 30 s RTF | RSS / Temp |
|---|---|---:|---:|---:|---:|---|
| QCS6490 DragonWing | W8A16 | 1.090,9 MB | 1.480 ms | 27,24 | 0,105 | 256 MB / 56,2 C |

| Tasa de error | Estos archivos | FP32 |
|---|---:|---:|
| WER ingles, 207 clips LibriSpeech | 2,39 % | 2,28 % |
| CER coreano, 100 clips FLEURS | 3,12 % | 3,06 % |

No se han publicado resultados de benchmarks comparativos adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible, por tratarse de un modelo puramente ASR.

## Requisitos de hardware

- NPU Qualcomm Hexagon HTP v68 (chip QCS6490 DragonWing); el repositorio esta especificamente compilado para esa plataforma.
- Memoria residente medida: 256 MB de RSS en inferencia.
- Tamano del binario cuantizado: 1.090,9 MB (repositorio total: 1,2 GB).
- Temperatura medida en ejecucion: 56,2 C en placa.
- Latencia: encoder 1.480 ms por ventana de 30 s; decoder 27,24 tokens/s con `AR=1`.
- Throughput: RTF 0,105 para 30 s (procesa audio ~9,5 veces mas rapido que tiempo real).
- No cabe en GPU consumer convencional; esta orientado a NPU. No se documenta despliegue en CUDA, llama.cpp, Ollama ni TGI.
- Stack de despliegue: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1`, `huggingface-hub`; en la placa, `fastrpc` 1.0.7 y paquete `fastrpc-dev`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/whisper-large-v3-turbo-QCS6490 | no disponible (binario 1.090,9 MB) | ventana audio 30 s | WER EN 2,39 % / CER KO 3,12 %; RTF 0,105 en QCS6490 | MIT | Hugging Face, ONNX/QNN |
| openai/whisper-large-v3-turbo | 809 M (referencia conocida del base) | ventana audio 30 s | WER EN 2,28 % / CER KO 3,06 % (FP32) | MIT | Hugging Face, safetensors |
| openai/whisper-large-v3 | 1.550 M (referencia conocida) | ventana audio 30 s | no disponible en esta ficha | MIT | Hugging Face, safetensors |
| No disponible | - | - | - | - | - |

La fila de parametros del modelo base no aparece en la informacion proporcionada; se indica como referencia conocida del modelo original. No se dispone de comparativa frente a otras distribuciones QNN de Whisper publicadas.

## Limitaciones y advertencias

- Orientado exclusivamente a NPU Hexagon HTP v68 / QCS6490: no se documenta funcionamiento en GPU, CPU general ni otras plataformas Qualcomm.
- Idiomas declarados limitados a multilingue generico, ingles y coreano; no hay evaluacion publicada de otros idiomas en la model card.
- El modelo puede alucinar transcripciones en audio con ruido o silencios prolongados, riesgo inherente a Whisper que la cuantizacion no elimina.
- La cuantizacion W8A16 introduce una degradacion medible frente a FP32 (0,11 puntos WER en ingles, 0,06 puntos CER en coreano).
- Limitacion de ventana de 30 s: los audios mas largos requieren segmentacion y postprocesado externo.
- Requiere `tokenizers<1` y versiones especificas de `fastrpc` en placa; puede aparecer incompatibilidad con stacks actualizados.
- El script `run_whisper_qc.py` fue reemplazado el 2026-12-29 porque la version anterior podia colgar la placa si la NPU rechazaba un archivo de pesos; deben usarse los pesos y el script de la misma revision.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas de Qualcomm.
- Licencia MIT heredada de openai/whisper-large-v3-turbo; revisar `NOTICE` y `LICENSE` del repositorio antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-large-v3-turbo-QCS6490
- Model card y repositorio base: https://huggingface.co/openai/whisper-large-v3-turbo
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/whisper-large-v3-turbo-qc/
- Benchmarks del autor: https://github.com/XylolabsInc/npu-benchmarks
- Referencia de pesos base (revision): https://huggingface.co/openai/whisper-large-v3-turbo/tree/41f01f3fe87f28c78e2fbf8b568835947dd65ed9
- Repositorio de assets del autor (imagenes): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
