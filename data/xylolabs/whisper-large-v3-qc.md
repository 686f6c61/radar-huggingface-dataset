# Xylolabs/whisper-large-v3-QC

## Resumen

whisper-large-v3-QC es una versión cuantizada en binarios de contexto QNN del modelo openai/whisper-large-v3, preparada por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm mediante ONNX Runtime QNN. No es un modelo nuevo: mantiene la arquitectura Whisper large-v3 (encoder de 32 capas y decoder autorregresivo de 32 capas, ventana de 30 s con 128 canales mel) y reempaqueta los pesos en formato de contexto QNN con cuantización W8A16.

El objetivo es desplegar reconocimiento automático de voz en hardware Qualcomm de bajo consumo (por ejemplo, QCS6490 DragonWing con Hexagon HTP v68) sin depender de GPU. El autor reporta paridad exacta a nivel de carácter en el encoder frente a FP32 y 0,00 % de diferencia de WER en el decoder, con un coste de 5696,4 ms para el encoder y 3,74 tokens/s en el decoder en el hardware medido.

Es relevante para desarrolladores que integran ASR en dispositivos edge con NPU Qualcomm y necesitan una ruta reproducible con onnxruntime-qnn, además de un script de ejecución incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3 (encoder-decoder transformer), 32 capas de encoder y 32 de decoder autorregresivo |
| Parametros totales | no disponible (heredados del base openai/whisper-large-v3; la card no indica cifra) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s con 128 canales mel; longitud textual no disponible |
| Tipos de cuantizacion | W8A16 en encoder y decoder (binarios QNN) |
| Idiomas soportados | en, ko, zh, ja, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | Binarios de contexto QNN para Hexagon NPU, ejecutados con onnxruntime-qnn; encoder en 2 shards (1,15 GB), decoder 814,9 MB; tamaño total del repo 2,1 GB |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura Whisper large-v3: un encoder de 32 capas que procesa espectrogramas mel de 128 canales sobre ventanas de 30 s y un decoder autorregresivo de 32 capas que genera texto a partir de tokens de prompt y audio codificado. En esta versión el encoder se divide en dos shards W8A16 y el decoder se ejecuta de forma "phased", con un proceso de NPU independiente por cada fichero de pesos, según el changelog del 2026-12-29.

No hay información sobre el entrenamiento original en la documentación proporcionada: se hereda de openai/whisper-large-v3 (commit 06f233fe06e7). La cuantización es W8A16 (pesos en 8 bits, activaciones en 16 bits) y no se documentan técnicas adicionales como decodificación especulativa o atención lineal. El autor reporta que la cuantización no degrada la salida: paridad exacta de caracteres en el encoder frente a FP32 y 0,00 % de diferencia de WER en el decoder frente a FP32.

## Capacidades

- Reconocimiento automático de voz (ASR) sobre ventanas de 30 s con espectrogramas mel de 128 canales.
- Generación de transcripciones multilingües, con soporte declarado para inglés, coreano, chino, japonés y el conjunto multilingüe de Whisper large-v3.
- Decodificación autorregresiva de tokens de texto a partir del audio.
- Ejecución en NPU Hexagon mediante ONNX Runtime QNN, con proceso separado por fichero de pesos.
- Script de inferencia incluido (`run_whisper_qc.py`) con parámetros `--wav` y `--language`.
- No se documentan tool calling, modo thinking, visión, audio generativo ni capacidades de agente.

## Casos de uso

- Transcripción en dispositivos edge con NPU Qualcomm: integración directa con onnxruntime-qnn sobre QCS6490 DragonWing u otros SoC con Hexagon HTP, evitando GPU y manteniendo la ventana de 30 s nativa de Whisper.
- Subtitulado multilingüe en local para contenido en inglés, coreano, chino y japonés: el modelo cubre esos idiomas de forma nativa y puede ejecutarse en el propio dispositivo sin enviar audio a la nube.
- Búsqueda y archivado de audio corporativo: transcripción por lotes de reuniones o grabaciones en hardware con NPU para construir índices de texto sin coste de GPU.
- Asistentes de voz embebidos: el decoder a 3,74 tokens/s en QCS6490 permite generar respuestas cortas o transcripciones parciales en dispositivos con recursos limitados, siempre que la latencia sea aceptable para el caso de uso.
- Pipelines de accesibilidad en kioscos o terminales: transcripción de comandos de voz en inglés y multilingüe en dispositivos de señalización o venta con NPU Qualcomm.
- Validación de pipelines NPU en I+D: el binario sirve como referencia de cuantización W8A16 con paridad medida frente a FP32 para comparar frente a otras configuraciones de precisión o hardware.

## Benchmarks y rendimiento

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---:|---|---:|
| Encoder (30 s, 2 shards) | QCS6490 DragonWing (Hexagon HTP v68, modo burst) | W8A16 | 1,15 GB | 5696,4 ms | Exacta a nivel de carácter frente a FP32 |
| Decoder (32L, AR=1) | QCS6490 DragonWing (Hexagon HTP v68, modo burst) | W8A16 | 814,9 MB | 3,74 tokens/s (EN, KO) | 0,00 % de diferencia de WER frente a FP32 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WER absoluto) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon (HTP v68 en QCS6490 DragonWing, modo burst). El modelo está empaquetado como binarios de contexto QNN, no como pesos genéricos para GPU o CPU.
- VRAM/GPU: no aplica de forma directa; no se documenta ruta de ejecución en GPU (A100, H100, RTX 4090) ni en tarjetas de consumo.
- Cabe en consumer GPU: no disponible; el formato QNN está orientado a NPU Qualcomm.
- Despliegue: ONNX Runtime con el paquete `onnxruntime-qnn`, `tokenizers<1`, `numpy` y `huggingface-hub`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: encoder 5696,4 ms por ventana de 30 s y decoder 3,74 tokens/s en QCS6490 DragonWing; otros hardware no disponibles.
- Espacio en disco: 2,1 GB para el repositorio completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Precisión / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/whisper-large-v3-QC | no disponible (heredados de large-v3) | 30 s, 128 mel | W8A16, binarios QNN para Hexagon | apache-2.0 | Hugging Face, 61 descargas |
| openai/whisper-large-v3 | no disponible en la documentación | 30 s, 128 mel | FP32/FP16, safetensors | apache-2.0 | Hugging Face (base) |
| Otras cuantizaciones de whisper-large-v3 (GGUF/ONNX) | no disponible en la documentación | no disponible | 8 bits u otras | apache-2.0 | no disponible en la información |

La comparativa se limita al modelo base y a la propia versión cuantizada; no hay datos de terceros en la información proporcionada.

## Limitaciones y advertencias

- Hardware restringido: los pesos son binarios de contexto QNN para NPU Hexagon; no se documenta ejecución en CPU o GPU fuera de esa plataforma.
- Rendimiento medido solo en un dispositivo (QCS6490 DragonWing) y en modo burst; 3,74 tokens/s puede ser insuficiente para transcripción en tiempo real de utterances largos.
- La licencia Apache-2.0 se hereda de openai/whisper-large-v3; revisar el fichero NOTICE.
- Es un proyecto comunitario independiente y no está afiliado, respaldado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- El changelog del 2026-12-29 indica que la versión anterior de `run_whisper_qc.py` podía colgar la placa si la NPU rechazaba un fichero de pesos; se recomienda usar la versión actual, que termina con error y separa un proceso por fichero de pesos.
- Riesgo de alucinación en pasajes sin voz o con ruido: no se documenta mitigación específica distinta de la propia de Whisper large-v3.
- Sesgos conocidos del modelo base no están documentados en esta card.
- El uso en producción exige validar el WER en el dominio concreto: la paridad reportada es frente a FP32 del mismo modelo, no frente a transcripción humana.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-large-v3-QC
- Modelo base: https://huggingface.co/openai/whisper-large-v3/tree/06f233fe06e710322aca913c1bc4249a0d71fce1
- Guía de ejecución: https://modelzoo.xylolabs.com/m/whisper-large-v3-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio relacionado (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
