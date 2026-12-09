# Tdamre/Photon-Unofficial-Inkling-2-Mini

## Resumen

Photon-Unofficial-Inkling-2-Mini es un sidecar de compresión jerárquica en formato GGUF publicado por el usuario Tdamre, no un modelo de lenguaje completo. Se trata de un adaptador de compresión de 22.161.285 parámetros (84,55 MiB en FP32) diseñado para acoplarse en tiempo de inferencia a los modelos base thinkingmachines/Inkling-2-Mini y ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF, con el objetivo de comprimir la caché KV y habilitar contextos de hasta 100 millones de tokens en una única GPU de consumo.

El componente implementa una arquitectura jerárquica de dos niveles (L=2, con C1=16, C2=8 y bloque B=128) que, combinada con un motor Triton propio y técnicas de decodificación especulativa (DSpark, n-gram), busca reducir el coste de memoria de la caché KV hasta en un factor de 219.298× frente a un estado FP16 completo. El autor reporta cifras de throughput de decodificación de hasta 2.847 tok/s en una RTX 4090 y compatibilidad zero-shot con las cuantizaciones IQ3_S, Q2_K_XL e IQ2_S del modelo base, sin reentrenamiento.

Es relevante ahora porque propone llevar contextos de escala extrema (cientos de millones de tokens) a hardware de consumo, un terreno tradicionalmente reservado a clústeres con GPUs de datacenter. No obstante, conviene subrayar que el repositorio tiene un carácter marcadamente experimental: las cifras provienen de la model card del autor y no de una evaluación independiente, y el proyecto se distribuye como adaptador dependiente de un modelo base de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sidecar de compresion jerarquica (L=2, C1=16, C2=8, B=128) sobre cache KV; motor Triton propio con decodificacion especulativa |
| Parametros totales | 22.161.285 (sidecar); el modelo base Inkling-2-Mini se describe como de 26B en la model card |
| Parametros activos | no disponible (el modelo base se etiqueta como MoE, pero el numero de parametros activos no se detalla) |
| Longitud de contexto | Hasta 100.000.000 de tokens reportados por el autor; operativo verificado en 64K, 128K, 1M y 100M |
| Tipos de cuantizacion | Sidecar FP32 (comprimible a INT4 group-64 en runtime); modelo base en IQ3_S, Q2_K_XL, IQ2_S |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF v3 (tensores FP32) |

## Arquitectura y entrenamiento

El componente no es un transformer generativo, sino un compresor jerarquico de la cache KV que se acopla al modelo base. La estructura de dos niveles (L=2) con parametros C1=16, C2=8 y bloque B=128 opera sobre los estados de atencion del modelo Inkling-2-Mini, cuya dimension de embedding es n_embd = 2304 y cuyo vocabulario alcanza n_vocab = 201024. El autor describe el sidecar como un adaptador de relacion (base_model_relation: adapter) que se aplica en tiempo de inferencia, sin reentrenamiento del modelo base.

El sistema se apoya en un motor propio escrito en Triton que implementa variantes de cuantizacion de cache KV (TurboQuant v3 y v4, con esquemas Turbo2-MSE, Turbo4-MSE y Turbo2.5-QJL), decodificacion especulativa mediante un borrador neuronal (DSpark) y n-gramas, y tecnicas de compresion de contexto de hasta 100M de tokens. El autor reporta entrenamiento de un componente PhotonLM de 752M de parametros (Track A) y una compresion exacta de la cache KV hasta 0,057 bits por elemento en 128K. No se detalla en la informacion disponible la composicion del dataset de entrenamiento ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de texto condicionada al modelo base Inkling-2-Mini (el sidecar en si no genera texto de forma autonoma).
- Extension del contexto efectivo hasta 100M de tokens mediante compresion de cache KV.
- Decodificacion especulativa con borrador neuronal (DSpark) y con n-gramas para acelerar la generacion.
- Cuantizacion de cache KV sub-bit (hasta 0,057 bpe) con esquemas TurboQuant en Triton.
- Soporte de streaming SSE compatible con la API de OpenAI y Hermes, segun el autor.
- Compatibilidad zero-shot con cuantizaciones IQ3_S, Q2_K_XL e IQ2_S del modelo base, sin reentrenamiento.
- Capacidades multilingues limitadas a ingles y japones (idiomas declarados).

## Casos de uso

- Analisis de repositorios de codigo completos: el autor reporta indexacion de un AST de 1,57M de tokens en 392 ms y refactorizacion en C++ en vivo a 197-235 tok/s, lo que permite procesar codebases enteras en una sola pasada.
- Procesamiento de documentos de muy larga extension: con contexto de hasta 100M de tokens, el sistema puede ingerir libros completos, expedientes o corpus documentales sin troceado, manteniendo coherencia entre secciones.
- Map-reduce sobre corpus masivos: el autor documenta sumas sobre 128K tokens en 8,88 s, util para agregacion de informacion sobre grandes volumenes de texto.
- Agentes multi-paso con memoria larga: la compresion de cache KV permite mantener el historial completo de una sesion de agente sin desbordar la VRAM de una GPU de consumo.
- Despliegue multi-usuario en una sola GPU: el autor reporta 4 usuarios concurrentes con 64K de contexto cada uno en 11,5 GB de VRAM, adecuado para prototipos de servicio.
- Investigacion en eficiencia de atencion: el sidecar sirve como banco de pruebas para experimentar con cuantizacion de cache KV, decodificacion especulativa y compresion jerarquica en hardware consumer.
- Inferencia de bajo coste en produccion experimental: con 8,9-11,5 GB de VRAM segun configuracion, permite ejecutar un modelo de 26B en una RTX 4090 sin desbordamiento a CPU.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor y no han sido verificados de forma independiente. Se presentan como referencia, no como resultados auditados.

| Configuracion | VRAM total | Cache KV | Prefill / contexto | Decodificacion | Puntuacion |
|---|---|---|---|---|---|
| Baseline denso 64K (UD-Q4_K_XL) | >24 GB | 12.000 MiB | spill a CPU | 12,4 tok/s | no disponible |
| IQ3_S directo PHOTON | 10,70 GB | 85,5 MiB | 469 ms @128K | 97,3-100,9 tok/s | 7/7 |
| IQ3_S + DSpark-Q4_0 | 11,11 GB | 304,0 MiB | 575 ms @64K | 217,2 media / 273,4 pico tok/s | 4/4 |
| IQ2_S cascada + AST Snap | 8,90 GB | 336,0 MiB | 761 ms @64K | 285,2 media / 475,3 pico tok/s | 6/6 |
| IQ3_S cascada + AST Snap | 11,15 GB | 336,0 MiB | 709 ms @64K | 300,8 media / 496,3 pico tok/s | 6/6 |
| v5 Zero-Mat IQ3_S lossless | 17,43 GiB | 560 MiB | 918 ms @3,1K | 2.128,4 pico / 1.420,7 media tok/s | 5/5 |
| v5 Zero-Mat IQ3_S + SpecPatch-v2 | 17,55-17,97 GiB | 560 MiB | 888 ms @3,1K | 2.785,0 FP8 / 2.847,1 BF16 pico | 5/5 |
| v5 PROTO-A MoE K=6 Zero-Mat FP8 | 17,55 GiB | 560 MiB | 845 ms @3,1K | 2.925,7 pico / 2.410,9 media tok/s | 5/5 |
| Multi-usuario np=4 (4x64K) | 11,50 GB | 646,0 MiB | 4 usuarios 64K | 242,5 tok/s agregados | 4/4 |
| Contexto 100M tokens | 12,4-13,9 GiB | 85,5 MiB | 10,13 s en frio / 641 ms en cache | 0,000073 bpe efectivo | 9/9 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores miden rendimiento de inferencia y memoria, no calidad de tarea.

## Requisitos de hardware

- VRAM estimada: entre 8,90 GB (IQ2_S cascada) y 22,07 GiB (configuracion headless Hermes 48K) segun la configuracion; las configuraciones mas eficientes rondan 10,7-11,5 GB.
- GPU recomendada: RTX 4090 (todas las cifras del autor se verificaron en una unica RTX 4090). No se documentan pruebas en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, en RTX 4090 con margen; el baseline denso sin el sidecar supera los 24 GB y desborda a CPU.
- Opciones de despliegue: motor Triton propio del autor con backend GGUF; el autor menciona compatibilidad con streaming SSE estilo OpenAI/Hermes. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 469 ms @128K (273K tok/s) en la configuracion IQ3_S directa; decodificacion de 97-100 tok/s en esa configuracion, hasta 2.847 tok/s pico con Zero-Mat y SpecPatch-v2 en contextos cortos, y 193-256 tok/s en escenarios de herramientas de 14K.

## Comparativa con modelos similares

No se dispone de una comparativa directa con otros sidecars de compresion de cache KV en la informacion proporcionada. Como referencia de categoria, se compara con el modelo base sin compresion:

| Aspecto | Photon-Unofficial-Inkling-2-Mini | Inkling-2-Mini (base, sin sidecar) | ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF |
|---|---|---|---|
| Naturaleza | Sidecar de compresion KV | Modelo de lenguaje (26B, MoE) | Cuantizaciones GGUF del base |
| Parametros | 22.161.285 (sidecar) | no disponible en detalle | no disponible |
| Contexto | Hasta 100M (reportado) | no disponible | no disponible |
| VRAM en 64K | 8,90-11,50 GB | >24 GB (baseline denso) | no disponible |
| Licencia | apache-2.0 | no disponible | no disponible |
| Disponibilidad | Hugging Face, 251 descargas | Hugging Face | Hugging Face |

## Limitaciones y advertencias

- Proyecto no oficial: el autor lo etiqueta explicitamente como "Unofficial"; no cuenta con el respaldo de thinkingmachines ni de ISTA-DASLab.
- Cifras no auditadas: todos los numeros de rendimiento y VRAM proceden de la model card del autor y no de una evaluacion independiente; deben tratarse con cautela.
- Dependencia del modelo base: el sidecar no funciona de forma autonoma; requiere cargar Inkling-2-Mini o una de sus cuantizaciones GGUF.
- Soporte limitado de idiomas: solo ingles y japones declarados, lo que restringe su uso en castellano u otros idiomas.
- Ecosistema de despliegue restringido: el motor es propio (Triton) y no se documenta integracion con vLLM, llama.cpp, Ollama o TGI, lo que complica su adopcion en produccion.
- Riesgo de alucinacion: heredado del modelo base; la compresion de cache KV con cuantizacion sub-bit puede introducir degradacion adicional en contextos muy largos (el autor reporta errores de 6,1e-5 en Turbo2-MSE, pero no se evalua su impacto en calidad).
- Madurez: repositorio con 251 descargas y 0 likes, actualizado en diciembre de 2026, con multiples versiones (v3, v4, v5, v5.5) en poco tiempo, lo que sugiere inestabilidad.
- Licencia apache-2.0 en el sidecar, pero conviene verificar la licencia del modelo base antes de uso comercial.
- Complejidad operativa alta: requiere configurar cuantizacion de cache, decodificacion especulativa y motor Triton, con multiples puntos de fallo.

## Enlaces

- Hugging Face: https://huggingface.co/Tdamre/Photon-Unofficial-Inkling-2-Mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizaciones GGUF del base: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Repositorio de codigo: https://github.com/adybag14-cyber/Photon-unofficial
- Paper (v3 Apogee Edition): paper/PHOTON_Unofficial_Paper.md y paper/PHOTON_Unofficial_Paper.tex (dentro del repositorio de GitHub)
