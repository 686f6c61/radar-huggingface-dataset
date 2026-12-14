# unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-2.9bpw-sm12x

## Resumen

DeepSeek-V4.1-Flash-1214-SiOQ-2.9bpw-sm12x es un empaquetado cuantizado estático del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario unigilby mediante la pila TensorFold (formato SiOQ v0.9.3). SiOQ (Silicon-Optimized Quantization) es un formato de pesos con mmap de copia cero y un stack de empaquetado y kernels de precisión mixta orientado a maximizar la eficiencia de ancho de banda de memoria y la fidelidad numérica por generación de ISA. El pack está calibrado específicamente para dos nodos NVIDIA DGX Spark GB10 (sm_121a, 128 GB de RAM unificada cada uno, 256 GB totales) con paralelismo experto TP2 sobre RoCE/NCCL.

El modelo base es un MoE de DeepSeek con 40 capas de expertos enrutados, atención MLA, torre de visión, tres capas MTP DSpark integradas y proyecciones Engram. El pack mantiene un tronco sin pérdida (embeddings, lm_head, atención MLA, 40 expertos compartidos, torre de visión, capas MTP y proyecciones Engram, 17,48 GiB en total) y cuantiza las 40 capas MoE enrutadas a 3,00 bpw en las capas externas y 2,75 bpw en las internas, con un peso medio de 2,9 bpw. El resultado ocupa 97,5 GiB de pesos por Spark (unos 110 GiB de RAM total por nodo), lo que permite ejecutar un MoE de gran tamaño en hardware de escritorio o edge con 128 GB de memoria unificada por nodo.

Es relevante porque demuestra que es posible servir un modelo de la familia DeepSeek V4.1 con contexto de 163.840 tokens y decodificación especulativa MTP en dos DGX Spark, con una fidelidad declarada del 97,4 % respecto a la referencia sin pérdida de 512 GB en la suite de calidad del propio autor, a costa de depender de un runtime y unos kernels muy específicos (tensorfold-dsv41) y de un modelo base cuyos datos públicos no están disponibles en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención MLA, torre de visión, 3 capas MTP DSpark y proyecciones Engram; 40 capas MoE enrutadas |
| Parametros totales | no disponible (el pack ocupa 209,1 GB en el repo; pesos por Spark: 97,5 GiB) |
| Parametros activos | no disponible |
| Longitud de contexto | 163.840 tokens (configurado en TF_DSV41_CONTEXT; verificado NIAH a 114.062 tokens) |
| Tipos de cuantizacion | SiOQ v0.9.3 CPT-I8 CurveTQ ROT_NONE, state_bits=12, escalas SIOQ_SCALE_TILE128_FP16; 3,00 bpw en capas externas (L0-7, L32-39) y 2,75 bpw en internas (L8-31); tronco sin pérdida; etiqueta fp8 en metadatos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | SiOQ (shards .sioq con mmap de copia cero, alineación 4 KiB); tablas Engram complementarias en binario NVMe |

## Arquitectura y entrenamiento

El modelo base es un MoE de DeepSeek con 40 capas de expertos enrutados, atención MLA (Multi-head Latent Attention), torre de visión, tres capas MTP (Multi-Token Prediction) DSpark integradas y proyecciones Engram. El pack de unigilby no entrena el modelo: cuantiza los pesos del checkpoint base (revisión 1589ebaad349c28fa53ee02584ff0b48c1728522) con la receta SiOQ v0.9.3, que combina cuantización CPT-I8 con CurveTQ y escalas FP16 por tile de 128 elementos, y empaqueta el tronco (embeddings, lm_head, atención MLA, 40 expertos compartidos, torre de visión, capas MTP y 8 tensores de proyección Engram) sin pérdida, mientras que las 40 capas MoE enrutadas se reparten en 13 shards con precisión variable según la profundidad (3,00 bpw en las capas externas y 2,75 bpw en las internas).

La innovación técnica principal es el propio formato SiOQ: pesos mapeados en memoria sin copia, kernels CUDA específicos para sm_121a sin stack ni spill, y un esquema de paralelismo experto TP2 sobre dos DGX Spark con transporte RoCE y NCCL. El pack incluye además una variante alternativa DynaMoE (2,1 bpw) con un pool caliente MXFP4 de 20 GiB por Spark que el autor declara 3× más rápida en prefill. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO.

## Capacidades

- Generación de texto conversacional y razonamiento, con modo de pensamiento ("thinking") verificado en la prueba de matemáticas 17 × 23.
- Razonamiento matemático y resolución de problemas paso a paso.
- Generación de código, con prueba de decodificación sobre quicksort.
- Llamada a herramientas en paralelo (tool calling): 2/2 PASS en la prueba con Tokyo y Paris.
- Capacidades de agente y razonamiento multi-paso, apoyadas en las capas MTP DSpark para decodificación especulativa.
- Capacidades multimodales de visión, al incluir la torre de visión en el tronco sin pérdida.
- Contexto largo de hasta 163.840 tokens, con prueba NIAH superada a 114.062 tokens.
- Capacidades multilingües: no disponible.
- Memoria externa Engram mediante tablas complementarias en NVMe (sin consumo de VRAM).

## Casos de uso

- Asistente conversacional de contexto largo: el modelo mantiene 163.840 tokens de ventana, lo que permite conversaciones multi-turno con documentos extensos o historiales largos sin truncar; el pack está pensado para servirse en local en dos DGX Spark.
- Generación de código en producción: soporta tool calling en paralelo y decodificación especulativa MTP (39,2 tok/s en código según el autor), adecuado para integrarse en pipelines de CI/CD o asistentes de IDE en entornos con requisitos de privacidad.
- Atención al cliente automatizada: el modo conversacional y la ventana de 163K permiten gestionar sesiones con contexto acumulado y derivar a herramientas externas mediante function calling.
- Análisis de documentos largos y búsqueda en contexto (NIAH): la prueba verificada a 114.062 tokens con recuperación exacta de una aguja respalda casos de extracción de información en contratos, informes o bases de conocimiento.
- Razonamiento matemático y tutoría: el modo de pensamiento y la prueba GSM8K (96/100 en la suite del autor) lo hacen apto para resolución guiada de problemas y verificación de cálculos.
- Agentes autónomos multi-paso: la combinación de tool calling, MTP y contexto largo permite orquestar tareas con varias llamadas a herramientas y mantener el estado entre pasos.
- Inferencia en edge o escritorio con memoria unificada: al ocupar 97,5 GiB de pesos por Spark, cabe en dos DGX Spark GB10 sin GPU de centro de datos, útil para prototipado y despliegue con soberanía de datos.
- Procesamiento multimodal con torre de visión: al conservar la torre de visión sin pérdida, se pueden abordar tareas de descripción de imágenes o extracción de información visual, aunque no hay benchmarks específicos publicados.

## Benchmarks y rendimiento

Datos verificados por el autor en 2× NVIDIA DGX Spark GB10 con TP2 sobre RoCE (contexto 163.840, MTP DSpark y Engram TP2 activos):

| Metrica | Resultado |
|---|---:|
| Carga en frío del modelo | 78,6 s (97,5 GiB de pesos / 110 GiB usados por Spark) |
| Matemáticas + thinking (17 × 23) | PASS (34,2 tok/s) |
| Tool calling en paralelo | 2/2 PASS (Tokyo, Paris) |
| Decodificación DSpark MTP c=1 (código / quicksort / matemáticas / chat) | 39,2 / 38,1 / 27,2 / 22,5 tok/s |
| Escalado de prefill (pp282 / pp2163 / pp8661) | 238,4 / 275,9 / 282,9 tok/s |
| NIAH a 131K (114.062 tokens) | PASS (291,9 tok/s, 390,8 s, aguja exacta 74928163) |

Suite de calidad TensorFold de 228 ítems (tools/quality_suite.py):

| Pack | Global (228) | GSM8K | MMLU | Instrucciones | Contexto largo | Acuerdo vs L0 512 GB |
|---|---:|---:|---:|---:|---:|---:|
| L0-nax (referencia sin pérdida 512 GB) | 212/228 (93,0 %) | 95/100 | 89/100 | 20/20 | 8/8 | Referencia |
| Spark TP2 2.9bpw-sm12x (estático) | 212/228 (93,0 %) | 96/100 | 88/100 | 20/20 | 8/8 | 222/228 (97,4 %) |
| Spark TP2 DynaMoE-2.1bpw-sm12x (20 GiB caliente/Spark) | 212/228 (93,0 %) | 96/100 | 88/100 | 20/20 | 8/8 | 226/228 (99,1 %) |

No hay benchmarks públicos independientes del modelo base en la información disponible; todas las cifras proceden de la model card del autor.

## Requisitos de hardware

- VRAM/RAM estimada: 97,5 GiB de pesos por Spark (unos 110 GiB de RAM unificada por nodo), más ~94,4 GiB por Spark de tablas Engram en NVMe (0 B de VRAM); el repo completo ocupa 209,1 GB.
- GPU objetivo: 2× NVIDIA DGX Spark GB10 (sm_121a, 128 GB de RAM unificada cada uno), con paralelismo experto TP2 sobre RoCE/NCCL.
- No cabe en una GPU de consumo convencional (RTX 4090, 24 GB) ni en una sola DGX Spark; requiere los dos nodos.
- Opciones de despliegue: tensorfold-dsv41 / tf-dsv41 (rama sioq-v093 del repositorio gilby/TensorFold), compilado con Zig y nvcc para sm=121; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 78,6 s de carga en frío; 22,5–39,2 tok/s en decodificación según tarea; 238,4–282,9 tok/s en prefill; 291,9 tok/s en NIAH a 114K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-SiOQ-2.9bpw-sm12x (este pack) | no disponible (97,5 GiB de pesos/Spark) | 163.840 tokens | 212/228 en suite del autor; 22,5–39,2 tok/s en 2× DGX Spark | MIT | Hugging Face, runtime TensorFold específico |
| DeepSeek-V4.1-Flash-1214-SiOQ-DynaMoE-2.1bpw-sm12x | no disponible (66,5 GiB frío + 20 GiB caliente/Spark) | 163.840 tokens | 212/228; 226/228 de acuerdo con L0; prefill 3× más rápido según el autor | MIT | Hugging Face, mismo runtime |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| L0-nax (referencia sin pérdida 512 GB) | no disponible (512 GB) | no disponible | 212/228 (referencia) | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El pack depende de un runtime y unos kernels muy específicos (tensorfold-dsv41, sm_121a, CUDA para Blackwell); no es portable a vLLM, llama.cpp ni Ollama sin trabajo adicional.
- Requiere exactamente dos DGX Spark GB10 con enlaces RoCE y las tablas Engram complementarias en NVMe; el despliegue en otro hardware no está soportado según la model card.
- La cuantización a 2,75–3,00 bpw en las capas MoE introduce pérdida respecto al modelo base; el autor reporta un acuerdo del 97,4 % con la referencia sin pérdida, pero no hay evaluación independiente.
- Todos los benchmarks proceden del autor del pack; no hay verificación externa ni resultados de terceros.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado tasas de alucinación ni evaluaciones de seguridad.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingüe más allá de lo que ofrezca el modelo base.
- Licencia MIT declarada en el pack, pero la licencia y las restricciones del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 no están disponibles en esta ficha y deben verificarse antes de uso comercial.
- El modelo base tiene fecha de revisión 1589ebaad349c28fa53ee02584ff0b48c1728522 y el pack se creó el 2026-12-14; no hay garantía de mantenimiento ni de compatibilidad con futuras versiones del runtime.
- La torre de visión está incluida, pero no se han publicado benchmarks multimodales que respalden su calidad tras la cuantización.

## Enlaces

- Hugging Face del pack: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-2.9bpw-sm12x
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Tablas Engram complementarias: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-engram-tp2
- Variante DynaMoE: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-DynaMoE-2.1bpw-sm12x
- Repositorio TensorFold (rama sioq-v093): https://github.com/gilby/TensorFold/tree/sioq-v093
