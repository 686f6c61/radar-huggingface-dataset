# Xylolabs/whisper-small-QC

## Resumen

whisper-small-QC es una versión cuantizada de openai/whisper-small preparada por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm mediante ONNX Runtime y el backend QNN. No es un modelo nuevo: es un paquete de binarios de contexto QNN del encoder y decoder de Whisper Small, cuantizados en W8A16, pensados para despliegue en dispositivos con acelerador Hexagon (por ejemplo, la plataforma QCS6490 DragonWing con HTP v68).

El objetivo es llevar el reconocimiento automático de voz (ASR) de Whisper Small a hardware embebido con aceleración NPU, manteniendo la paridad numérica con el modelo FP32 original (0,00 % de diferencia de WER según la model card) y consiguiendo latencias de alrededor de un segundo para ventanas de 30 segundos de audio en el encoder.

Es relevante porque demuestra un flujo de cuantización y empaquetado específico para aceleradores Qualcomm, con artefactos listos para ejecutar mediante onnxruntime-qnn. El repositorio ocupa unos 0,4 GB y se distribuye bajo licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Small (transformer encoder-decoder) cuantizado a W8A16 para QNN |
| Parametros totales | no disponible (modelo base Whisper Small: 244 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos (log-mel) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits); KV cache en UINT16 |
| Idiomas soportados | en, ko, ja, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime QNN EP); repo de 0,4 GB |

## Arquitectura y entrenamiento

El modelo es una cuantización de openai/whisper-small (commit `973afd24965f`). La arquitectura subyacente es el transformer encoder-decoder de Whisper, con encoder que procesa ventanas log-mel de 30 segundos y un decoder autorregresivo de 12 capas. En esta versión, el encoder se divide en 2 shards y el decoder se empaqueta como binario de contexto QNN con precisión W8A16.

No se ha realizado entrenamiento adicional: es un proceso de cuantización post-entrenamiento y compilación para el backend QNN de ONNX Runtime. La model card no detalla el dataset de calibración ni el método exacto de cuantización. Se reporta paridad con FP32 (0,00 % de diferencia de WER) en el hardware de referencia.

## Capacidades

- Reconocimiento automático de voz (ASR) sobre audio en ventanas de 30 segundos.
- Soporte multilingüe según la model card: inglés, coreano, japonés, chino y etiqueta multilingual.
- Ejecución acelerada en NPU Qualcomm Hexagon mediante onnxruntime-qnn.
- Decoder autorregresivo con KV cache en UINT16.
- No se documentan capacidades de tool calling, agentes ni visión.

## Casos de uso

- Transcripción en dispositivos embebidos con NPU Hexagon: el modelo está compilado como binarios QNN, por lo que puede desplegarse en plataformas como QCS6490 para transcribir audio localmente sin depender de la nube.
- Asistentes de voz en el borde: con una latencia de encoder de ~1 s para 30 s de audio y un factor de tiempo real de 0,116 en el decoder, es adecuado para aplicaciones de dictado o comandos por voz en tiempo casi real.
- Subtitulado o transcripción de reuniones en inglés, coreano, japonés o chino en equipos con acelerador Qualcomm.
- Pipelines de accesibilidad: generación de transcripciones para personas con discapacidad auditiva en dispositivos de bajo consumo.
- Procesamiento por lotes de audio en edge computing: al ejecutarse sobre NPU, libera CPU y reduce el consumo energético frente a inferencia en CPU.
- Integración en aplicaciones IoT industriales que requieren reconocimiento de voz local por privacidad o conectividad limitada.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder (ventana 30 s) | QCS6490 DragonWing | W8A16 | 192,4 MB | 1053,6 ms | 0,00 % diff WER vs FP32 |
| Decoder (AR=1, KV UINT16) | QCS6490 DragonWing | W8A16 | 143,0 MB | 17,2 tps (58,1 ms) | factor de tiempo real 0,116 para 30 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible; los datos anteriores son de latencia y paridad en el hardware de referencia.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon (HTP v68 en QCS6490 DragonWing según la model card).
- Tamaño de artefactos: encoder 192,4 MB (2 shards) y decoder 143,0 MB en W8A16.
- No está pensado para GPU consumer (A100, H100, RTX 4090): los binarios QNN son específicos de Hexagon.
- Despliegue mediante `onnxruntime` y `onnxruntime-qnn`; el script de ejemplo es `run_whisper_qc.py`.
- Latencia reportada: ~1053,6 ms para el encoder de 30 s y 17,2 tokens/s en el decoder (58,1 ms por token).
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/whisper-small-QC | Whisper Small (~244 M base) | Audio 30 s | Binarios QNN (W8A16) | Apache-2.0 | Hugging Face |
| openai/whisper-small | ~244 M | Audio 30 s | PyTorch/safetensors | Apache-2.0 | Hugging Face |
| whisper.cpp (small, GGUF) | ~244 M | Audio 30 s | GGUF | MIT (código) / Apache-2.0 (pesos) | GitHub / Hugging Face |

La diferencia clave de whisper-small-QC frente a las alternativas es el empaquetado específico para NPU Hexagon con cuantización W8A16 y paridad con FP32; las otras opciones están orientadas a CPU/GPU genéricas.

## Limitaciones y advertencias

- Solo funciona en hardware Qualcomm Hexagon compatible con QNN; no es portable a GPU o CPU convencionales sin reconvertir.
- La ventana de audio está limitada a 30 segundos por inferencia, como en Whisper Small.
- Los idiomas cubiertos según la model card son en, ko, ja, zh y multilingual; no se garantiza el rendimiento en otros idiomas.
- Riesgo de alucinación típico de Whisper en audio con ruido o silencios largos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto comunitario sin afiliación con Qualcomm.
- Licencia Apache-2.0 heredada del modelo base; se debe revisar el archivo NOTICE para atribuciones.
- No se documenta el dataset de calibración de la cuantización, lo que dificulta evaluar sesgos introducidos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-small-QC
- Modelo base: https://huggingface.co/openai/whisper-small/tree/973afd24965f72e36ca33b3055d56a652f456b4d
- Benchmarks detallados: BENCHMARKS.md (referenciado en el repositorio)
- Licencia y avisos: NOTICE (referenciado en el repositorio)
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
