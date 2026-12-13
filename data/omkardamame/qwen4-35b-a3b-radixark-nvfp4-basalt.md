# omkardamame/Qwen4-35B-A3B-RadixArk-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-RadixArk-NVFP4-Basalt es un empaquetado cuantizado del modelo Qwen4-35B-A3B de Alibaba (serie Qwen4), publicado por el usuario omkardamame en formato propietario `.basalt`. El objetivo es ejecutar un modelo MoE de 35.000 millones de parametros totales con vision y una ventana de contexto de 864K tokens en GPUs consumer Blackwell de 16 GB de VRAM, un escenario que con los pesos originales en BF16 seria inviable.

El pack combina expertos enrutados en NVFP4 calibrado, proyecciones densas en Q6_K/Q8_0, hyper-connections en BF16 y una tabla de embeddings N-gram por capa (PLE, 20.500 millones de parametros) cuantizada a Q8_0 y transmitida desde SSD por NVMe. Incluye decodificacion especulativa con un drafter DFlash 2, MTP y vision en BF16, todo dentro del motor basalt-062-qol-072.

La relevancia reside en el equilibrio entre calidad y huella de memoria: 19,4 GiB cargados (13,5 GiB en VRAM incluyendo KV int8 de 864K y 5,9 GiB en RAM del sistema), con 516 tok/s de decodificacion media y 81,7% en tool calling (BFCL v4). Es un artefacto de despliegue, no un modelo nuevo: hereda las capacidades del base Qwen4-35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con hyper-connections y tabla N-gram por capa (PLE) |
| Parametros totales | 35.000 millones (aproximado, segun nombre del modelo base) |
| Parametros activos | no disponible (top-8 sobre 256 expertos enrutados; total de activos no declarado) |
| Longitud de contexto | 884.736 tokens (864K, KV en int8) |
| Tipos de cuantizacion | Expertos NVFP4 calibrado; densas Q6_K/Q8_0; hyper-connections BF16; tabla PLE Q8_0; vision BF16 |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base Qwen4-35B-A3B) |
| Formato de pesos | `.basalt` (pack propietario del motor basalt); tamano 46.176.597.864 bytes (46,2 GB / 43,0 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 256 expertos enrutados con top-8 por token, proyecciones densas ("dense spine") y hyper-connections. Sobre esa estructura, este pack aplica cuantizacion mixta: NVFP4 calibrado para los expertos enrutados (a partir de RadixArk/Qwen4-35B-A3B-NVFP4), Q6_K y Q8_0 para las proyecciones densas, BF16 para las hyper-connections y Q8_0 para la tabla de embeddings N-gram por capa (PLE, 20.500 millones de parametros, 21,8 GB). Esa tabla se transmite desde SSD por NVMe con `--ple-io direct`, sin ocupar VRAM ni RAM.

El autor no documenta el entrenamiento original (tokens, composicion del dataset, RLHF/DPO); esa informacion corresponde a la model card de Qwen4-35B-A3B, no incluida aqui. La innovacion del pack es de despliegue: decodificacion especulativa con drafter DFlash 2 (`--spec 8 --suffix-draft 2`), MTP, vision dinamica en GPU y cache de conversacion configurable. El motor basalt-062-qol-072 parte de las kernels de decodificacion de v0.6.2 e incorpora 21 correcciones de errores retroportadas de v0.7.1 y v0.7.2, con 1.929 tests unitarios en Python superados.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de esfuerzo de razonamiento configurable (`reasoning_effort` en xhigh, low u off).
- Codigo: generacion, depuracion y resolucion de problemas tipo LiveCodeBench v6 y HumanEval+.
- Matematicas: evaluado en AIME 2025 con resultados del 83,3% al 86,7%.
- Vision imagen-texto: pipeline `image-text-to-text`, vision dinamica en GPU, probado con imagenes de 12 MP.
- Tool calling y function calling: 81,7% de precision en BFCL v4, con esquemas JSON estrictos.
- Salida JSON estructurada (suite JSON incluida en la evaluacion del autor).
- Contexto largo: ventana de 864K tokens con KV en int8, con decodificacion a 820K de 133,1 tok/s.
- Decodificacion especulativa integrada (DFlash 2 con 80,2% de aceptacion) y MTP.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local sobre GPU de 16 GB: el pack permite generar y depurar codigo con 411-563 tok/s en prompts cortos, adecuado para integrarse en un IDE o CLI sin depender de la nube.
- Automatizacion de agentes con tool calling: la precision del 81,7% en BFCL v4 y la salida JSON estricta permiten encadenar llamadas a APIs y funciones con esquemas verificables.
- Analisis de repositorios y documentos extensos: la ventana de 864K tokens permite cargar bases de codigo o expedientes completos en una sola pasada, con decodificacion sostenida de 133 tok/s a 820K.
- Procesamiento de imagenes de alta resolucion: la vision dinamica admite imagenes de 12 MP, util para inspeccion de documentos escaneados, capturas de pantalla o diagramas tecnicos.
- Razonamiento matematico asistido: los resultados en AIME 2025 (83,3%-86,7%) lo hacen apto para tutoria o verificacion de calculos con modo de razonamiento alto.
- Despliegue en estacion de trabajo unica: con 19,4 GiB de huella total (13,5 GiB VRAM + 5,9 GiB RAM) cabe en una RTX 5070 Ti de 16 GB, lo que permite prototipado y demos sin infraestructura de servidor.
- Cache de conversaciones multi-turno: el motor soporta cache en RAM y disco con politica de desalojo por valor, util para sesiones largas de soporte o asistencia.

## Benchmarks y rendimiento

Resultados declarados por el autor en RTX 5070 Ti 16 GB, temperatura 0, N=332 en 8 suites:

| Configuracion | Global (N=332) | BFCL v4 | LiveCodeBench v6 | AIME 2025 | Depuracion | Decode medio |
|---|---:|---:|---:|---:|---:|---:|
| Basalt v0.6.2+QoL-072 + RadixArk (este repo) | 255/332 (76,8%) | 98/120 (81,7%) | 13/30 (43,3%) | 25/30 (83,3%) | 13/24 (54,2%) | 516,2 tok/s |
| Basalt v0.6.2+QoL + RadixArk (baseline previo) | 258/332 (77,7%) | 99/120 (82,5%) | 13/30 (43,3%) | 26/30 (86,7%) | 14/24 (58,3%) | 515,8 tok/s |
| Basalt v0.6.2+QoL + aktor-lab Pack B-Q6K | 256/332 (77,1%) | 98/120 (81,7%) | 12/30 (40,0%) | 22/30 (73,3%) | 17/24 (70,8%) | 512,7 tok/s |
| Basalt v0.7.2 upstream + RadixArk | 257/332 (77,4%) | 95/120 (79,2%) | 16/30 (53,3%) | 25/30 (83,3%) | 14/24 (58,3%) | 470,0 tok/s |
| Basalt v0.7.2 upstream + NVFP4 oficial (34,4 GB) | 252/332 (75,9%) | 91/120 (75,8%) | 14/30 (46,7%) | 27/30 (90,0%) | 12/24 (50,0%) | 518,9 tok/s |

Rendimiento por longitud de contexto:

| Configuracion | Prompts cortos (codigo/mate/tool) | 128K prefill/decode | 820K prefill/decode | Vision 12 MP |
|---|---|---|---|---|
| Este repo | 411-437 / 563 / 426 tok/s | 9.026 tok/s prefill | 5.695 / 133,1 tok/s | PASS |
| aktor-lab Pack B-Q6K | 404-448 / 554 / 416 tok/s | 9.021 / 217,6 tok/s | 5.695 / 123,4 tok/s | PASS |
| Basalt v0.7.2 upstream + RadixArk | 365-383 / 516 / 347 tok/s | 11.290 / 181,1 tok/s | 8.979 / 148,2 tok/s | no disponible |

## Requisitos de hardware

- VRAM: 13,5 GiB con contexto de 864K y KV int8; 5,9 GiB adicionales en RAM del sistema; 19,4 GiB de huella total cargada.
- GPU validadas por el autor: RTX 5070 Ti 16 GB (hardware de prueba); el pack se declara orientado a RTX 5060 Ti 16 GB, RTX 5070 Ti 16 GB y RTX 5080 16 GB (Blackwell).
- GPU no validadas: A100, H100 u otras arquitecturas no Blackwell no aparecen en la documentacion; el formato NVFP4 requiere soporte de esa precision.
- Almacenamiento: SSD NVMe obligatorio para la tabla PLE de 21,8 GB transmitida en streaming.
- CPU y RAM de referencia: Ryzen 5 7600 con 30 GiB DDR5.
- Despliegue: exclusivamente mediante el motor basalt (basalt-062-qol-072); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato `.basalt` es propietario.
- Flags recomendados: `--kv int8 --max-context 884736 --spec 8 --suffix-draft 2 --vision dynamic --ple-row-cache 4194304 --conversation-cache-mib 2048 --vram-reserve-mib 192 --max-running 1`.
- Throughput: 516 tok/s de decodificacion media; 133,1 tok/s a 820K de contexto; prefill de 9.026 tok/s a 128K y 5.695 tok/s a 820K.

## Comparativa con modelos similares

| Modelo / pack | Parametros | Contexto | Calidad global (N=332) | Decode | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| Este repo (RadixArk 46,2 GB) | 35B MoE | 864K | 76,8% | 516,2 tok/s | other | Hugging Face, 86 descargas |
| RadixArk NVFP4 oficial (34,4 GB) | 35B MoE | 864K | 75,9% | 518,9 tok/s | other | Hugging Face |
| aktor-lab Pack B-Q6K (46,2 GB) | 35B MoE | 864K | 77,1% | 512,7 tok/s | other | Hugging Face |
| Pack MXFP8 (61,9 GB) | 35B MoE | 864K | no disponible | 75-225 tok/s (16 GB) | other | Hugging Face |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Formato y motor propietarios: el pack `.basalt` solo se ejecuta con el motor basalt, lo que limita la portabilidad y crea dependencia de un proyecto de un unico autor.
- Requiere GPU Blackwell con soporte NVFP4; no hay validacion en A100, H100 ni GPUs AMD.
- Requiere SSD NVMe y al menos 30 GiB de RAM del sistema para el streaming de la tabla PLE.
- Dependencia de flags de ejecucion concretos: omitir `--ple-io direct` o los parametros de cache degrada el rendimiento o impide la carga.
- Sesgos conocidos: no documentados en la informacion proporcionada; se heredan los del modelo base Qwen4-35B-A3B.
- Riesgo de alucinacion: no cuantificado; los benchmarks del autor miden tareas acotadas, no fiabilidad factual en abierto.
- Idiomas soportados: no declarados; el rendimiento multilingue no esta verificado.
- Licencia "other": las condiciones de uso comercial dependen de la licencia del modelo base Qwen4-35B-A3B, que no se detalla en la informacion disponible; verificar antes de produccion.
- Los benchmarks proceden del propio autor, con N=332 y una sola GPU; no hay replicacion independiente.
- `--max-running 1` implica una sola peticion concurrente, lo que limita el uso como servidor multiusuario.
- El pack incluye 21 correcciones retroportadas sobre v0.6.2; no es una version upstream oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omkardamame/Qwen4-35B-A3B-RadixArk-NVFP4-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack NVFP4 de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Motor basalt-062-qol-072: https://github.com/omkardamame/basalt-062-qol-072
- Issue upstream #1587 (referenciado en la model card): no disponible como URL directa en la informacion proporcionada
