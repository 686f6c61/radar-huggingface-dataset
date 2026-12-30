# Xylolabs/Raon-1-nano-QC

## Resumen
Raon-1-nano-QC es un paquete de binarios de contexto QNN cuantizados para NPU Qualcomm Hexagon, generado por Xylolabs a partir del modelo base KRAFTON/Raon-1-nano. Se trata de una distribución orientada a la acelaración en hardware, no de un modelo entrenado desde cero: el trabajo de Xylolabs consiste en convertir y cuantizar los pesos del modelo a W8A16 por canal y empaquetarlos en dos context binaries con pesos compartidos (`AR=8` y `AR=1`), más una LM head W8A16, todo dentro de un único dominio de protección FastRPC con `ctx_len=1024`.

El modelo base, desarrollado por KRAFTON AI, es un transformer denso de 1,5B parámetros efectivos (3,1B totales, incluyendo una tabla de embeddings por capa de 1,5B). Su arquitectura híbrida de 24 capas combina 18 capas de Residual Delta Attention (RDA) con 6 capas de Multi-Head Latent Attention (MLA) absorbida sin RoPE (NoPE), además de conexiones hiper-híbridas de 4 flujos con restricción de manifold (mHC) y embeddings por capa (PLE).

La relevancia de esta ficha radica en que permite ejecutar un modelo de ~1,5B parámetros efectivos en una NPU de móvil o placa embebida (QCS6490 DragonWing) con aproximadamente 7,2 tok/s de decodificación y una fidelidad muy alta respecto al original en BF16 (90/92 respuestas correctas). Es un caso práctico de despliegue on-device para escenarios sin GPU dedicada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 24 capas (18 RDA + 6 MLA absorbida NoPE), con 4-stream mHC y PLE |
| Parametros totales | 3,1B (incluye tabla de embeddings por capa de 1,5B) |
| Parametros activos | No aplica (modelo denso; 1,5B efectivos) |
| Longitud de contexto | Nativa hasta 262.144 tokens en el modelo base; los binarios QNN de este paquete están limitados a `ctx_len=1024` |
| Tipos de cuantizacion | W8A16 por canal para pesos; LM head W8; estado RDA en `UINT16`; caché KV latente MLA en `UINT8`; binarios `AR=8`/`AR=1` con pesos compartidos |
| Idiomas soportados | Coreano (`ko`), inglés (`en`), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | QNN context binaries (ONNX Runtime QNN, ejecutados vía FastRPC); el modelo base está disponible en GGUF, MLX y LiteRT-LM |

## Arquitectura y entrenamiento
La arquitectura del paquete QNN es la del modelo base KRAFTON/Raon-1-nano, de 24 capas, con dos mecanismos de atención distintos según la capa: 18 capas usan Residual Delta Attention (RDA) y 6 capas usan Multi-Head Latent Attention (MLA) absorbida con NoPE. Esta combinación busca reducir el coste de la caché KV manteniendo capacidad de contexto largo. Además, incorpora hyper-connections de 4 flujos restringidas a manifold (mHC) y embeddings por capa (PLE), que añaden 1,5B parámetros de tabla pero solo ~1,5B efectivos en cómputo.

En cuanto al entrenamiento, el modelo base fue desarrollado por KRAFTON AI. La información proporcionada no detalla el número de tokens, composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El trabajo de cuantización de Xylolabs se realizó sobre el checkpoint `b2ad9e4ba2e3`, con calibración W8A16 por canal y empaquetado en dos context binaries con ratios de atención `AR=8` y `AR=1` para hacer viable la ejecución en NPU Hexagon con `ctx_len=1024`. El paquete incluye scripts (`run_raon_qcs6490.py`, `qnn_multipd.py`) y una actualización el 2026-12-29 que corrige posibles cuelgues en la placa si la NPU rechaza un archivo de pesos.

## Capacidades
- Generación de texto en coreano e inglés con instrucciones complejas y seguimiento de contexto conversacional.
- Seguimiento de instrucciones (instruction following) dentro de conversaciones multi-turno.
- Tool calling / function calling dentro de conversaciones, orientado a tareas de oficina y control de dispositivo móvil.
- Capacidades multilingües limitadas a coreano e inglés con soporte multilingüe residual.
- Razonamiento matemático básico y preguntas de conocimiento general (según la evaluación de 92 preguntas cortas en inglés y coreano).
- Ejecución local en NPU Qualcomm Hexagon con cuantización W8A16.
- No se documenta visión, audio ni modo thinking en la información proporcionada.

## Casos de uso
- Asistente on-device para placas QCS6490/DragonWing: el modelo se ejecuta en la NPU Hexagon con ~7,2 tok/s de decodificación, por lo que encaja en aplicaciones embebidas donde no hay GPU y se requiere procesamiento local sin nube.
- Atención al cliente en coreano con contexto corto: el paquete soporta `ctx_len=1024` tokens, suficiente para diálogos breves y consultas de soporte; la fidelidad de 90/92 respuestas frente al BF16 permite usar plantillas de respuesta consistentes.
- Automatización de tareas de oficina mediante tool calling: el modelo base está diseñado para invocar herramientas en conversación; el paquete QNN permite integrarlo en asistentes locales que ejecuten acciones sobre archivos, calendario o correo.
- Control de dispositivo móvil por voz/texto en hardware embebido: con 7,2 tok/s y 366 MB de RSS, el modelo cabe en memoria de placas con recursos limitados y responde en tiempo razonable para comandos cortos.
- Prototipado de agentes conversacionales en coreano/inglés en entornos sin GPU: la combinación de binarios `AR=8` y `AR=1` y el prefill con `--use-ar-prefill` permiten procesar prompts de 8 tokens en paralelo.
- Investigación de cuantización NPU: el paquete sirve como caso reproducible de cuantización W8A16 por canal con pesos compartidos y estado RDA en `UINT16` para validar pipelines de conversión a QNN.
- Evaluación comparativa de calidad BF16 frente a W8A16: los resultados de 90/92 y 81/85 coincidencias textuales son útiles como referencia en estudios de degradación de cuantización.

## Benchmarks y rendimiento
Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, un núcleo Cortex-A78 con `taskset -c 4`, `pp128`/`tg32`, `ctx_len=1024`):

| Hardware | Precisión | Tamaño binarios (shards + head) | Prefill (`pp128`) | Decode (`tg32`) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 + W8 head | 1.574,1 MB | 8,78 / 35,80 tok/s | 7,21 tok/s | 366 MB / 57,9 °C |

Evaluación de precisión (92 preguntas cortas en inglés y coreano, decodificación greedy; 4 de 96 excluidas por estar en prompts de calibración):

| Modelo | Correctas | Texto idéntico al original |
|---|---|---|
| KRAFTON/Raon-1-nano, BF16 | 90 de 92 | — |
| Este paquete, QCS6490 DragonWing | 90 de 92 | 81 |
| Este paquete con `--use-ar-prefill` | 90 de 92 | 85 |

No se han publicado benchmarks estándar tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware
- VRAM/RAM: en la medición del paquete con QNN, el RSS reportado es de 366 MB en la placa y los binarios suman 1.574,1 MB en disco (shards + LM head).
- GPU recomendadas: no disponible (el paquete está orientado a NPU Qualcomm Hexagon, no a GPU).
- Hardware objetivo: QCS6490 DragonWing con Hexagon HTP v68 y soporte FastRPC (se requiere `fastrpc-dev` en la placa con FastRPC 1.0.7).
- Cabe en hardware de consumo embebido (placa QCS6490) pero no está pensado para GPU de consumo; para GPU/CPU se recomienda usar el modelo base en GGUF, MLX o LiteRT-LM.
- Opciones de despliegue: ONNX Runtime con `onnxruntime-qnn`, script `run_raon_qcs6490.py`; el modelo base soporta GGUF, MLX y LiteRT-LM.
- Latencia y throughput: prefill 8,78 tok/s (1 token cada vez) o 35,80 tok/s con `--use-ar-prefill` (8 tokens a la vez); decodificación 7,21 tok/s con `tg32`; RSS 366 MB; temperatura 57,9 °C.
- Limitación de contexto en la NPU: los binarios QNN están compilados con `ctx_len=1024`, muy inferior al contexto nativo del modelo base (hasta 262.144 tokens).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Raon-1-nano-QC (este paquete) | 1,5B efectivos / 3,1B totales | 1024 tokens (en QNN) | Prefill 8,78–35,80 tok/s; decode 7,21 tok/s en QCS6490 | Apache 2.0 | Hugging Face (Xylolabs) |
| KRAFTON/Raon-1-nano (BF16, base) | 1,5B efectivos / 3,1B totales | Hasta 262.144 tokens | 90/92 en evaluación de 92 preguntas; sin cifras de velocidad en la info disponible | Apache 2.0 | Hugging Face (KRAFTON), GGUF/MLX/LiteRT-LM |
| Modelos similares de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- Este paquete está compilado para NPU Qualcomm Hexagon; no es ejecutable en GPU ni CPU genéricas.
- Contexto efectivo limitado a `ctx_len=1024` tokens en los binarios QNN, frente a los 262.144 tokens del modelo base.
- Precisión degradada en coincidencia textual: 81 de 92 con decodificación por defecto y 85 de 92 con `--use-ar-prefill`, aunque el número de respuestas correctas se mantiene (90/92).
- La cuantización W8A16 y W8 puede introducir errores en tareas sensibles a precisión numérica (cálculo, formato exacto).
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.
- Idiomas limitados a coreano e inglés; el rendimiento en otros idiomas no está documentado.
- Requiere FastRPC 1.0.7 y `fastrpc-dev` en la placa; versiones anteriores de los scripts (`run_raon_qcs6490.py` y `qnn_multipd.py` anteriores al 2026-12-29) podían colgar la placa si la NPU rechazaba un archivo de pesos.
- Los archivos de pesos anteriores al 2026-12-27 deben descargarse de nuevo.
- Licencia Apache 2.0 permite uso comercial; se recomienda revisar el `NOTICE` y el `LICENSE` incluidos.
- Marcas: Qualcomm, Dragonwing y Hexagon son marcas de Qualcomm; el proyecto es independiente y no está afiliado ni patrocinado por Qualcomm.
- En modelos de 1,5B efectivos, la capacidad de razonamiento complejo y el seguimiento de instrucciones muy largas es inferior a la de modelos de mayor tamaño.

## Enlaces
- Hugging Face (este paquete): https://huggingface.co/Xylolabs/Raon-1-nano-QC
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Guía Model Zoo: https://modelzoo.xylolabs.com/m/raon-1-nano-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Homepage KRAFTON AI: https://krafton.ai/en/
- Hugging Face KRAFTON: https://huggingface.co/KRAFTON
- X (Twitter) KRAFTON AI: https://x.com/Krafton_AI
- Discord Community KRAFTON: https://discord.gg/sDG7mmZPnc
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
