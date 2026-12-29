# Xylolabs/Qwen3-ASR-1.7B-QC

## Resumen

Qwen3-ASR-1.7B-QC es una version cuantizada y empaquetada para el NPU Hexagon de Qualcomm del modelo de reconocimiento automatico del habla Qwen3-ASR-1.7B de Qwen. La publica Xylolabs como proyecto comunitario independiente, sin afiliacion con Qualcomm, y distribuye los pesos como context binaries de QNN que se ejecutan mediante ONNX Runtime con el proveedor QNN.

El paquete resuelve la inferencia de ASR en dispositivos con NPU Hexagon (por ejemplo, el QCS6490 DragonWing con HTP v68), donde no es practico ejecutar el modelo en FP32 o en GPU. Combina un codificador de audio de 24 capas con ventana de 8 segundos en W8A16 y un decodificador Qwen3 de 28 capas en W8A16 con KV cache en UINT8 y longitud de contexto de 512, lo que reduce el tamano del repositorio a 4,2 GB frente a los pesos originales.

Su relevancia radica en que demuestra un flujo completo de transcripcion multilingue (ingles, coreano, chino, japones) sobre hardware de borde Qualcomm con metricas publicadas de latencia y paridad numerica frente a FP32, algo poco habitual en el ecosistema de modelos ASR abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio de 24 capas (ventana de 8 s) + decodificador Qwen3 de 28 capas, en formato QNN context binary |
| Parametros totales | 1.7B (modelo base Qwen3-ASR-1.7B) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 512 tokens en el decodificador |
| Tipos de cuantizacion | W8A16 en codificador y decodificador; KV cache en UINT8 |
| Idiomas soportados | Ingles, coreano, chino, japones, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | QNN context binaries consumidos via onnxruntime-qnn (repo de 4,2 GB) |

## Arquitectura y entrenamiento

La ficha no documento el entrenamiento del modelo base, por lo que no hay datos disponibles sobre numero de tokens, composicion del dataset ni uso de RLHF o DPO. Lo que si se describe es la arquitectura del paquete publicado: un codificador de audio de 24 capas que procesa ventanas de 8 segundos y un decodificador autorregresivo Qwen3 de 28 capas con KV cache en UINT8 y contexto de 512 tokens. Ambos componentes se compilan como context binaries para el NPU Hexagon (HTP v68 en el caso medido) y se invocan a traves de ONNX Runtime con el execution provider QNN.

La innovacion tecnica relevante es el empaquetado y la cuantizacion especifica para NPU: pesos en W8A16, KV cache en UINT8 y dos variantes de decodificador con distinto tamano de binario segun el factor de autoregresion (AR=1 con 1,73 GB y AR=64 con 1,42 GB). El codificador pesa 371,8 MB. Las mediciones publicadas indican una similitud coseno de 0,9962 frente a FP32 en el codificador y transcripciones identicas a FP32 en clips de coreano e ingles.

## Capacidades

- Reconocimiento automatico del habla multilingue en ingles, coreano, chino y japones.
- Procesamiento de audio por ventanas de 8 segundos con el codificador de 24 capas.
- Generacion autorregresiva de transcripciones con el decodificador Qwen3 de 28 capas.
- Ejecucion en NPU Qualcomm Hexagon mediante ONNX Runtime QNN.
- Dos modos de decodificador (AR=1 y AR=64) con binarios de distinto tamano.
- No se documentan capacidades de tool calling, agentes, vision, audio de salida ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Transcripcion en dispositivos de borde con NPU Qualcomm: el paquete se ejecuta sobre el Hexagon HTP del QCS6490 DragonWing con 204,2 ms de latencia para una ventana de audio de 8 segundos, adecuado para equipos industriales o embebidos sin GPU.
- Notas de voz multilingues en coreano, chino o japones: el modelo cubre los cuatro idiomas principales con transcripciones identicas a FP32 en las pruebas publicadas, util para aplicaciones de dictado.
- Procesamiento de audio por lotes en el dispositivo: el modo AR=64 reduce el decodificador a 1,42 GB y permite mayor aprovechamiento del NPU en flujos de muchas ventanas de 8 segundos.
- Validacion de pipeline ASR en prototipos QNN: el script `run_qwen3_asr_qc.py` y las instrucciones de inicio rapido permiten integrar la transcripcion en un flujo Python con `onnxruntime-qnn` en pocos pasos.
- Transcripcion embebida en kioscos o terminales interactivos: la ventana de contexto de 512 tokens y las ventanas de audio de 8 segundos encajan con interacciones cortas y controladas.
- Evaluacion comparativa de cuantizacion W8A16: el codificador con coseno de 0,9962 frente a FP32 sirve como referencia para medir perdida de precision en otras cuantizaciones destinadas a NPU.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo burst):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Codificador de audio (8 s) | QCS6490 DragonWing | W8A16 | 371,8 MB | 204,2 ms | 0,9962 cos frente a FP32 |
| Decodificador (AR=1 / AR=64) | QCS6490 DragonWing | W8A16 + KV UINT8 | 1,73 GB / 1,42 GB | 7,92 tokens/s (KO) / 7,83 (EN) | Clips KO y EN exactos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros de ASR como WER) en la informacion disponible.

## Requisitos de hardware

- Ejecucion prevista sobre NPU Qualcomm Hexagon (HTP v68 en las mediciones del QCS6490 DragonWing); no se documenta ejecucion en GPU convencional.
- Tamano de los binarios: 371,8 MB para el codificador y 1,73 GB (AR=1) o 1,42 GB (AR=64) para el decodificador, sobre un repositorio de 4,2 GB.
- No cabe en GPU de consumo mediante el formato QNN; para GPU habria que recurrir al modelo base Qwen3-ASR-1.7B en otros formatos.
- Despliegue mediante `onnxruntime` y `onnxruntime-qnn` con el execution provider QNN; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Velocidad medida de 7,92 tokens/s en coreano y 7,83 tokens/s en ingles; latencia de 204,2 ms por ventana de audio de 8 segundos en el codificador.
- Requiere `tokenizers<1` y `huggingface-hub` para el flujo de descarga y ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-ASR-1.7B-QC | 1.7B | 512 tokens | W8A16, QNN context binaries | Apache-2.0 | Hugging Face, 74 descargas |
| Qwen/Qwen3-ASR-1.7B | 1.7B | no disponible | Pesos originales (precision no detallada en esta ficha) | Apache-2.0 | Hugging Face |
| Otros modelos ASR de 1-2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos ni de otros modelos equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete esta orientado exclusivamente a NPU Qualcomm Hexagon; no es portable a GPU, CPU o aceleradores de otros fabricantes en este formato.
- La longitud de contexto del decodificador es de 512 tokens, suficiente para transcripciones cortas pero limitada para audios largos sin troceado previo.
- El codificador procesa ventanas de 8 segundos; audios mas largos deben segmentarse externamente.
- Cuantizacion W8A16 y KV UINT8 implican una perdida de precision frente a FP32, aunque el autor reporta coseno de 0,9962 en el codificador y transcripciones exactas en los clips de KO y EN analizados.
- No hay garantias de comportamiento equivalente a FP32 en idiomas o acentos no validados en las pruebas del autor; los sesgos conocidos del modelo base no se documentan.
- Riesgo de alucinacion y errores de transcripcion inherente a los modelos ASR en audio ruidoso o con hablantes superpuestos; no se publican tasas de WER.
- La licencia Apache-2.0 se hereda del modelo base Qwen3-ASR-1.7B; el proyecto se declara comunitario e independiente de Qualcomm, cuya marca se menciona en los avisos.
- El script `run_qwen3_asr_qc.py` se reemplazo el 2026-12-29; ahora termina con error si el NPU rechaza un archivo de pesos (la version anterior podia colgar la placa), por lo que conviene usar la version actual.
- El modelo base se fija a un commit concreto (`7278e1e70fe2`), lo que puede dificultar la reproducibilidad si dicho commit cambia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-ASR-1.7B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B/tree/7278e1e70fe206f11671096ffdd38061171dd6e5
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-asr-1.7b-qc/
- Repositorio de benchmarks del NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de assets y empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark completo: BENCHMARKS.md (enlazado desde la model card)
