# Xylolabs/kanana-2-o-1.3b-QC

## Resumen

kanana-2-o-1.3b-QC es una compilacion de binarios de contexto QNN de kanana-2-o-1.3b de Kakao, orientada a la NPU Hexagon de Qualcomm. Incluye torre de vision de 384x384 en W8A16, torre de audio en W8A16 y un decoder de texto W8A16 con longitud de contexto de 1024, todo ejecutable con ONNX Runtime y el provider onnxruntime-qnn.

El modelo base es multimodal (pipeline image-text-to-text) con soporte de coreano e ingles, y esta preparado para despliegue en dispositivos con NPU Hexagon, como la placa QCS6490 DragonWing. En la model card se reportan 90 respuestas correctas de 96 preguntas cortas para el decoder de texto, con 0.9860 y 0.9907 de similitud coseno en las torres de vision y audio respectivamente.

Este modelo resulta relevante ahora porque permite ejecutar un modelo multimodal en una NPU de bajo consumo, con binarios ya compilados para Hexagon HTP v68 y un flujo de ejecucion reproducible from ONNX Runtime QNN, lo que reduce la friccion para prototipos en edge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal (visión, audio y decoder de texto) compilado a ONNX Runtime QNN |
| Parametros totales | 1.3B segun el nombre del modelo base; no disponible el desglose por componente |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (ctx_len=1024) |
| Tipos de cuantizacion | W8A16, KV cache UINT8 |
| Idiomas soportados | ko, en |
| Licencia | Kanana Open License Agreement (other) |
| Formato de pesos | ONNX / QNN context binaries |

## Arquitectura y entrenamiento

El paquete entregado por Xylolabs no reentrena el modelo, sino que cuantiza y compila a binarios QNN, con el tag onnxruntime-qnn y el provider de Qualcomm. La model card indica que se compila a QNN context binaries, con una torre de vision de 384x384 en W8A16, una torre de audio en W8A16 y un decoder de texto en W8A16 con KV cache de precision UINT8. Las torres de vision y audio se mantienen sin cambios respecto a la version anterior del paquete; el decoder de texto paso de pesos de 4 bits a 8 bits en el cambio del 2026-12-29.

No se aportan datos sobre composicion del corpus de entrenamiento, numero de tokens ni uso de RLHF o DPO. La precision de cuantizacion se aplica a pesos (W8) y activaciones (A16), lo que explica el incremento de tamano de 4 a 8 bits del decoder y una velocidad de decodificacion menor (5.79 tok/s frente a 6.74 tok/s) a cambio de mayor fidelidad (90 de 96 preguntas correctas frente a 76).

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Procesamiento de imagen y texto en un pipeline image-text-to-text (torre de vision de 384x384).
- Procesamiento de audio (torre de audio W8A16, 5.12 s de audio en la version reportada).
- Inferencia en NPU Qualcomm Hexagon v68 mediante onnxruntime-qnn, con modo burst.
- Ejecucion via script de inferencia `run_kanana_omni.py` con imagen, prompt y limite de tokens generados.
- Soporte de despliegue con ONNX Runtime y el provider QNN en Linux/aarch64 con fastrpc.

## Casos de uso

- Procesamiento de imagen en edge: el model card muestra la ejecucion con `--image photo.png` y un prompt en coreano; se puede usar en placas con QCS6490 para descripcion de imagenes sin requerir un servidor externo.
- Descriptor de imagenes para accesibilidad: el pipeline image-text-to-text permite generar descripciones a partir de una imagen de entrada y un prompt en coreano o ingles.
- Interfaz de voz limitada: la torre de audio integrada en W8A16 permite procesar entrada de audio en el propio dispositivo.
- Prototipos NPU: util para validar flujos ONNX Runtime QNN en placas DragonWing antes de pasar a produccion.
- Asistentes conversacionales de bajo consumo: el contexto de 1024 tokens permite gestionar interacciones cortas en dispositivos con NPU.
- Integracion en pipelines CI de validacion de ONNX: el script de ejecucion y los binarios QNN permiten pruebas de regresion de cuantizacion (comparando respuestas entre versiones).
- Evaluacion de cuantizacion: comparar la version W8A16 con la de 4 bits previa para medir el compromiso entre precision y velocidad.

## Benchmarks y rendimiento

Resultados reportados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo burst):

| Componente | Hardware | Precision | Binario | Velocidad / latencia | Paridad |
|---|---|---|---|---|---|
| Text decoder | QCS6490 DragonWing | W8A16 + UINT8 KV | 1,319 MB | pp128 118.49 / tg32 5.79 tok/s | 90 de 96 preguntas (original: 90) |
| Vision tower | QCS6490 DragonWing | W8A16 | 129.2 MB | 748.3 ms | 0.9860 cos |
| Audio tower | QCS6490 DragonWing | W8A16 | 121.8 MB | 63.9 ms | 0.9907 cos |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU: Qualcomm Hexagon HTP v68 (por ejemplo, QCS6490 DragonWing) con onnxruntime-qnn.
- Almacenamiento: repositorio de aproximadamente 1.9 GB; el decoder de texto ocupa 1,319 MB, la torre de vision 129.2 MB y la torre de audio 121.8 MB.
- GPU: no aplica; el paquete esta compilado para NPU Qualcomm, no para CUDA ni consumer GPU.
- Entorno de ejecucion: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1`, `pillow`, `soundfile`, `huggingface-hub`; en placa, `fastrpc` 1.0.7 y `fastrpc-dev`.
- Latencia: vision 748.3 ms, audio 63.9 ms; decoder con `tg32` de 5.79 tok/s y `pp128` de 118.49.
- Lenguajes de despliegue: Python mediante `run_kanana_omni.py`.

## Comparativa con modelos similares

No se han facilitado modelos comparables en la informacion disponible. El propio paquete convivio en su historial con una version previa con decoder de 4 bits, cuyos datos se muestran a href:

| Version | Precision | tg32 | Correctas |
|---|---|---|---|
| Paquete actual | W8A16 + UINT8 KV | 5.79 tok/s | 90 de 96 |
| Version previa | 4 bits | 6.74 tok/s | 76 de 96 |

## Limitaciones y advertencias

- La longitud de contexto esta limitada a 1024 tokens, insuficiente para conversaciones largas o documentos extensos.
- Solo soporta ko y en; no hay soporte declarado para espanol.
- Inferencia atada a plataformas con NPU Qualcomm Hexagon: no es ejecutable en GPUs o CPUs convencionales con el flujo descrito.
- La cuantizacion W8A16 introduce deriva en precision (se reportan 90 de 96 respuestas correctas en preguntas cortas) y limitaciones en tareas que requieran mayor fidelidad numerica.
- Ligado a versiones concretas de `onnxruntime-qnn` y `fastrpc`; cambios de version pueden afectar la ejecucion.
- Licencia: Kanana Open License Agreement, con restricciones de cumplimiento legal y las Directrices de IA Responsable de Kakao, que se aplican tambien a terceros receptores de los archivos; es necesario leer LICENSE y NOTICE antes de uso comercial.
- Proyecto comunitario independiente, sin afiliacion ni respaldo de Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-QC
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Revision base referenciada: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/5112669c1f031c13c2e648c23fdaaa6e33ad88e3
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/kanana-2-o-1.3b-qc/
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Directrices de IA Responsable de Kakao: https://www.kakaocorp.com/page/responsible/detail/guidelinesForResponsibleAI
- Repositorio de assets/quantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
