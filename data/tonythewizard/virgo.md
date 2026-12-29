# TonyTheWizard/Virgo

## Resumen
Virgo es una familia de modelos de lenguaje en formato GGUF publicada por TonyTheWizard el 22 de diciembre de 2026 y pensada para inferencia 100 % local en una unica GPU de consumo de 8 GB. La familia incluye cuatro variantes con nombre propio (Virgo 1 Ultra, Virgo Coder, Virgo 1 Pro y Virgo 1) que comparten un objetivo claro: ofrecer codigo, matematicas y conocimiento enciclopedico bilingue italiano-ingles sin depender de la nube. El repositorio acumula 4.115 descargas y 1 «like», y sus pesos suman 5.154.930.176 parametros segun los metadatos del Hub.

Los pilares tecnicos declarados por el autor son la cuantizacion con imatrix (`Q4_K_XL`, `IQ4_XS`, `Q5_K_M`), la expansion selectiva de capas FFN con conocimiento de Wikipedia en italiano e ingles, la decodificacion especulativa MTP con precision `Q8_0` y un router automatico de dos capas integrado en la plantilla Jinja de chat que conmuta entre modo rapido, razonamiento profundo y modos de programacion de sistemas. Todo el paquete es MIT, lo que permite uso comercial sin restricciones de atribucion mas alla de la licencia.

Su relevancia actual reside en la combinacion de tamano reducido (de 1,30 GiB a 6,35 GiB en disco segun la variante), rendimiento declarado competitivo en tareas de codigo y matemeticas de un solo disparo, y una velocidad de hasta 512 tok/s con decodificacion especulativa ngram, lo que lo hace viable en portatiles y estaciones de trabajo modestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas SSM (hibrído SSM/attention segun la nomenclatura del autor: `SSM F32`), decodificacion especulativa MTP y expansion FFN selectiva |
| Parametros totales | 5.154.930.176 (metadatos del Hub); el autor describe la variante Ultra como «flagship 9B» |
| Parametros activos | No disponible (no se declara arquitectura MoE) |
| Longitud de contexto | 8.192 tokens (valor recomendado en `num_ctx` y `-c` en los ejemplos de Ollama y llama.cpp) |
| Tipos de cuantizacion | `Q4_K_XL`, `Q5_K_M`, `IQ4_XS` con imatrix; componentes internos en `F32` (`SSM`) y `Q8_0` (`nextn.eh_proj`, MTP) |
| Idiomas soportados | Italiano (it) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama y LM Studio) |

## Arquitectura y entrenamiento
La familia Virgo se distribuye exclusivamente como ficheros GGUF cuantizados, no como pesos base en safetensors, por lo que no se publican detalles del entrenamiento previo (corpus, numero de tokens, composicion del dataset, fases de RLHF o DPO). El autor si documenta decisionoes de posprocesado y empaquetado: cuantizacion con matrices de importancia (imatrix) especificas para codigo en Virgo Coder, proteccion en `F32` de las capas SSM para evitar degradacion numerica, y cuantizacion en `Q8_0` de la proyeccion `nextn.eh_proj` empleada por la cabeza MTP de decodificacion especulativa.

Un elemento distintivo es la «expansion FFN de Wikipedia»: en Virgo 1 Ultra se anade una expansion dispersa de capas interiores, en Virgo 1 Pro se anaden 4.096 unidades y en Virgo 1 se expanden seis capas. Segun el autor, esto eleva el recuerdo factual sobre Wikipedia sin aumentar proporcionalmente el coste de inferencia. La plantilla Jinja de chat incorpora un router automatico de dos capas, con 0 MB de pesos adicionales, que decide entre respuesta directa sin razonamiento, identidad bilingue, programacion de sistemas C11/Linux y razonamiento profundo; tambien se exponen modos manuales con barra (`/fast`, `/deep`, `/c11`, `/check`, `/optimize`, `/break`, `/forge`, `/build`). No se han encontrado resultados de benchmarks en la informacion disponible sobre el proceso de entrenamiento ni sobre tecnicas como atencion lineal o ventana deslizante.

## Capacidades
- Generacion de texto conversacional en italiano e ingles, con identidad bilingue gestionada por el router de la plantilla de chat.
- Programacion y ejecucion de comandos de terminal: el autor reporta tareas de CLI multiturno evaluadas con Terminal-Bench 2.1 y 4.1.
- Generacion de codigo en C11 y programacion de sistemas Linux mediante modos dedicados (`/c11`, `/check`, `/optimize`).
- Razonamiento matematico de un solo disparo con modo «Math-Exec» (ejecucion de la expresion aritmetica generada).
- Razonamiento multi-paso y modos de «pensamiento profundo» conmutable via `/deep`; las etiquetas think se documentan en la model card como parte del enrutado.
- Recuerdo factual sobre Wikipedia en italiano e ingles gracias a la expansion FFN especifica.
- Decodificacion especulativa MTP (multi-token prediction) con precisión `Q8_0` y decodificacion especulativa ngram (`--spec-type ngram-simple`), descrita como sin perdida de calidad.
- Compatibilidad con endpoints OpenAI (`endpoints_compatible`), lo que facilita el uso con clientes existentes.
- No se declaran capacidades de vision, audio, tool calling estructurado ni function calling en la informacion disponible.

## Casos de uso
- Asistente de programacion local en el portatil: Virgo Coder (4,73 GiB) cabe en 8 GB de VRAM y con llama.cpp u Ollama permite autocompletar y refactorizar codigo sin enviar el codigo a la nube, algo critico en entornos con codigo propietario.
- Automatizacion de tareas de terminal: las puntuaciones declaradas en Terminal-Bench 2.1 (87,5 % en Virgo Coder) lo hacen adecuado para agentes que ejecutan comandos, interpretan errores y aplican correcciones sobre entornos Linux.
- Generacion de script de sistemas en C11: los modos `/c11` y `/check` de la plantilla Jinja apuntan a pipelines de compilacion donde se necesita codigo de bajo nivel con comprobaciones de memoria.
- Tutoria y resolucion de problemas matematicos en italiano: Virgo 1 Ultra declara un 95,0 % en GSM8K greedy, util en aplicaciones educativas que necesitan respuestas offline y en idioma local sin costes por token.
- Busqueda factual bilingue sobre contenidos enciclopedicos italianos: la expansion FFN de Wikipedia permite asistentes que responden preguntas sobre cultura, historia o geografia italiana sin conexion.
- Asistente de atencion al cliente en italiano en despliegues embebidos: el router automatico conmuta entre respuesta rapida y razonamiento segun la consulta, y la licencia MIT permite integrarlo en productos comerciales cerrados.
- Evaluacion e investigacion de cuantizacion: el repositorio documenta la configuracion imatrix y los componentes protegidos en F32 y Q8_0, por lo que sirve como caso de estudio reproducible de cuantizacion avanzada en llama.cpp.
- Servidor local compatible con OpenAI: `llama-server` expone una API en el puerto 8080 que clientes existentes pueden consumir sin cambios, util para prototipado de aplicaciones agenticas desconectadas.

## Benchmarks y rendimiento
El autor publica resultados medidos integramente offline sobre una NVIDIA RTX 3070 Ti (8 GB de VRAM), con llama.cpp CUDA (`sm_86`) en sandboxes aislados. No se han publicado resultados de benchmarks en la informacion disponible para MMLU ni otras evaluaciones generales.

| Variante | HumanEval 164 (1-shot greedy) | HE-20 (Agent V3) | GSM8K (greedy / Math-Exec) | Terminal-Bench 2.1 / 4.1 | Fluidez IT / EN | Velocidad / MTP |
|---|---:|---:|---:|:---:|---:|---:|
| Virgo 1 Ultra (6,35 GiB) | 83,54 % | 100 % | 95,0 % / 95,0 % | 81,2 % (13/16) / 62,5 % (10/16) | 83,3 % (73,3 / 93,3) | 117 tok/s (1,39× MTP) |
| Virgo Coder (4,73 GiB) | 83,54 % | 100 % | No disponible | 87,5 % (14/16) / 50,0 % (8/16) | 76,7 % (66,7 / 86,7) | 140 tok/s (1,35-1,71× MTP) |
| Virgo 1 Pro (2,68 GiB) | 77,44 % | 100 % | 79,0 % / 81,0 % | 6,2 % / No disponible | 73,3 % (66,7 / 80,0) | 155-512 tok/s |
| Virgo 1 (1,30 GiB) | 63,41 % | 95 % | 56,0 % / 68,0 % | 12,5 % / No disponible | 46,7 % (40,0 / 46,7) | 255+ tok/s |

Notas a los datos publicados: (1) los benchmarks de generacion de codigo se evaluan con muestreo greedy y un solo ejemplo de contexto; (2) el «100 % Agent V3 on HE-20» corresponde a un subconjunto de 20 tareas de HumanEval con el agente V3 del autor; (3) los resultados de velocidad se miden con la cuantizacion indicada y, en el caso de Virgo 1 Pro, la cifra de 512 tok/s depende de la decodificacion especulativa ngram activada; (4) la fluidez IT/EN es una metrica propia del autor sin metodologia publica detallada; (5) Wikipedia IT/EN se reporta como «Yes» o «Code Spec.» en la tabla, con un 17,7 % de recuerdo sobre 60 sondas en el caso de Virgo 1 Pro.

## Requisitos de hardware
- VRAM estimada para inferencia: el autor situa todas las variantes en una unica GPU de consumo de 8 GB; el fichero mas grande ocupa 6,35 GiB en disco y necesita margen para el contexto de 8.192 tokens (la KV cache depende del modelo base, no cuantificada en la documentacion).
- GPU recomendadas por variante: Virgo 1 Ultra (6,35 GiB) cabe en RTX 3070 Ti 8 GB, RTX 4060 Ti 8 GB, RTX 4070 12 GB, A10 o superiores; Virgo Coder (4,73 GiB) y Virgo 1 Pro (2,68 GiB) caben en RTX 3060 6 GB y RTX 2060 6 GB; Virgo 1 (1,30 GiB) cabe en GPUs de 4 GB como GTX 1650 o RTX 3050.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server` con `-ngl 99`), Ollama (>= 0,4 con `ollama run hf.co/TonyTheWizard/Virgo:<fichero>.gguf`), LM Studio y cualquier runtime GGUF compatible.
- Latencia y throughput declarados: 117 tok/s en Virgo 1 Ultra con MTP a 1,39×; 140 tok/s en Virgo Coder con MTP a 1,35-1,71×; 155-512 tok/s en Virgo 1 Pro; 255+ tok/s en Virgo 1. Las cifras se midieron en una RTX 3070 Ti con llama.cpp CUDA `sm_86`.
- Decodificacion especulativa opcional: `--spec-type ngram-simple` en llama.cpp para el modo sin perdida de 0 MB, y la cabeza MTP cuantizada en `Q8_0` que ya acompaña a los GGUF de Ultra y Coder.

## Comparativa con modelos similares
No se han publicado datos comparativos en la informacion disponible frente a modelos de terceros; la model card solo compara las cuatro variantes entre si. La tabla siguiente resume las alternativas internas de la misma familia:

| Modelo | Tamano en disco | HumanEval 164 | GSM8K greedy | Terminal-Bench 2.1 | Velocidad | Licencia |
|---|---:|---:|---:|---:|---:|---|
| Virgo 1 Ultra | 6,35 GiB | 83,54 % | 95,0 % | 81,2 % | 117 tok/s | MIT |
| Virgo Coder | 4,73 GiB | 83,54 % | No disponible | 87,5 % | 140 tok/s | MIT |
| Virgo 1 Pro | 2,68 GiB | 77,44 % | 79,0 % | 6,2 % | 155-512 tok/s | MIT |
| Virgo 1 | 1,30 GiB | 63,41 % | 56,0 % | 12,5 % | 255+ tok/s | MIT |

Para una comparacion frente a modelos de la misma categoria (por ejemplo, modelos GGUF de 1 a 8 B param) no hay datos disponibles en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la model card; el entrenamiento centrado en italiano e ingles y en Wikipedia puede infrarrepresentar otras lenguas y otras fuentes de conocimiento.
- Riesgo de alucinacion: las tareas enciclopedicas se evaluan con 60 sondas y un 17,7 % de recuerdo en Virgo 1 Pro; el autor no reporta tasas de alucinacion ni evaluaciones como TruthfulQA.
- Limitaciones de contexto e idioma: el contexto recomendado es de 8.192 tokens; no se publica soporte para contextos mas largos ni comportamiento fuera de italiano e ingles. La metrica de fluidez IT/EN es propia del autor y cae al 46,7 % en la variante mas pequena.
- Riesgo comercial minimo por licencia MIT, pero el repositorio no publica pesos base sin cuantizar ni ficha detallada del proceso de entrenamiento, lo que dificulta auditar la trazabilidad de los datos.
- Las cifras de HumanEval y GSMM8K se midieron con estrategias concretas (1-shot greedy, Math-Exec, agente V3 con 20 tareas) que no son directamente comparables con evaluaciones zero-shot de terceros.
- El router automatico y los modos con barra dependen de la plantilla Jinja de chat; el comportamiento fuera de esa plantilla (APIs directas, otros runtimes) no esta documentado.
- La expansion FFN de Wikipedia y la decodificacion especulativa ngram dependen de soporte concreto en llama.cpp; en runtimes no verificados puede degradarse el rendimiento o la calidad.
- El rendimiento medido (hasta 512 tok/s) corresponde a una RTX 3070 Ti con CUDA y puede variar en Apple Silicon, CPU o GPUs con menos VRAM.
- Repositorio con 1 «like» y 4.115 descargas: el ecosistema de usuario es muy nuevo, por lo que la validacion independiente de las cifras es limitada.
- No se declara soporte de tool calling estructurado ni de function calling; las integraciones agenticas dependen de los modos propios del modelo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/TonyTheWizard/Virgo
- Fichero de licencia en el repositorio: https://huggingface.co/TonyTheWizard/Virgo/blob/main/LICENSE
- Guia de inicio rapido con Ollama y llama.cpp: incluida en la model card del enlace anterior
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
