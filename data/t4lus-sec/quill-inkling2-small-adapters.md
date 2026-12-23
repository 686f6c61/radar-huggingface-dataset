# t4lus-sec/quill-inkling2-small-adapters

## Resumen

Quill Adapters es un conjunto de adaptadores de post-entrenamiento (LoRA, expertos compartidos injertados, indexador DSA, borrador especulativo MTP y mapa de colocación de expertos) publicado por t4lus-sec para el modelo base Inkling-2-Small en su variante cuantizada EXL3 a 2,33 bits por peso (bpw). No es un modelo independiente: es un stack de artefactos que se aplica sobre el checkpoint base `t4lus-sec/Inkling-2-Small-EXL3-2.33bpw-alltech` y que requiere el motor de inferencia propietario `inklingd` para ejecutarse.

El modelo subyacente es un transformer MoE de 48 capas con enrutamiento de 6 expertos efectivos, un bucle latente recurrente StepFun B5 en las capas L30–L35, adaptación LoRA de rango 32 con RLVR (refuerzo con recompensa verificable) y un borrador especulativo MTP-4 de 5 capas orientado a decodificación especulativa. El repo pesa 6,8 GB y se distribuye bajo licencia Apache-2.0.

La relevancia de esta publicación es fundamentalmente técnica: documenta una receta completa de post-entrenamiento con métricas de salud de RLVR (KL de tokens 0,00840, KL de parada 0,00493, top-1 del profesor 97,79 %) sobre un modelo MoE cuantizado agresivamente a 2,33 bpw, un régimen poco habitual donde la mayoría de adaptadores estándar degradan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE de 48 capas con bucle latente recurrente StepFun B5 (L30–L35) y adaptador LoRA de rango 32 |
| Parametros totales | no disponible |
| Parametros activos | 6 expertos enrutados efectivos (`k_eff = 6`) más expertos compartidos injertados |
| Longitud de contexto | 128K (indexador DSA Long-128K) |
| Tipos de cuantizacion | EXL3 a 2,33 bpw en expertos enrutados; NVFP4 en expertos compartidos y MTP; MXFP8 en shards densos; KV en FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA, expertos compartidos, MTP), binario propietario (indexador DSA), texto plano (mapa de expertos calientes) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 48 capas. Sobre él, este stack introduce varias modificaciones: un bucle latente recurrente StepFun B5 en las capas 30 a 35 con `p2_r = 16` y `halt_h = 128`, que permite iterar el estado oculto antes de continuar; adaptación LoRA de rango 32 aplicada tanto a pesos como a routers; expertos compartidos injertados con `k_eff = 6` servidos en NVFP4; un indexador DSA (Dynamic Sparse Attention) de 8 capas con GQA-8 y rango 32 calibrado para contexto de 128K; y un borrador especulativo MTP-4 de 5 capas con bloque 8, calibrado on-policy y servido en NVFP4.

El entrenamiento se realizó con RLVR (refuerzo con recompensa verificable) en profundidad, con calibración de temperatura T2. Las métricas reportadas de salud del entrenamiento son: `tok_kl = 0,00840`, `halt_kl = 0,00493`, `teacher_top1 = 97,79 %`, `mean_p_loop = 0,546` y `router_entropy = 5,924`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases previas de SFT o DPO.

## Capacidades

- Generación de texto autoregresiva con contexto largo de hasta 128K tokens mediante el indexador DSA recalibrado.
- Razonamiento multi-paso potenciado por el bucle latente recurrente StepFun B5, que itera el estado oculto en las capas 30–35 antes de continuar.
- Decodificación especulativa acelerada mediante el borrador MTP-4 de 5 capas, con calibración on-policy.
- Enrutamiento MoE con 6 expertos efectivos y expertos compartidos injertados, con mapa de colocación optimizado para cargas diversas de 128K.
- Capacidades de visión: el modelo base se empareja con archivos de visión de `Mia-AiLab/Inkling-2-Small-EXL3-2.55bpw`, aunque la información disponible no detalla el alcance exacto de esas capacidades.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el bucle latente y el MTP apuntan a cargas de razonamiento.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia de contexto largo (128K) en servidores propios: el indexador DSA Long-128K y el mapa de expertos calientes `hot_map_r19a_v2_k6sh_128k_diverse.txt` están diseñados específicamente para cargas diversas de 128K, lo que permite procesar documentos extensos, contratos o bases de código completas en una sola pasada.
- Despliegue en GPUs con VRAM limitada: la cuantización EXL3 a 2,33 bpw en expertos enrutados y NVFP4 en expertos compartidos reduce el peso del modelo a un rango compatible con GPUs de consumo de gama alta, algo inviable con el modelo en precisión completa.
- Aceleración de latencia en producción mediante decodificación especulativa: el borrador MTP-4 de 5 capas permite generar varios tokens por paso del modelo principal, reduciendo la latencia percibida en aplicaciones interactivas.
- Investigación en post-entrenamiento sobre modelos cuantizados: las métricas de salud de RLVR (KL de tokens, KL de parada, top-1 del profesor) documentadas en `metrics_r26_q233tech.json` sirven como referencia para estudiar cómo se comportan adaptadores LoRA sobre bases MoE cuantizadas agresivamente.
- Evaluación de técnicas de bucle latente: el bucle StepFun B5 con `halt_h` y `mean_p_loop` permite estudiar el equilibrio entre profundidad efectiva y coste computacional en tareas de razonamiento.
- Integración como servidor compatible con OpenAI: el script `inkd_openai_server.py` del motor `inklingd` expone una API estilo OpenAI, lo que facilita integrar el modelo en pipelines existentes que ya hablan ese protocolo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las únicas métricas reportadas son de salud del entrenamiento RLVR (`tok_kl = 0,00840`, `halt_kl = 0,00493`, `teacher_top1 = 97,79 %`, `mean_p_loop = 0,546`, `router_entropy = 5,924`), que no son comparables con benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo de adaptadores pesa 6,8 GB, pero el modelo base EXL3 a 2,33 bpw no está incluido en este repo y su tamaño completo no se detalla en la información disponible. Los expertos compartidos (2,85 GiB) y el MTP (3,19 GiB) se sirven en NVFP4.
- GPU recomendadas: no disponible en la información proporcionada. El uso de NVFP4 y MXFP8 sugiere GPUs con soporte para formatos de punto flotante de baja precisión (generaciones recientes de NVIDIA), pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: el stack requiere el motor propietario `inklingd` (`t4lus-sec/inklingd`), con el script `inkd_openai_server.py` para exponer una API compatible con OpenAI. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La decodificación especulativa MTP-4 con bloque 8 está orientada a reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Quill Adapters (Inkling-2-Small EXL3 2,33 bpw) | MoE 48L, k_eff=6 (totales no disponibles) | 128K | Apache-2.0 | Hugging Face, requiere motor `inklingd` |
| Inkling-2-Small EXL3 2,55 bpw (Mia-AiLab) | MoE 48L (totales no disponibles) | no disponible | Apache-2.0 | Hugging Face |
| Inkling-2-Small base (Thinking Machines Lab) | MoE 48L (totales no disponibles) | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. La diferencia principal entre Quill Adapters y las otras dos es que Quill añade adaptadores LoRA, expertos compartidos, indexador DSA, borrador MTP y mapa de expertos calientes, mientras que las otras son checkpoints base o cuantizaciones sin post-entrenamiento adicional.

## Limitaciones y advertencias

- Dependencia de un motor propietario: el stack solo se ejecuta con `inklingd`, lo que limita la portabilidad frente a ecosistemas estándar como vLLM o llama.cpp.
- El repo de adaptadores no incluye el modelo base completo; es necesario descargar por separado `t4lus-sec/Inkling-2-Small-EXL3-2.33bpw-alltech` y los archivos densos, config, tokenizer y visión de `Mia-AiLab/Inkling-2-Small-EXL3-2.55bpw`.
- Cuantización agresiva a 2,33 bpw: aunque las métricas de RLVR son saludables, no hay benchmarks públicos que confirmen la calidad final frente al modelo en precisión completa.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles, lo que impide garantizar cobertura multilingüe.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la licencia del modelo base y de los archivos de visión de Mia-AiLab debe verificarse por separado.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación comunitaria.
- Fecha de creación 2026-12-22: el stack es muy reciente, sin historial de mantenimiento.

## Enlaces

- Hugging Face (adaptadores): https://huggingface.co/t4lus-sec/quill-inkling2-small-adapters
- Modelo base EXL3 2,33 bpw: https://huggingface.co/t4lus-sec/Inkling-2-Small-EXL3-2.33bpw-alltech
- Motor de inferencia `inklingd`: https://github.com/t4lus-sec/inklingd
- Cuantización EXL3 2,55 bpw de Mia-AiLab: https://huggingface.co/Mia-AiLab/Inkling-2-Small-EXL3-2.55bpw
- Modelo base original de Thinking Machines Lab: `thinkingmachines/Inkling-2-Small` (Apache-2.0)
