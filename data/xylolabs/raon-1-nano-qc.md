# Xylolabs/Raon-1-nano-QC

## Resumen

Raon-1-nano-QC es una cuantización para NPU Qualcomm Hexagon del modelo KRAFTON/Raon-1-nano, publicada por Xylolabs. Se distribuye como binarios de contexto QNN (Qualcomm Neural Network) en formato ONNX Runtime con el backend `onnxruntime-qnn`, pensados para ejecutarse en aceleradores Hexagon HTP (probado en QCS6490 DragonWing, HTP v68). El modelo base es un transformer denso híbrido de 1.500 millones de parámetros efectivos (3.100 millones totales, incluyendo una tabla de embeddings por capa de 1.500 millones), diseñado por KRAFTON AI para seguir instrucciones, mantener contexto conversacional y llamar herramientas en coreano e inglés.

La arquitectura combina 18 capas de Raon Delta Attention (atención lineal con estado recurrente de tamaño fijo) y 6 capas de Multi-Head Latent Attention (MLA) absorbida sin codificación posicional, con hyper-connections restringidas a manifold (mHC) de 4 flujos y embeddings por capa (PLE). La cuantización es W8A16 por canal, con dos binarios de contexto que comparten pesos (AR=8 y AR=1), estado RDA en UINT16, caché KV latente MLA en UINT8 y cabeza LM W8A16 en un único dominio de protección FastRPC, con longitud de contexto de 1024 tokens.

Es relevante porque demuestra la viabilidad de ejecutar un modelo de 1,5B efectivos con atención lineal híbrida en hardware de NPU de gama baja (QCS6490), con un consumo de memoria de 1.574,9 MB en binarios y 363 MB de RSS, a 5,31 tok/s de decodificación. La licencia Apache 2.0 del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido: 18 capas Raon Delta Attention (RDA, atención lineal con estado recurrente) + 6 capas MLA absorbida NoPE; 24 capas totales; mHC de 4 flujos; embeddings por capa (PLE) de 256 dimensiones |
| Parametros totales | 3.100 millones (incluye tabla de embeddings por capa de 1.500 millones) |
| Parametros activos | 1.500 millones efectivos (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens en el modelo base; 1.024 tokens en los binarios QNN cuantizados |
| Tipos de cuantizacion | W8A16 por canal (pesos W8, activaciones A16); estado RDA en UINT16; caché KV latente MLA en UINT8; cabeza LM W8A16 |
| Idiomas soportados | Coreano (ko), inglés (en), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime QNN EP) para NPU Hexagon; el modelo base está disponible en GGUF, MLX y LiteRT-LM |

## Arquitectura y entrenamiento

El modelo base Raon-1-nano emplea una arquitectura híbrida de atención lineal y atención completa. Dieciocho de las 24 capas son Raon Delta Attention (RDA), una atención lineal con regla delta con compuertas de borrado y escritura separadas y estado recurrente de tamaño fijo, lo que permite procesar secuencias largas con coste computacional lineal. Las seis capas restantes son Multi-Head Latent Attention (MLA) absorbida sin codificación posicional, que aportan capacidad de atención completa sobre el contexto. Además, el modelo incorpora Raon-mHC (hyper-connections restringidas a manifold, una versión optimizada de las mHC de DeepSeek que reduce el coste computacional y acelera el entrenamiento) y embeddings por capa (PLE): cada capa tiene su propio embedding de 256 dimensiones por token que ajusta la salida tras el MLP.

La cuantización QC de Xylolabs convierte el modelo a W8A16 por canal y lo empaqueta en dos binarios de contexto QNN con pesos compartidos (AR=8 y AR=1), estado RDA en UINT16, caché KV latente MLA en UINT8 y una cabeza LM W8A16, todo en un único dominio de protección FastRPC con `ctx_len=1024`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en coreano e inglés, con capacidades sólidas en inglés junto a su fortaleza en coreano.
- Seguimiento de instrucciones y conversación multi-turno, con énfasis en conversación natural y fiel al contexto.
- Llamada a herramientas (tool calling / function calling) dentro de conversaciones, orientada a tareas cotidianas como trabajo de oficina y control móvil.
- Razonamiento de múltiples pasos y soporte de agentes (según las capacidades declaradas del modelo base).
- Capacidades multilingües (etiqueta `multilingual`, aunque el entrenamiento se centra en coreano e inglés).
- Despliegue en dispositivo (on-device): el modelo base está disponible en GGUF, MLX y LiteRT-LM para inferencia local, incluido Apple silicon; la versión QC está optimizada para NPU Qualcomm Hexagon.
- Contexto largo nativo de hasta 262.144 tokens en el modelo base (limitado a 1.024 tokens en los binarios QNN cuantizados).

## Casos de uso

- Asistentes conversacionales en coreano en dispositivos móviles o embebidos: el modelo gestiona conversaciones multi-turno con tool calling, y la versión QC permite ejecutarlo en la NPU Hexagon de un QCS6490 con 363 MB de RSS, sin depender de la nube.
- Control de dispositivos móviles mediante llamadas a herramientas: el modelo base está diseñado para invocar herramientas en tareas de control móvil; la versión QC lo habilita en hardware de gama baja con latencia de decodificación de 5,31 tok/s.
- Automatización de tareas de oficina en local: generación de texto y seguimiento de instrucciones en coreano e inglés para resúmenes, redacción y gestión de correo, ejecutándose íntegramente en el dispositivo.
- Evaluación de modelos de atención lineal en NPU: la ficha y los benchmarks permiten comparar el rendimiento de RDA frente a MLA en hardware Hexagon, útil para investigadores que estudian arquitecturas híbridas.
- Prototipado de aplicaciones de borde (edge AI) con contexto limitado: con `ctx_len=1024`, es adecuado para tareas de ventana corta como clasificación de intenciones, extracción de entidades o respuestas rápidas en asistentes de voz.
- Integración en pipelines de inferencia ONNX Runtime con backend QNN: los binarios se cargan con `onnxruntime-qnn` y el script `run_raon_qcs6490.py`, lo que facilita su incorporación en aplicaciones C++/Python sobre dispositivos Qualcomm.
- Benchmarking de cuantización W8A16 en NPU: el repositorio `XylolabsInc/npu-benchmarks` y el script de benchmark permiten reproducir las métricas de prefill y decode en QCS6490.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `pp128` / `tg32`, `ctx_len=1024`, pesos compartidos AR=8/AR=1):

| Hardware | Precision | Binaries (shards+head) | Prefill (`pp128`, `AR=1` / `AR=8`) | Decode (`tg32`) | RSS / Temp |
| --- | --- | ---: | ---: | ---: | --- |
| QCS6490 DragonWing | W8A16 + W8 head | 1.574,9 MB | 6,81 / 30,61 tok/s | 5,31 tok/s | 363 MB / 46,9 °C |

No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card del modelo base menciona comparativas con modelos abiertos de tamaño similar en seguimiento de instrucciones, seguimiento de contexto y conversación en coreano, pero sin cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 1.574,9 MB de binarios (shards + cabeza) y 363 MB de RSS en el QCS6490; el modelo base en otras cuantizaciones no tiene cifras disponibles.
- GPU/NPU recomendadas: NPU Qualcomm Hexagon HTP v68 (QCS6490 DragonWing) es el hardware de referencia probado; no se dispone de datos para otras NPU o GPU.
- ¿Cabe en GPU de consumo? La versión QC está pensada para NPU Hexagon, no para GPU de consumo. El modelo base (1,5B efectivos) es compatible con GPU de consumo en cuantizaciones GGUF/MLX, pero no se proporcionan cifras de VRAM.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn` con el script `run_raon_qcs6490.py`; el modelo base soporta GGUF (llama.cpp), MLX (Apple silicon) y LiteRT-LM.
- Latencia y throughput: prefill de 6,81 tok/s (AR=1) y 30,61 tok/s (AR=8) con `pp128`; decodificación de 5,31 tok/s con `tg32`; temperatura de 46,9 °C.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de modelos comparables en la información proporcionada. La model card del modelo base indica que lidera frente a modelos abiertos de tamaño similar en seguimiento de instrucciones, seguimiento de contexto y conversación en coreano, pero no detalla qué modelos ni con qué métricas.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Raon-1-nano-QC (Xylolabs) | 1,5B efectivos / 3,1B totales | 1.024 (QNN); 262.144 (base) | Apache 2.0 | Binarios QNN para NPU Hexagon | Cuantización W8A16 para QCS6490 |
| KRAFTON/Raon-1-nano | 1,5B efectivos / 3,1B totales | 262.144 | Apache 2.0 | GGUF, MLX, LiteRT-LM | Modelo base sin cuantizar para NPU |
| Otros modelos de ~1,5B | no disponible | no disponible | no disponible | no disponible | Sin datos en la información proporcionada |

## Limitaciones y advertencias

- La versión QC limita el contexto a 1.024 tokens, muy por debajo de los 262.144 tokens del modelo base; no es adecuada para tareas que requieran contexto largo.
- El rendimiento de decodificación es bajo (5,31 tok/s en QCS6490), lo que limita su uso en aplicaciones interactivas de tiempo real.
- Solo se ha validado en QCS6490 DragonWing (Hexagon HTP v68); el comportamiento en otras NPU Qualcomm no está documentado.
- El modelo está entrenado principalmente en coreano e inglés; el soporte multilingüe más allá de estos idiomas no está cuantificado.
- Riesgo de alucinación no evaluado en la información disponible; como modelo de 1,5B efectivos, es esperable una capacidad de razonamiento limitada frente a modelos mayores.
- Sesgos conocidos no documentados en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el archivo NOTICE; el proyecto es independiente y no está afiliado ni respaldado por Qualcomm.
- Las marcas Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated; su mención no implica respaldo.
- El repositorio ocupa 13,0 GB, lo que puede ser un obstáculo para dispositivos con almacenamiento limitado.
- No se proporcionan datos sobre el dataset de entrenamiento, el número de tokens ni si se aplicó RLHF/DPO, lo que dificulta evaluar la calidad y los sesgos del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-QC
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/raon-1-nano-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Raon-1-nano-QC/blob/main/BENCHMARKS.md
- Página de KRAFTON AI: https://krafton.ai/en/
- Perfil de KRAFTON en Hugging Face: https://huggingface.co/KRAFTON
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- X (Twitter) de KRAFTON AI: https://x.com/Krafton_AI
- Discord de la comunidad: https://discord.gg/sDG7mmZPnc
- Paper (arXiv:2605.28207): https://arxiv.org/abs/2605.28207
