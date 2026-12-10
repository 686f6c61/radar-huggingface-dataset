# SkyIsNotGreen/Facet-Qwen4-35B-A4B

## Resumen

Facet-Qwen4-35B-A4B es una cuantizacion GGUF del modelo Qwen4-35B-A3B-FP8 de Alibaba Qwen, publicada por el usuario independiente SkyIsNotGreen bajo licencia Apache 2.0. Se trata de un MoE (mixture of experts) de 35.896 millones de parametros totales que, en esta configuracion, activa 12 expertos por token (unos 4B de parametros activos, de ahi la denominacion A4B) en lugar de los 8 del modelo base (A3B). El paquete incluye el cuerpo cuantizado, la tabla PLE de n-gramas como shard separado, la cabeza MTP oficial y el tower de vision completo en F16.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de cuantizacion por grupos con importancia (IQ2/IQ3) aplicada a expertos de un MoE, y por otro introduce requisitos de runtime no estandar. La tabla PLE usa un tipo de tensor propio (`Q4_0_G128`, tipo 147) y un flag `--ple` que solo existen en el fork Loom de llama.cpp (v1.0.1), optimizado para RDNA3 (gfx1100). El llama.cpp oficial no puede cargar estos ficheros.

El modelo esta pensado para despliegue local en una unica GPU de consumo de gama alta, con un tamano de paquete de 24,31 GB (punto small) o 26,46 GB (punto quality), incluyendo tabla y proyector. Soporta texto, vision y tool calling, con idiomas declarados ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4), con cabeza MTP y tabla PLE de n-gramas |
| Parametros totales | 35.896.231.808 |
| Parametros activos | ~4B (12 expertos por token; +0,503B respecto al top-8 del base) |
| Longitud de contexto | 16.384 tokens (configuracion documentada en la model card) |
| Tipos de cuantizacion | IQ2_XS, IQ2_S, IQ3_XXS (expertos por grupos), Q6_K (cuerpo), Q8 (MTP small), F16 (MTP quality y vision tower), Q4_0_G128 (tabla PLE) |
| Idiomas soportados | Ingles, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas de mezcla de expertos (MoE) dispersas. Facet no reentrena ni aplica correcciones aprendidas: es una cuantizacion post-entrenamiento del checkpoint FP8 oficial. La innovacion tecnica esta en el esquema de cuantizacion: los expertos se cuantizan por grupos con criterio de importancia (IQ2_XS, IQ2_S, IQ3_XXS segun el fichero), mientras que el cuerpo se mantiene en Q6_K para preservar calidad. La cabeza MTP (multi-token prediction) oficial se conserva, en Q8 para el punto small y en F16 para el quality, y se usa para decodificacion especulativa.

El paquete separa tres componentes que en el modelo original van integrados: la tabla PLE de n-gramas (10,56 GB, se carga desde host/SSD con `--ple`), el proyector de vision (0,90 GB, tower de 27 bloques en F16, se carga con `--mmproj`) y el cuerpo principal. Esta separacion permite mantener el cuerpo pequeno en VRAM y la tabla en almacenamiento, a costa de requerir un runtime especifico. No se documentan en la informacion disponible el numero de tokens de entrenamiento del base ni la composicion del dataset original.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Razonamiento matematico: resultados reportados en AIME-30 (20/30 en el punto quality, 19/30 en el small).
- Generacion de codigo: la model card menciona evaluacion de velocidad en tareas de codigo con MTP `n=3`.
- Vision multimodal: tower de 27 bloques en F16, con resultados en Vision150 (131/150).
- Tool calling / function calling: soportado via plantilla Jinja (`--jinja`), con salidas verificadas equivalentes a Loom v1.0.0.
- Decodificacion especulativa mediante cabeza MTP integrada en el fichero (`draft-mtp`).
- Capacidades multilingues limitadas a ingles y chino segun metadatos.
- Modo de razonamiento: no se detalla en la informacion disponible; la model card no menciona etiquetas think.

## Casos de uso

- Asistente conversacional local en estacion de trabajo con GPU de 20 GB: el paquete small (24,31 GB con tabla y proyector) permite mantener el cuerpo en VRAM y la tabla PLE en SSD, gestionando conversaciones multi-turno de hasta 16k tokens sin depender de la nube.
- Analisis de documentos e imagenes: con el proyector F16 cargado via `--mmproj`, el modelo procesa prompts con imagen (se reportan 666,1 tok/s de prefill en un prompt de 368 tokens) para tareas de descripcion, extraccion o respuesta sobre capturas y diagramas.
- Automatizacion de agentes con tool calling: la plantilla Jinja y el soporte de function calling permiten integrar el modelo en pipelines de agentes que encadenan llamadas a APIs, con la ventaja de que todo el procesamiento ocurre en local.
- Razonamiento matematico asistido: los resultados en AIME-30 (20/30) lo hacen util para tutoria o verificacion de problemas de competicion en entornos educativos, siempre con supervision humana.
- Generacion de codigo en flujos de desarrollo: el modelo puede integrarse en editores o scripts de CI para sugerencias y revisiones, aprovechando la decodificacion especulativa MTP n=2 (114,7 tok/s en RX 7900 XT) para reducir latencia interactiva.
- Prototipado de investigacion en cuantizacion: al ser una publicacion abierta con logs de evaluacion y hashes, sirve como referencia reproducible para estudiar el impacto de IQ2/IQ3 por grupos en calidad (PPL 8,69 frente a 8,44 del base) y velocidad.
- Despliegue en hardware AMD RDNA3: es uno de los pocos paquetes verificados en gfx1100 (RX 7900 XT), util para equipos que trabajan exclusivamente con ROCm.

## Benchmarks y rendimiento

Resultados reportados en la model card (RX 7900 XT, 20 GB, gfx1100, contexto 16k, `-np 1 -ngl 99 -fa on`, 512 tokens generados, temperatura 0):

| Metrica | Small (IQ2_XS/IQ2_S) | Quality (IQ2_S/IQ3_XXS) |
|---|---:|---:|
| Tamano del cuerpo | 12,85 GB | 15,00 GB |
| Tamano del paquete | 24,31 GB | 26,46 GB |
| PPL 200x512 | 8,6939 | 8,4371 |
| HS1000 | 80,7% | 81,3% |
| AIME-30 | 19/30 | 20/30 |
| Vision150 | no disponible | 131/150 |

Rendimiento de decodificacion (Loom, RX 7900 XT, cuerpo small + tabla):

| Motor | MTP | Decode tok/s | Aceptacion de draft |
|---|---|---:|---:|
| Loom v1.0.0 | off | 61,2 | — |
| Loom v1.0.0 | draft-mtp n=2 | 76,7 | 0,507 |
| Loom v1.0.1 | off | 78,4 | — |
| Loom v1.0.1 | draft-mtp n=2 | 114,7 | 0,556 |

Vision (prompt de imagen de 368 tokens): prefill 526,5 a 666,1 tok/s y decode 58,2 a 76,5 tok/s entre v1.0.0 y v1.0.1. El modo adaptativo de MTP midio 107,0 tok/s con menor aceptacion. No se publican resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el cuerpo small ocupa 12,85 GB y el quality 15,00 GB; sumando proyector (0,90 GB) y margen de contexto, se recomienda al menos 16-20 GB de VRAM. La tabla PLE (10,56 GB) se mantiene en host/SSD y no consume VRAM.
- GPU verificada: AMD Radeon RX 7900 XT (20 GB, gfx1100) con ROCm en Linux. Otras plataformas requieren compilar desde el tag `loom-v1.0.1`.
- GPU recomendadas: RX 7900 XT/XTX para el camino verificado; en NVIDIA se puede compilar el fork, pero no hay verificacion documentada. El motor usa una GPU por defecto; un segundo `--device` esta contemplado pero no detallado en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas de 20 GB o mas con el punto small; el quality exige mas margen.
- Despliegue: exclusivamente Loom v1.0.1 (fork de llama.cpp), con `llama-server`, flags `--ple`, `--mmproj`, `--spec-type draft-mtp` y `--override-kv qwen4exp.expert_used_count=int:8` para el punto de velocidad A3B. vLLM, TGI, Ollama y llama.cpp oficial no soportan el tipo de tensor de la tabla.
- Latencia y throughput: 78,4 tok/s sin MTP y 114,7 tok/s con MTP n=2 en RX 7900 XT; prefill de vision 666,1 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Facet-Qwen4-35B-A4B (small) | 35,9B | ~4B | 16k | Apache 2.0 | GGUF (Loom) | IQ2/IQ3 por grupos, requiere runtime propio |
| Qwen4-35B-A3B-FP8 (base) | 35,9B | ~3B | no disponible | Apache 2.0 | safetensors FP8 | Referencia oficial; sin cuantizar para consumo |
| Scion (familia del mismo autor) | 35,9B | ~4B | 16k | Apache 2.0 | GGUF (Loom v1.0.0) | Expertos ternarios con correcciones; runtime distinto |

No se dispone de datos de benchmarks comparativos con otras familias (Llama, Mistral, DeepSeek) en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de runtime: el modelo no carga en llama.cpp oficial, Ollama, vLLM ni TGI; el tipo de tensor 147 y el flag `--ple` son exclusivos de Loom v1.0.1. Scion y Facet usan versiones distintas del fork.
- Idiomas: solo ingles y chino declarados; el rendimiento en castellano no esta evaluado y probablemente sea inferior.
- Cuantizacion agresiva: IQ2_XS/IQ2_S en expertos implica perdida medible de calidad (PPL 8,69 frente a 8,44 del quality y presumiblemente menor que el base FP8); no recomendado para tareas que exijan precision alta sin validacion.
- Alucinacion: no se documentan evaluaciones de factualidad ni tasas de alucinacion; como todo modelo generativo, requiere verificacion en produccion.
- Sesgos: no se publica analisis de sesgos del modelo base ni de la cuantizacion.
- Licencia: Apache 2.0 permite uso comercial, pero el runtime Loom y sus condiciones deben revisarse por separado; la model card no detalla la licencia del fork.
- Hardware: verificado solo en gfx1100 (RX 7900 XT); en otras GPUs el rendimiento y la estabilidad no estan garantizados.
- Madurez: 0 descargas y 0 likes en el momento de la consulta, publicacion de un autor independiente sin validacion de la comunidad; tratar los resultados como preliminares.
- Vision: el punto small no reporta resultado en Vision150; solo el quality tiene metrica publicada.

## Enlaces

- Hugging Face: https://huggingface.co/SkyIsNotGreen/Facet-Qwen4-35B-A4B
- Discusiones: https://huggingface.co/SkyIsNotGreen/Facet-Qwen4-35B-A4B/discussions
- GitHub del metodo y resultados: https://github.com/sky-is-green/Facet
- Runtime Loom v1.0.1: https://github.com/sky-is-green/loom-llama.cpp/releases/tag/loom-v1.0.1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
