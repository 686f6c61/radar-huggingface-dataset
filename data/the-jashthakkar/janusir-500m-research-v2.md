# the-jashthakkar/JanusIR-500m-Research-v2

## Resumen

JanusIR-500m-Research-v2 es un modelo de pesos abiertos de 503.358.573 parametros (aproximadamente 500 millones) desarrollado por Jash Thakkar, orientado especificamente al razonamiento sobre representacion intermedia de compiladores (LLVM IR). A diferencia de los modelos de codigo genericos, que tratan el codigo como una secuencia plana de tokens, este modelo combina un transformer causal decoder-only con una red de atencion sobre grafos (RGAT) que modela explicitamente el grafo de flujo de control (CFG), el grafo de flujo de datos (DFG) y las relaciones de forma de asignacion unica estatica (SSA).

La relevancia del modelo radica en su enfoque dual: procesa cada funcion LLVM IR por dos vias simultaneas, una secuencia de tokens y una estructura de grafo tipada, fusionadas mediante atencion cruzada con sesgo de alineacion. Esto lo hace adecuado para tareas de verificacion estructural que los LLM planos resuelven por proximidad de linea, como determinar alcanzabilidad de bloques basicos, cadenas def-uso o nodos phi de SSA.

Esta es la version v2 del release anterior (JanusIR-500M-Research), y segun la model card duplica el F1 de razonamiento sobre compiladores en el conjunto de test retenido. El modelo se distribuye bajo licencia Apache-2.0 y esta entrenado exclusivamente con corpus permisivos verificados por SPDX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (GQA, QK-RMSNorm, RoPE, SwiGLU) + RGAT de 4 relaciones + puente de fusion por atencion cruzada |
| Parametros totales | 503.358.573 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento

El modelo consta de dos vias nativas. La via A es un transformer decoder-only de 22 capas con `d_model=1280`, atencion GQA con 20 cabezas de consulta y 4 de clave/valor, QK-RMSNorm, RoPE y SwiGLU con `d_ff=4480`, sobre un tokenizador de subpalabras y palabras clave de LLVM IR con vocabulario de 8192 y cero tokens desconocidos. La via B es una RGAT de 4 capas con `d_graph=512` que propaga mensajes tipados sobre cuatro relaciones: control secuencial intra-bloque (`CFG_SEQ`), saltos condicionales y switch inter-bloque (`CFG_BRANCH`), enlaces productor-consumidor SSA (`DFG_DEF_USE`) y procedencia de valores y predecesores en nodos phi (`SSA_PHI`). Ambas vias se conectan mediante 4 capas de atencion cruzada con 8 cabezas, un sesgo estructural de logits y puertas residuales `tanh`, sumando 26,60 millones de parametros estructurales y de fusion.

El entrenamiento se organizo en cinco etapas. La etapa A realizo preentrenamiento lexico de siguiente token sobre 3600 funciones LLVM IR deduplicadas por SHA-1 (MIT: 2140, Apache-2.0: 787, BSD-3-Clause: 285, ISC: 222, BSD-2-Clause: 156, Unlicense: 10), agrupadas por fichero fuente sin fuga entre particiones, reduciendo la perplejidad de validacion de 10547,95 a 4,29 en la epoca 3. La etapa B preentreno la RGAT de forma independiente en prediccion de enlaces relacionales de 5 vias y recuperacion de opcodes enmascarados al 20 por ciento. La etapa C unio ambas vias con alineacion contrastiva InfoNCE, bajando `align_loss` de 2,541 a 0,175. La etapa D aplico SFT estructurado de 6 tareas sobre 14.450 ejemplos de entrenamiento y 600 de validacion, con enmascaramiento de perdida solo en la completacion, NEFTune (`alpha=5.0`) y trazas de razonamiento con etiquetas think y marcador `#FINAL:`, alcanzando 0,4469 de perdida de validacion (perplejidad de completacion 1,56). La etapa E aplico DPO anclado a referencias precalculadas contra alucinaciones corrompidas por el compilador, con una puerta automatica de campeon que selecciono el checkpoint de la etapa D como modelo final.

## Capacidades

- Generacion de texto especializada en LLVM IR y razonamiento sobre compiladores.
- Verificacion estructural de grafos: alcanzabilidad de bloques basicos (CFG_BLOCKS), destinos de salto (BRANCH_TARGETS), cadenas def-uso (DEF_USE) y nodos phi SSA (SSA_PHI).
- Razonamiento multi-paso con trazas explicitas mediante etiquetas think y marcador `#FINAL:`.
- Recuperacion de opcodes enmascarados en representacion intermedia.
- Prediccion de enlaces relacionales tipados sobre grafos de compilador.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente: no disponible.
- Capacidades multilingues: limitadas al ingles.
- Vision o audio: no soportadas.

## Casos de uso

- Analisis estatico asistido en pipelines de CI: el modelo puede verificar si un bloque basico es alcanzable dado un guard de rama, integrándose como paso previo a un analizador estatico tradicional para reducir falsos positivos.
- Deteccion de codigo muerto: usando las relaciones DFG y SSA, el modelo puede identificar registros muertos candidatos a eliminacion de codigo muerto (DCE) antes de ejecutar el pase optimizador real.
- Depuracion de optimizaciones: dado un fragmento IR antes y despues de un pase, el modelo puede razonar sobre que valores SSA cambiaron de productor o consumidor y señalar transformaciones sospechosas.
- Educacion en compiladores: el modelo puede explicar paso a paso, con trazas think, por que un nodo phi recibe un valor de un predecesor concreto en un CFG dado.
- Generacion de anotaciones estructurales: etiquetar funciones LLVM IR con metadatos de CFG/DFG para alimentar herramientas de visualizacion o bases de datos de grafos de codigo.
- Filtrado previo en pipelines de fuzzing: descartar mutaciones de IR que rompen invariantes estructurales basicas (por ejemplo, saltos a bloques inexistentes) antes de invocar al compilador, ahorrando ciclos de ejecucion.
- Asistencia a revisiones de seguridad de IR: señalar cadenas def-uso que transportan valores controlados por el atacante hasta puntos sensibles, como base para un analisis de flujo de informacion mas profundo.

## Benchmarks y rendimiento

Resultados sobre 40 programas retenidos y 236 consultas de verificacion, en decodificacion determinista (`temperature=0.0`):

| Tarea | Jaccard | Precision | Recall | F1 |
|---|---|---|---|---|
| CFG_BLOCKS | 67,07% | 79,52% | 69,95% | 72,54% |
| BRANCH_TARGETS | 70,00% | 72,50% | 72,50% | 72,50% |
| DEF_USE | 42,99% | 51,97% | 45,22% | 47,43% |
| SSA_PHI | 70,17% | 74,52% | 70,94% | no disponible (truncado en la model card) |

La model card indica que v1 obtuvo 33,09% de Jaccard y 37,74% de F1 en el agregado, y que v2 duplica el F1 de razonamiento sobre compiladores respecto a v1, aunque no se aporta la cifra agregada exacta de v2.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1,0 GB solo para pesos; con activaciones y cache de atencion para contexto 1024, el consumo realista se situa en torno a 1,5-2,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor entreno en NVIDIA L4 (22,03 GB) con bfloat16 y FlashAttention SDPA.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4060 Ti, RTX 4070, RTX 4090 y equivalentes; tambien en GPUs de portatil con 6 GB o mas.
- Opciones de despliegue: PyTorch nativo (unico formato documentado); no se publican pesos GGUF, por lo que llama.cpp y Ollama no son viables sin conversion previa. vLLM y TGI requeririan adaptar la arquitectura dual (transformer + RGAT) a sus kernels.
- Latencia: mediana de 1828,3 ms por consulta determinista sin cache KV, segun la model card. El throughput no esta documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JanusIR-500m-Research-v2 | 503,4 M | 1024 | Transformer + RGAT sobre LLVM IR | Apache-2.0 | Hugging Face |
| JanusIR-500M-Research (v1) | ~500 M | no disponible | Transformer + RGAT sobre LLVM IR | Apache-2.0 | Hugging Face |
| Modelos de codigo genericos de ~500 M (p. ej. CodeT5+, StarCoder-base) | 200-800 M | 512-2048 | Transformer plano sobre codigo fuente | Variable (a menudo permisiva) | Hugging Face |

La comparacion con modelos de codigo genericos es cualitativa: no hay benchmarks comunes publicados en la informacion disponible, y las tareas de verificacion estructural de IR no forman parte de los suites estandar (MMLU, HumanEval, GSM8K).

## Limitaciones y advertencias

- Contexto muy limitado (1024 tokens): funciones LLVM IR grandes pueden truncarse y degradar la calidad de la verificacion.
- Solo ingles: no se garantiza comportamiento correcto en otros idiomas, aunque el dominio tecnico reduce el impacto.
- Benchmark con muestra pequena: 40 programas y 236 consultas; las cifras tienen alta varianza y no deben extrapolarse a corpus mas amplios sin validacion adicional.
- Resultado de SSA_PHI truncado en la model card; el F1 de esa tarea no esta disponible.
- Riesgo de alucinacion: aunque la etapa E aplica DPO contra alucinaciones corrompidas por el compilador, el modelo puede inventar bloques, valores o aristas inexistentes en IR de entrada.
- Licencia Apache-2.0 permite uso comercial, pero el corpus de entrenamiento se limita a codigo permisivo verificado por SPDX; conviene revisar la procedencia si se reentrena o destila.
- Despliegue limitado: no hay pesos cuantizados ni GGUF publicados; la arquitectura dual requiere integracion especifica fuera de PyTorch.
- Latencia alta para su tamano: 1,83 s por consulta sin cache KV, lo que limita su uso interactivo en produccion.
- Modelo de investigacion: el nombre incluye "Research" y no se documentan garantias de robustez en IR generado por compiladores distintos de los del corpus.

## Enlaces

- Hugging Face v2: https://huggingface.co/the-jashthakkar/JanusIR-500m-Research-v2
- Release v1: https://huggingface.co/the-jashthakkar/JanusIR-500M-Research
- No se han encontrado en la informacion disponible papers, blogs, repositorios o demos adicionales.
