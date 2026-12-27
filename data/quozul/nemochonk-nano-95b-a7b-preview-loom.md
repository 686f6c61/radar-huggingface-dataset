# Quozul/NemoChonk-Nano-95B-A7B-Preview-loom

## Resumen
NemoChonk-Nano-95B-A7B-Preview-loom es una distribucion optimizada del modelo NemoChonk-Nano-95B-A7B-Preview de Mistral AI, empaquetada por Quozul para el runtime AMD Loom (loom-serve) sobre hardware Strix Halo. El paquete consta de programas `.loom` y un `model.json` que permiten ejecutar localmente una arquitectura MoE de 95B de parametros totales con 7B activos, derivada de los pesos GGUF `UD-Q4_K_XL` publicados por Unsloth.

La relevancia de esta ficha radica en su enfoque en las optimizaciones de inferencia: cuantizacion Q4R con repacking en tiempo de carga, decodificacion especulativa adaptativa basada en MTP con profundidad de borrador 7, contexto nativo de 1.048.576 tokens y hasta cuatro filas concurrentes. El autor reporta 87,14 tok/s en decodificacion de flujo unico, 140,81 tok/s agregados con 4 flujos y 2.964 tok/s en prefill para 32K sobre AMD Strix Halo.

El modelo soporta entrada de imagen y texto, vision Pixtral, llamadas a herramientas y niveles de esfuerzo de razonamiento (`low`, `high`, `max`). Requiere la version `hrx-loom 0.3.1.dev0` o posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible como especificacion formal; se describe como MoE con soporte de vision Pixtral y MTP para decodificacion especulativa |
| Parametros totales | 95B (denominacion del modelo: NemoChonk-Nano-95B-A7B-Preview) |
| Parametros activos | 7B (denominacion A7B del modelo) |
| Longitud de contexto | 1.048.576 tokens (1M) nativos |
| Tipos de cuantizacion | Q4R (repacking Q8_0 a Q4R en carga); pesos fuente `UD-Q4_K_XL`, MTP en `Q8_0`, `mmproj` en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (pesos fuente) y `.loom` (programas + `model.json`) para AMD Loom |

## Arquitectura y entrenamiento
La informacion disponible no detalla el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO o proceso de ajuste). La arquitectura subyacente se presenta como un Mixture of Experts (MoE) de 95B de parametros totales y 7B activos, con soporte de vision a traves de un codificador Pixtral y Multi-Token Prediction (MTP) integrado como mecanismo de decodificacion especulativa.

Las optimizaciones especificas del paquete Loom incluyen: repacking en tiempo de carga de `Q8_0` a `Q4R` para reducir el consumo de memoria; decodificacion especulativa adaptativa con profundidad de borrador 7; prompt-lookup speculation; una criba de `lm_head` con Q4_G32 y Cauchy-Schwarz; prefill Panel-A K=64; empaquetado de escalas de expertos en delta de 2 bits con UE8M0 (T6); arbol especulativo dinamico para 4 filas (T2); routing por lotes con `C=8`; y un escaner JSON de tool-call conawareness de comillas y escape (`@nc_scan_json_obj`). Tambien se referencia una idea de skipping de expertos en rutas ReLU^2 (ProSparse `arXiv:2402.13516`, Catanzaro et al. `arXiv:1401.7662`).

## Capacidades
- Generacion de texto y razonamiento con niveles configurables de esfuerzo (`low`, `high`, `max`).
- Entrada multimodal imagen-texto: pipeline `image-text-to-text` con vision Pixtral.
- Llamadas a herramientas (tool calling) con un escaner JSON dedicado para tool-calls.
- Compatibilidad de historial de herramientas: los resultados deben seguir el orden de call-ID del asistente, con resultados sin emparejar al final; no se reordena historial no canonico.
- Decodificacion especulativa adaptativa con MTP (profundidad de borrador 7).
- Contexto largo nativo de 1.048.576 tokens.
- Concurrencia de hasta 4 filas simultaneas en el preset `chat`.
- Capacidad multilingue: no disponible en la informacion proporcionada.

## Casos de uso
- Razonamiento sobre documentos largos: el contexto nativo de 1.048.576 tokens permite procesar libros, expedientes o bases de codigo extensas en una sola ventana sin estrategias de chunking complejas.
- Asistentes multimodales en local: tiene soporte de vision y entrada imagen-texto, lo que habilita transcripcion y Q&A sobre capturas o diagramas en equipos Strix Halo con GPU integrada.
- Agentes de codigo con herramientas: el tool calling y el escaner JSON permiten integrar el modelo como backend de agentes que invocan APIs o ejecutan funciones, con la restriccion de orden canonico de call-ID.
- Atencion al cliente multisesion: hasta cuatro filas concurrentes permiten atender varias conversaciones en paralelo con un unico servidor `loom-serve`.
- Inferencia en hardware sin GPU discreta: al ejecutarse sobre AMD Strix Halo con `hrx-loom`, es adecuado para entornos donde no hay A100/H100 y se busca un MoE grande con 7B activos.
- Evaluacion y desarrollo de decodificacion especulativa: el paquete incluye MTP con profundidad 7 y prompt-lookup speculation, siendo util como banco de pruebas de tecnicas de speculation y routing por lotes.
- Despliegue con prefill rapido para contextos moderados: 2.964 tok/s en prefill de 32K segun el autor, adecuado para servidores de chat con prompts largos recurrentes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento son los publicados por el autor para AMD Strix Halo:

| Metrica | Valor |
|---|---|
| Decodificacion, 1 flujo | hasta 87,14 tok/s |
| Decodificacion, 4 flujos (agregado) | hasta 140,81 tok/s |
| Prefill 32K | 2.964 tok/s |
| Preset `chat`: contexto | 1.048.576 tokens |
| Preset `chat`: filas concurrentes | 4 |
| Preset `chat`: prefill cap | 5.632 |
| Preset `chat`: draft depth | 7 |

## Requisitos de hardware
- Entorno objetivo: AMD Strix Halo (GPU integrada con memoria unificada) ejecutando `hrx-loom 0.3.1.dev0` o posterior.
- VRAM estimada: no disponible de forma explicita; el autor indica que el repacking `Q8_0 -> Q4R` en carga reduce el uso de memoria. Los pesos fuente son `UD-Q4_K_XL` y el MTP `Q8_0`, con `mmproj` BF16.
- GPU recomendadas: Strix Halo segun el paquete; no se indica compatibilidad con A100, H100 ni RTX 4090.
- GPU de consumo: no aplica en el sentido clasico; el despliegue es sobre iGPU/unified memory.
- Opciones de despliegue: `loom-serve` con `loom-fetch` (comandos en la model card); el formato `.loom` no es compatible con vLLM, llama.cpp, Ollama o TGI segun la documentacion disponible.
- Latencia y throughput: ver tabla de benchmarks (hasta 87,14 tok/s en 1 flujo, 140,81 tok/s agregados en 4 flujos, 2.964 tok/s en prefill 32K).
- Preset unico: `chat` (default) con dos epocas de continuacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Quozul/NemoChonk-Nano-95B-A7B-Preview-loom | 95B totales / 7B activos | 1.048.576 | `.loom` (AMD Loom) | MIT | Optimizado para Strix Halo; MTP draft depth 7; 4 filas |
| loom-fun/NemoChonk-Nano-95B-A7B-Preview-loom | 95B / 7B activos | no disponible | `.loom` | no disponible | Paquete upstream del que deriva este; base de programas y presets |
| unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF | 95B / 7B activos | no disponible | GGUF (`UD-Q4_K_XL`) | no disponible | Pesos fuente GGUF; MTP `Q8_0` y `mmproj-BF16` |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B activos | no disponible | no disponible | no disponible | Modelo base original |

## Limitaciones y advertencias
- Restriccion de compatibilidad de tool-calls: los resultados de herramientas deben seguir el orden de call-ID del asistente y los no emparejados ir al final; no se soporta reordenar historial no canonico.
- Runtime especifico: requiere `hrx-loom 0.3.1.dev0` o posterior y no es desplegable en vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Hardware objetivo limitado: las optimizaciones y metricas estan orientadas a AMD Strix Halo; no hay datos de rendimiento en GPUs discretas.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no disponible; se trata de un modelo de lenguaje con generacion abierta.
- Idiomas soportados: no disponibles.
- Licencia MIT en el paquete Loom, pero la licencia del modelo base y de los pesos fuente no se especifica en la informacion proporcionada; verificar antes de uso comercial.
- Version Preview: el nombre indica caracter preliminar, por lo que pueden existir cambios o inestabilidad.
- Repositorio con 77 descargas y 0 likes; adopcion y soporte comunitario limitados.
- Tamano del repo reportado como 0.0 GB, lo que sugiere que los artefactos pueden no estar completos o se gestionan de forma externa.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Quozul/NemoChonk-Nano-95B-A7B-Preview-loom
- Modelo base (Mistral AI): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Pesos GGUF de Unsloth: https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Paquete Loom upstream: https://huggingface.co/loom-fun/NemoChonk-Nano-95B-A7B-Preview-loom
- AMD Loom (ROCm): https://github.com/ROCm/hrx-system
- crucible-strix-halo: https://github.com/jaedync/crucible-strix-halo
- gufochonk: https://github.com/boomskats/gufochonk
- Paper ProSparse: https://arxiv.org/abs/2402.13516
- Paper Catanzaro et al.: https://arxiv.org/abs/1401.7662
- GitHub Sponsors del autor: https://github.com/sponsors/Quozul
- Ko-fi del autor: https://ko-fi.com/Quozul
- Issues de ROCm/hrx-system: https://github.com/ROCm/hrx-system/issues/4099 , https://github.com/ROCm/hrx-system/issues/4101 , https://github.com/ROCm/hrx-system/issues/4116
