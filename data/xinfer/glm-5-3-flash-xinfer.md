# Xinfer/GLM-5.3-Flash-Xinfer

## Resumen

GLM-5.3-Flash-Xinfer es un artefacto pre-cuantizado y empaquetado en formato nativo `.xinfer` v1 del modelo `zai-org/GLM-5.3-Flash`, una arquitectura MoE hibrida KDA/MLA con capacidad de vision. Lo distribuye el usuario Xinfer mediante la receta `glm5next_5080`, pensada para ejecutar un modelo de gran tamano en GPUs de consumo con 16 GB de VRAM (verificado en RTX 5080) mediante offload escalonado a RAM de sistema y a SSD NVMe a traves de Microsoft DirectStorage 1.4.0.

El empaquetado ocupa 188,65 GB (175,70 GiB) repartidos en 88 shards `.xinfer` de menos de 4 GB, con 47 chunks Zstd de DirectStorage sobre 11.985. Los expertos MoE enrutados se almacenan en NVFP4 sin comprimir para permitir streaming entre una cache de VRAM de ~5,84 GiB, una cache L2 en RAM de host y NVMe. Incluye cabezas cuantizadas `mtp` y `dflash2` para decodificacion especulativa, lo que permite alcanzar 11,7 tok/s de decodificacion en codigo sobre una RTX 5080.

Es relevante porque demuestra una via practica para servir modelos MoE de cientos de gigabytes en hardware de consumo, a costa de requisitos de almacenamiento (~180 GiB en NVMe), RAM (32 GB+) y una dependencia fuerte de Windows 11 x64 y del runtime propietario Xinfer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida KDA/MLA (transformer con atencion lineal KDA y MLA), con cabezas MTP y DFlash2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en el modelo base; en la configuracion verificada se limita a 8192 tokens (KV cache FP8 de 904,0 MiB para ~13,6k tokens) |
| Tipos de cuantizacion | NVFP4 en expertos MoE enrutados; Q4/Q5 en proyecciones densas y de atencion; Q5 en cabeza de salida; cabeza draft `dflash2` cuantizada; KV cache FP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.xinfer` v1 (88 shards de < 4 GB, con chunks Zstd de DirectStorage) |
| Tamano del repositorio | 570,7 GB |
| Tamano del artefacto distribuido | 188,65 GB (175,70 GiB) |
| Pipeline | image-text-to-text |
| Componentes incluidos | text, vision, mtp, dflash2 |
| Receta de conversion | glm5next_5080 |

## Arquitectura y entrenamiento

El modelo base `zai-org/GLM-5.3-Flash` es una arquitectura MoE hibrida que combina atencion lineal KDA (Kernelized/Key-Value Decoupled Attention, segun la nomenclatura del autor) con MLA (Multi-head Latent Attention), lo que reduce el coste de la cache KV frente a atencion completa. Este repositorio no es un entrenamiento nuevo: es una conversion cuantizada del modelo base, con expertos MoE enrutados en NVFP4 y proyecciones densas, de atencion y de salida en Q4/Q5, mas una cabeza draft `dflash2` cuantizada para decodificacion especulativa.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF, DPO u otras tecnicas de alineamiento. La innovacion tecnica destacable de este artefacto es el diseno de despliegue: los expertos NVFP4 se guardan sin comprimir para permitir streaming directo desde NVMe con DirectStorage hacia una cache escalonada (VRAM -> RAM -> disco), evitando la necesidad de 160+ GiB de RAM de sistema, y se apoya en decodificacion especulativa con `dflash2` y n-gram draft para mejorar el throughput en hardware limitado.

## Capacidades

- Generacion de texto y razonamiento multimodal image-text-to-text (componente `vision` incluido).
- Generacion de codigo: el autor reporta 11,7 tok/s de decodificacion en codigo sobre RTX 5080, con 77,3% de aceptacion de DFlash2.
- Decodificacion especulativa mediante cabeza draft `dflash2` y n-gram draft (`--ngram-draft-tokens 7 --ngram-min-match 6`).
- Componente `mtp` (multi-token prediction) incluido en el artefacto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el repositorio no declara idiomas.
- Modo thinking con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo local en estacion de trabajo Windows: con 16 GB de VRAM, 32 GB de RAM y ~180 GiB de NVMe, el modelo puede servir autocompletado y generacion de codigo a ~11,7 tok/s, adecuado para uso interactivo individual con contexto de 8192 tokens.
- Analisis de imagenes y documentos en local: el componente de vision permite tareas image-text-to-text (descripcion, extraccion de informacion, VQA) sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Prototipado e investigacion de modelos MoE de gran escala: permite evaluar el comportamiento de un MoE hibrido KDA/MLA de cientos de GB en hardware de consumo, estudiando el impacto del offload escalonado y de la cuantizacion NVFP4 en la calidad.
- Evaluacion de decodificacion especulativa: el artefacto incluye `dflash2` y `mtp`, por lo que sirve para medir tasas de aceptacion y ganancias de throughput con distintas configuraciones de draft.
- Procesamiento por lotes nocturno en un solo equipo: con throughput moderado pero coste marginal nulo tras la inversion en hardware, es viable para tareas de generacion o clasificacion de lotes pequenos que no requieren baja latencia.
- Base para experimentos de cuantizacion y empaquetado: la receta `glm5next_5080` y el formato `.xinfer` v1 sirven como referencia reproducible para crear artefactos similares de otros modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento proporcionados son mediciones de inferencia del autor sobre RTX 5080 16 GB con la configuracion indicada:

| Metrica | Valor |
|---|---|
| Decodificacion en codigo | 11,7 tok/s |
| Prefill | 17,4 tok/s |
| Aceptacion DFlash2 | 77,3% |
| Pesos en GPU | 6,65 GiB |
| Cache de expertos en VRAM | 5,84 GiB |
| Cache KV FP8 | 904,0 MiB (~13,6k tokens) |
| Contexto maximo configurado | 8192 tokens |
| Headroom de memoria | 256 MiB |

## Requisitos de hardware

- VRAM: minimo 16 GB en GPU NVIDIA Blackwell o Ada (verificado en RTX 5080 16 GB con 6,65 GiB de pesos, 5,84 GiB de cache de expertos y 904 MiB de KV cache FP8).
- RAM de sistema: 32 GB o mas recomendados (`HostExperts` + cache L2 MoE en host).
- Almacenamiento: ~180 GiB libres en SSD NVMe; se admite `--expert-stripe` repartido entre varias unidades NVMe.
- Sistema operativo y runtime: Windows 11 x64 con Xinfer y Microsoft DirectStorage 1.4.0.
- GPU recomendadas: RTX 5080 16 GB (verificada); cualquier Blackwell o Ada con >= 16 GB deberia ser compatible segun el autor. No hay datos para A100, H100 ni otras GPUs de datacenter.
- Cabe en GPU de consumo: si, en RTX 5080 16 GB y presumiblemente en RTX 4090 24 GB (no verificado en la informacion).
- Opciones de despliegue: exclusivamente Xinfer (runtime propio) con DirectStorage en Windows; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 11,7 tok/s de decodificacion y 17,4 tok/s de prefill en RTX 5080 con `--spec dflash2 --draft-tokens 1 --ngram-draft-tokens 7 --ngram-min-match 6 --route-prior 0.75 --route-tail-skip 2`.

## Comparativa con modelos similares

No hay datos suficientes en la informacion proporcionada para comparar con alternativas concretas: no se declaran parametros totales ni activos, ni resultados de benchmarks. Como referencia estructural, el unico comparable directo es el modelo base sin cuantizar `zai-org/GLM-5.3-Flash`, del que este repositorio es una conversion cuantizada; no se dispone de sus especificaciones en la informacion.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GLM-5.3-Flash-Xinfer | no disponible | no disponible (8192 en config verificada) | MIT | `.xinfer` v1 | Cuantizado NVFP4/Q4/Q5, offload a NVMe, solo Windows + Xinfer |
| zai-org/GLM-5.3-Flash | no disponible | no disponible | no disponible | no disponible | Modelo base sin cuantizar |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dependencia total de Windows 11 x64, del runtime Xinfer y de DirectStorage 1.4.0: no es portable a Linux ni a stacks estandar (vLLM, llama.cpp, TGI, Ollama).
- Requisito de almacenamiento muy alto (~180 GiB en NVMe) y de 32 GB+ de RAM; sin NVMe rapido el rendimiento caera drasticamente por el streaming de expertos.
- El throughput medido (11,7 tok/s) es bajo para produccion con concurrencia; el artefacto esta orientado a uso individual o lotes pequenos.
- Contexto efectivo limitado a 8192 tokens en la configuracion verificada; la longitud de contexto nativa del modelo base no se declara.
- La cuantizacion NVFP4 en expertos y Q4/Q5 en proyecciones puede degradar la calidad respecto al modelo base; no se publican evaluaciones que lo cuantifiquen.
- Riesgo de alucinacion y sesgos: no disponible; no hay informacion sobre evaluaciones de seguridad, sesgos ni alineamiento.
- Idiomas soportados no declarados: no se puede asumir buen rendimiento en castellano sin evaluacion previa.
- Licencia MIT declarada en el repositorio, pero la licencia del modelo base `zai-org/GLM-5.3-Flash` no se especifica en la informacion; conviene verificar compatibilidad antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card marca `inference: false`: es un artefacto reciente y sin validacion comunitaria.
- No se declara soporte de tool calling ni de agentes; no asumir estas capacidades en produccion sin pruebas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xinfer/GLM-5.3-Flash-Xinfer
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Runtime Xinfer: https://github.com/Judge-M/Xinfer
