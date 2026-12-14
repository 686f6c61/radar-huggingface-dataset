# Xylolabs/MobileNetV2-QC

## Resumen

MobileNetV2-QC es un paquete de binarios de contexto QNN precompilados para el acelerador NPU Hexagon HTP v68 de Qualcomm, generados a partir de MobileNetV2 (torchvision, ImageNet-1K) para clasificación de imágenes. Lo publica Xylolabs y se distribuye con licencia BSD-3-Clause. El objetivo es ofrecer inferencia 100 % sobre la NPU Hexagon, sin fallback a CPU, mediante ONNX Runtime con el execution provider QNN.

El paquete incluye dos variantes cuantizadas: W8A8 (pesos y activaciones en int8) y W8A16 (pesos int8, activaciones en fp16), ambas con cuantización simétrica per-channel QInt8. Sobre un QCS6490 DragonWing (Hexagon HTP v68) la variante W8A8 alcanza 678,29 FPS con latencia mediana de 1,474 ms, y la W8A16 484,25 FPS con 2,065 ms, manteniendo paridad top-1 16/16 frente a FP32.

Es relevante porque demuestra un flujo completo de despliegue de visión por computador en NPU de borde con binarios listos para usar, sin necesidad de recompilar el grafo para el HTP v68, algo poco habitual en el ecosistema open source de Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (CNN con bloques residuales invertidos y convoluciones separables en profundidad) |
| Parametros totales | no disponible (no se indica en la model card; MobileNetV2 estándar ronda 3,4 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes) |
| Tipos de cuantizacion | W8A8 (int8 pesos y activaciones) y W8A16 (int8 pesos, fp16 activaciones); pesos QInt8 simétricos per-channel |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | Binarios de contexto QNN para Hexagon HTP v68 (no safetensors ni GGUF); empaquetado para ONNX Runtime QNN |

## Arquitectura y entrenamiento

El modelo subyacente es MobileNetV2 de torchvision, entrenado sobre ImageNet-1K para clasificación de imágenes en 1.000 clases. La arquitectura es una CNN ligera basada en bloques residuales invertidos con convoluciones separables en profundidad, diseñada para inferencia de bajo coste computacional en dispositivos de borde. La model card no detalla el proceso de entrenamiento original (épocas, aumentos de datos, optimizador), ya que se trata del checkpoint estándar de torchvision.

La contribución de este repositorio es la calibración, cuantización y compilación de ese checkpoint a binarios de contexto QNN ejecutables íntegramente en Hexagon HTP v68. Se ofrecen dos precisiones (W8A8 y W8A16) con cuantización simétrica per-channel QInt8 en los pesos. La ejecución se realiza con `session.disable_cpu_ep_fallback=1`, lo que garantiza que ninguna operación cae a CPU, requisito habitual en despliegues de NPU de borde con presupuesto térmico y de latencia estricto. El runner se ejecuta con `onnxruntime==1.27.0` y `onnxruntime-qnn==2.9.0`.

## Capacidades

- Clasificación de imágenes en ImageNet-1K (1.000 clases) sobre entradas de tamaño `[1, 3, 224, 224]`.
- Inferencia 100 % en NPU Hexagon HTP v68, sin fallback a CPU.
- Dos variantes de precisión: W8A8 (mayor throughput) y W8A16 (mayor fidelidad numérica).
- Paridad top-1 con el modelo FP32 de referencia (16/16 en las pruebas publicadas).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de visión puro.

## Casos de uso

- Clasificación de imágenes en tiempo real en dispositivos de borde con NPU Qualcomm: el modelo procesa frames a 224×224 a 678 FPS en W8A8, lo que permite clasificar vídeo a alta cadencia en un QCS6490 sin saturar la CPU.
- Control de calidad industrial en línea de producción: con latencias de 1,5 ms por imagen, se puede inspeccionar cada pieza a velocidad de cinta y descartar defectos con un clasificador ajustado o sustituido por fine-tuning previo a la compilación QNN.
- Vigilancia y analítica de aforo en cámaras IP: el bajo consumo y la ejecución íntegra en NPU permiten mantener clasificación continua en dispositivos alimentados por batería o PoE con presupuesto térmico limitado (55 °C de pico medido).
- Preprocesado de pipelines de visión en robots móviles: clasificar escenas o materiales antes de activar modelos mayores, aprovechando que el clasificador no compite por la CPU.
- Prototipado de aplicaciones de visión en placas Radxa Dragon Q6A u otros SoC con HTP v68: los binarios precompilados evitan el ciclo de calibración y compilación QNN, acelerando la validación de la cadena ONNX Runtime QNN.
- Benchmarking y comparación de NPUs: el repositorio forma parte de un conjunto de datos cruzados entre NPUs (npu-benchmarks), útil para evaluar el rendimiento relativo de HTP v68 frente a otras aceleradoras en una carga estándar de clasificación.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Radxa Dragon Q6A, Hexagon HTP v68, 12 GB RAM, Radxa OS R2, kernel `6.18.2-3-qcom`, QNN en modo `burst`, 2026-12-14, entrada `[1, 3, 224, 224]`):

| Precision | Binario | Single FPS | Latencia mediana | Coseno vs FP32 | Paridad top-1 | RSS host | Temp. pico |
|---|---:|---:|---:|---:|---|---:|---:|
| W8A8 | 5,52 MB | 678,29 | 1,474 ms | 0,989937 | 16/16 vs FP32 | 75,5 MB | 55,1 °C |
| W8A16 | 5,53 MB | 484,25 | 2,065 ms | 0,993184 | 16/16 vs FP32 | 75,5 MB | 56,3 °C |

No se han publicado resultados de benchmarks adicionales (por ejemplo, precisión top-1/top-5 sobre el conjunto completo de ImageNet) en la información disponible.

## Requisitos de hardware

- NPU: Qualcomm Hexagon HTP v68 (obligatorio para ejecutar los binarios QNN; no son portables a otras NPUs ni a CPU).
- Plataforma de referencia: QCS6490 DragonWing (Radxa Dragon Q6A), 12 GB de RAM.
- VRAM/RAM: el RSS del host medido es de 75,5 MB; el modelo reside en la NPU, por lo que el requisito de memoria del host es bajo.
- No cabe en GPU consumer ni en CPU: los binarios están compilados específicamente para HTP v68 y requieren el execution provider QNN.
- Despliegue: ONNX Runtime con `onnxruntime==1.27.0` y `onnxruntime-qnn==2.9.0`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 1,474 ms y 678,29 FPS en W8A8; 2,065 ms y 484,25 FPS en W8A16, en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MobileNetV2-QC (W8A8) | no disponible (MobileNetV2 estándar ~3,4 M) | no aplica | 678,29 FPS en HTP v68, coseno 0,9899 vs FP32 | BSD-3-Clause | Hugging Face, binarios QNN para HTP v68 |
| MobileNetV2-QC (W8A16) | no disponible | no aplica | 484,25 FPS en HTP v68, coseno 0,9932 vs FP32 | BSD-3-Clause | Hugging Face, binarios QNN para HTP v68 |
| MobileNetV2 (torchvision, FP32) | ~3,4 M | no aplica | no disponible en esta comparativa | BSD-3-Clause | PyTorch/torchvision |
| Otras variantes cuantizadas de MobileNetV2 para NPU | no disponible | no aplica | no disponible | variable | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada más allá del propio paquete.

## Limitaciones y advertencias

- Los binarios están compilados exclusivamente para Hexagon HTP v68; no funcionan en otras NPUs, GPUs ni CPU.
- Dependencia estricta de versiones: `onnxruntime==1.27.0` y `onnxruntime-qnn==2.9.0`; otras versiones pueden no cargar los context binaries.
- Es un clasificador de ImageNet-1K sin fine-tuning; su precisión en dominios específicos (industrial, médico, satélite) no está garantizada.
- No se publican métricas de precisión top-1/top-5 sobre el conjunto completo de ImageNet, solo paridad top-1 en 16 muestras frente a FP32.
- La cuantización W8A8 introduce una pérdida de fidelidad numérica (coseno 0,9899) mayor que W8A16 (0,9932); en aplicaciones sensibles conviene validar la variante W8A16.
- El modelo no tiene capacidades lingüísticas, de razonamiento ni de tool calling; no debe usarse para tareas fuera de clasificación de imágenes.
- La licencia BSD-3-Clause permite uso comercial con atribución y sin endoso; deben respetarse las cláusulas de redistribución y el NOTICE del repositorio.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MobileNetV2-QC
- MobileNetV2 (torchvision): https://pytorch.org/vision/stable/models/mobilenetv2.html
- Benchmarks del repositorio: BENCHMARKS.md (referenciado en la model card)
- Manifest: MANIFEST (referenciado en la model card)
- Datos cruzados entre NPUs: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
