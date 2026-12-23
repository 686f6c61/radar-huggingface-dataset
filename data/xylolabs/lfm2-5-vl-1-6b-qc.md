# Xylolabs/LFM2.5-VL-1.6B-QC

## Resumen

LFM2.5-VL-1.6B-QC es una cuantizacion para NPU de Qualcomm Hexagon del modelo multimodal LiquidAI/LFM2.5-VL-1.6B, publicada por Xylolabs. No es un modelo nuevo, sino una conversion a binarios de contexto QNN (Qualcomm Neural Network) empaquetados en ONNX Runtime con el proveedor de ejecucion `onnxruntime-qnn`, pensada para ejecutar inferencia de imagen-texto a texto directamente sobre el acelerador Hexagon HTP de SoCs Qualcomm.

El paquete incluye un codificador visual de 384x384 en precision W8A16 (596,6 MB) y un decodificador de texto en W4A16 con KV cache en UINT8 (658,2 MB), con una longitud de contexto configurada de 1024 tokens. El repositorio ocupa 2,1 GB en total e incluye scripts de ejecucion (`run_lfm2_vl_qc.py`) y documentacion de benchmarks.

Su relevancia radica en que permite desplegar un modelo vision-language de 1,6B parametros en hardware movil y de borde con NPU Qualcomm, algo poco habitual en el ecosistema abierto, donde la mayoria de cuantizaciones se orientan a GPU o CPU. La licencia heredada es LFM Open License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo base LiquidAI/LFM2.5-VL-1.6B, vision-language; codificador visual + decodificador de texto) |
| Parametros totales | 1,6B (segun nombre del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | 1024 tokens (ctx_len configurado en los binarios QNN) |
| Tipos de cuantizacion | Vision encoder W8A16; text decoder W4A16 con KV cache UINT8 |
| Idiomas soportados | Ingles, coreano, multilingue |
| Licencia | LFM Open License v1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | ONNX / binarios de contexto QNN para Qualcomm Hexagon NPU |
| Libreria | onnxruntime (con onnxruntime-qnn) |
| Tamano del repo | 2,1 GB |
| Pipeline | image-text-to-text |
| Modelo base | LiquidAI/LFM2.5-VL-1.6B (revision 919fde3d022e) |

## Arquitectura y entrenamiento

La informacion disponible corresponde a la cuantizacion, no al entrenamiento del modelo base. Se trata de un modelo vision-language con dos componentes diferenciados en el paquete: un codificador visual que procesa imagenes a 384x384 en W8A16 y un decodificador de texto en W4A16 con cache KV cuantizada a UINT8. Los binarios estan compilados como contextos QNN para el Hexagon Tensor Processor (HTP) de Qualcomm, lo que implica que la inferencia se ejecuta en la NPU del SoC y no en CPU o GPU generica.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion. Tampoco se detallan innovaciones arquitectonicas especificas (atencion lineal, decodificacion especulativa, etc.) en la informacion proporcionada. La cuantizacion emplea el formato Tensix BFP-GPTQ de Xylolabs, segun los enlaces del repositorio.

## Capacidades

- Generacion de texto a partir de imagen y texto (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales.
- Comprension visual con entrada de imagen a resolucion 384x384.
- Soporte multilingue limitado a ingles, coreano y otros idiomas etiquetados como multilingue.
- Ejecucion en NPU Qualcomm Hexagon mediante ONNX Runtime con el proveedor QNN.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido en la informacion disponible.
- No se documentan capacidades de audio ni de vision de video.

## Casos de uso

- Asistentes visuales en dispositivos moviles con SoC Qualcomm: el modelo se ejecuta en la NPU Hexagon con un codificador visual de 596,6 MB y un decodificador de 658,2 MB, lo que permite describir imagenes o responder preguntas sobre ellas sin depender de la nube.
- Accesibilidad en tiempo real: descripcion de escenas o lectura de texto en imagenes para personas con discapacidad visual, aprovechando la latencia de 761,9 ms del codificador visual en QCS6490.
- Inspeccion visual en el borde (edge): verificacion de etiquetas, productos o componentes en lineas de produccion o dispositivos de campo con conectividad limitada, usando el contexto de 1024 tokens para prompts cortos y respuestas concisas.
- Clasificacion y moderacion de imagenes en local: analisis de contenido subido por usuarios antes de enviarlo a servidores, reduciendo coste de red y exposicion de datos.
- Prototipado de aplicaciones IoT con vision: integracion en dispositivos con Qualcomm QCS6490 u otros SoC con Hexagon HTP v68 para tareas de reconocimiento y descripcion.
- Evaluacion de cuantizaciones en NPU: uso como referencia para medir throughput (`pp128` 121,32 tokens/s, `tg32` 20,70 tokens/s en QCS6490) y comparar precisiones W8A16/W4A16 en pipelines de despliegue.
- Documentacion automatica de imagenes en flujos internos: generacion de pies de foto y metadatos para archivos fotograficos en entornos sin acceso a GPU dedicada.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, vision 384x384 y texto con `ctx_len=1024`):

| Componente | Hardware | Precision | Binario | Velocidad / Latencia | RSS / Temp |
|---|---|---|---|---|---|
| Vision tower | QCS6490 DragonWing | W8A16 | 596,6 MB | 761,9 ms | 121 MB / 47,7 °C |
| Text decoder | QCS6490 DragonWing | W4A16 + UINT8 KV | 658,2 MB (AR=1) | pp128: 121,32 tokens/s; tg32: 20,70 tokens/s | 121 MB / 47,7 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos anteriores son de rendimiento y consumo en hardware concreto, no de exactitud de la tarea.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP (probado en QCS6490 DragonWing, HTP v68). No esta pensado para GPU NVIDIA ni CPU generica.
- Memoria en dispositivo: los binarios suman aproximadamente 1,25 GB (596,6 MB vision + 658,2 MB texto); el RSS medido en QCS6490 es de 121 MB durante la inferencia.
- No cabe en GPU de consumo en este formato: los pesos son binarios QNN especificos de Hexagon, no safetensors ni GGUF.
- Opciones de despliegue: ONNX Runtime con `onnxruntime-qnn`, script `run_lfm2_vl_qc.py` incluido en el repositorio; el modelo base LiquidAI/LFM2.5-VL-1.6B puede desplegarse por separado con otras herramientas (no documentadas aqui).
- Throughput y latencia estimados: 761,9 ms por imagen en el codificador visual; 121,32 tokens/s en prefill de 128 tokens y 20,70 tokens/s en generacion de 32 tokens en QCS6490.
- Consumo termico observado: 47,7 °C en el escenario medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-VL-1.6B-QC (este) | 1,6B | 1024 | ONNX/QNN, Hexagon NPU | LFM 1.0 | Hugging Face (31 descargas) |
| LiquidAI/LFM2.5-VL-1.6B (base) | 1,6B | No disponible | Pesos originales para GPU/CPU | LFM 1.0 | Hugging Face |
| Otras cuantizaciones QNN de VLMs de ~1-2B | No disponible | No disponible | ONNX/QNN | Variable | No disponible |

No se dispone de datos de benchmarks comparativos frente a alternativas en la informacion proporcionada, por lo que no es posible establecer una comparativa de rendimiento fiable.

## Limitaciones y advertencias

- Contexto muy limitado: 1024 tokens, insuficiente para conversaciones largas o documentos extensos.
- Imagen de entrada fija a 384x384 en el codificador visual incluido; no se documenta soporte de resoluciones mayores.
- Dependencia total de hardware Qualcomm Hexagon: los binarios QNN no son portables a GPU NVIDIA, AMD, Apple Silicon ni CPU generica.
- La licencia LFM Open License v1.0 puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE y NOTICE antes de desplegar en produccion.
- Riesgo de alucinacion inherente a modelos de 1,6B en tareas visuales; no se han publicado evaluaciones de exactitud.
- Cobertura multilingue limitada (ingles, coreano y multilingue generico); no se garantiza buen rendimiento en castellano.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Qualcomm, segun la propia model card.
- Repositorio con muy poca traccion (31 descargas, 0 likes) y creado recientemente; no hay historial de mantenimiento ni soporte.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento, lo que limita su uso en pipelines complejos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-VL-1.6B-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-1.6B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/lfm2.5-vl-1.6b-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio Tensix BFP-GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
