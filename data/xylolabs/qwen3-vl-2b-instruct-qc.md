# Xylolabs/Qwen3-VL-2B-Instruct-QC

## Resumen

Xylolabs/Qwen3-VL-2B-Instruct-QC es una cuantización y empaquetado para NPU de Qualcomm (Hexagon) del modelo multimodal Qwen3-VL-2B-Instruct de Alibaba Qwen. El repositorio no redistribuye pesos en formato safetensors ni GGUF, sino binarios de contexto QNN (Qualcomm Neural Network) listos para ejecutarse con `onnxruntime-qnn` sobre aceleradores Hexagon HTP, con un codificador visual cuantizado en W8A16 a resolución 384x384 y un decodificador de texto en W4A16 con caché KV en UINT8 y longitud de contexto limitada a 1024 tokens.

El interés de esta ficha es práctico: permite ejecutar un modelo visión-lenguaje de 2B parámetros en hardware Qualcomm de gama edge (el autor reporta mediciones sobre QCS6490 DragonWing con HTP v68) sin necesidad de GPU dedicada. El repositorio ocupa 3,0 GB y se distribuye bajo licencia Apache-2.0 heredada del modelo base. Es un proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; modelo base Qwen3-VL-2B-Instruct (visión-lenguaje) empaquetado como binarios QNN para Hexagon NPU |
| Parametros totales | 2B (según el nombre del modelo base; desglose no disponible) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en el decodificador de texto) |
| Tipos de cuantizacion | Codificador visual W8A16; decodificador de texto W4A16 con caché KV UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (QNN context binaries) para onnxruntime-qnn; no safetensors ni GGUF |
| Resolucion de vision | 384x384 |
| Libreria | onnxruntime (onnxruntime-qnn) |
| Tamano del repo | 3,0 GB |
| Hardware objetivo | Qualcomm Hexagon NPU (HTP), probado en QCS6490 DragonWing (HTP v68) |

## Arquitectura y entrenamiento

El repositorio es una conversión de formato y cuantización, no un entrenamiento nuevo. El modelo base es Qwen/Qwen3-VL-2B-Instruct (commit `89644892e4d85e24eaac8bacfd4f463576704203`), un modelo visión-lenguaje de 2B parámetros de la familia Qwen3-VL. Xylolabs lo compila a binarios de contexto QNN para el Hexagon Tensor Processor de Qualcomm, con el codificador visual en precisión W8A16 y el decodificador de texto en W4A16, más una caché KV cuantizada a UINT8.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF o DPO. Tampoco se documentan innovaciones técnicas del empaquetado más allá de la propia cuantización y del uso del modo `burst` del HTP en las mediciones. El decodificador se ejecuta con `AR=1` (un token autoregresivo por paso) en el benchmark reportado.

## Capacidades

- Generación de texto e imagen-a-texto (pipeline `image-text-to-text`): descripción de imágenes, respuesta a preguntas visuales y conversación multimodal.
- Conversación multi-turno dentro del límite de 1024 tokens de contexto.
- Comprensión de imágenes a resolución 384x384.
- Capacidades multilingües limitadas a inglés, chino y coreano según los metadatos del repositorio.
- Ejecución en NPU Qualcomm Hexagon mediante `onnxruntime-qnn`, con un script de ejemplo (`run_qwen3_vl_qc.py`) que acepta imagen y prompt.
- No se documentan en la información disponible soporte de tool calling, function calling, modo de razonamiento extendido, audio ni agentes multi-paso.

## Casos de uso

- Asistencia visual en dispositivos edge: el modelo puede describir o responder preguntas sobre imágenes capturadas por una cámara en un dispositivo con SoC Qualcomm (por ejemplo, QCS6490), ejecutándose íntegramente en la NPU Hexagon sin GPU dedicada.
- Etiquetado automático de imágenes en campo: clasificación y generación de descripciones breves en aplicaciones de inspección o inventario donde el contexto de 1024 tokens es suficiente para prompts cortos.
- Accesibilidad en dispositivos móviles o embebidos: descripción de escenas para usuarios con discapacidad visual en hardware de bajo consumo, aprovechando la latencia de 710,2 ms del codificador visual medida en QCS6490.
- Prototipado de aplicaciones de visión-lenguaje en robótica o IoT industrial: integración de un VLM de 2B parámetros en un pipeline local con `onnxruntime-qnn` para consultas sobre imágenes de sensores.
- Chat multimodal ligero en inglés, chino o coreano: atención al cliente o asistentes de producto en esos tres idiomas con respuestas de una sola imagen y contexto corto.
- Evaluación y benchmarking de NPUs Qualcomm: el repositorio sirve como referencia reproducible para medir latencia y throughput de un VLM cuantizado en Hexagon HTP v68 en modo `burst`.

## Benchmarks y rendimiento

Mediciones publicadas por el autor sobre QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, visión 384x384 y texto con `ctx_len=1024`):

| Componente | Hardware | Precision | Binario | Latencia / Throughput | RSS / Temp |
|---|---|---|---|---|---|
| Vision tower | QCS6490 DragonWing | W8A16 | 551,7 MB | 710,2 ms | 245 MB / 48,4 °C |
| Text decoder | QCS6490 DragonWing | W4A16 + UINT8 KV | 1.076,4 MB (`AR=1`) | `pp128` 186,58 / `tg32` 7,19 tokens por segundo | 265 MB / 48,4 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible; los únicos datos son de latencia, throughput y consumo de memoria en el hardware citado.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon (HTP). Las mediciones se realizaron en QCS6490 DragonWing con HTP v68 en modo `burst`.
- Memoria: el repositorio ocupa 3,0 GB; en ejecución, el autor reporta RSS de 245 MB para el codificador visual y 265 MB para el decodificador de texto.
- No está pensado para GPU consumer (RTX 4090, etc.) ni para A100/H100: los binarios son específicos de QNN/Hexagon y no se distribuyen pesos en safetensors ni GGUF.
- Despliegue: `onnxruntime` + `onnxruntime-qnn`, con dependencias `numpy`, `tokenizers`, `pillow` y `huggingface-hub`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 710,2 ms por imagen en el codificador visual; 186,58 tokens/s en prefill de 128 tokens (`pp128`) y 7,19 tokens/s en generación (`tg32`) en el decodificador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-2B-Instruct-QC | 2B | 1024 tokens | Binarios QNN para Hexagon NPU | Apache-2.0 | Hugging Face (72 descargas) |
| Qwen/Qwen3-VL-2B-Instruct (base) | 2B | No disponible en esta ficha | Pesos originales para GPU/CPU | Apache-2.0 | Hugging Face |
| Otros VLM de ~2B (p. ej. familia PaliGemma, SmolVLM) | ~2B | No disponible | Safetensors/GGUF para GPU/CPU | Variable | Hugging Face |

La comparativa se limita al modelo base y a alternativas de tamaño similar; no se dispone en la información proporcionada de datos de rendimiento de esos modelos para comparar calidad. La diferencia clave de esta variante es el formato QNN para NPU Qualcomm, que la hace útil solo en ese ecosistema.

## Limitaciones y advertencias

- Contexto muy limitado: 1024 tokens, insuficiente para conversaciones largas, documentos extensos o prompts con muchas imágenes.
- Resolución de visión fija en 384x384: se pierde detalle en imágenes de alta resolución o con texto pequeño.
- Solo tres idiomas (en, zh, ko); no hay soporte declarado de español.
- Formato específico de Qualcomm Hexagon: no ejecutable en GPU NVIDIA/AMD ni en CPU convencional sin conversión adicional.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Riesgo de alucinación inherente a un VLM de 2B parámetros; no se han publicado evaluaciones de calidad en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar el archivo NOTICE del repositorio por obligaciones de atribución.
- El repositorio tiene muy poca tracción (72 descargas, 0 likes) y fue creado en diciembre de 2026; la madurez y el mantenimiento no están garantizados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Commit del modelo base referenciado: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct/tree/89644892e4d85e24eaac8bacfd4f463576704203
- Benchmarks detallados: BENCHMARKS.md (en el propio repositorio)
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
