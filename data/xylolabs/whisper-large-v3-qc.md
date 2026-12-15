# Xylolabs/whisper-large-v3-QC

## Resumen

whisper-large-v3-QC es una version cuantizada y empaquetada en binarios de contexto QNN de openai/whisper-large-v3, orientada a la NPU Hexagon de Qualcomm. El repositorio pertenece a Xylolabs y se distribuye bajo licencia Apache-2.0, con la libreria onnxruntime y el backend onnxruntime-qnn. Se trata de un modelo de reconocimiento automatico del habla (ASR) multilingue con encoder y decoder de 32 capas cada uno.

La ficha tecnica del autor indica que el encoder se divide en dos shards con cuantizacion W8A16 (1.15 GB en total) y que el decoder es autorregresivo W8A16 (814.9 MB), con una ventana de 128 mel y 30 segundos y ejecucion por fases. El objetivo es ejecutar Whisper large-v3 en hardware movil y edge con aceleracion NPU, manteniendo una paridad muy alta frente a FP32: coincidencia exacta de caracteres en el encoder y 0.00% de diferencia de WER en el decoder.

Es relevante porque muestra el estado del arte en despliegue cuantizado de Whisper sobre NPU Hexagon (HTP v68) con onnxruntime-qnn, un nicho donde escasean artefactos listos para usar. El repositorio ocupa 2.1 GB y se publico en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3), 32 capas en encoder y 32 en decoder |
| Parametros totales | no disponible (modelo base Whisper large-v3: aproximadamente 1550 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s con 128 mel; contexto de texto no disponible |
| Tipos de cuantizacion | W8A16 (pesos de 8 bits, activaciones de 16 bits) |
| Idiomas soportados | en, ko, zh, ja y multilingue (heredados de Whisper large-v3) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN para onnxruntime-qnn (encoder en 2 shards, decoder autorregresivo) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de openai/whisper-large-v3 (commit 06f233fe06e7) para la NPU Hexagon de Qualcomm. Conserva la arquitectura original de Whisper large-v3: encoder de 32 capas que procesa espectrogramas mel de 128 bandas en ventanas de 30 segundos, y decoder autorregresivo de 32 capas que genera tokens de texto. El autor no documenta un reentrenamiento propio; el proceso consiste en conversion y cuantizacion W8A16 con empaquetado en binarios de contexto QNN ejecutables mediante onnxruntime-qnn.

El encoder se reparte en dos shards (1.15 GB en conjunto) y el decoder se ejecuta de forma autorregresiva con AR=1 y ejecucion por fases (814.9 MB). No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de RLHF/DPO, ya que el modelo hereda el entrenamiento de Whisper large-v3 y la model card no lo detalla. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la cuantizacion W8A16 y la particion del encoder.

## Capacidades

- Reconocimiento automatico del habla (ASR) multilingue sobre audio de hasta 30 segundos por ventana.
- Transcripcion en ingles, coreano, chino, japones y otros idiomas cubiertos por Whisper large-v3 (etiqueta multilingual).
- Ejecucion acelerada en NPU Hexagon (HTP v68) mediante onnxruntime-qnn.
- Decoder autorregresivo con ejecucion por fases y AR=1.
- No se documentan capacidades de traduccion, deteccion de idioma, timestamps, tool calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Transcripcion en dispositivos edge con NPU Qualcomm: el modelo se ejecuta sobre Hexagon HTP v68 con onnxruntime-qnn, lo que permite ASR local sin depender de la nube en equipos QCS6490 DragonWing.
- Aplicaciones de accesibilidad en tiempo casi real: con 5695.1 ms para una ventana de 30 s en encoder y 3.79 tokens/s en decoder, es adecuado para subtitulado diferido o transcripcion por lotes en dispositivos moviles.
- Procesamiento de audio multilingue en coreano, chino, japones e ingles: el modelo cubre los idiomas etiquetados y mantiene 0.00% de diferencia de WER frente a FP32 en el decoder.
- Pipelines de transcripcion por lotes en servidores con aceleradores Qualcomm: el formato de binarios QNN y la integracion con onnxruntime-qnn facilitan el despliegue en entornos con NPU Hexagon.
- Prototipado de ASR en entornos de bajo consumo: el tamano de 2.1 GB del repositorio y la cuantizacion W8A16 reducen el uso de memoria frente al modelo FP32.
- Evaluacion de cuantizacion y paridad numerica: el modelo sirve como referencia para validar tecnicas W8A16 en Whisper, dado que el autor reporta paridad char-exact y 0.00% de diferencia de WER.

## Benchmarks y rendimiento

Datos proporcionados por el autor, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo burst):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder (30 s, 2 shards) | QCS6490 DragonWing | W8A16 | 1.15 GB | 5695.1 ms | Char-exact vs FP32 |
| Decoder (32L, AR=1) | QCS6490 DragonWing | W8A16 | 814.9 MB | 3.79 tokens/s (EN) / 3.78 (KO) | 0.00% WER diff vs FP32 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 2.1 GB y los binarios QNN suman aproximadamente 1.96 GB (encoder 1.15 GB + decoder 814.9 MB).
- GPU recomendadas: no aplica; el modelo esta orientado a NPU Qualcomm Hexagon (HTP v68). No se documenta soporte para GPU NVIDIA o AMD.
- Cabe en consumer GPU: no disponible; el artefacto esta empaquetado para onnxruntime-qnn y no se indica compatibilidad con CUDA.
- Opciones de despliegue: onnxruntime con onnxruntime-qnn (backend QNN para Hexagon). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: encoder 5695.1 ms por ventana de 30 s; decoder 3.79 tokens/s en ingles y 3.78 tokens/s en coreano, medidos en QCS6490 DragonWing.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-QC (este) | no disponible (base ~1550 M) | 30 s audio, 128 mel | Encoder 5695.1 ms; decoder 3.79 tok/s en QCS6490; paridad 0.00% WER vs FP32 | Apache-2.0 | Hugging Face, onnxruntime-qnn |
| openai/whisper-large-v3 (FP32) | ~1550 M | 30 s audio, 128 mel | No disponible en esta ficha | Apache-2.0 | Hugging Face |
| Otras cuantizaciones de Whisper large-v3 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo esta empaquetado exclusivamente para NPU Qualcomm Hexagon con onnxruntime-qnn; no es portable a GPU o CPU sin reconversion.
- La cuantizacion W8A16 puede introducir diferencias numericas frente a FP32 en entradas fuera de la distribucion evaluada, aunque el autor reporta paridad char-exact y 0.00% WER diff en sus pruebas.
- La ventana de audio esta limitada a 30 s con 128 bandas mel; audios mas largos requieren segmentacion.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni limitaciones de idioma mas alla de los idiomas etiquetados (en, ko, zh, ja, multilingual).
- La licencia Apache-2.0 permite uso comercial, pero se debe consultar el archivo NOTICE del repositorio.
- El proyecto es una iniciativa comunitaria independiente y no esta afiliado ni respaldado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria practicamente nula.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/whisper-large-v3-QC
- Modelo base: https://huggingface.co/openai/whisper-large-v3/tree/06f233fe06e710322aca913c1bc4249a0d71fce1
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, sin URL directa disponible)
- Repositorio de assets: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
