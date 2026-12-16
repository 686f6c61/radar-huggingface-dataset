# WonseokJayJung/ZERA-35B-GGUF

## Resumen

ZERA v2 · 35B es una distribucion en formato GGUF de un modelo multimodal (image-text-to-text) derivado del checkpoint base Qwen/Qwen4-35B-A3B, publicado por el autor WonseokJayJung bajo la marca OPCT OS × ELDO Browser · Guardian AI. El modelo se presenta como una variante afinada y empaquetada para automatizacion de navegador y flujos de agentes, con soporte declarado de tool calling, vision y decodificacion especulativa mediante MTP (multi-token prediction).

El repositorio distribuye un cuantizado principal `ZERA-35B-v2-UD-Q4_K_M.gguf` con MTP integrado, un adaptador LoRA `ZERA-35B-ELDO-LoRA.gguf` (etiquetado `qwen4exp`, alpha 22.4) y un proyector de vision `mmproj-ZERA-35B-BF16.gguf`. La ejecucion prevista es via `llama-server` con `--spec-type draft-mtp`, `-ngl 99`, contexto de 32768 tokens y `--jinja`, orientada a Apple Silicon y llama.cpp.

El modelo es relevante para evaluar pipelines de agentes con vision y tool calling en local, pero debe tratarse con cautela: la licencia es no comercial (zera-non-commercial-1.0), los idiomas declarados son coreano e ingles (sin castellano), y las metricas publicadas provienen de un benchmark propio del autor (10 tareas, 3.87 s y 88.4 tok/s) sin comparacion con suites estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen/Qwen4-35B-A3B (MoE, segun la nomenclatura A3B del base); detalles internos no disponibles |
| Parametros totales | 35B (segun el nombre del modelo y el base A3B; recuento no verificado) |
| Parametros activos | 3B (inferido de la nomenclatura A3B del modelo base; no verificado) |
| Longitud de contexto | 32768 tokens (valor usado en el comando de ejemplo de la model card) |
| Tipos de cuantizacion | GGUF UD-Q4_K_M (cuantizado principal); proyector de vision en BF16 |
| Idiomas soportados | ko, en |
| Licencia | zera-non-commercial-1.0 (licencia "other", no comercial) |
| Formato de pesos | GGUF (llama.cpp), con LoRA GGUF y mmproj GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un modelo base de tipo mixture-of-experts con aproximadamente 35B parametros totales y unos 3B activos segun la convencion de nomenclatura A3B. Sobre ese base, el autor aplica un adaptador LoRA denominado `ZERA-35B-ELDO-LoRA.gguf` (configuracion `qwen4exp`, alpha 22.4) orientado a tareas de automatizacion de navegador y agentes, y anade un proyector de vision `mmproj-ZERA-35B-BF16.gguf` para habilitar entrada de imagen.

La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La innovacion tecnica destacada es el soporte de MTP (multi-token prediction) integrado en el cuantizado Q4_K_M, usado como mecanismo de decodificacion especulativa (`--spec-type draft-mtp --spec-draft-n-max 2`) para acelerar la generacion. Tambien se menciona compatibilidad con Apple Silicon y llama.cpp, y un Modelfile incluido en el repositorio para despliegue con Ollama.

## Capacidades

- Generacion de texto y razonamiento conversacional en coreano e ingles.
- Entrada multimodal image-text-to-text mediante el proyector de vision BF16.
- Tool calling y function calling, segun las etiquetas y la orientacion del modelo a agentes.
- Automatizacion de navegador y flujos multi-paso (ELDO Browser, OPCT OS), con un adaptador LoRA especifico.
- Decodificacion especulativa con MTP para reducir latencia.
- Ejecucion local en llama.cpp y Apple Silicon.
- Capacidades de "Guardian AI" declaradas por el autor, sin detalle tecnico publicado.
- No se documentan capacidades de audio, thinking mode explicito ni otros modos especiales.

## Casos de uso

- Automatizacion de navegador: el modelo, junto con el LoRA ELDO, puede gestionar tareas multi-paso de navegacion web (rellenar formularios, extraer datos, ejecutar acciones) en un contexto de 32768 tokens, adecuado para mantener el estado de la sesion.
- Agentes con tool calling en local: integrable en pipelines de agentes que invocan funciones externas, aprovechando el soporte declarado de function calling y la ejecucion via `llama-server` con plantilla Jinja.
- Asistente multimodal de escritorio: el proyector de vision permite analizar capturas de pantalla o imagenes junto con texto, util para asistencia sobre interfaces graficas.
- Procesamiento de documentos con imagen en ingles y coreano: extraccion y resumen de contenido visual y textual en esos dos idiomas.
- Desarrollo y pruebas en Apple Silicon: el cuantizado Q4_K_M y el soporte de llama.cpp permiten prototipar agentes en equipos Mac con memoria unificada.
- Evaluacion de decodificacion especulativa: caso de estudio para medir el impacto de MTP en throughput y latencia frente a generacion autoregresiva estandar.
- Asistencia interna no comercial: prototipos de investigacion o uso personal, dado que la licencia prohibe el uso comercial.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---|---|
| Live 10-Task Bench (propio) | 10/10 (100%) | Benchmark del autor, 0 paradas falsas, 100% batch |
| Tiempo de finalizacion | 3.87 s de media | Con `draft-mtp` |
| Throughput | 88.4 tok/s | Con `draft-mtp` |
| MMLU / HumanEval / GSM8K | No disponible | No se han publicado resultados en la informacion disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las cifras de la tabla corresponden exclusivamente al benchmark propio del autor y no son comparables con suites publicas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El cuantizado principal es UD-Q4_K_M de un modelo de 35B parametros; el tamano del repo es de 71.5 GB, que incluye cuantizado, LoRA, proyector y ficheros auxiliares.
- GPU recomendadas: no especificadas por el autor. El comando de ejemplo usa `-ngl 99` (descarga completa de capas a GPU), lo que requiere memoria suficiente para el cuantizado completo.
- Consumer GPU: no confirmado. Un Q4_K_M de 35B suele exceder la VRAM de GPUs consumer de 24 GB; el autor enfatiza Apple Silicon con memoria unificada.
- Opciones de despliegue: `llama-server` (llama.cpp) con `--lora`, `--mmproj`, `--spec-type draft-mtp`, `-c 32768` y `--jinja`; Modelfile incluido para Ollama.
- Latencia y throughput: 3.87 s de media y 88.4 tok/s segun el benchmark propio con `draft-mtp`; no hay mediciones independientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ZERA-35B-GGUF | 35B (3B activos, no verificado) | 32768 | zera-non-commercial-1.0 | GGUF en HF | Vision, tool calling, MTP, LoRA ELDO |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos, no verificado) | No disponible | No disponible | HF | Modelo base del que deriva ZERA |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

La unica comparacion directa posible es con el modelo base Qwen/Qwen4-35B-A3B, del que ZERA hereda arquitectura y parametros; no se dispone de datos de rendimiento del base en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Licencia no comercial (zera-non-commercial-1.0): prohibido el uso comercial sin autorizacion; revisar LICENSE y NOTICE antes de cualquier despliegue productivo.
- Idiomas limitados a coreano e ingles; no se declara soporte de castellano, lo que limita su uso en entornos hispanohablantes.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones independientes de fidelidad ni de tasas de error.
- Las metricas publicadas (10/10, 3.87 s, 88.4 tok/s) provienen de un benchmark propio del autor y no estan verificadas externamente.
- El recuento de parametros no esta verificado; el tamano de pesos y la VRAM no deben inferirse del nombre del modelo.
- Dependencia de llama.cpp y de la plantilla Jinja; el soporte de MTP y del LoRA puede variar segun la version del runtime.
- El adaptador LoRA ELDO esta orientado a automatizacion de navegador; su comportamiento fuera de ese dominio no esta documentado.
- No se documentan sesgos conocidos, pero al derivar de un modelo base multilingue limitado a ko/en, es previsible un sesgo hacia esos idiomas y culturas.
- El contexto de 32768 tokens es el valor del ejemplo de despliegue; no se confirma si es el maximo nativo del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WonseokJayJung/ZERA-35B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo relacionado (Connect-C1): https://huggingface.co/WonseokJayJung/Connect-C1-0.8B-v0.1-GGUF
- Modelo relacionado (ZERA-Vision v1): https://huggingface.co/WonseokJayJung/ZERA-Vision-LoRA
- Sitio del autor: https://www.ezerai.xyz
- Ficheros incluidos en el repo: SHA256SUMS.txt, Modelfile, LICENSE, NOTICE (referenciados en la model card)
