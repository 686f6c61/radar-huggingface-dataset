# Xylolabs/LFM2.5-1.2B-Thinking-QC

## Resumen

LFM2.5-1.2B-Thinking-QC es una cuantización específica para NPU de Qualcomm Hexagon del modelo LiquidAI/LFM2.5-1.2B-Thinking, publicada por Xylolabs. No es un modelo nuevo, sino un paquete de binarios de contexto QNN (QNN context binaries) generados con ONNX Runtime QNN para ejecutar el modelo base en aceleradores HTP de Qualcomm. El modelo base es un decoder híbrido de 16 capas con 1.200 millones de parámetros y modo de razonamiento (thinking).

La relevancia de esta ficha radica en que permite desplegar un modelo de razonamiento de 1,2B en hardware de borde con NPU integrada (por ejemplo, la plataforma QCS6490 DragonWing con Hexagon HTP v68), algo poco habitual en modelos con capacidad de razonamiento. La cuantización aplicada es W4A16 con caché KV en UINT8 y una longitud de contexto de 1024 tokens, lo que reduce el peso del binario a 658 MB (AR=1) o 526 MB (AR=64).

El proyecto es independiente y no está afiliado ni patrocinado por Qualcomm. La licencia heredada del modelo base es LFM Open License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder híbrido de 16 capas (modelo base LFM2.5-1.2B-Thinking) |
| Parametros totales | 1.200 millones (1.2B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 1024 tokens (ctx_len configurado en la cuantización QC) |
| Tipos de cuantizacion | W4A16 con caché KV en UINT8; binarios QNN (AR=1 y AR=64) |
| Idiomas soportados | inglés, coreano, chino, japonés, multilingüe |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | ONNX / binarios de contexto QNN (onnxruntime-qnn) para Hexagon NPU |
| Tamano del repo | 1,5 GB |

## Arquitectura y entrenamiento

El modelo base es un decoder híbrido de 16 capas de LiquidAI, con 1.2B de parámetros y capacidad de razonamiento en modo thinking (etiquetas think). La información disponible no detalla la composición exacta del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO; estos datos deben consultarse en la model card del modelo base.

La contribución de esta versión QC es la cuantización y empaquetado para el stack de Qualcomm: se generan binarios de contexto QNN con pesos en W4A16 (pesos de 4 bits, activaciones de 16 bits) y caché KV en UINT8, con dos variantes de tamaño de batch autoregresivo (AR=1 y AR=64). El paquete se ejecuta mediante onnxruntime-qnn sobre el Hexagon HTP, lo que permite inferencia en NPU sin GPU dedicada. El repositorio incluye un script `run_lfm25_qc.py` para lanzar la inferencia desde línea de comandos.

## Capacidades

- Generación de texto en modo razonamiento (thinking), heredada del modelo base LFM2.5-1.2B-Thinking.
- Razonamiento multi-paso y resolución de problemas, con la salvedad del contexto reducido a 1024 tokens en esta cuantización.
- Soporte multilingüe: inglés, coreano, chino, japonés y uso multilingüe general.
- Ejecución en NPU Qualcomm Hexagon mediante ONNX Runtime QNN.
- Dos variantes de binario según el tamaño de batch autoregresivo (AR=1 para baja latencia, AR=64 para mayor throughput).
- No se documenta soporte de tool calling, function calling, visión, audio ni agentes en la información disponible.

## Casos de uso

- Inferencia en dispositivos de borde con NPU Qualcomm: el modelo se ejecuta sobre Hexagon HTP v68 (por ejemplo, QCS6490 DragonWing) con 658 MB o 526 MB de binario, adecuado para equipos embebidos sin GPU.
- Asistentes locales con razonamiento en dispositivos IoT o industriales: el modo thinking permite resolver consultas de lógica o cálculo sencillas sin conexión a la nube, con un contexto de 1024 tokens suficiente para prompts cortos.
- Clasificación y resumen de textos breves en coreano, chino, japonés o inglés: el soporte multilingüe permite atender documentación o mensajes cortos en estos idiomas en el propio dispositivo.
- Prototipado de pipelines ONNX Runtime QNN: el repositorio sirve como referencia para integrar modelos cuantizados en aplicaciones que usan onnxruntime-qnn y el SDK de Qualcomm.
- Evaluación de rendimiento en NPU: los binarios AR=1 y AR=64 permiten medir latencia y throughput (456,47 tokens/s en prefill pp128 y 19,33 tokens/s en generación tg32 sobre QCS6490) para dimensionar aplicaciones de borde.
- Educación e investigación en cuantización W4A16: el paquete documenta el proceso de cuantización y los benchmarks asociados, útil para estudiar el impacto de la precisión en modelos de razonamiento pequeños.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 658 MB / 526 MB | 456,47 | 19,33 | 126 MB / 51,9 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible; solo se aportan métricas de rendimiento de inferencia en la NPU indicada.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 658 MB (AR=1) o 526 MB (AR=64) de binario QNN, con 126 MB de RSS medidos en QCS6490.
- GPU recomendadas: no aplica; el paquete está orientado a NPU Qualcomm Hexagon (HTP v68 en QCS6490 DragonWing). No se documenta ejecución en GPU NVIDIA/AMD.
- Cabe en hardware de borde con NPU Qualcomm; no se indica compatibilidad con GPU de consumo (RTX 4090, etc.) en esta versión QC.
- Opciones de despliegue: onnxruntime + onnxruntime-qnn (requiere `pip install onnxruntime onnxruntime-qnn numpy tokenizers huggingface-hub`) y el script `run_lfm25_qc.py` incluido en el repositorio.
- Latencia y throughput: 456,47 tokens/s en prefill (pp128) y 19,33 tokens/s en generación (tg32) sobre QCS6490 DragonWing en modo burst; temperatura de 51,9 °C.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Thinking-QC | 1,2B | 1024 tokens (cuantización QC) | ONNX/QNN para Hexagon NPU | LFM Open License v1.0 | Hugging Face (Xylolabs) |
| LiquidAI/LFM2.5-1.2B-Thinking (base) | 1,2B | no disponible en la información | safetensors/ONNX según repo base | LFM Open License v1.0 | Hugging Face (LiquidAI) |
| Alternativas de 1-3B para borde | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otras alternativas de la misma categoría (modelos de ~1-3B para NPU de borde) no está disponible en la información proporcionada. La diferencia clave frente al modelo base es el empaquetado para NPU Qualcomm y la reducción de contexto a 1024 tokens.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens en esta cuantización, muy por debajo de lo habitual en modelos de razonamiento; puede truncar cadenas de pensamiento largas.
- La cuantización W4A16 y la caché KV en UINT8 pueden degradar la calidad respecto al modelo base en tareas de razonamiento; no se publican benchmarks de calidad que lo cuantifiquen.
- Dependencia de hardware Qualcomm Hexagon (HTP v68); no es portable a GPU o CPU genéricas sin recompilar.
- Licencia LFM Open License v1.0: es necesario revisar los términos de uso comercial antes de desplegar en producción.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm; el soporte y las actualizaciones dependen de Xylolabs.
- Riesgo de alucinación inherente a modelos de 1,2B, agravado por la cuantización de 4 bits.
- Idiomas soportados documentados: inglés, coreano, chino y japonés; el rendimiento en castellano no está documentado.
- No se documenta soporte de tool calling, agentes ni visión en esta versión.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-1.2B-Thinking-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Repositorio de herramientas de cuantización (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos (referenciado en la model card): BENCHMARKS.md dentro del repositorio de Hugging Face
- Licencia (referenciada): LICENSE y NOTICE dentro del repositorio de Hugging Face
