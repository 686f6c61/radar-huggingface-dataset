# Xylolabs/LFM2.5-VL-1.6B-QC

## Resumen

LFM2.5-VL-1.6B-QC es una cuantizacion del modelo multimodal LiquidAI/LFM2.5-VL-1.6B (1.600 millones de parametros) preparada por Xylolabs para ejecutarse en la NPU Hexagon de Qualcomm mediante ONNX Runtime QNN. El paquete incluye los binarios de contexto QNN del codificador de vision (384x384, W8A16) y del decodificador de texto (W4A16, con contexto de 1024 tokens), lo que permite inferencia imagen-texto en hardware de borde sin GPU.

Su relevancia radica en que demuestra la viabilidad de desplegar un modelo vision-language de 1.6B en un SoC de bajo consumo, como el QCS6490 DragonWing (Hexagon HTP v68), con 761.9 ms de latencia para la vision y 20.70 tokens/s en generacion de texto. Es un proyecto comunitario independiente, no afiliado a Qualcomm, y hereda la licencia LFM Open License v1.0 de LiquidAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal vision-language; el paquete contiene encoder de vision y decoder de texto en formato QNN) |
| Parametros totales | 1.6B (segun nomenclatura del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en el decodificador) |
| Tipos de cuantizacion | Vision encoder W8A16; text decoder W4A16 con KV cache UINT8 |
| Idiomas soportados | en, ko, multilingual |
| Licencia | LFM Open License v1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime QNN (tamano del repo: 2.1 GB) |

## Arquitectura y entrenamiento

El paquete QC no documenta la arquitectura interna del modelo base ni su proceso de entrenamiento; la informacion disponible solo indica que se trata de una cuantizacion del modelo LiquidAI/LFM2.5-VL-1.6B (revision `919fde3d022e`). La cuantizacion esta dividida en dos componentes: un codificador de vision a 384x384 en precision W8A16 y un decodificador de texto en W4A16 con cache KV en UINT8, disenados para ejecutarse en la NPU Hexagon HTP v68 de Qualcomm.

El despliegue se realiza mediante ONNX Runtime QNN, con binarios especificos de contexto QNN. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto condicionada a imagen (pipeline image-text-to-text).
- Descripcion y comprension de imagenes a resolucion 384x384.
- Capacidades multilingues (ingles, coreano y otros idiomas segun la etiqueta multilingual).
- Ejecucion en NPU Hexagon de Qualcomm mediante ONNX Runtime QNN.
- No se ha documentado soporte de tool calling, function calling ni modo agente en la informacion disponible.
- No se ha documentado modo thinking ni capacidades de audio.

## Casos de uso

- Asistencia visual en dispositivos de borde: el modelo puede describir imagenes capturadas por la camara de un dispositivo con SoC Qualcomm, ejecutandose en la NPU sin conexion a la nube y con 761.9 ms de latencia en el codificador de vision.
- Accesibilidad para personas con discapacidad visual: generacion de descripciones de escenas o textos en imagenes en tiempo casi real sobre hardware embebido.
- Clasificacion y etiquetado automatico de imagenes en produccion industrial: integracion en flujos de inspeccion visual donde el modelo genera explicaciones textuales de cada captura.
- Atencion al cliente multimodal en kioscos: respuesta a consultas con imagenes adjuntas (facturas, productos, capturas) en un contexto de 1024 tokens.
- Prototipado de aplicaciones VLM en Raspberry Pi o placas con QCS6490: uso como referencia para validar pipelines ONNX Runtime QNN en hardware disponible.
- Investigacion en cuantizacion de modelos multimodales: comparacion de precision W8A16 (vision) y W4A16 (texto) frente al modelo base en tareas de image-text-to-text.
- Generacion de texto corto y contextualizado en coreano o ingles en dispositivos IoT con NPU Hexagon.

## Benchmarks y rendimiento

Medidos por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, vision 384x384 y ctx_len=1024):

| Componente | Hardware | Precision | Binario | Velocidad / Latencia | RSS / Temp |
|---|---|---|---|---|---|
| Vision tower | QCS6490 DragonWing | W8A16 | 596.6 MB | 761.9 ms | 121 MB / 47.7 °C |
| Text decoder | QCS6490 DragonWing | W4A16 + UINT8 KV | 658.2 MB (AR=1) | pp128: 121.32 tok/s; tg32: 20.70 tok/s | 121 MB / 47.7 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon de Qualcomm (probado en QCS6490 DragonWing, Hexagon HTP v68); no es un paquete para GPU convencional.
- Tamano de binarios: 596.6 MB (vision, W8A16) y 658.2 MB (texto, W4A16), total en torno a 1.25 GB de pesos.
- Memoria: RSS de 121 MB medida durante la ejecucion en el dispositivo; temperatura de 47.7 °C.
- No cabe en GPU consumer convencional porque el formato QNN esta disenado para la NPU Hexagon; para GPU seria necesario el modelo base en ONNX estandar o GGUF, no incluido en este repo.
- Despliegue: ONNX Runtime QNN (`onnxruntime-qnn`), con script de ejecucion `run_lfm2_vl_qc.py` incluido en el repositorio.
- Rendimiento: 761.9 ms por imagen en el codificador de vision; 121.32 tokens/s en prefill (pp128) y 20.70 tokens/s en generacion (tg32) con AR=1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision de despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-VL-1.6B-QC (este) | 1.6B | 1024 tokens | W8A16 vision, W4A16 texto, QNN | LFM Open License v1.0 | ONNX Runtime QNN (Qualcomm) |
| LiquidAI/LFM2.5-VL-1.6B (base) | 1.6B | no disponible en esta informacion | Pesos originales no cuantizados | LFM Open License v1.0 | Hugging Face |
| Otros VLM de ~1.6B para NPU Qualcomm | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La longitud de contexto esta limitada a 1024 tokens, insuficiente para conversaciones largas o documentos extensos.
- La resolucion de vision esta fijada en 384x384, lo que limita la lectura de texto pequeno o detalles finos en imagenes.
- Es una cuantizacion agresiva (W4A16 en el decodificador), con posible perdida de calidad frente al modelo base; no se han publicado evaluaciones de calidad.
- Solo soporta ejecucion en NPU Hexagon mediante ONNX Runtime QNN; no es portable a otros aceleradores sin conversion adicional.
- Riesgo de alucinacion inherente a modelos de 1.6B, especialmente en descripciones visuales detalladas.
- Restricciones de licencia: LFM Open License v1.0; es necesario revisar los terminos de uso comercial antes de desplegar en produccion.
- Proyecto comunitario independiente; no afiliado, respaldado ni patrocinado por Qualcomm.
- Changelog del 2026-12-29: el script `run_lfm2_vl_qc.py` fue reemplazado; versiones antiguas podian bloquear la placa si la NPU rechazaba un fichero de pesos. Los pesos no han cambiado.
- El repositorio tiene solo 72 descargas y 0 likes en el momento de la consulta; la validacion comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-VL-1.6B-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-1.6B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/lfm2.5-vl-1.6b-qc/
- Repositorio de benchmarks en NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de utilidades (assets del proyecto): https://github.com/XylolabsInc/tensix-bfp-gptq
