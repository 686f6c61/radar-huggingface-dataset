# Xylolabs/Qwen3-VL-8B-Thinking-QC

## Resumen

Qwen3-VL-8B-Thinking-QC es una version cuantizada del modelo multimodal Qwen/Qwen3-VL-8B-Thinking, publicada por Xylolabs y empaquetada como binarios de contexto QNN (Qualcomm Neural Network) para ejecutarse en la NPU Hexagon de Qualcomm. El modelo base es un modelo de vision-lenguaje de 8.000 millones de parametros desarrollado por el equipo Qwen (Alibaba), orientado a tareas de razonamiento multimodal con modo de pensamiento (etiquetas think).

La relevancia de esta version radica en que traslada un modelo de 8B con capacidad de vision a hardware de borde con NPU Hexagon, algo poco habitual: incluye un codificador visual cuantizado W8A16 a resolucion 384x384 y un decodificador de texto W4A16 con KV cache en UINT8 y longitud de contexto de 1024 tokens. El repositorio ocupa 10,0 GB y se distribuye bajo licencia Apache-2.0.

Es un proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm, pensado para desarrolladores que quieran desplegar inferencia multimodal local en dispositivos con acelerador Hexagon (por ejemplo, la plataforma QCS6490 DragonWing).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo vision-lenguaje transformer (base Qwen3-VL-8B-Thinking); empaquetado como binarios QNN para NPU Hexagon |
| Parametros totales | Aproximadamente 8.000 millones (segun el nombre del modelo base; no se detalla desglose en la model card) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 1024 tokens en esta version cuantizada (`ctx_len=1024`) |
| Tipos de cuantizacion | Vision encoder W8A16; text decoder W4A16 con KV cache UINT8 |
| Idiomas soportados | Ingles (en), chino (zh), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (ONNX/QNN, libreria onnxruntime con backend onnxruntime-qnn) |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-8B-Thinking pertenece a la familia Qwen3-VL, modelos transformer multimodales que procesan imagen y texto para generar respuestas, con un modo de razonamiento explicito (etiquetas think) que permite al modelo elaborar cadenas de pensamiento antes de responder. Esta version QC no reentrena el modelo: es una cuantizacion del checkpoint `92f3c4b4fead` de Qwen/Qwen3-VL-8B-Thinking, convertida a binarios de contexto QNN compatibles con el runtime onnxruntime-qnn.

La cuantizacion aplica precision mixta: el codificador visual usa W8A16 a 384x384 (binario de 760,7 MB) y el decodificador de texto usa W4A16 con KV cache en UINT8 (binario de 4.293,5 MB con `AR=1`). El contexto de texto se limita a 1024 tokens en esta configuracion. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de imagenes y texto (pipeline `image-text-to-text`).
- Modo de pensamiento (etiquetas think) heredado del modelo base Qwen3-VL-8B-Thinking, orientado a razonamiento paso a paso.
- Comprension de imagenes: descripcion, respuesta a preguntas visuales y extraccion de informacion de la imagen (a resolucion de entrada 384x384 en esta version).
- Capacidades multilingues limitadas a ingles, chino y coreano segun la model card.
- Inferencia acelerada en NPU Hexagon mediante binarios QNN y el backend onnxruntime-qnn.
- No se documentan en la informacion disponible capacidades de tool calling, function calling ni comportamiento agentico especifico de esta version cuantizada.

## Casos de uso

- Asistente visual en dispositivos de borde: el modelo puede describir imagenes o responder preguntas sobre ellas ejecutandose en la NPU Hexagon de un SoC como QCS6490, sin depender de la nube, con latencias de vision de 924,3 ms por imagen.
- Clasificacion y triaje de imagenes en camaras o sensores industriales: el codificador visual W8A16 a 384x384 permite procesar capturas y generar una descripcion textual que alimente un sistema de alertas.
- Accesibilidad en dispositivos empotrados: generacion de descripciones de imagenes en ingles, chino o coreano para usuarios con discapacidad visual en hardware de bajo consumo.
- Procesamiento de documentos cortos con imagen: con contexto de 1024 tokens, el modelo es adecuado para turnos breves de pregunta-respuesta sobre una imagen o un recorte de documento.
- Prototipado de pipelines multimodales en NPU: util para evaluar el rendimiento real de un modelo de 8B cuantizado en Hexagon antes de decidir un despliegue en produccion.
- Investigacion en cuantizacion para NPU: sirve como referencia reproducible de cuantizacion W4A16/W8A16 con binarios QNN y benchmarks publicados en QCS6490.
- Asistencia de campo en modo sin conexion: un operario puede consultar el modelo sobre una foto de un equipo o etiqueta, con la limitacion de contexto y de idiomas indicada.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, vision 384x384 y texto con `ctx_len=1024`):

| Componente | Hardware | Precision | Binario | Velocidad / Latencia | RSS / Temp |
|---|---|---|---|---|---|
| Vision tower | QCS6490 DragonWing | W8A16 | 760,7 MB | 924,3 ms | 639 MB / 52,0 °C |
| Text decoder | QCS6490 DragonWing | W4A16 + KV UINT8 | 4.293,5 MB (`AR=1`) | `pp128` 61,41 tok/s / `tg32` 2,61 tok/s | 604 MB / 52,0 °C |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor remite a BENCHMARKS.md y al repositorio XylolabsInc/npu-benchmarks para el desglose completo.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon de Qualcomm con soporte QNN (el benchmark se midio en QCS6490 DragonWing, Hexagon HTP v68).
- Peso en disco de los binarios: aproximadamente 10,0 GB de repositorio; vision tower 760,7 MB y text decoder 4.293,5 MB.
- Memoria RSS medida durante la inferencia: 639 MB para la torre de vision y 604 MB para el decodificador de texto.
- No cabe en GPU consumer generica: los binarios son especificos de QNN/Hexagon y no se distribuyen pesos en safetensors ni GGUF para ejecucion en CUDA o CPU.
- Opciones de despliegue: onnxruntime con onnxruntime-qnn (`pip install onnxruntime onnxruntime-qnn numpy "tokenizers<1" pillow huggingface-hub`), descarga con `hf download` y ejecucion mediante el script incluido `run_qwen3_vl_qc.py`.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI para esta version.
- Rendimiento observado: 924,3 ms por imagen en vision; 61,41 tokens/s en prefill (`pp128`) y 2,61 tokens/s en generacion (`tg32`) sobre QCS6490.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables en el mismo hardware (QCS6490 / Hexagon HTP v68), por lo que la comparativa cuantitativa no esta disponible.

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-8B-Thinking-QC | ~8B | 1024 tokens | QNN / onnxruntime-qnn | Apache-2.0 | Cuantizado W8A16 vision + W4A16 texto, NPU Hexagon |
| Qwen/Qwen3-VL-8B-Thinking (base) | ~8B | No disponible en esta ficha | Pesos originales de Qwen | Apache-2.0 | Modelo sin cuantizar; contexto completo del base |
| Otros modelos de vision-lenguaje en NPU Hexagon | No disponible | No disponible | QNN | No disponible | No se han encontrado datos comparables en la informacion disponible |

## Limitaciones y advertencias

- Contexto muy reducido: `ctx_len=1024` tokens en esta version, lo que limita conversaciones multi-turno largas y documentos extensos.
- Resolucion de vision fija a 384x384 en el codificador W8A16, con perdida de detalle en imagenes de alta resolucion.
- Idiomas limitados a ingles, chino y coreano; no se garantiza rendimiento en castellano.
- La cuantizacion W4A16 del decodificador puede degradar la calidad de generacion y el razonamiento respecto al modelo base sin cuantizar; no se publican evaluaciones de calidad comparativas.
- Riesgo de alucinacion inherente a los modelos de lenguaje y vision-lenguaje, agravado por la cuantizacion agresiva.
- Dependencia de hardware Qualcomm Hexagon: los binarios QNN no son portables a GPU NVIDIA, AMD ni CPU convencional.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Numero de descargas muy bajo (31) y sin likes, lo que indica un proyecto reciente y poco validado por la comunidad.
- Licencia Apache-2.0 heredada del modelo base; se recomienda revisar NOTICE y LICENSE del repositorio antes de uso comercial.
- No se documentan capacidades de tool calling ni agenticas especificas de esta version.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Thinking-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Thinking
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-vl-8b-thinking-qc/
- Benchmarks del proyecto: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio relacionado del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
