# Xylolabs/Qwen3-VL-4B-Instruct-QC

## Resumen

Qwen3-VL-4B-Instruct-QC es una cuantizacion en binarios de contexto QNN del modelo multimodal Qwen3-VL-4B-Instruct de Qwen (Alibaba), publicada por Xylolabs para su ejecucion en la NPU Hexagon de Qualcomm. El paquete incluye un codificador de vision a 384x384 en W8A16 y un decodificador de texto en W4A16 con KV en UINT8 y una longitud de contexto de 1024 tokens. El modelo resuelve tareas de imagen-a-texto (descripcion de imagenes, respuesta visual a preguntas) sobre hardware movil y de borde con aceleracion NPU.

Su relevancia radica en que traslada un modelo de vision-lenguaje de 4.000 millones de parametros a un formato ejecutable con ONNX Runtime QNN, algo poco comun en el ecosistema de modelos abiertos, que mayoritariamente se distribuye en safetensors o GGUF para GPU. El repositorio ocupa 5,5 GB e incluye scripts de ejecucion y documentacion de benchmarks medidos sobre un QCS6490 DragonWing. La licencia Apache-2.0 heredada del modelo base permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador de vision + decodificador de texto), cuantizado para QNN; detalles internos no disponibles |
| Parametros totales | 4.000 millones (heredados de Qwen3-VL-4B-Instruct) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en los binarios QNN) |
| Tipos de cuantizacion | W8A16 en el codificador de vision, W4A16 + KV en UINT8 en el decodificador de texto; modelo base quantized |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN consumidos via ONNX Runtime (onnxruntime-qnn); tamano del repo 5,5 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-4B-Instruct es un modelo de vision-lenguaje que combina un codificador de vision con un decodificador de lenguaje basado en transformer. Xylolabs no modifica el entrenamiento del modelo base: aplica una cuantizacion post-entrenamiento orientada a la NPU Hexagon, generando binarios de contexto QNN para el codificador de vision (W8A16, 560,7 MB) y el decodificador de texto (W4A16 con KV en UINT8, 2.272,3 MB con AR=1).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineacion (RLHF/DPO) ni innovaciones tecnicas añadidas en la cuantizacion mas alla de las precisiones y formatos indicados. El modelo base se referencia en el commit `ebb281ec70b0` de Qwen/Qwen3-VL-4B-Instruct.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text): descripcion de imagenes y respuesta a preguntas visuales.
- Razonamiento multimodal limitado por la ventana de contexto efectiva de 1024 tokens.
- Soporte multilingue en ingles, chino y coreano.
- Encoder de vision con entrada fijada a 384x384 pixeles en esta cuantizacion.
- Ejecucion en NPU Hexagon mediante ONNX Runtime QNN, con modo `burst`.
- Capacidades de tool calling, agentes o modo de razonamiento extendido: no disponibles en esta distribucion.

## Casos de uso

- Asistentes en dispositivos de borde: ejecutar reconocimiento visual (descripcion de fotos o documentos) localmente en hardware con NPU QCS6490 sin depender de la nube, con latencias de codificacion de imagen de unos 580 ms.
- Captura de formularios: extraer texto estructurado de capturas o fotos en dispositivos de campo, usando el encauce 384x384 y prompts de extraccion.
- Moderacion local de imagenes: clasificar y describir contenido en el propio dispositivo antes de subirlo, cumpliendo requisitos de privacidad de datos.
- Aplicaciones de accesibilidad: descripcion de escenas en voz alta en dispositivos moviles con NPU, con un throughput de generacion de ~4,3 tokens/s suficiente para respuestas cortas.
- Asistentes en vehiculos o kioscos: responder consultas visuales sencillas con prompts de hasta 1024 tokens en equipos con Qualcomm Hexagon.
- Prototipado de vision-lenguaje en entornos QNN: validar pipelines de inferencia embebida antes de integrar un modelo mayor, usando los scripts de `run_qwen3_vl_qc.py` como referencia.

## Benchmarks y rendimiento

Medidas proporcionadas por el autor sobre QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, vision 384x384 + texto ctx_len=1024):

| Componente | Hardware | Precision | Binario | Velocidad / latencia | RSS / temp. |
|---|---|---|---|---|---|
| Vision tower | QCS6490 DragonWing | W8A16 | 560,7 MB | 704,7 ms | 462 MB / 50,0 °C |
| Text decoder | QCS6490 DragonWing | W4A16 + KV UINT8 | 2.272,3 MB (AR=1) | prefill 128 tokens: 85,06 tokens/s; generacion 32 tokens: 4,28 tokens/s | 439 MB / 50,0 °C |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon, medido sobre QCS6490 DragonWing (HTP v68). Requiere entorno con ONNX Runtime QNN.
- Memoria: binarios de 560,7 MB (vision) y 2.272,3 MB (texto); huella RSS medida de 462 MB y 439 MB respectivamente en ejecucion.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable directamente; estos binarios QNN estan orientados a NPU Hexagon y no se documenta ejecucion en GPU.
- Consumo de memoria del repo: 5,5 GB en disco.
- Opciones de despliegue: ONNX Runtime con el proveedor de ejecucion QNN (`onnxruntime-qnn`), Python con numpy, tokenizers<1, pillow y huggingface-hub.
- Latencia y throughput: 704,7 ms de codificacion de imagen; 85,06 tokens/s en prefill de 128 tokens y 4,28 tokens/s en generacion de 32 tokens en QCS6490.
- Temperatura reportada: 50,0 °C en ambos componentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia |
|---|---|---|---|---|
| Xylolabs/Qwen3-VL-4B-Instruct-QC | 4.000 M | 1024 | Binarios QNN / NPU Hexagon | Apache-2.0 |
| Qwen/Qwen3-VL-4B-Instruct (base) | 4.000 M | no disponible en esta ficha | safetensors / GPU | Apache-2.0 |
| Otras cuantizaciones QNN de modelos VL de 4B | no disponible | no disponible | QNN | no disponible |

El modelo base mantiene el contexto completo de Qwen3-VL-4B-Instruct (no disponible el valor exacto en la informacion), mientras que esta cuantizacion lo limita a 1024 tokens por restricciones del despliegue en NPU.

## Limitaciones y advertencias

- Ventana de contexto reducida a 1024 tokens: insuficiente para conversaciones largas o documentos extensos.
- Resolucion de vision fija a 384x384: se pierde detalle en imagenes de alta resolucion o texto pequeno.
- Cuantizacion W4A16 en el decodificador: degradacion no cuantificada frente al modelo base; el autor no publica evaluaciones de calidad.
- Idiomas limitados a en, zh y ko; no se declara soporte de castellano.
- Riesgo de alucinacion inherente a modelos generativos, agravado por la cuantizacion; recomendable validacion en aplicaciones sensibles.
- Requiere hardware Qualcomm Hexagon y `onnxruntime-qnn`; no es portable a GPU sin reconvertir a otro formato.
- El repositorio indica que es un proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm.
- Sin datos publicados de sesgos; uso comercial permitido por Apache-2.0 con atribucion y aviso de cambios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Guia de ejecucion de Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-4b-instruct-qc/
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-QC/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-QC/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-QC/blob/main/NOTICE
