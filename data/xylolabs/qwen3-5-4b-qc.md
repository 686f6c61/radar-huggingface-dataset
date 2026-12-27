# Xylolabs/Qwen3.5-4B-QC

## Resumen

Qwen3.5-4B-QC es una compilación cuantizada del modelo Qwen/Qwen3.5-4B (commit `851bf6e806ef`) publicada por Xylolabs para ejecutarse en la NPU Hexagon de Qualcomm mediante ONNX Runtime QNN. El paquete contiene binarios de contexto QNN con pesos cuantizados con GPTQ en formato W4A16 (con protección W8 por canal en las proyecciones sensibles), más una cabeza LM W8A16 en dos partes, repartidos en cinco dominios de protección FastRPC con una longitud de contexto configurada de 1024 tokens.

El objetivo es permitir la inferencia del modelo base de 4B parámetros en hardware edge de Qualcomm (plataforma QCS6490 DragonWing, Hexagon HTP v68), algo que el modelo original en Transformers no puede ejecutar directamente en esa NPU. La relevancia actual es doble: por un lado, el modelo base Qwen3.5-4B incorpora una arquitectura híbrida con Gated DeltaNet y atención parcial con RoPE, y por otro, este build demuestra una ruta de despliegue (quantización GPTQ + binarios QNN) para llevar modelos de ese tamaño a dispositivos con NPU.

El autor advierte explícitamente en la model card que este build responde con menos precisión que el original (78 aciertos de 96 preguntas de prueba frente a 91 del original) y que se publicará una versión corregida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: decodificador de 32 capas con 24 capas Gated DeltaNet (atención lineal) y 8 capas Gated Attention con Partial-RoPE y GQA; empaquetada como binarios de contexto QNN |
| Parametros totales | 4B (modelo base Qwen3.5-4B; dimensión oculta 2560, FFN intermedio 9216, embeddings 248320 con LM head atado) |
| Parametros activos | No disponible (no se indica que el 4B sea MoE; la model card del base menciona una familia con MoE disperso, pero no para este checkpoint) |
| Longitud de contexto | 1024 tokens en los binarios QNN (`ctx_len=1024`); el modelo base soporta 262,144 de forma nativa y hasta 1,010,000 extendido, no aplicable a este paquete |
| Tipos de cuantizacion | GPTQ W4A16 con protección W8 por canal en proyecciones sensibles; LM head W8A16; estado recurrente en UINT16 y caché KV en UINT8; `AR=8`/`AR=1` con pesos compartidos entre las 5 particiones PD |
| Idiomas soportados | en, zh, ko y multilingüe (el modelo base declara cobertura de 201 idiomas y dialectos) |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3.5-4B) |
| Formato de pesos | ONNX / ONNX Runtime QNN (binarios de contexto QNN; repo de 3,8 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B es un modelo de lenguaje causal con codificador de visión en el original, con 32 capas dispuestas en un patrón de 8 bloques que alternan tres subcapas Gated DeltaNet seguidas de una Gated Attention. Las capas DeltaNet usan atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128; las capas de atención usan 16 cabezas para Q y 4 para KV con dimensión 256 y RoPE parcial de dimensión 64. Incluye Multi-Token Prediction (MTP) entrenado en varios pasos. El entrenamiento del base combina preentrenamiento y postentrenamiento con RL a gran escala en entornos multiagente; no se detalla en la información disponible el número de tokens ni la composición del dataset, ni si hubo DPO o RLHF específico.

El paquete Qwen3.5-4B-QC no entrena el modelo: lo cuantiza con GPTQ y lo compila a binarios de contexto QNN para la NPU Hexagon. Se generan cuatro binarios de pesos compartidos con factores de agregación `AR=8` y `AR=1`, repartidos en cinco dominios de protección FastRPC, con el estado recurrente en UINT16 y la caché KV en UINT8. La cabeza LM se distribuye en dos partes en W8A16. No se ha documentado en la información disponible ninguna innovación adicional del proceso de compilación (por ejemplo, decodificación especulativa o atención lineal optimizada para NPU).

## Capacidades

- Generación de texto autorregresiva en inglés, chino, coreano y otros idiomas cubiertos por el modelo base.
- Razonamiento y matemáticas heredados de Qwen3.5-4B, limitados por la ventana de 1024 tokens del build QNN y por la pérdida de precisión del cuantizado.
- Generación de código y tareas de instrucción del modelo base (no se detalla en la model card del build QNN si el formato de prompt chat está incorporado).
- Capacidades de visión del modelo base descartadas en este paquete: los binarios QNN son de decodificador de texto; no se menciona codificador de visión.
- No se menciona soporte de tool calling, function calling, modo thinking ni agentes en la información disponible.

## Casos de uso

- Asistente de texto local en dispositivos edge con NPU Qualcomm: el paquete está compilado para QNN y se ejecuta con `onnxruntime-qnn` sobre Hexagon HTP, por lo que encaja en aplicaciones embebidas con presupuesto de memoria reducido (RSS medido de 666 MB).
- Prototipado de modelos de 4B en hardware QCS6490 DragonWing: sirve para validar pipelines de cuantización GPTQ a QNN antes de llevar modelos más grandes o más recientes a la misma plataforma.
- Generación de texto en entornos sin GPU: la ejecución sobre NPU permite inferencia sin acelerador dedicado, con 3,93 tok/s de prefill y 3,42 tok/s de decodificación en `pp128`/`tg32`.
- Integración en aplicaciones de línea de comandos o scripts de evaluación: el repositorio incluye `run_qwen3_5_qcs6490.py` con flag `--bench`, útil para reproducir mediciones de rendimiento en nuevos dispositivos.
- Evaluación comparativa de precisión tras cuantización: el propio autor documenta la caída de aciertos (78/96 frente a 91/96) para estudios de tolerancia a W4A16 en este tipo de arquitecturas híbridas.
- Despliegue de bajo consumo en dispositivos con Hexagon HTP v68: la temperatura reportada (49,3 °C) y el estado recurrente en UINT16 sugieren viabilidad en entornos con disipación limitada.
- Base para tareas de generación corta en idiomas asiáticos (chino y coreano) en dispositivos de borde, dado el soporte multilingüe del modelo original.

## Benchmarks y rendimiento

Resultados de rendimiento medidos por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `pp128` / `tg32`, `ctx_len=1024`, 5 particiones PD con pesos compartidos `AR=8`/`AR=1`):

| Hardware | Precisión | Binarios (shards+cabeza) | Prefill (`pp128`, `AR=1`) | Decode (`tg32`) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + cabeza W8 | 2.473,6 MB | 3,93 tok/s | 3,42 tok/s | 666 MB / 49,3 °C |

Precisión de la evaluación de calidad del autor: 78 aciertos de 96 preguntas en este build, frente a 91 del modelo original (no se detalla el conjunto de test ni el protocolo).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (plataforma QCS6490 DragonWing); no se documenta ejecución en GPU de sobremesa.
- Tamaño en disco: 3,8 GB en el repositorio; suma de binarios + cabeza de 2.473,6 MB según la tabla de benchmarks.
- Memoria en ejecución: RSS medido de 666 MB en QCS6490.
- GPU recomendadas: no aplica; el paquete requiere `onnxruntime-qnn` y NPU Qualcomm.
- ¿Cabe en GPU de consumo? No es su ruta de despliegue documentada; no hay información sobre ejecución con CUDA/ROCm de estos binarios QNN.
- Opciones de despliegue: ONNX Runtime con el ejecutor QNN (`onnxruntime-qnn`), script `run_qwen3_5_qcs6490.py`. No se documenta vLLM, llama.cpp ni Ollama.
- Latencia y throughput: 3,93 tok/s en prefill (`pp128`, `AR=1`) y 3,42 tok/s en decodificación (`tg32`) con ventana de 1024 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-QC (este) | 4B (W4A16) | 1024 (build QNN) | 3,93/3,42 tok/s en QCS6490; 78/96 en test del autor | Apache 2.0 | Hugging Face: Xylolabs/Qwen3.5-4B-QC |
| Qwen/Qwen3.5-4B (base) | 4B | 262.144 nativo, extensible a 1.010.000 | 91/96 en test del autor; sin datos de throughput en esta información | Apache 2.0 | Hugging Face: Qwen/Qwen3.5-4B |
| Otros builds QNN de modelos 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Precisión degradada reconocida por el autor: 78/96 frente a 91/96 del modelo original; existe una versión corregida anunciada pero no publicada en esta información.
- Ventana de contexto muy limitada: 1024 tokens en los binarios QNN, frente a 262.144 nativos del modelo base; no apta para tareas de contexto largo.
- Rendimiento reducido: 3,42 tok/s de decodificación es un throughput bajo para aplicaciones interactivas.
- Sin capacidades de visión en este paquete: el modelo base es multimodal, pero el build QNN es solo de decodificador de texto.
- Sin información sobre soporte de herramientas, agentes o modo thinking en el build; no asumir que funcionan como en el modelo base.
- El autor no detalla el conjunto de evaluación de precisión (96 preguntas), por lo que la calidad real en producción puede variar.
- Licencia Apache 2.0 heredada del modelo base; revisar `LICENSE` y `NOTICE` del repo.
- Marcas: proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- Requiere hardware específico (NPU Qualcomm Hexagon); no hay ruta documentada para los usuarios sin esa NPU.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-5-4b-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio relacionado (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
