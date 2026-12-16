# Xylolabs/LFM2.5-VL-3B-QC

## Resumen

LFM2.5-VL-3B-QC es una cuantizacion del modelo multimodal LiquidAI/LFM2.5-VL-3B, publicada por Xylolabs como binarios de contexto QNN listos para ejecutarse en la NPU Hexagon de Qualcomm. El paquete incluye el codificador de vision en precision W8A16 con resolucion de 384x384 y el decodificador de texto en W4A16 con una longitud de contexto de 1024 tokens, empaquetados en formato ONNX Runtime con el proveedor de ejecucion QNN (onnxruntime-qnn).

El modelo resuelve el despliegue de un vision-language model de 3B de parametros sobre hardware Qualcomm de gama baja (el benchmark se ha medido en un QCS6490 DragonWing con Hexagon HTP v68), donde no es viable ejecutar el modelo en FP16 ni en GPU dedicada. La relevancia practica esta en que permite inferencia local de imagen-texto en dispositivos embebidos con un consumo de memoria de aproximadamente 226 MB de RSS y temperaturas en torno a 48 grados Celsius.

El repositorio ocupa 3.9 GB e incluye scripts de ejecucion (`run_lfm2_vl_qc.py`) e instrucciones de descarga. La licencia es la LFM Open License v1.0 heredada del modelo base, y el proyecto es una iniciativa comunitaria independiente sin afiliacion con Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base multimodal vision-language de LiquidAI; el paquete contiene un tower de vision y un text decoder) |
| Parametros totales | 3B (segun el nombre del modelo base, LFM2.5-VL-3B) |
| Parametros activos | No disponible |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en los binarios QNN) |
| Tipos de cuantizacion | Vision encoder W8A16; text decoder W4A16 con KV cache UINT8 |
| Idiomas soportados | Ingles (en), coreano (ko), multilingue |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime con onnxruntime-qnn) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base LiquidAI/LFM2.5-VL-3B ni su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se documenta es la estructura del paquete cuantizado: un tower de vision en W8A16 que ocupa 601,7 MB y un decodificador de texto en W4A16 con KV cache en UINT8 que ocupa 1492,2 MB (AR=1). El decodificador se ejecuta con contexto de 1024 tokens y el codificador de vision procesa imagenes a 384x384.

No se describe en la model card ninguna innovacion tecnica especifica del proceso de cuantizacion (algoritmo GPTQ, calibracion, etc.), mas alla de las precisiones indicadas. El repositorio de Xylolabs hace referencia a un proyecto `tensix-bfp-gptq`, lo que sugiere el uso de GPTQ, pero este dato no se afirma explicitamente en la informacion proporcionada.

## Capacidades

- Generacion de texto e inferencia imagen-texto (pipeline `image-text-to-text`).
- Descripcion de imagenes y respuesta a preguntas sobre contenido visual.
- Soporte multilingue limitado a ingles, coreano y otros idiomas etiquetados como multilingue.
- Ejecucion en NPU Hexagon de Qualcomm mediante ONNX Runtime con el proveedor QNN.
- Capacidad de tool calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Descripcion automatica de imagenes en dispositivos embebidos: el modelo puede generar descripciones de imagenes de 384x384 directamente en la NPU de un SoC Qualcomm, sin necesidad de GPU ni conexion a la nube, con una latencia del tower de vision de 776,7 ms medida en QCS6490.
- Asistencia visual en dispositivos IoT o industriales: integracion en camaras o sensores conectados que necesiten interpretar escenas y emitir alertas en texto, aprovechando el bajo consumo de memoria (226 MB de RSS) y la temperatura controlada (48 grados Celsius).
- Prototipado de aplicaciones de accesibilidad: lectura de contenido visual para usuarios con discapacidad visual en dispositivos de bajo coste, con la limitacion de contexto de 1024 tokens que restringe la longitud de las respuestas.
- Clasificacion y etiquetado de imagenes en el borde: uso del modelo para generar etiquetas o categorias textuales a partir de imagenes en pipelines de datos, ejecutandose localmente en hardware Qualcomm.
- Demostraciones y evaluaciones de cuantizacion: el paquete sirve como referencia reproducible para medir el impacto de W8A16 y W4A16 en calidad y rendimiento sobre NPU Hexagon, con benchmarks documentados en BENCHMARKS.md.
- Aplicaciones de vision con requisitos de privacidad: al ejecutarse localmente en el dispositivo, las imagenes no salen del hardware, lo que resulta adecuado para entornos con datos sensibles.

## Benchmarks y rendimiento

Los datos publicados en la model card se midieron en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, vision 384x384 y texto con ctx_len=1024):

| Componente | Hardware | Precision | Binario | Velocidad / Latencia | RSS / Temperatura |
|---|---|---|---|---|---|
| Vision tower | QCS6490 DragonWing | W8A16 | 601,7 MB | 776,7 ms | 226 MB / 48,0 °C |
| Text decoder | QCS6490 DragonWing | W4A16 + UINT8 KV | 1492,2 MB (AR=1) | pp128 61,14 tokens/s / tg32 9,66 tokens/s | 226 MB / 48,0 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria: el paquete requiere aproximadamente 2,1 GB de binarios (601,7 MB de vision + 1492,2 MB de texto) y un RSS medido de 226 MB en ejecucion sobre QCS6490.
- GPU recomendadas: no aplica; el despliegue esta orientado a NPU Hexagon de Qualcomm (HTP v68 en el benchmark). No se documentan requisitos para GPU NVIDIA o AMD.
- Compatibilidad con GPU de consumo: no disponible; el formato QNN esta disenado para NPU Qualcomm, no para GPU de consumo.
- Opciones de despliegue: ONNX Runtime con onnxruntime-qnn; el repositorio incluye `run_lfm2_vl_qc.py` y requiere `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers`, `pillow` y `huggingface-hub`.
- Latencia y throughput: vision tower 776,7 ms por imagen; text decoder 61,14 tokens/s en prefill (pp128) y 9,66 tokens/s en generacion (tg32) sobre QCS6490 DragonWing.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| LFM2.5-VL-3B-QC | 3B | 1024 tokens | LFM Open License v1.0 | Binarios QNN para NPU Hexagon |
| LiquidAI/LFM2.5-VL-3B (base) | 3B | No disponible | LFM Open License v1.0 | Pesos originales del modelo base |
| Otros VLM de ~3B | No disponible | No disponible | No disponible | No disponible |

La comparativa con modelos alternativos de la misma categoria no esta disponible en la informacion proporcionada, mas alla de la referencia al modelo base LiquidAI/LFM2.5-VL-3B del que deriva esta cuantizacion.

## Limitaciones y advertencias

- La longitud de contexto esta limitada a 1024 tokens, lo que restringe conversaciones multi-turno y respuestas largas.
- La resolucion de vision esta fijada en 384x384, lo que limita el detalle de imagenes de alta resolucion.
- La cuantizacion W4A16 del decodificador y W8A16 del encoder puede degradar la calidad respecto al modelo base en FP16; no se han publicado metricas de calidad comparativas.
- El soporte de idiomas se limita a ingles, coreano y una etiqueta generica de multilingue; no se garantiza un buen rendimiento en castellano.
- La licencia LFM Open License v1.0 impone condiciones para uso comercial; es necesario revisar el archivo LICENSE y NOTICE antes de desplegar en produccion.
- El modelo esta disenado exclusivamente para NPU Qualcomm Hexagon; no es portable a GPU o CPU sin reconversion.
- Es un proyecto comunitario independiente, sin soporte oficial de Qualcomm ni de LiquidAI.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de fiabilidad en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-VL-3B-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-3B
- Repositorio de referencia del proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (incluido en el repositorio de Hugging Face)
- Licencia: LICENSE y NOTICE (incluidos en el repositorio de Hugging Face)
