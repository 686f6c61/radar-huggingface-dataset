# Xylolabs/Qwen3-VL-4B-Instruct-QC

## Resumen

Qwen3-VL-4B-Instruct-QC es una version cuantizada del modelo multimodal Qwen/Qwen3-VL-4B-Instruct, publicada por Xylolabs como paquetes de contexto QNN (Qualcomm Neural Network) listos para ejecutarse sobre la NPU Hexagon de Qualcomm. El repositorio contiene dos binarios: un codificador de vision a resolucion 384x384 en precision W8A16 (560,7 MB) y un decodificador de texto en W4A16 con KV cache en UINT8 (2.272,3 MB), con una longitud de contexto de 1024 tokens.

El modelo base es un transformer multimodal de 4.000 millones de parametros que acepta imagen y texto como entrada y genera texto (pipeline image-text-to-text). Su relevancia actual radica en que permite desplegar un modelo de vision-lenguaje en hardware movil o de borde con aceleracion NPU, fuera de GPUs de escritorio, a cambio de una ventana de contexto reducida y una resolucion de imagen fija.

La licencia es Apache-2.0, heredada del modelo base, y el repo ocupa 5,5 GB. El proyecto es independiente y no esta afiliado ni patrocinado por Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision encoder + text decoder), exportado a ONNX/QNN |
| Parametros totales | 4B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | Vision encoder W8A16; text decoder W4A16 con KV cache UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime QNN EP); repo de 5,5 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-4B-Instruct es un transformer multimodal compuesto por un codificador de vision y un decodificador de texto. Esta version concreta no se ha reentrenado: Xylolabs ha cuantizado y empaquetado los pesos para el backend ONNX Runtime QNN, generando binarios de contexto especificos para la NPU Hexagon (HTP v68 en el hardware de referencia). El codificador de vision opera a 384x384 en W8A16 y el decodificador de texto en W4A16 con KV cache en UINT8.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. Tampoco se detallan innovaciones de decodificacion especulativa ni atencion lineal. El unico dato tecnico de despliegue relevante es el uso de `AR=1` (auto-regresivo con un solo hilo de ejecucion) en el decodificador y el modo `burst` de la NPU en las mediciones.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y dialogos sobre contenido visual.
- Comprension de imagenes a resolucion 384x384 mediante el codificador de vision W8A16.
- Generacion de texto autoregresiva con ventana de contexto de 1024 tokens.
- Soporte multilingue limitado a ingles, chino y coreano.
- Ejecucion en NPU Hexagon de Qualcomm mediante ONNX Runtime con el execution provider QNN.
- No se documentan capacidades de tool calling, function calling, agentes, modo thinking, audio ni vision de video en la informacion disponible.

## Casos de uso

- Asistente visual en dispositivos de borde: el modelo puede ejecutarse en la NPU de un SoC Qualcomm (por ejemplo, QCS6490) para describir imagenes o responder preguntas sobre una captura en local, sin enviar datos a la nube, gracias a los binarios QNN precompilados.
- Clasificacion y etiquetado de imagenes en produccion industrial: con 704,7 ms de latencia en el codificador de vision sobre QCS6490, es viable procesar imagenes en cadena para inspeccion visual basica o generacion de metadatos.
- Accesibilidad en aplicaciones moviles: descripcion de escenas o lectura de contenido visual para usuarios con discapacidad visual, ejecutando el decodificador W4A16 en la NPU con bajo consumo (RSS de 439 MB).
- Prototipado de asistentes multimodales con contexto corto: dialogos de una o pocas interacciones sobre una imagen, donde los 1024 tokens de contexto son suficientes para una pregunta y una respuesta breve.
- Evaluacion de pipelines ONNX Runtime QNN: el repositorio sirve como referencia reproducible para medir el rendimiento de un VLM de 4B en Hexagon HTP v68 con precisiones W8A16 y W4A16.
- Integracion en sistemas embebidos con requisitos de memoria acotados: el decodificador ocupa 2.272,3 MB y el codificador 560,7 MB, lo que permite planificar el presupuesto de memoria de un dispositivo de borde.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, vision 384x384 y texto con `ctx_len=1024`):

| Componente | Hardware | Precision | Binario | Velocidad / latencia | RSS / temperatura |
|---|---|---|---|---|---|
| Vision tower | QCS6490 DragonWing | W8A16 | 560,7 MB | 704,7 ms | 462 MB / 50,0 °C |
| Text decoder | QCS6490 DragonWing | W4A16 + UINT8 KV | 2.272,3 MB (`AR=1`) | `pp128` 85,06 tokens/s; `tg32` 4,28 tokens/s | 439 MB / 50,0 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon de Qualcomm (HTP v68 en QCS6490 DragonWing); no se documenta ejecucion en GPU ni CPU.
- Memoria: el decodificador ocupa 2.272,3 MB y el codificador de vision 560,7 MB en disco; el RSS medido es de 439 MB (decodificador) y 462 MB (vision).
- No cabe en GPU de consumo por diseno: los binarios son especificos de QNN y no se distribuyen pesos en safetensors ni GGUF.
- Despliegue: ONNX Runtime con el execution provider `onnxruntime-qnn`, junto con `numpy`, `tokenizers`, `pillow` y `huggingface-hub`; el script de ejemplo es `run_qwen3_vl_qc.py`.
- Throughput medido: 85,06 tokens/s en prefill de 128 tokens (`pp128`) y 4,28 tokens/s en generacion de 32 tokens (`tg32`) con `AR=1`.
- Latencia del codificador de vision: 704,7 ms por imagen a 384x384.
- No se dispone de datos de latencia o throughput en A100, H100 ni RTX 4090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-4B-Instruct-QC (este) | 4B | 1024 | QNN / NPU Hexagon | Apache-2.0 | Hugging Face (Xylolabs) |
| Qwen/Qwen3-VL-4B-Instruct (base) | 4B | no disponible en esta ficha | Pesos originales del modelo base | Apache-2.0 | Hugging Face (Qwen) |
| Otras alternativas de VLM de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se han proporcionado datos de otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Ventana de contexto muy reducida (1024 tokens): no apta para conversaciones largas ni documentos extensos.
- Resolucion de imagen fija a 384x384: se pierde detalle en imagenes de alta resolucion.
- Solo se soportan ingles, chino y coreano; no hay soporte declarado de castellano.
- Dependencia total de hardware Qualcomm Hexagon: los binarios QNN no son portables a GPU o CPU sin reconversion.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de calidad tras la cuantizacion W4A16.
- La cuantizacion W4A16 y la KV cache UINT8 pueden degradar la precision respecto al modelo base; no hay datos publicados que cuantifiquen esa perdida.
- Licencia Apache-2.0 con NOTICE del proyecto; el proyecto es independiente y no esta afiliado a Qualcomm, cuyas marcas (Qualcomm, Dragonwing, Hexagon) estan registradas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Revision del modelo base citada: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct/tree/ebb281ec70b05090aa6165b016eac8ec08e71b17
- Benchmarks detallados: BENCHMARKS.md (incluido en el repositorio)
- Licencia: LICENSE (incluido en el repositorio)
- Aviso legal: NOTICE (incluido en el repositorio)
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
