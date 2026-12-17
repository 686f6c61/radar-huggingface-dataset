# Xylolabs/flint-v1.1-Tenstorrent-Tensix

## Resumen

Flint v1.1 es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Recursive, disenado especificamente para agentes de programacion. Cuenta con 39.800 millones de parametros totales y aproximadamente 2.500 millones activos por token, lo que permite un rendimiento de inferencia propio de un modelo mucho mas pequeno. Su arquitectura es un Transformer decoder-only con 49 capas (2 densas y 47 MoE), atencion hibrida con 35 capas de ventana deslizante de 513 tokens y 14 capas de atencion completa, y una ventana de contexto documentada de 262.144 tokens.

La variante publicada en este repositorio, `Xylolabs/flint-v1.1-Tenstorrent-Tensix`, es una cuantizacion especifica para el hardware Tensix de Tenstorrent. Los pesos de atencion, MLP y expertos enrutados/compartidos se almacenan en formato block-floating-point `bfloat4_b` mediante GPTQ, mientras que el resto de tensores permanecen en bf16. El paquete empaquetado ocupa 23,330 GB y presenta una divergencia media de KL de 0,809 frente al modelo BF16 de referencia sobre 16.320 posiciones de texto en ingles y coreano.

Es relevante ahora porque demuestra la viabilidad de cuantizacion agresiva a 4 bits especifica para aceleradores de IA no convencionales (Tenstorrent Blackhole/Wormhole), manteniendo una degradacion controlada de calidad y con licencia Apache 2.0, lo que facilita su adopcion tanto en investigacion como en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only MoE (2 capas densas + 47 capas MoE) |
| Parametros totales | 39,8B (modelo base); repo cuantizado de 23,330 GB empaquetado |
| Parametros activos | Aproximadamente 2,5B por token (incluyendo la cabeza de salida) |
| Longitud de contexto | 262.144 tokens (prompt + salida generada) |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`, GPTQ) en atencion, MLP y expertos enrutados/compartidos; bf16 en el resto de tensores |
| Idiomas soportados | No disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en `bfp4-packed/` (formato Tensix BFP4) |

## Arquitectura y entrenamiento

Flint v1.1 emplea un Transformer decoder-only con mezcla de expertos: 49 capas en total, de las cuales las dos primeras son densas y las 47 restantes son MoE. Cada capa MoE contiene 256 expertos enrutados, de los que se seleccionan 6 por token, mas un experto compartido siempre activo. La atencion combina 35 capas de ventana deslizante de 513 tokens (token actual mas 512 precedentes) con 14 capas de atencion completa; las capas de ventana usan RoPE, mientras que las de atencion completa no aplican codificacion posicional. El modelo tiene 32 cabezas de consulta y 4 cabezas clave/valor con dimension de cabeza 128, normalizacion QK RMSNorm por cabeza y sumideros de atencion aprendidos por cabeza. El vocabulario es de 150.144 tokens.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La variante Tensix aplica cuantizacion GPTQ a formato block-floating-point `bfloat4_b` sobre los tensores de atencion, MLP y expertos, dejando el resto en bf16; el proceso de empaquetado usa TT-NN 0.81.1 y se distribuye con scripts de verificacion (`verify_grid.py`) y empaquetado (`pack_tensix.py`) bajo Apache 2.0. La cuantizacion muestra robustez: segun la model card, la cuantizacion NVFP4 simulada en BF16 reduce la tasa de resolucion en 1,2 puntos (92,0% a 90,8%) frente a 3,4 puntos en la version anterior Flint.

## Capacidades

- Generacion de texto en ingles y coreano (segun la evaluacion KL reportada).
- Razonamiento y modo de pensamiento (la model card menciona soporte de reasoning).
- Uso de herramientas multi-turno (tool calling / function calling) con generalizacion entre distintos harnesses de agentes de programacion.
- Agentes de programacion: investigacion de codigo base, correccion de bugs, implementacion de funcionalidades y escritura de tests.
- Razonamiento multi-paso para tareas agenticas.
- Capacidad de ejecucion en hardware Tenstorrent Tensix mediante TT-NN y tt-forge.
- No se mencionan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Agentes de programacion autonomos: el modelo esta disenado para investigar codigos base, corregir bugs e implementar funcionalidades; su contexto de 262.144 tokens permite cargar repositorios completos y mantener el estado de la tarea a lo largo de multiples pasos.
- Integracion en harnesses de agentes (Pi, Mini-SWE-Agent, Claude Code, Cline, Codex): la model card reporta tasas de resolucion del 91,0% al 93,5% con errores de llamada a herramienta inferiores al 0,4%, lo que lo hace adecuado para pipelines de CI/CD con ejecucion de herramientas.
- Generacion y ejecucion de tests automatizados: con 96,2% en IFEval y buen rendimiento en SWE-bench Verified (76,6%), puede generar tests y parches verificables en flujos de integracion continua.
- Despliegue en aceleradores Tenstorrent: la variante BFP4 empaquetada permite ejecutar el modelo en hardware Blackhole/Wormhole con 23,3 GB de pesos, util en entornos con requisitos de eficiencia energetica o sin GPUs NVIDIA.
- Busqueda y recuperacion agentica: con 66,6% en WideSearch, puede usarse en agentes que combinan recuperacion web y sintesis de respuestas.
- Servicio de inferencia de bajo coste por token: al activar solo unos 2,5B de parametros por token, es adecuado para servir cargas concurrentes en produccion con latencia reducida en comparacion con modelos densos de tamano similar.
- Evaluacion y prototipado de cuantizacion: los scripts de verificacion y empaquetado permiten a investigadores reproducir y validar el proceso de cuantizacion BFP4 sobre el checkpoint BF16.

## Benchmarks y rendimiento

Resultados reportados en la model card del modelo base (temperatura 1,0, top-p 0,95, top-k 20; pass@1 medio sobre 5 intentos salvo indicacion):

| Benchmark | Resultado |
|---|---|
| Terminal-Bench 2.1 (Terminus 2) | 64,5% |
| SWE-bench Pro v2 | 91,5% |
| SWE-bench Verified (mini-swe-agent) | 76,6% |
| MCP-Atlas (filtrado, pass@0.75, subconjunto 407/500) | 66,8% |
| WideSearch (Item F1) | 66,6% |
| IFEval | 96,2% |
| Tasa de resolucion en 6 harnesses de programacion (200 tareas cada uno) | 91,0%–93,5% |
| Errores de llamada a herramienta no ejecutables | <= 0,4% |
| Degradacion por cuantizacion NVFP4 simulada (media en 6 harnesses) | -1,2 puntos (92,0% -> 90,8%) |

Para la variante Tensix BFP4, la model card reporta una divergencia media de KL de 0,809 frente a BF16 sobre 16.320 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con un limite de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas en la informacion disponible para la variante cuantizada Tensix.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete BFP4 empaquetado ocupa 23,330 GB, por lo que se necesita al menos ~24 GB de memoria en el acelerador para cargar los pesos, mas memoria adicional para el contexto KV (que crece con los 262.144 tokens de contexto).
- GPU/aceleradores recomendados: hardware Tenstorrent Tensix (Blackhole y Wormhole, segun las marcas registradas mencionadas en la model card), con TT-NN 0.81.1 y ttsim para el empaquetado. Para el checkpoint BF16 base se recomienda hardware con al menos ~80 GB (A100/H100) o cuantizaciones separadas para NVIDIA y Apple Silicon que la model card indica que se preparan por separado.
- Cabe en GPU de consumo: no disponible para la variante Tensix (requiere hardware Tenstorrent). Para el modelo base BF16 no cabe en GPUs de consumo; las variantes cuantizadas para NVIDIA y Apple Silicon se distribuyen aparte.
- Opciones de despliegue: TT-NN (0.81.1), tt-forge, y el kit de servicio SGLang incluido en el repositorio del modelo base. Transformers 5.22.2 o superior para el quickstart.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Flint v1.1 (Recursive) | 39,8B / ~2,5B | 262.144 tokens | Apache 2.0 | Enfoque en agentes de programacion; 91,5% SWE-bench Pro v2 |
| Flint (version anterior) | No disponible | No disponible | No disponible | Referencia de la model card: 81,6% -> 78,2% con NVFP4, frente a 92,0% -> 90,8% en v1.1 |
| Alternativas MoE de ~40B | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion suficiente en la fuente para comparar con modelos concretos de terceros; la unica comparacion directa disponible es con la version anterior Flint.

## Limitaciones y advertencias

- La evaluacion de la cuantizacion BFP4 solo cubre texto en ingles y coreano (16.320 posiciones); el comportamiento en otros idiomas no esta verificado.
- La divergencia KL de 0,809 frente a BF16 implica una degradacion medible de la distribucion de salida, aunque dentro del limite de 1,5 veces la referencia Q4_K_M.
- La variante Tensix requiere hardware Tenstorrent y las herramientas TT-NN/ttsim; no es directamente ejecutable en GPUs convencionales sin el proceso de empaquetado o una variante alternativa.
- La model card no detalla datos de entrenamiento, sesgos conocidos ni riesgos de alucinacion; se recomienda evaluacion propia antes de uso en produccion.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero los cambios respecto al modelo base se documentan en `NOTICE`, que debe revisarse.
- No se han publicado resultados de benchmarks de tareas para la variante cuantizada Tensix; los datos de rendimiento corresponden al modelo base BF16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/flint-v1.1-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Organizacion Recursive en Hugging Face: https://huggingface.co/RecursiveSI
- Repositorio de cuantizacion Tensix BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Motor local de Recursive: https://github.com/recursive-oss/rec
- Documentacion de Recursive: https://docs.recursive.com/getting-started
