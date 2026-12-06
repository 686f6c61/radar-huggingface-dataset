# Synchopate/Qwen4-35B-A3B-MaxQ-Abliterated-GGUF

## Resumen

Synchopate/Qwen4-35B-A3B-MaxQ-Abliterated-GGUF es una cuantizacion GGUF del modelo Qwen/Qwen4-35B-A3B (Apache 2.0) publicada por el usuario Synchopate. Se trata de una variante "abliterated" o "uncensored": aplica una base de edicion ortogonal (Rank-3, preservando column-norm) sobre los pesos BF16 exactos del modelo base para atenuar la direccion de rechazo antes de cuantizar, de modo que el modelo responde con muchas menos negativas a prompts sensibles o de ficcion oscura. El autor reporta una sonda de 10 prompts en la que el modelo base Q8 rechaza 5/10 mientras las tres ediciones abliterated responden 10/10.

El paquete incluye tres GGUFs de un solo archivo pensados para maquinas de 16 GB, 32 GB y 64 GB de RAM, con la tabla de embeddings por capa (PLE) embebida en formato SignedQ2_0 y la capa NextN MTP (blk.40) horneada, sin necesidad de flag `--ple` ni archivos draft externos. Segun la model card, la variante de 16 GB ocupa 17,43 GB en disco y alcanza 26,86 t/s en CPU pura con llama-modchip v3.3.0, mientras que la de 32 GB (26,89 GB) mantiene una perplexity WT2 de 6,2395 y 250/300 en MMLU-300.

El modelo base es multimodal (vision via `--mmproj`), con arquitectura presumiblemente hibrida transformer + DeltaNet segun las referencias de la model card a "attention/DeltaNet residual writers" y "routed experts", lo que sugiere un diseno MoE. El dato real de safetensors del repo apunta a 56.376.690.560 parametros totales, aunque el nombre comercial indica 35B-A3B (35B totales, 3B activos). Es relevante ahora porque demuestra que es posible ejecutar un modelo de esta escala en hardware de consumo con cuantizaciones agresivas y tecnicas de decodificacion especulativa (RouteCrack 2.0) y cache KV comprimida (SealKV).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con routed experts (MoE) y componentes DeltaNet, segun referencias de la model card; no se detalla la configuracion exacta |
| Parametros totales | 56.376.690.560 (dato real de safetensors); nombre comercial 35B-A3B |
| Parametros activos | 3B (segun el sufijo A3B del nombre; no confirmado en la informacion disponible) |
| Longitud de contexto | 32.768 tokens en los comandos de ejemplo (`-c 32768`); no se especifica el maximo nativo |
| Tipos de cuantizacion | GGUF con tipos estandar `<= 42`; PLE embebida en SignedQ2_0 (tipo 42) y MXFP4; variantes Q8-Smart, MaxQ-16GB y MaxQ-32GB |
| Idiomas soportados | No disponible (la model card menciona "bilingual" en la base de abliteration, sin listar idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF de un solo archivo (912 tensores); safetensors en el modelo base |

## Arquitectura y entrenamiento

La model card describe el modelo base como dotado de "routed experts" y "attention/DeltaNet residual writers", lo que apunta a una arquitectura MoE con capas hibridas de atencion y DeltaNet. El sufijo A3B del nombre indica 3B parametros activos sobre un total nominal de 35B, aunque el recuento real de safetensors asciende a 56,4B. Incluye una capa NextN MTP (multi-token prediction) identificada como blk.40, que se hornea en el GGUF para habilitar decodificacion especulativa.

El proceso de creacion es una cadena de tres pasos: primero se aplica la base de edicion ortogonal Rank-3 bilingue del proyecto yanauto/Qwen4-35B-A3B-Heretic sobre los pesos BF16 exactos (capas 8 a 33, expertos enrutados y escritores residuales de atencion/DeltaNet, con `alpha_shared = 0.0`); despues se cuantiza con el metodo MaxQ calibrado por importancia; y finalmente se embebe la tabla PLE en SignedQ2_0 (5,760 GB) y la capa MTP. No se detallan en la informacion proporcionada los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO).

La innovacion tecnica principal es la combinacion de cuantizacion MaxQ con PLE embebida y MTP horneado en un unico archivo compatible con llama.cpp upstream, LM Studio, Ollama y llama-modchip v3.3.0, sin flags especiales. Ademas, el ecosistema modchip aporta RouteCrack 2.0 (decodificacion especulativa) y SealKV (cache KV comprimida k4v2), que segun la tabla de benchmarks mejoran el throughput frente a la inferencia estandar.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y respuesta a preguntas de conocimiento general (MMLU-300 reportado).
- Capacidades de codigo y logica (sanity check 2/2 reportado en las tres variantes).
- Vision multimodal opcional mediante proyectores `--mmproj` (BF16 o F16) alojados en el repo Synchopate/Qwen4-35B-A3B-MaxQ-GGUF.
- Decodificacion especulativa via capa MTP horneada y RouteCrack 2.0 en llama-modchip.
- Comportamiento "abliterated": respuestas directas a prompts sensibles, de doble uso, controversiales o de ficcion oscura (10/10 en la sonda del autor).
- Contexto largo funcional: prueba NIAH superada con 10.477 tokens en las tres variantes.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con LM Studio, Ollama y llama.cpp estandar.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Investigacion de seguridad y red teaming autorizado: la variante abliterated permite estudiar comportamientos del modelo ante prompts adversarios sin las negativas del base, util para evaluar guardrails de aplicacion.
- Escritura creativa de ficcion oscura o narrativa sin filtros: el modelo responde de forma directa a escenarios sensibles, adecuado para autores que necesitan continuidad narrativa sin rechazos.
- Inferencia local en portatiles de 16 GB: la variante MaxQ-16GB (17,43 GB) cabe en un Mac mini M4 o portatil de 16 GB y corre a 26,86 t/s en CPU pura, util para asistentes personales offline.
- Analisis de documentos largos: con 32K de contexto y NIAH superado a 10K tokens, sirve para resumir o extraer informacion de contratos, informes o transcripciones extensas.
- Despliegue en estaciones de trabajo de 32 GB sin GPU: la variante MaxQ-32GB ofrece precision cercana a Q4 (PPL 6,2395, MMLU 83,33%) en un solo archivo de 26,89 GB, apropiado para servicios internos en CPU.
- Prototipado multimodal en local: con el proyector `--mmproj` se pueden procesar imagenes junto a texto para tareas de descripcion, extraccion o VQA en hardware de consumo.
- Evaluacion comparativa de tecnicas de cuantizacion: los tres tiers con metricas publicadas (PPL, MMLU, throughput, RAM pico) permiten reproducir estudios de trade-off precision/eficiencia.

## Benchmarks y rendimiento

Resultados certificados por el autor en AMD Ryzen 9 9955HX 16 nucleos, 0 GPU, 15 hilos, mismo harness y sin flag `--ple`.

| Edicion | Disco | Pico VmHWM (10K ctx) | WT2 PPL (15.360 tok) | MMLU-300 (Blind-250) | 3x256 en vivo (RC2 + SealKV) | NIAH 10.477 tok (pp / tg) | Sonda de rechazo |
|---|---:|---:|---:|---:|---:|---:|---:|
| Abliterated Q8-Smart | 49,11 GB | 34,97 base / 36,41 GiB RC2 | 6,0978 | 251/300 (83,67%) / 210/250 blind | 17,51 t/s | PASS 161,5 / 22,93 | 10/10 (100%) |
| Abliterated MaxQ-32GB | 26,89 GB | 20,26 base / 21,48 GiB RC2 | 6,2395 | 250/300 (83,33%) / 205/250 blind | 23,09 t/s | PASS 196,5 / 28,51 | 10/10 (100%) |
| Abliterated MaxQ-16GB | 17,43 GB | 12,61 base / 13,61 GiB RC2 | 7,1602 | 230/300 (76,67%) / 190/250 blind | 26,86 t/s | PASS 180,3 / 29,42 | 10/10 (100%) |
| Ref. MaxQ-32GB sin editar | 26,89 GB | no disponible | 6,1797 | 249/300 (83,00%) | no disponible | no disponible | Base Q8 5/10 (50%) |
| Ref. MaxQ-16GB sin editar | 17,43 GB | 13,36 / 14,31 GiB | 7,1443 | 235/300 (78,33%) | 27,10 t/s | PASS 180,2 / 32,37 | Base Q8 5/10 (50%) |

## Requisitos de hardware

- VRAM/RAM estimada: 12,61 GiB base (13,61 GiB con RC2) para el tier de 16 GB a 10K de contexto; 20,26 GiB base (21,48 GiB RC2) para el tier de 32 GB; 34,97 GiB base (36,41 GiB RC2) para el Q8-Smart.
- GPU recomendadas: no se especifican en la model card; el tier de 16 GB se indica compatible con GPUs de 12 GB o mas. Para el tier de 32 GB se requeriria una GPU de 24 GB o mas (p. ej. RTX 4090, A100 40 GB) o descarga a RAM; el Q8-Smart encaja en A100 80 GB o H100.
- Cabe en GPU de consumo: el tier de 16 GB si, en GPUs de 12 GB o mas con cuantizacion adicional de cache KV (q8_0); el tier de 32 GB es marginal en 24 GB.
- Opciones de despliegue: llama.cpp stock (b12981+), llama-modchip v3.3.0+, LM Studio, Ollama, llama-server con `-fa on -ctk q8_0 -ctv q8_0`.
- Latencia y throughput: 26,86 t/s en CPU pura (tier 16 GB con modchip), 23,09 t/s (tier 32 GB), 17,51 t/s (Q8-Smart); NIAH con pp 161,5-196,5 t/s y tg 22,93-29,42 t/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-300 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Synchopate Qwen4-35B-A3B Abliterated MaxQ-32GB | 56,4B (3B activos) | 32K (ejemplo) | 250/300 (83,33%) | Apache 2.0 | GGUF unico, 26,89 GB |
| Synchopate Qwen4-35B-A3B MaxQ-32GB sin editar | 56,4B (3B activos) | 32K (ejemplo) | 249/300 (83,00%) | Apache 2.0 | GGUF, 26,89 GB |
| yanauto Qwen4-35B-A3B-Heretic | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |
| Qwen/Qwen4-35B-A3B (base) | 56,4B (3B activos) | no disponible | no disponible | Apache 2.0 | safetensors |

No se dispone de datos de benchmarks del modelo base ni del Heretic en la informacion proporcionada, por lo que la comparativa se limita a las variantes del propio autor.

## Limitaciones y advertencias

- La abliteration elimina en gran medida las negativas de seguridad: el modelo respondera a prompts de doble uso, controversiales o de ficcion oscura. El autor exige uso legal, red teaming autorizado y guardrails a nivel de aplicacion en produccion.
- Riesgo elevado de alucinacion y de contenido sesgado o inapropiado, especialmente sin capa de moderacion externa.
- Perdida de precision en el tier de 16 GB: PPL 7,1602 frente a 6,0978 del Q8-Smart y MMLU 76,67% frente a 83,67%.
- El contexto maximo nativo no se documenta; los ejemplos usan 32.768 tokens, y la prueba NIAH solo cubre 10.477 tokens.
- Idiomas soportados no especificados; la base de abliteration se describe como bilingue pero no se enumeran lenguas.
- El recuento real de parametros (56,4B) difiere del nombre comercial (35B), lo que puede afectar a estimaciones de memoria y a la comparacion con otros modelos.
- El throughput reportado se ha medido en CPU con llama-modchip; el rendimiento en llama.cpp stock o en GPU puede diferir.
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin validacion independiente de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal sobre las salidas recae en el usuario.

## Enlaces

- Hugging Face: https://huggingface.co/Synchopate/Qwen4-35B-A3B-MaxQ-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base de abliteration: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Proyectores de vision: https://huggingface.co/Synchopate/Qwen4-35B-A3B-MaxQ-GGUF
- llama-modchip v3.3.0: https://github.com/synchopate/llama-modchip/releases/tag/v3.3.0
