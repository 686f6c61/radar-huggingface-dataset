# Xylolabs/Qwen3-VL-4B-Instruct-QC

## Resumen

Qwen3-VL-4B-Instruct-QC es una version cuantizada del modelo multimodal Qwen3-VL-4B-Instruct de Alibaba Qwen, publicada por Xylolabs como binarios de contexto QNN para la NPU Qualcomm Hexagon. El modelo original es un transformer vision-language de 4.000 millones de parametros que acepta imagen y texto y genera texto, con licencia Apache-2.0.

La version QC incluye un codificador de vision W8A16 a resolucion 384x384 y un decodificador de texto W4A16 con KV cache en UINT8, empaquetados para ejecutarse con ONNX Runtime QNN. Se distribuye en formato ONNX y ocupa 5,5 GB en el repositorio.

Su relevancia es practica: permite ejecutar un modelo vision-language de 4B en placas con NPU Hexagon sin GPU, con un consumo de memoria medido por debajo de 500 MB en tiempo de ejecucion y una velocidad de generacion de 4,28 tokens/s en el dispositivo de pruebas. Es una alternativa para prototipado y despliegue en edge con aceleracion QNN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language multimodal (codificador de vision + decodificador de texto) |
| Parametros totales | ~4.000 millones (modelo base Qwen3-VL-4B-Instruct) |
| Parametros activos | No disponible |
| Longitud de contexto | 1024 tokens (ctx_len en esta version) |
| Tipos de cuantizacion | Vision: W8A16; texto: W4A16 con KV cache UINT8 |
| Idiomas soportados | Ingles (en), chino (zh), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / QNN context binaries (onnxruntime-qnn) |

## Arquitectura y entrenamiento

Qwen3-VL-4B-Instruct-QC hereda la arquitectura del Qwen3-VL-4B-Instruct: un modelo multimodal compuesto por un codificador de vision y un decodificador de texto de tipo transformer, disenado para tareas image-text-to-text. El modelo base de Alibaba Qwen se entrena con instrucciones (sufijo Instruct) y soporta entrada de imagen y texto con salida de texto.

La contribucion de Xylolabs es la cuantizacion y empaquetado especifico para Qualcomm Hexagon NPU (HTP v68), con binarios QNN separados por componente: el vision tower en W8A16 (560,7 MB) y el text decoder en W4A16 con KV cache en UINT8 (2.272,3 MB con AR=1). El modelo se ejecuta mediante ONNX Runtime con el execution provider QNN. No se dispone de datos sobre los datos de entrenamiento del modelo base ni sobre el proceso de cuantizacion (calibracion, dataset o metodologia) en la informacion proporcionada.

## Capacidades

- Generacion de texto condicionada a imagen y texto (image-text-to-text).
- Descripcion de imagenes, respuesta a preguntas visuales y tareas multimodal basicas.
- Generacion de texto en ingles, chino y coreano.
- Ejecucion en NPU Qualcomm Hexagon mediante ONNX Runtime QNN, sin necesidad de GPU.
- Soporte de cuantizacion a 4 y 8 bits para reducir huella de memoria.
- No se documenta soporte explicito de tool calling, function calling, agentes, vision de video, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Descripcion de imagenes en dispositivos edge: el modelo recibe una imagen 384x384 y un prompt y genera una descripcion en texto, ejecutandose en la NPU Hexagon de una placa QCS6490 con memoria RSS de 462 MB en el codificador de vision.
- Asistencia visual en aplicaciones moviles o embebidas: mediante `run_qwen3_vl_qc.py` se integra un flujo imagen-pregunta-respuesta en Python sobre ONNX Runtime QNN.
- Prototipado de aplicaciones de accesibilidad (descripcion de escenas) en hardware sin GPU.
- Evaluacion de cuantizacion W4A16/W8A16: util como referencia para medir el impacto de la cuantizacion en calidad y velocidad en NPU Qualcomm.
- Clasificacion o etiquetado asistido de imagenes en el dispositivo, con la ventana de contexto de 1024 tokens para prompts y respuestas cortas.
- Validacion y benchmarking de pipeline QNN: el repositorio incluye benchmarks y scripts para medir latencia y throughput en HTP v68.
- Integracion en pipelines de borde con requisitos de temperatura y memoria: RSS de 439-462 MB y 50,0 °C medidos en el dispositivo de pruebas.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, vision 384x384 y ctx_len=1024):

| Componente | Hardware | Precision | Binario | Velocidad / Latencia | RSS / Temp |
|---|---|---|---|---|---|
| Vision tower | QCS6490 DragonWing | W8A16 | 560,7 MB | 704,7 ms | 462 MB / 50,0 °C |
| Text decoder | QCS6490 DragonWing | W4A16 + UINT8 KV | 2.272,3 MB (AR=1) | pp128: 85,06 tokens/s; tg32: 4,28 tokens/s | 439 MB / 50,0 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon (HTP v68), probado en QCS6490 DragonWing.
- Tamano de binarios: vision tower 560,7 MB; text decoder 2.272,3 MB (AR=1) en precision W4A16.
- Memoria de ejecucion medida: aproximadamente 462 MB (vision) y 439 MB (texto) de RSS.
- No esta disponible para GPU consumer: es un paquete ONNX Runtime QNN especifico para NPU Qualcomm.
- Despliegue: ONNX Runtime con `onnxruntime-qnn`; requiere `fastrpc` 1.0.7 y `fastrpc-dev` en la placa.
- Instalacion: `pip install onnxruntime onnxruntime-qnn numpy "tokenizers<1" pillow huggingface-hub` y descarga con `hf download`.
- Fichero de ejecucion incluido: `run_qwen3_vl_qc.py` y `qnn_multipd.py`.
- Latencia/throughput conocidos: 704,7 ms de vision tower; 85,06 tokens/s en prefill (pp128) y 4,28 tokens/s en generacion (tg32).
- Temperatura medida: 50,0 °C.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-4B-Instruct-QC | ~4B | 1024 tokens | ONNX/QNN, NPU Hexagon | Apache-2.0 | Hugging Face (108 descargas) |
| Qwen/Qwen3-VL-4B-Instruct | ~4B | No disponible en la informacion | Pesos originales (safetensors, segun convencion de Qwen) | Apache-2.0 | Hugging Face |
| Otros modelos de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks cuantitativos en la informacion proporcionada para comparar calidad frente al modelo base u otras alternativas de 4B.

## Limitaciones y advertencias

- La ventana de contexto se limita a 1024 tokens en esta version, lo que restringe prompts largos y conversaciones multi-turno extensas.
- La resolucion de la vision tower es 384x384, insuficiente para detalles finos o texto pequeno en imagenes.
- La cuantizacion W4A16/W8A16 puede degradar la precision frente al modelo base; no se publican evaluaciones de calidad.
- Solo cubre tres idiomas (ingles, chino, coreano); no se documenta castellano.
- Requiere hardware Qualcomm Hexagon y `onnxruntime-qnn`; no es portable a GPU sin reconvertir los pesos.
- El proyecto es independiente y no esta afiliado ni avalado por Qualcomm Incorporated.
- Descargas e interacciones muy bajas (108 descargas, 0 likes) en la fecha de consulta; el ecosistema de soporte es minimo.
- Riesgo de alucinacion propio de modelos generativos de 4B, no cuantificado en la model card.
- El modelo base es Instruct pero no se documenta alineacion (RLHF/DPO) ni filtros de seguridad en esta version.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-4b-instruct-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de utilidades BFP-GPTQ (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
