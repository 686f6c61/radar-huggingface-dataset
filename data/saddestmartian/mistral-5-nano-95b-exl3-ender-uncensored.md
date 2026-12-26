# saddestmartian/Mistral-5-Nano-95B-EXL3-ENDER-Uncensored

## Resumen

Mistral-5-Nano-95B-EXL3-ENDER-Uncensored es un paquete de pesos cuantizados en formato `.jane` (EXL3 `mul1`) derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo MoE de Mistral con 95B parametros totales y 7B activos. Lo publica el usuario saddestmartian como runtime bundle para su motor de inferencia Phylotic, orientado a GPUs Blackwell (sm_120a) y con soporte de contexto GPU-residente de hasta 1M tokens.

El paquete combina el tronco denso en una cuantizacion de mayor precision (5.0/6.0 bpw) y los expertos enrutados en 2.0/2.5 bpw, sin repack, junto con un drafter especulativo `Tree-DFlash2` de 5 capas en NVFP4 y el tokenizer de Hugging Face. Su relevancia radica en habilitar decodificacion especulativa exacta (TVD=0), checkpoints de prefijo en VRAM en O(1) y batching continuo sobre una sola RTX 5090 de 32 GB, con una variante "uncensored" y una licencia propia de Mistral con clausulas de Model-as-a-Service e ingresos comerciales.

No es un modelo nuevo: es una cuantizacion y empaquetado especifico para el motor Phylotic. La informacion disponible no detalla la composicion del entrenamiento original, solo el proceso de cuantizacion y las metricas del motor de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) derivada de Mistral NemoChonk-Nano |
| Parametros totales | 95B (segun nombre del modelo) |
| Parametros activos | 7B (segun nombre del modelo) |
| Longitud de contexto | 256K a 1M tokens (512K K8V8 y 1M K4V4 en GPU) |
| Tipos de cuantizacion | EXL3 `mul1`: tronco denso 5.0/6.0 bpw, expertos 2.0/2.5 bpw; drafter NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | `.jane` (JANEv001) + `tokenizer.json` |
| Tamano del repo | 29.2 GB (pesos principales 26.405 GiB + drafter 0.807 GiB) |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

Arquitectura MoE de Mistral con 95B parametros totales y 7B activos por token (segun la nomenclatura del modelo). Esta variante no reentrena el modelo base: aplica cuantizacion EXL3 `mul1` diferenciada (tronco denso a mayor precision que los expertos enrutados) y la empaqueta para el motor Phylotic en formato `.jane`. La modificacion "Uncensored" proviene de `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored`, segun indica la model card.

El sistema incluye un drafter especulativo `Tree-DFlash2 B=8` de 5 capas en NVFP4 con verificacion exacta (TVD=0), junto con aceleracion de edicion de codigo `SAM K=63` y checkpoints de prefijo en VRAM en O(1). No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset, ni si se aplico RLHF o DPO. La innovacion destacable es de sistema de inferencia mas que de entrenamiento: decodificacion especulativa exacta, 1M de contexto GPU-residente y batching continuo de c=2 a c=64.

## Capacidades

- Generacion de texto y razonamiento en contexto largo (hasta 1M tokens con configuracion K4V4).
- Codigo: edicion de codigo acelerada con `SAM K=63` (1,994-2,565 t/s segun la model card).
- Decodificacion especulativa exacta (TVD=0) con `Tree-DFlash2 B=8`.
- Capacidad "uncensored": menor rechazo a contenido sensible que el modelo base.
- Batching continuo (c=2 a c=64) orientado a servidores concurrentes.
- Multi-turno con prefijos calientes: TTFT de 101.6 ms a 256K, 134.3 ms a 512K y 210.9 ms a 1M.
- Recuperacion/agujas en contexto largo: 9/9 PASS de 1K a 1M segun la model card.
- No se menciona soporte de tool calling, vision, audio ni agentes multi-paso.

## Casos de uso

- Servidor local de alto rendimiento en una sola GPU: usar Phylotic con variante uncensored para desplegar un MoE de 95B sobre una RTX 5090 de 32 GB aprovechando cuantizacion agresiva de expertos (2.0/2.5 bpw) y batching continuo (hasta c=16 con ~2,808 t/s E2E segun la card).
- Atencion con contexto muy largo: procesar documentos o conversaciones de 256K-1M tokens con checkpoints de prefijo O(1), reduciendo TTFT a 101-210 ms en turnos calientes.
- Edicion de codigo asistida en IDE o CI: emplear la aceleracion `SAM K=63` para aplicar parches o refactorizaciones sobre codebases grandes dentro de una ventana amplia, con tasas declaradas de 1,994-2,565 t/s.
- Analisis de repositorios enteros: cargar de 100K a 1M tokens de codigo o documentacion y consultar sobre ellos aprovechando los 9/9 needles PASS declarados hasta 1M.
- Prototipado e investigacion en inferencia especulativa: util para desarrolladores que quieran evaluar un drafter exacto Tree-DFlash2 con TVD=0 en un modelo MoE grande.
- Aplicaciones de contenido libre de filtros (creacion editorial, roleplay, stub de tests): la etiqueta uncensored indica menor rechazo, aunque la licencia sigue imponiendo restricciones comerciales.
- Servicios concurrentes multi-cliente: batching continuo de c=2..64 con prefijos calientes para chat o asistentes multi-turno en produccion local.

## Benchmarks y rendimiento

La model card aporta metricas del motor de inferencia (no evaluaciones independientes del modelo base). Los valores de calidad provienen de la variante hermana de 2.12 bpw (`Mistral-5-Nano-95B-EXL3-ENDER`, K8V8, 68K, T=0.6) con 154 items; para esta variante H2 no hay ledger dedicado publicado.

| Prueba | Resultado |
|---|---|
| Ledger 154 items (variante hermana 2.12 bpw) | 135/154 (87.7%), 0 capped |
| MMLU-Pro (variante hermana) | 32/42 |
| GPQA (variante hermana) | 34/40 |
| IFEval (variante hermana) | 58/60 |
| LiveCodeBench v6 (variante hermana) | 11/12 (101/114, 419.3 t/s decode) |
| Decodificacion especulativa c=1, TVD=0 (H2) | 550.1 t/s medio (494.1 H2), 725.7 t/s pico |
| Decodificacion plain T=1 | 424.6 t/s |
| Prefill frio 4K / 64K / 256K / 1M | 17.2K / 14.7-16.2K / 12.1K / 5.45K pp/s |
| TTFT frio corto | 11.1 ms |
| TTFT caliente multi-turno 256K / 512K / 1M | 101.6 / 134.3 / 210.9 ms |
| Contexto | 512K K8V8, 1M K4V4 |
| Arranque en frio | 4.42-5.02 s |

No hay comparativas publicadas frente a otros modelos ni resultados propios del H2 en el ledger de calidad.

## Requisitos de hardware

- VRAM estimada: el paquete requiere ~27.2 GiB en disco; en GPU, la model card reporta operacion en 1x RTX 5090 32 GB, con 512K K8V8 o 1M K4V4 residentes en memoria.
- GPU recomendadas: Blackwell sm_120a (RTX 5090 de 32 GB como referencia verificada). Otras GPU consumer no se mencionan; arquitecturas no Blackwell no estan validadas por el autor.
- Comisiones de memoria extra: el drafter NVFP4 anade ~0.8 GiB; la cache KV se ajusta segun configuracion (K8V8 para 512K, K4V4 para 1M).
- Opciones de despliegue: exclusivamente Phylotic (repo `saddestmartian/phylotic`), con `phylotic pull mistral5-nano --variant uncensored` y `phylotic run --model-preset mistral5-nano --variant uncensored --open-ui`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: segun la model card, 550.1 t/s medios en speculative decode c=1, hasta 725.7 t/s pico, 2,808-3,036 t/s E2E en c=16; prefill de 17.2K pp/s a 4K y 5.45K pp/s a 1M.
- Riposte de servidor: UI local en `http://127.0.0.1:8099/`; batching continuo c=2..64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Calidad reportada |
|---|---|---|---|---|---|
| Mistral-5-Nano-95B-EXL3-ENDER-Uncensored (este) | 95B totales, 7B activos | 256K-1M en GPU | `.jane` EXL3 H2 (trunk 5/6 bpw, expertos 2/2.5 bpw) | Mistral 5 Ecosystem Open-Weight | Ledger no publicado para este H2 |
| Mistral-5-Nano-95B-EXL3-ENDER (hermano) | 95B totales, 7B activos | 68K en la evaluacion | EXL3 2.12 bpw | Mistral 5 Ecosystem Open-Weight | 135/154 (87.7%), MMLU-Pro 32/42, GPQA 34/40, IFEval 58/60, LCB v6 11/12 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales, 7B activos | no disponible | no disponible (pesos completos) | no disponible | no disponible |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B totales, 7B activos | no disponible | no disponible | no disponible | no disponible |

Los unicos puntos de comparacion en la informacion disponible son el pack hermano de 2.12 bpw (mejor calidad reportada, menor precision) y los modelos base y uncensored de los que deriva. No hay datos de modelos externos como referencia.

## Limitaciones y advertencias

- Licencia Mistral 5 Ecosystem Open-Weight con clausulas explicitas de Model-as-a-Service e ingresos comerciales; el uso comercial y el despliegue como servicio estan sujetos a esas condiciones.
- El modelo es "Uncensored": menor rechazo a peticiones sensibles, con los riesgos legales, eticos y de reputacion que conlleva en produccion.
- La cuantizacion agresiva de expertos (2.0/2.5 bpw) puede degradar calidad frente al modelo base; la calidad solo esta verificada en la variante hermana de 2.12 bpw a 68K, no en esta H2.
- Dependencia del motor Phylotic y de GPUs Blackwell sm_120a; no hay soporte confirmado en vLLM, llama.cpp, Ollama u otras GPU consumer o datacenter no Blackwell.
- Repositorio recien creado (21/12/2026) con 0 descargas y 0 likes; sin validacion comunitaria ni benchmarks independientes.
- No se indican idiomas soportados ni datos de entrenamiento; el comportamiento multilingue es incierto.
- Riesgo de alucinacion: no hay evaluacion publicada de tasas de alucinacion en la informacion disponible.
- Contexto declarado hasta 1M, pero las pruebas 9/9 needles son declaraciones del autor sin replicacion externa.
- El ledger de calidad 154 items no se ha ejecutado aun sobre esta variante H2 segun la card.

## Enlaces

- Hugging Face: https://huggingface.co/saddestmartian/Mistral-5-Nano-95B-EXL3-ENDER-Uncensored
- Repositorio del motor Phylotic: https://github.com/saddestmartian/phylotic
- Variante hermana 2.12 bpw: https://huggingface.co/saddestmartian/Mistral-5-Nano-95B-EXL3-ENDER
- Modelo base: mistralai/NemoChonk-Nano-95B-A7B-Preview (no se ha encontrado URL directa en la informacion proporcionada)
- Modelo intermedio: OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored (no se ha encontrado URL directa en la informacion proporcionada)
- Licencia: LICENSE.md adjunto en el repositorio de Hugging Face
