# wimmmm/deepseek-v4.1-flash-iq1s

## Resumen

DeepSeek-V4.1-Flash-IQ1S es un contenedor de cuantizacion del checkpoint oficial `deepseek-ai/DeepSeek-V4.1-Flash-1017`, empaquetado por el usuario wimmmm en formato `.rad` (RAD2) para su uso con el runtime Radiance sobre GPUs AMD. No se trata de un modelo nuevo ni de un fine-tune: es una compilacion byte-fiel del modelo oficial de DeepSeek, sin el paso de abliteration que si aplica la variante "uncensored" del mismo autor, con el objetivo de preservar el comportamiento original del checkpoint.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales de entrada imagen-texto, segun declara el pipeline `image-text-to-text`. La receta de cuantizacion (`deepseek41-ud-iq1s.recipe`) aplica `iq1_s`/`iq2_xxs` a los expertos enrutados con la imatrix UD-IQ1_S de Unsloth, `q6_K`–`q8_0` a atencion y capas compartidas, e `iq4_nl` a la tabla Engram; el drafter DSpark se omite. El resultado ocupa 243 GiB en disco (261,1 GB de repositorio) y sirve hasta 393.216 tokens de contexto, aunque la ventana nativa del modelo es de 1.048.576.

Su relevancia es practica: demuestra que un MoE de gran tamano puede servirse en hardware AMD consumer/prosumer (4x Radeon AI PRO R9700, gfx1201) mediante Radiance, con decodificacion de 71,5 tok/s en un solo stream y 172,7 tok/s agregados en cuatro streams. La licencia MIT facilita su adopcion, aunque el modelo es muy reciente (creado en diciembre de 2026) y no cuenta aun con traccion en la comunidad (0 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) multimodal imagen-texto; arch `deepseek41` en runtime Radiance |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 393.216 tokens servidos (nativa 1.048.576) |
| Tipos de cuantizacion | iq1_s / iq2_xxs (expertos enrutados), q6_K–q8_0 (atencion y capas compartidas), iq4_nl (tabla Engram); contenedor `.rad` RAD2 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (RAD2), 243 GiB; plantilla de chat incluida en el contenedor |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con entrada multimodal (imagen y texto), segun el pipeline declarado. El checkpoint base es `deepseek-ai/DeepSeek-V4.1-Flash-1017`, desarrollado por DeepSeek. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; esa informacion no esta disponible en la documentacion proporcionada.

La innovacion tecnica de esta publicacion no reside en el modelo sino en el empaquetado: la receta UD-IQ1_S de Unsloth se aplica selectivamente por tipo de capa (expertos enrutados a 1-2 bits, atencion y capas compartidas a 6-8 bits, tabla Engram a 4 bits), lo que permite comprimir el checkpoint hasta 243 GiB manteniendo un comportamiento byte-fiel al original. El runtime Radiance incorpora un drafter especulativo DSpark que en esta build se omite (num-speculative-tokens: 0), y admite colocacion por niveles de expertos en GPU, host y disco (`expert_tiered`, `weights-disk-tier`), lo que hace viable servir el modelo con memoria grafica limitada.

## Capacidades

- Generacion de texto y razonamiento multi-turno con ventana de contexto de hasta 393.216 tokens servidos.
- Procesamiento de entrada imagen-texto (pipeline `image-text-to-text`), lo que habilita tareas de comprension visual combinadas con texto.
- Capacidad de recuperacion en contextos largos: la prueba de needle retrieval a 100.000 tokens supera el test.
- Plantilla de chat incluida en el contenedor, sin necesidad de fichero jinja externo.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking y otras capacidades especiales: no disponibles.

## Casos de uso

- Analisis de documentos extensos con imagen: el modelo puede procesar contratos, informes o articulos cientificos de decenas de miles de tokens junto con figuras y tablas, gracias a la ventana de 393.216 tokens y a la entrada multimodal.
- Recuperacion sobre corpus largos (RAG de gran escala): con needle retrieval validado a 100.000 tokens, es adecuado para responder preguntas sobre bases documentales extensas sin trocear en exceso.
- Servicio de chat multi-usuario en infraestructura AMD: con 172,7 tok/s agregados en cuatro streams sobre 4x R9700, puede atender varias conversaciones concurrentes en un nodo de gama prosumer.
- Procesamiento por lotes de imagenes con descripcion textual: catalogacion de imagenes, generacion de alt-text o extraccion de informacion de capturas y diagramas.
- Evaluacion y benchmarking de runtimes alternativos: al ser byte-fiel al modelo oficial, sirve como referencia para comparar Radiance frente a otras pilas de inferencia en hardware AMD.
- Prototipado de asistentes de codigo y analisis tecnico: el modelo base DeepSeek tiene tradicion en tareas de codigo, aunque esta build no documenta benchmarks especificos que lo confirmen.
- Despliegue en entornos con memoria grafica limitada: la colocacion por niveles (`expert_tiered`, `weights-disk-tier`) permite servir el modelo repartiendo expertos entre GPU, host y disco.

## Benchmarks y rendimiento

Rendimiento medido por el autor sobre 4x AMD Radeon AI PRO R9700 (gfx1201), limite de potencia retirado / 300 W, el 2026-12-05:

| Metrica | Valor |
|---|---|
| Decodificacion, 1 stream | 71,5 tok/s |
| Decodificacion, 4 streams | 172,7 tok/s agregados (43,2 por stream) |
| Prefill a 2k / 8k / 32k | 1.234 / 2.489 / 3.412 tok/s |
| Needle retrieval a 100k tokens | PASS (prefill 2.227 tok/s) |
| Sondas de humo | 6/8 limpias, 2 ruidosas pero correctas |

Comparativa interna del autor: la variante uncensored de la misma receta mide 69,6 tok/s en 1 stream y 171,6 tok/s en 4, dentro del margen de ruido de esta build vanilla.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el contenedor pesa 243 GiB y la configuracion de referencia usa 4 GPUs con 16 GiB de pool en host y tier de disco para pesos.
- GPU recomendadas: 4x AMD Radeon AI PRO R9700 (gfx1201, RDNA4) segun la configuracion probada por el autor; el tag `rocm` y `gfx1201` indica soporte ROCm.
- Cabe en GPU consumer: si, en el sentido de que las R9700 son GPUs prosumer, pero requiere cuatro unidades y uso de tier de disco; no cabe en una unica GPU consumer.
- Opciones de despliegue: runtime Radiance (imagen `quay.io/wvdschel/radiance:bakon-ds41-novl-b8542e34455d` o `stilldeadcode/radiance:2.4.1` para la conversion), con podman y acceso a `/dev/kfd` y `/dev/dri`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 71,5 tok/s en 1 stream y 172,7 tok/s en 4 streams; prefill de 1.234 a 3.412 tok/s segun longitud.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-IQ1S (esta ficha) | no disponible (MoE) | 393.216 servidos | 71,5 tok/s x1 en 4x R9700 | MIT | Hugging Face, contenedor `.rad` |
| DeepSeek-V4.1-Flash-1017 (oficial) | no disponible (MoE) | 1.048.576 nativo | no disponible | no disponible en esta ficha | Hugging Face, pesos oficiales |
| DeepSeek-V4.1-Flash-1017-uncensored-rad (bakon3) | no disponible (MoE) | no disponible | 69,6 tok/s x1 / 171,6 x4 | no disponible | Hugging Face, contenedor `.rad` |

La comparativa se limita a variantes del mismo checkpoint base, ya que la informacion disponible no permite contrastar con modelos de otros desarrolladores de forma fiable.

## Limitaciones y advertencias

- Modelo muy reciente y sin traccion: 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validacion independiente del empaquetado.
- La cuantizacion a 1-2 bits en los expertos enrutados puede degradar la calidad frente al checkpoint oficial; las sondas de humo reportan 2 de 8 "ruidosas pero correctas".
- Ventana de contexto servida reducida a 393.216 tokens frente a los 1.048.576 nativos, lo que limita casos de uso que requieran el contexto completo.
- El drafter especulativo DSpark esta omitido, por lo que no se aprovecha la decodificacion especulativa.
- Dependencia de una pila poco comun (Radiance + ROCm + gfx1201) y de una imagen fork concreta; la portabilidad a otros entornos no esta documentada.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingue concreto.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones de sesgo ni de robustez publicadas.
- Licencia MIT permite uso comercial, pero conviene verificar las condiciones del checkpoint base de DeepSeek antes de desplegar en produccion.
- El modelo requiere 243 GiB de almacenamiento y un nodo multi-GPU AMD; no es apto para entornos de un solo acelerador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wimmmm/deepseek-v4.1-flash-iq1s
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Variante uncensored de referencia: https://huggingface.co/bakon3/DeepSeek-V4.1-Flash-1017-uncensored-rad
- Imagen de runtime Radiance (fork): quay.io/wvdschel/radiance:bakon-ds41-novl-b8542e34455d
- Imagen de conversion: stilldeadcode/radiance:2.4.1
