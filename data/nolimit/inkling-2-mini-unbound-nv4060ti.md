# nolimit/Inkling-2-Mini-Unbound-nv4060ti

## Resumen

Inkling-2-Mini-Unbound-nv4060ti es una cuantizacion asimetrica de un solo fichero del modelo `nokeepai/Inkling-2-Mini-Unbound`, un MoE de 26.4B parametros con vision nativa y decodificacion especulativa DSpark (drafter Block-8), publicado por el usuario `nolimit` bajo licencia Apache-2.0. El artefacto, en formato propietario `.ik4060`, esta disenado especificamente para ejecutarse en una GPU consumer de 16 GB (RTX 4060 Ti, `sm_89`) mediante el motor nativo C++/CUDA `lzsnolimit/ink4060ti`.

La relevancia de esta ficha radica en que demuestra una estrategia de cuantizacion por rol: las capas Loop-Core del MoE (layers 6..17, invocadas 3 veces por token) se conservan en NVFP4 nativo sin perdida (`SQNR = ∞ dB`), mientras que las capas Outer MoE (1 vez por token) se comprimen a 3.25 bpw. El resultado es un peso total de 12,553 MiB en VRAM con 0 spill de expertos y una ventana de contexto efectiva de 156,576 tokens en la configuracion `k4v4`.

El modelo no es compatible con llama.cpp, vLLM ni Ollama: requiere el runtime propietario del autor, lo que limita su portabilidad pero habilita un despliegue zero-config en Windows con integracion directa en Claude Code, Cursor, Cline y Roo Code.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con vision nativa y drafter DSpark Block-8 |
| Parametros totales | 26.4B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 156,576 tokens (`k4v4`) / 113,584 tokens (`k8v4`) en pool VRAM completo |
| Tipos de cuantizacion | NVFP4 nativo (Loop-Core), NF3_G32_E4M3 3.25 bpw (Outer MoE), Q6_G32 (attention + unembed), Q8_G32 (DSpark drafter), BF16/FP32 (embed, vision, norms) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ik4060` (single-file, 14,747,503,504 bytes / 13.735 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 26.4B parametros con torre de vision nativa y un drafter DSpark Block-8 para decodificacion especulativa. La cuantizacion `nv4060ti` aplica una estrategia asimetrica por rol: las capas Loop-Core (layers 6..17), que se ejecutan 3 veces por token, se mantienen en NVFP4 nativo sin perdida; las capas Outer MoE (layers 0..5 y 18..23), invocadas 1 vez por token, se comprimen a `NF3_G32_E4M3` a 3.25 bpw; la atencion densa y el unembed usan `Q6_G32`; el drafter usa `Q8_G32`; y el embedding, la torre de vision y las normas se mantienen en BF16/FP32 en RAM del host con carga lazy.

El fichero `.ik4060` es autocontenido: embebe `config.json`, `tokenizer.json`, la torre de vision en BF16 y el drafter DSpark. El modelo base esta marcado como "uncensored / abliterated", lo que implica que se ha aplicado una tecnica de abliteration para reducir los rechazos del modelo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto largo (hasta 156K tokens en `k4v4`).
- Generacion de codigo, con integracion directa en Claude Code, Cursor, Cline y Roo Code mediante el runtime `ink4060ti`.
- Capacidades multimodales: pipeline `image-text-to-text` con torre de vision nativa en BF16, codificacion lazy (0 MiB permanentes en VRAM, ~200 ms en caliente).
- Decodificacion especulativa DSpark Block-8 activada por defecto, con ganancias de throughput en decode.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Modo thinking: no disponible.

## Casos de uso

- Asistente de programacion en IDE local: el modelo se conecta directamente a Claude Code, Cursor, Cline o Roo Code mediante el runtime `ink4060ti`, ofreciendo generacion de codigo con contexto de hasta 156K tokens en una RTX 4060 Ti de 16 GB, sin depender de APIs en la nube.
- Analisis de repositorios completos: con 156K tokens de contexto y una cache de 3 niveles (VRAM, 25% RAM, 200 GiB SSD) que logra 99%+ de reutilizacion de prefijo, el modelo puede mantener el contexto de un proyecto mediano durante sesiones largas de refactorizacion.
- Procesamiento de imagenes y documentos tecnicos: la torre de vision nativa permite pasar capturas de pantalla, diagramas o documentacion escaneada junto con texto, con codificacion lazy que no consume VRAM permanente.
- Inferencia en hardware consumer: pensado para desarrolladores con una RTX 4060 Ti 16 GB que quieren ejecutar un MoE de 26.4B en local con 53-62 tok/s en decode para codigo corto y 28.6 tok/s a 150K de contexto.
- Evaluacion de tecnicas de cuantizacion asimetrica: el artefacto sirve como caso de estudio reproducible de cuantizacion por rol con metricas de fidelidad publicadas (KLD, Top-1, Top-5, SQNR), util para investigadores que comparan estrategias de compresion.
- Prototipado de agentes multimodales en local: la combinacion de vision nativa, contexto largo y decodificacion especulativa permite probar flujos de agentes que alternan texto e imagen sin salir de la maquina.
- Despliegue en entornos con requisitos de integridad de cadena de suministro: el formato `.ik4060` evita ejecucion de plantillas Jinja2 y deserializacion Pickle, con verificacion estricta de EOF y SHA-256, adecuado para entornos que exigen auditoria del artefacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos publicados son metricas de fidelidad de cuantizacion y rendimiento de inferencia:

| Metrica | Valor |
|---|---|
| KLD vs lossless (`12g-tight + k4v4`) | 0.0216 |
| Top-1 vs lossless (`k4v4`) | 96.90% |
| Top-5 vs lossless (`k4v4`) | 100.00% |
| KLD vs lossless (`--kv-quant k8v4`) | 0.0138 |
| Top-1 vs lossless (`k8v4`) | 97.38% |
| Prefill (`chunk=1024`, 2K) | 1,956 tok/s |
| Prefill (16K) | 1,810 tok/s |
| Prefill (64K) | 1,497 tok/s |
| Prefill (100K) | 1,316 tok/s |
| Prefill (150K) | 1,136 tok/s |
| Decode (DSpark ON, codigo corto) | 53-62 tok/s |
| Decode (DSpark ON, 16K-64K) | 46-55 tok/s |
| Decode (DSpark ON, 150K) | 28.6 tok/s |
| Rearranque en frio 64K | 4.9 s |
| Rearranque en frio 150K | 9.2 s |

Comparativa de cuantizacion referenciada por el autor: Strata `SQ-10` reporta KLD 0.0720 y Top-1 92.35% en la misma clase de 16 GB.

## Requisitos de hardware

- VRAM estimada: 12,553 MiB para pesos + drafter (0 spill de expertos), mas el pool KV (156,576 tokens en `k4v4` o 113,584 en `k8v4`).
- GPU recomendada: RTX 4060 Ti 16 GB (`sm_89`), probada y verificada end-to-end en hardware fisico.
- RTX 5060 Ti 16 GB (`sm_120a`, NVFP4 nativo Blackwell): soporte teorico/compilado, no probado en hardware fisico; se puede forzar fallback a BF16 Tensor Core con `INK4060_DISABLE_SM120_FP4=1`.
- No cabe en GPUs consumer de menos de 16 GB.
- Opciones de despliegue: exclusivamente el runtime nativo C++/CUDA `lzsnolimit/ink4060ti` (binario Windows x64, ~5.6 MiB). No compatible con llama.cpp, vLLM, Ollama ni TGI.
- Cache de 3 niveles: VRAM, 25% RAM y 200 GiB SSD, con 99%+ de reutilizacion de prefijo.
- Vision: 0 MiB permanentes en VRAM, ~200 ms de codificacion en caliente.
- Espacio en disco recomendado: >= 30 GB libres en SSD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-nv4060ti | 26.4B MoE | 156K (`k4v4`) | Apache-2.0 | Solo runtime `ink4060ti` | Cuantizacion asimetrica por rol, vision nativa, DSpark |
| nokeepai/Inkling-2-Mini-Unbound | 26.4B MoE | no disponible | Apache-2.0 | safetensors estandar | Modelo base sin cuantizar |
| Strata `SQ-10` (referencia del autor) | no disponible | no disponible | no disponible | no disponible | KLD 0.0720, Top-1 92.35% en clase 16 GB |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria (MoE de ~26B con vision) en parametros activos, contexto o rendimiento.

## Limitaciones y advertencias

- El formato `.ik4060` es propietario y no es compatible con llama.cpp, vLLM, Ollama ni TGI; el modelo solo se puede ejecutar con el runtime `lzsnolimit/ink4060ti`.
- El soporte para RTX 5060 Ti 16 GB (`sm_120a`) es teorico/compilado y no se ha probado en hardware fisico.
- El modelo base esta marcado como "uncensored / abliterated", lo que reduce los rechazos pero puede aumentar el riesgo de generar contenido inapropiado o sesgado; requiere filtros adicionales en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad factual; el modelo es un MoE cuantizado con perdida en las capas Outer (SQNR ~15.8 dB, cos ~0.987).
- La cuantizacion introduce perdida medible: KLD 0.0216 y Top-1 96.90% frente al modelo lossless; en tareas sensibles a la precision puede degradar la calidad.
- Idiomas soportados no disponibles; no se garantiza un rendimiento multilingue.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el runtime `ink4060ti` tiene su propia licencia que debe verificarse por separado.
- El modelo solo se ha verificado en Windows con WDDM; no hay datos de rendimiento en Linux.
- La ventana de contexto efectiva depende del pool KV: 156K en `k4v4` y 113K en `k8v4`, no del maximo nominal del modelo base.
- El artefacto tiene 14.7 GB; la descarga y el almacenamiento requieren planificacion (>= 30 GB libres en SSD).
- Verificar el SHA-256 `702296d234255fdcc64f8439d806037c683a3d69be1fb1479e94f91e6faca6ac` antes de cargar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/nolimit/Inkling-2-Mini-Unbound-nv4060ti
- Modelo base: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Runtime y releases: https://github.com/lzsnolimit/ink4060ti
- Releases del runtime: https://github.com/lzsnolimit/ink4060ti/releases
