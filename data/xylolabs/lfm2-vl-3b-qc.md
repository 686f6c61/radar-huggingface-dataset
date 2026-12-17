# Xylolabs/LFM2-VL-3B-QC

## Resumen

LFM2-VL-3B-QC es una cuantizacion de LFM2-VL-3B, un modelo multimodal de vision y lenguaje de 3.000 millones de parametros desarrollado originalmente por LiquidAI y empaquetado por Xylolabs en formato QNN context binary para ejecutarse sobre la NPU Hexagon de Qualcomm. El repositorio incluye dos componentes separados: un codificador de vision a resolucion 384x384 en precision W8A16 (606 MB) y un decodificador de texto en W4A16 con KV cache en UINT8 y longitud de contexto de 1024 tokens (1.363,7 MB en modo autoregresivo).

El modelo resuelve el problema de desplegar inferencia multimodal en hardware de borde con aceleracion NPU, un escenario donde las alternativas en formato GGUF o safetensors no aprovechan el motor Hexagon HTP. La relevancia practica esta en que permite ejecutar un VLM de 3B en plataformas como QCS6490 DragonWing con latencias medidas y consumo de memoria acotado (127 MB RSS), algo que no es posible con las distribuciones estandar del modelo base.

La ficha se centra en la version cuantizada para Qualcomm, aunque se referencian datos del modelo base LiquidAI/LFM2-VL-3B cuando estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal vision-lenguaje (base LiquidAI/LFM2-VL-3B); empaquetado como QNN context binaries para Hexagon NPU |
| Parametros totales | 3B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (ctx_len configurado en la version QC) |
| Tipos de cuantizacion | Vision encoder W8A16; text decoder W4A16 con KV cache UINT8 |
| Idiomas soportados | en, ko, multilingual |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | ONNX / QNN context binaries (onnxruntime-qnn) |
| Resolucion de vision | 384x384 |
| Libreria | onnxruntime |
| Tamano del repo | 3,5 GB |
| Hardware objetivo | Qualcomm Hexagon NPU (probado en QCS6490 DragonWing, HTP v68) |

## Arquitectura y entrenamiento

La informacion disponible describe la version cuantizada de LFM2-VL-3B, no la arquitectura interna detallada del modelo base. El paquete QC divide el modelo en dos subgrafos: un vision tower W8A16 de 606,0 MB que procesa imagenes a 384x384 y un text decoder W4A16 con KV cache en UINT8 de 1.363,7 MB en modo autoregresivo (`AR=1`), con una ventana de contexto de 1024 tokens. La cuantizacion se orienta a ejecucion en la NPU Hexagon mediante el backend `onnxruntime-qnn`, con modo `burst` en el HTP.

No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas especificas del modelo base en la informacion proporcionada. El repositorio referencia el commit `97a81f5c18b7` del modelo base LiquidAI/LFM2-VL-3B como origen de la cuantizacion.

## Capacidades

- Generacion de texto condicionada a imagen (pipeline `image-text-to-text`).
- Descripcion de imagenes y respuesta a preguntas visuales (VQA) a resolucion 384x384.
- Conversacion multimodal de un turno o multi-turno dentro de la ventana de 1024 tokens.
- Soporte multilingue segun la model card: ingles, coreano y otros idiomas bajo la etiqueta `multilingual`.
- Ejecucion en NPU Hexagon de Qualcomm con backend `onnxruntime-qnn`.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, audio ni otras capacidades especiales en la informacion disponible.

## Casos de uso

- Asistente visual en dispositivos de borde: el modelo cabe en 1.363,7 MB para el decodificador y 606,0 MB para el codificador, lo que permite desplegar VQA local en plataformas con NPU Hexagon sin depender de la nube.
- Inspeccion de imagenes en kioscos o terminales industriales: con 779,6 ms de latencia por imagen en QCS6490, es viable procesar capturas de camara para clasificacion o descripcion en flujos de control de calidad.
- Accesibilidad en movilidad: descripcion de escenas para usuarios con discapacidad visual en dispositivos empotrados con NPU, aprovechando el consumo acotado (127 MB RSS).
- Documentacion de campo: transcripcion y resumen de fotos de etiquetas o paneles en ingles o coreano, integrado en aplicaciones Android o Linux embebido con soporte QNN.
- Prototipado de pipelines multimodales en onnxruntime: util como referencia para medir rendimiento de cuantizacion W4A16/W8A16 sobre HTP antes de portar modelos mayores.
- Clasificacion y filtrado de imagenes en edge: con throughput de 10,23 tokens/s en generacion y 63,54 tokens/s en prefill (`pp128`), adecuado para tareas de descripcion corta donde la latencia prima sobre la longitud de la respuesta.
- Demostraciones y evaluacion de cuantizacion: el repositorio incluye BENCHMARKS.md con desglose de precision, util para comparar configuraciones de cuantizacion en el mismo hardware.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, vision 384x384 y texto con `ctx_len=1024`):

| Componente | Hardware | Precision | Binario | Velocidad / Latencia | RSS / Temp |
|---|---|---|---|---|---|
| Vision tower | QCS6490 DragonWing | W8A16 | 606,0 MB | 779,6 ms | 127 MB / 47,7 °C |
| Text decoder | QCS6490 DragonWing | W4A16 + UINT8 KV | 1.363,7 MB (`AR=1`) | `pp128` 63,54 tokens/s / `tg32` 10,23 tokens/s | 127 MB / 47,7 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El repositorio remite a BENCHMARKS.md para el desglose completo de precision.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 2 GB para los binarios (606,0 MB vision + 1.363,7 MB texto); RSS medido de 127 MB durante la ejecucion en QCS6490.
- Hardware objetivo: NPU Qualcomm Hexagon (HTP v68 en QCS6490 DragonWing); no esta pensado para GPU NVIDIA ni CPU generica.
- No cabe en consumer GPU NVIDIA en su formato actual: los pesos estan en QNN context binaries especificos de Hexagon, no en safetensors ni GGUF.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn` sobre dispositivos con NPU Hexagon; el repositorio incluye `run_lfm2_vl_qc.py` como script de inferencia.
- Latencia y throughput estimados: 779,6 ms por imagen (vision tower); 63,54 tokens/s en prefill (`pp128`) y 10,23 tokens/s en generacion (`tg32`) en QCS6490.
- Consumo termico medido: 47,7 °C en el escenario de benchmark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| LFM2-VL-3B-QC (este) | 3B | 1024 | QNN context binaries (ONNX) | Hexagon NPU (QCS6490) | lfm1.0 |
| LiquidAI/LFM2-VL-3B | 3B | no disponible | safetensors (modelo base) | GPU/CPU generica | lfm1.0 |
| Alternativas VLM de ~3B en edge | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva esta cuantizacion, ya que no se han proporcionado datos de otros modelos comparables en la misma categoria de VLM cuantizado para NPU Hexagon.

## Limitaciones y advertencias

- Ventana de contexto reducida a 1024 tokens, lo que limita conversaciones multi-turno largas y prompts con muchas imagenes o texto extenso.
- Resolucion de vision fija a 384x384; imagenes con texto pequeno o detalles finos pueden perder informacion.
- Dependencia estricta de hardware Qualcomm Hexagon: los binarios QNN no son portables a GPU NVIDIA, AMD o CPU generica.
- Licencia LFM Open License v1.0: es necesario revisar los terminos del archivo LICENSE y NOTICE antes de uso comercial; la licencia no es Apache 2.0 ni MIT.
- El modelo es un proyecto comunitario independiente, sin afiliacion ni respaldo de Qualcomm Incorporated (segun la propia model card).
- Riesgo de alucinacion inherente a modelos de 3B; no se han publicado evaluaciones de calidad en la informacion disponible.
- Idiomas documentados: ingles, coreano y multilingue generico; el rendimiento en castellano no esta verificado.
- No se documenta soporte de tool calling, agentes ni modo thinking, por lo que no es adecuado para pipelines que requieran esas capacidades.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LFM2-VL-3B-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM2-VL-3B
- Commit base referenciado: https://huggingface.co/LiquidAI/LFM2-VL-3B/tree/97a81f5c18b73352134099952a4856e2553d42d7
- Repositorio de Xylolabs (assets referenciados en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de benchmarks del repo: BENCHMARKS.md (referenciado en la model card, sin URL directa en la informacion disponible)
