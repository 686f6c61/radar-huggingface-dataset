# Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-Mobilint-ARIES

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-Mobilint-ARIES es la versión cuantizada y compilada para tarjetas NPU PCIe del modelo Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA, empaquetada por Xylolabs. Se trata de un modelo de mezcla de expertos (MoE) de 30.000 millones de parámetros totales con 3.000 millones activos por token, orientado a generación de texto y, de forma destacada, a programación agéntica (uso de terminal, ingeniería de software, front-end y ciberseguridad).

El artefacto publicado contiene únicamente el decodificador de texto del modelo original, con revisión fijada a `69f8b672dd1512d2c3025183798d2276ef400c52`, compilado con el compilador `xylo-npu-compiler` en un único fichero `cascade3_30b_w4moe_w8a16o16_global8.n40pack` de 17,48 GB en precisión W4 MoE y W8A16 (Global8). La relevancia práctica radica en que lleva un modelo de 30B a un perfil de memoria propio de hardware acelerador de 16 GB, aunque con restricciones importantes de licencia y de compatibilidad de formato.

La ficha se centra en el paquete publicado por Xylolabs; los datos de arquitectura y benchmarks corresponden al modelo base de NVIDIA, ya que el paquete no publica documentación técnica adicional ni resultados propios tras la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), familia Nemotron H; solo decodificador de texto |
| Parametros totales | 30B (30.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4 para expertos MoE y W8A16 (activaciones de 16 bits, pesos de 8) con esquema Global8 en formato `n40pack` |
| Idiomas soportados | no disponible |
| Licencia | Paquete compilado: Xylolabs Proprietary License 1.0 (`xylolabs-proprietary-1.0`). Modelo original: OpenMDW-1.1 |
| Formato de pesos | `n40pack` (contenedor propietario de Xylolabs para NPU), 17,48 GB en un único fichero |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de 30B parámetros con 3B activos, identificado con el tag `nemotron_h`, desarrollado dentro de la línea Nemotron-Cascade de NVIDIA. Se post-entrenó a partir de `NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16`, el mismo modelo base que Nemotron-Cascade 2, mediante Cascade RL y destilación on-policy multi-dominio (MOPD). La escala de entrenamiento se centró en entornos y datos de programación agéntica: cerca de un millón de entornos y tareas repartidos entre ingeniería de software, uso de terminal, desarrollo front-end, ciberseguridad y creación 3D.

El paquete de Xylolabs no ha sido entrenado de nuevo: aplica cuantización W4 a los expertos MoE y W8A16 al resto con esquema Global8, y compila los pesos para una tarjeta NPU PCIe mediante el compilador `xylo-npu-compiler`. Es un artefacto exclusivamente de inferencia para NPU, no reutilizable en GPUs convencionales ni en stacks como vLLM o llama.cpp. No se documenta en la información disponible el número exacto de tokens de preentrenamiento, la composición completa del dataset ni si hubo fases de RLHF o DPO adicionales.

## Capacidades

- Generación de texto con ventana de contexto no especificada en la model card del paquete.
- Programación agéntica: resolución de tareas de ingeniería de software sobre repositorios reales, uso de terminal, depuración y tareas de front-end.
- Razonamiento de varios pasos y planificación de acciones encadenadas, propio de un modelo post-entrenado con RL para tareas agénticas.
- Ciberseguridad y creación 3D, según los dominios declarados en el entrenamiento del modelo base.
- Soporte de tool calling / function calling: no disponible de forma explícita en la card del paquete; el modelo base está orientado a agentes, pero el paquete no documenta la interfaz.
- Capacidades multilingües: no disponibles como lista cerrada; los benchmarks incluyen SWE Multilingual (código multi-idioma), no idiomas naturales.
- Modo de razonamiento extendido: no disponible en la información del paquete; la card no menciona etiquetas think.
- Visión, audio u otras modalidades: no disponibles; el paquete contiene solo el decodificador de texto.

## Casos de uso

- Agentes de resolución de incidencias sobre repositorios: con puntuaciones como 75,7 en SWE Verified y 73,1 en SWE Multilingual, el modelo es adecuado para agentes que leen el repo, localizan el fallo y proponen un parche en pipelines de integración continua.
- Automatización de operaciones de terminal: los resultados en Terminal Bench 2.1 (85,3) lo sitúan en el rango alto para tareas de shell encadenadas, útil en scripts de aprovisionamiento y diagnóstico de sistemas.
- Asistentes de desarrollo front-end: el entrenamiento incluye dominios de front-end y las tareas SWE Pro (95,3 en V2) son indicativas para conversiones de maquetación y refactorizaciones guiadas por pruebas.
- Despliegue en hardware NPU con presupuesto de 16 GB: al estar compilado en un único fichero de 17,48 GB en W4 MoE, encaja en tarjetas NPU PCIe donde un BF16 de 30B no cabría, por ejemplo en análisis de código en premisa o en servidores de borde.
- Tareas de análisis de seguridad de código como apoyo: el entrenamiento abarca ciberseguridad, de modo que puede asistir en revisión estática guiada y generación de casos de prueba, siempre con supervisión humana.
- Generación asistida en herramientas de creación 3D: la línea base incluye creación 3D en su mezcla de dominios, aplicable a generación de scripts de modelado y escenas.
- Evaluación comparativa interna de agentes: sirve como referencia de código abierto (bajo OpenMDW en el modelo original) para calibrar agentes propios frente a qwen y otros, con la advertencia de que las cifras reportadas son del modelo sin cuantizar.

## Benchmarks y rendimiento

Los resultados corresponden al modelo base Nemotron-Labs-Cascade-3-30B-A3B publicados por NVIDIA. El paquete cuantizado W4/W8A16 para NPU no publica evaluaciones propias, por lo que el rendimiento efectivo tras la cuantización no está medido en la información disponible.

| Benchmark | Qwen3.6 35B-A3B | Qwen3.8 27B | Muse Glimmer-30B | Inkling2 Mini 26B-A5B (loop) | Qwen4 35B-A3B | Cascade-3-30B-A3B |
|---|---|---|---|---|---|---|
| SWE Verified | 73,4 | — | 76,0 | 79,2 | — | 75,7 |
| SWE Multilingual | 67,2 | — | 66,9 | 73,7 | — | 73,1 |
| SWE Pro V1 | 49,5 | 61,7 | 51,2 | — | — | 59,4 |
| SWE Pro V2 | — | — | — | — | — | 95,3 |
| SWE Pro V2 (Hard) | — | — | — | 77,9 | — | 79,2 |
| DeepSWE v1.1 | — | 42,2 | — | 48,2 | 61,8 | 55,4 |
| Terminal Bench 2.1 | 44,9 | 73,0 | 51,7 | 71,6 | 85,7 | 85,3 |
| Terminal Bench 4.0 | 0 | 3,3 | — | 5,6 | 19,9 | 19,1 |
| Terminal Bench 4.1 | 0 | — | — | — | 21,2 | 18,5 |

## Requisitos de hardware

- VRAM equivalente: 17,48 GB de fichero de pesos en W4 MoE y W8A16 (Global8); el consumo real en tarjeta NPU no se detalla.
- GPU convencionales: no aplica; el formato `n40pack` está compilado para tarjetas NPU PCIe y requiere `npu40-rt`, no un runtime CUDA.
- Cabe en tarjetas aceleradoras de 16 GB o más en perfil de memoria; en GPUs de consumo (RTX 4090, 24 GB) no es ejecutable directamente por el formato propietario.
- Opciones de despliegue: runtime `npu40-rt` de Xylolabs; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- Advertencia de formato: la card indica que los ficheros usan el layout de contenedor anterior, por lo que `npu40-rt` solo podrá cargarlos cuando se sustituyan por copias convertidas en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros (total/activos) | Contexto | Licencia | Formato / despliegue | Rendimiento de referencia |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (original) | 30B / 3B | no disponible | OpenMDW-1.1 | BF16 y compatibles; apto para GPUs | Base de las cifras de la tabla anterior |
| Xylolabs ...-Mobilint-ARIES (esta ficha) | 30B / 3B | no disponible | Xylolabs Proprietary 1.0 | `n40pack` solo NPU | Sin evaluaciones publicadas |
| Qwen3.6 35B-A3B | 35B / 3B | no disponible | no disponible | pesos estándar | SWE Verified 73,4; TB 2.1 44,9 |
| Qwen3.8 27B | 27B denso | no disponible | no disponible | pesos estándar | SWE Pro V1 61,7; TB 2.1 73,0 |
| Muse Glimmer-30B | 30B | no disponible | no disponible | pesos estándar | SWE Verified 76,0; TB 2.1 51,7 |

## Limitaciones y advertencias

- Licencia restrictiva: el paquete compilado queda bajo Xylolabs Proprietary License 1.0, con pesos, arquitectura y tokenizador copyright de NVIDIA; el uso comercial del artefacto está sujeto a esa licencia, no a OpenMDW-1.1.
- Dependencia total del hardware NPU de Mobilint y del compilador de Xylolabs; no hay portabilidad a GPUs.
- Incompatibilidad conocida de layout: según la card, los ficheros actuales no cargan en `npu40-rt` hasta que se sustituyan por copias convertidas.
- Solo decodificador de texto: no incluye otras cabezas del modelo original si existieran (por ejemplo, visión), y la card no lo aclara.
- Sin benchmarks tras cuantización: la pérdida de calidad introducida por W4 MoE y W8A16 no está medida.
- Ventana de contexto e idiomas no documentados en el paquete; no asumir contexto largo sin verificarlo contra el modelo base.
- Riesgo de alucinación y sesgos no cuantificados en la información disponible.
- Creado el 22 de diciembre de 2026 y con cero descargas y cero likes: artefacto recién publicado y sin validación externa.
- El tag `base_model:quantized` indica cuantización del original, por lo que los resultados de la tabla no son extrapolables sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-Mobilint-ARIES
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Revisión del modelo base citada: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B/tree/69f8b672dd1512d2c3025183798d2276ef400c52
- Repositorio del compilador de NPU: https://github.com/XylolabsInc/xylo-npu-compiler
- Repositorio del entorno de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Modelo base del post-entrenamiento: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Blog de Nemotron-Cascade-3: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/
- Colección Nemotron-Cascade: https://huggingface.co/collections/nvidia/nemotron-cascade
- Colección Nemotron-Cascade-2: https://huggingface.co/collections/nvidia/nemotron-cascade-2
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
