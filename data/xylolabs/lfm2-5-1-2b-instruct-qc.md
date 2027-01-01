# Xylolabs/LFM2.5-1.2B-Instruct-QC

## Resumen
LFM2.5-1.2B-Instruct-QC es una cuantización específica para NPU Qualcomm Hexagon del modelo instructivo LiquidAI/LFM2.5-1.2B-Instruct, publicada por Xylolabs. El modelo original es un decodificador híbrido de 16 capas que combina convolución corta con atención GQA, pensado para generación de texto multilingüe (inglés, coreano, chino, japonés y otros). Esta variante transforma los pesos originales en binarios de contexto QNN para ejecutarse mediante ONNX Runtime QNN en aceleradores Hexagon, con cuantización W4A16 y caché KV en UINT8.

La relevancia de esta ficha radica en que empaqueta un LLM de 1.200 millones de parámetros en un formato desplegable sobre hardware embebido de Qualcomm, lejos de GPUs convencionales. La model card reporta 658 MB en modo AR=1 y 526 MB en AR=64, un contexto efectivo de 1.024 tokens y métricas medidas sobre un QCS6490 DragonWing. Es un ejemplo de portabilidad de modelos abiertos a NPUs de borde mediante ONNX Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador híbrido de 16 capas: convolución corta (short-convolution) + atención GQA |
| Parametros totales | 1.200 millones (según nombre del modelo base LFM2.5-1.2B) |
| Parametros activos | No aplica; no es MoE |
| Longitud de contexto | 1.024 tokens (`ctx_len=1024`) en esta cuantización |
| Tipos de cuantizacion | W4A16 con KV en UINT8; binarios de contexto QNN |
| Idiomas soportados | Inglés, coreano, chino, japonés y multilingüe |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | ONNX / binarios de contexto QNN (Context Binaries) para Qualcomm Hexagon NPU |

## Arquitectura y entrenamiento
La arquitectura heredada del modelo base es un decodificador de 16 capas que mezcla capas de convolución corta con mecanismos de atención agrupada por cabezas (GQA). Esta combinación busca reducir coste de memoria y cómputo manteniendo capacidad de modelado de lenguaje instructivo. La variante QC conserva esa topología y la traduce a grafo QNN ejecutable en el Hexagon Tensor Processor (HTP) mediante ONNX Runtime QNN.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones adicionales como decodificación especulativa en esta variante. Lo que sí está documentado es el proceso de cuantización: pesos en W4A16, caché KV en UINT8 y binarios de contexto asociados a una revisión concreta del modelo base (`b9d816ab510f`). El script `run_lfm25_qc.py` sustituido el 29 de diciembre de 2026 termina con error si la NPU rechaza un archivo de pesos y declara los archivos que omite cuando falta alguno.

## Capacidades
- Generación de texto instructivo multilingüe en inglés, coreano, chino, japonés y lenguas adicionales.
- Ejecución en NPU Qualcomm Hexagon HTP mediante ONNX Runtime QNN, sin necesidad de GPU discreta.
- Inferencia con ventana de 1.024 tokens, adecuada a tareas de contexto corto o iterativo.
- Despliegue por línea de comandos con `run_lfm25_qc.py` sobre hardware de borde (por ejemplo, QCS6490 DragonWing con HTP v68).
- Soporte declarado en la librería onnxruntime con pipeline `text-generation`.
- Capacidades de razonamiento, código, matemáticas y uso de herramientas no documentadas en la información disponible.

## Casos de uso
- Asistentes locales en dispositivos embebidos: un agente embebido en un panel industrial o dispositivo IoT con NPU Hexagon puede atender preguntas de operador con contexto de 1.024 tokens, evitando salida a la nube y manteniendo la latencia dentro de un entorno controlado.
- Automatización de atención al cliente en modalidad offline o edge: puestos de atención con hardware Qualcomm pueden servir respuestas multilingües (inglés, coreano, chino, japonés) con modelos desplegados por ONNX Runtime QNN, sin necesidad de GPU.
- Clasificación y resumen de texto corto en tiempo real: con 1.024 tokens de contexto el modelo es apropiado para resumir textos breves o clasificar mensajes en una cadena de decisión en el borde.
- Prototipado y evaluación de modelos abiertos en placas de desarrollo: sobre placas QCS6490 DragonWing, este paquete permite probar el comportamiento del modelo base en un acelerador embebido sin reexportar el modelo.
- Generación de respuestas en aplicaciones de robótica móvil o automoción embebida: tareas de diálogo breve con control de temperatura (la model card reporta 51,5 °C) y memoria limitada (RSS de 130 MB).
- Investigación sobre cuantización W4A16 y KV en UINT8: permite analizar calidad frente al modelo base sin cuantizar y comparar throughput entre modos AR=1 y AR=64 en inferencia embebida.

## Benchmarks y rendimiento

| Hardware | Precision | Binary (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing (Hexagon HTP v68, `burst`, `ctx_len=1024`) | W4A16 + UINT8 KV | 658 MB / 526 MB | 475,40 | 20,54 | 130 MB / 51,5 °C |

No se han publicado resultados de benchmarks de calidad de modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM/VRAM equivalente: no aplica en GPUs convencionales; esta cuantización está destinada a NPU Qualcomm Hexagon.
- GPU recomendadas: NPU Hexagon HTP v68 (validado en QCS6490 DragonWing); otras NPU Hexagon no documentadas en la información disponible.
- Almacenamiento requerido: binarios de 658 MB en modo AR=1 o 526 MB en AR=64; el repositorio completo ocupa 1,5 GB.
- Memoria residente observada: 130 MB RSS en el benchmark del DragonWing.
- Opciones de despliegue: ONNX Runtime QNN; `fastrpc` 1.0.7 y opcionalmente `fastrpc-dev` según la model card. vLLM, llama.cpp, Ollama y TGI no están soportados en esta variante QNN.
- Latencia y throughput del benchmark en modo `burst`: 475,40 tokens/s en prefill `pp128` y 20,54 tokens/s en generación `tg32`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato de despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct-QC | 1.200 M | 1.024 tokens | ONNX/QNN para NPU Hexagon | lfm1.0 | Cuantizado W4A16, KV UINT8 |
| LiquidAI/LFM2.5-1.2B-Instruct | 1.200 M | No disponible en la información | Pesos originales del modelo base | lfm1.0 | Referencia sin cuantizar para comparar calidad y throughput en GPU/CPU |
| Alternativas embebidas de 1B con soporte QNN | No disponible | No disponible | No disponible | No disponible | No hay datos proporcionados |

La comparativa directa se limita al modelo base del cual deriva esta versión. No se dispone de datos de otros modelos comparables en la información suministrada.

## Limitaciones y advertencias
- Contexto reducido a 1.024 tokens en esta cuantización: no es adecuada para conversaciones largas ni documentos extensos.
- La cuantización W4A16 con KV UINT8 puede degradar calidad respecto al modelo base; no se proporcionan medidas de calidad comparativa.
- Modelo orientado exclusivamente a NPU Qualcomm Hexagon HTP; no se ejecuta en GPUs convencionales ni en CPU sin adaptación.
- Riesgo de alucinación presente como en cualquier modelo instructivo de 1.200 millones de parámetros; no se documentan mitigaciones específicas.
- Sesgos: no se han publicado análisis de sesgos en la información disponible.
- Licencia lfm1.0 (LFM Open License v1.0): es responsabilidad del usuario revisar los términos del LICENSE y NOTICE antes del uso comercial.
- Proyecto comunitario independiente: no está afiliado a Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- El runner actualizado debe usarse; la versión previa de `run_lfm25_qc.py` podía bloquear la placa si la NPU rechazaba un archivo de pesos.
- Es necesario alinear la revisión del modelo base (`b9d816ab510f`) con la de los binarios de contexto para evitar incompatibilidades.
- Se requiere `fastrpc` 1.0.7 en la placa y, opcionalmente, `fastrpc-dev` mediante `apt`.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-1.2B-Instruct-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/lfm2.5-1.2b-instruct-qc/
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas de cuantización (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
