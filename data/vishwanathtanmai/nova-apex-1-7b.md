# vishwanathtanmai/nova-apex-1.7b

## Resumen

Nova Apex 1.7B es un modelo de generacion de texto de 1.720.574.976 parametros (1,72B) desarrollado por el usuario vishwanathtanmai y publicado en Hugging Face bajo licencia Apache 2.0. Se construye sobre la arquitectura propietaria `nova-llm` (version v0.7.2) y se presenta como un modelo multi-dominio y multi-formato orientado a generacion de codigo, datos estructurados y respuestas tecnicas en ingles.

Su rasgo diferencial es el paradigma de entrenamiento: el autor declara un entrenamiento 100% libre de datos externos ("zero-data"), sin ficheros de dataset estaticos, mediante sintesis procedural en memoria de tareas en 14 dominios y verificadores ejecutables en vivo (`exec()`, `sqlite3` en memoria, `json.loads()`, `csv.reader()`, SymPy y contratos cuantitativos). El modelo se distribuye en `safetensors` en `bfloat16` con un adaptador fusionado de 112 capas lineales de atencion (rank 16, alpha 32,0, 6.422.528 parametros entrenables, 0,37%).

Es relevante como experimento de entrenamiento sin corpus externo y por su enfoque en formatos verificables, aunque su adopcion es muy limitada (133 descargas, 0 likes) y la informacion publicada procede unicamente de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `nova-llm` v0.7.2 (framework `ECALCausalTrainer`), transformer causal con adaptadores LoRA fusionados |
| Parametros totales | 1.720.574.976 (1,72B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en `bfloat16`; el repo incluye exportacion ONNX) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (`bfloat16`), `onnx` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer causal (`nova-llm`) con 112 capas lineales de atencion adaptadas mediante LoRA (rank 16, alpha 32,0) que posteriormente se fusionan en los pesos base en `bfloat16`. El entrenamiento se realiza con el framework `nova-llm v0.7.2` (`ECALCausalTrainer`) bajo el paradigma "Verifier-Guided Zero-Data ECAL" (Energy-Constrained Adaptive Learning): en lugar de un corpus estatico, el sistema sintetiza tareas procedurales en memoria en 14 dominios y certifica las salidas contra verificadores programaticos ejecutables (`exec()`, `sqlite3`, `json.loads()`, `csv.reader()`, SymPy y contratos exactos de identidad y formulas).

El autor reporta una precision global de tokens del 99,86% (partiendo de 78,16%), una precision minima por dominio del 98,75% (pico 99,51%) y una perdida de evaluacion de 0,0091 con perplejidad de 1,01. La suite de pruebas ejecutables reporta 28/28 comprobaciones superadas. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; toda esta informacion procede exclusivamente de la model card del autor y no ha sido verificada de forma independiente.

## Capacidades

- Generacion de texto en ingles con formato de pregunta/respuesta (`### Question:` / `### Answer:`).
- Generacion de codigo Python verificado contra pruebas unitarias en sandbox aislado.
- Generacion de SQL ejecutable en SQLite3 en memoria.
- Generacion de JSON, CSV, YAML y Markdown con validacion estructural.
- Generacion de codigo JavaScript (closures, timers, construcciones ES6).
- Generacion de codigo y comandos de sistemas (Rust y CLI POSIX/Linux).
- Razonamiento matematico simbolico (ecuaciones y calculo con SymPy).
- Contenido de ciencia (mecanica newtoniana, constantes fisicas), finanzas (ROI, interes simple) y salud (IMC y clasificacion OMS).
- Respuestas sobre conceptos generales de IA y sistemas (ML supervisado frente a no supervisado, TLS/HTTPS).
- Soporte de streaming de salida mediante `TextIteratorStreamer`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento (etiquetas think).

## Casos de uso

- Generacion de utilidades Python en pipelines de datos: el modelo produce funciones pequenas con firma solicitada que pueden validarse automaticamente con pruebas unitarias antes de integrarlas en un repositorio.
- Creacion de consultas SQL para analitica: genera sentencias ejecutables contra SQLite3, util para prototipado de consultas y generacion de fixtures de prueba.
- Generacion de payloads JSON y ficheros de configuracion YAML: adecuado para tareas de relleno de esquemas y plantillas en herramientas internas, con validacion posterior con `json.loads()`.
- Extraccion y formateo de datos tabulares en CSV: util en tareas de conversion de registros a tablas con cabecera y filas verificables.
- Generacion de fragmentos JavaScript para utilidades de interfaz (por ejemplo, funciones de debounce o gestion de timers) en entornos de prototipado.
- Resolucion de ejercicios matematicos simbolicos: ecuaciones y derivadas basicas con verificacion mediante SymPy, util en herramientas educativas o de autoevaluacion.
- Calculos financieros y de salud con formulas exactas (ROI, interes simple, IMC): util en calculadoras internas o asistentes de dominio acotado donde la respuesta debe ajustarse a una formula.
- Generacion de documentacion Markdown con tablas: util para crear README y fichas tecnicas con estructura de tabla pipe.

## Benchmarks y rendimiento

Los unicos datos disponibles son los reportados por el autor en la model card, sin comparacion con modelos externos:

| Metrica | Valor reportado |
|---|---|
| Precision global de tokens | 99,86% (desde 78,16%) |
| Precision minima por dominio | 98,75% |
| Precision pico por dominio | 99,51% |
| Perdida de evaluacion | 0,0091 |
| Perplejidad | 1,01 |
| Suite de pruebas ejecutables | 28/28 superadas |
| SQL, JSON, CSV, YAML, Rust/Linux, Matematicas, Ciencia, Finanzas, General AI | 100,0% |
| Python | >=99,5% |
| JavaScript | >=99,0% |
| Identidad, Markdown, Healthcare | >=98,75% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: aproximadamente 3,5-4 GB para los pesos, mas overhead de activaciones y KV cache; el repositorio ocupa 4,7 GB.
- En cuantizacion de 8 bits: aproximadamente 2 GB; en 4 bits: aproximadamente 1,2 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia en `bfloat16`; A100 y H100 no son necesarias.
- Cabe en GPU consumer: si, incluida la mayoria de portatiles con GPU dedicada de 6-8 GB.
- Opciones de despliegue: `transformers` (documentado en la model card), `text-generation-inference` (etiqueta `text-generation-inference` en el Hub), `endpoints_compatible`, y exportacion ONNX incluida en el repo. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nova Apex 1.7B | 1,72B | no disponible | Apache 2.0 | Hugging Face (133 descargas) | Entrenamiento zero-data, multi-formato |
| Qwen3 1.7B | aproximadamente 1,7B | no disponible en esta ficha | Apache 2.0 | Hugging Face | Arquitectura Qwen3, ecosistema amplio |
| SmolLM2 1.7B | 1,7B | no disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo pequeno de Hugging Face, ampliamente evaluado |
| Gemma 2 2B | 2,6B | no disponible en esta ficha | Gemma Terms of Use | Hugging Face | Requiere aceptar terminos de licencia |

La comparativa se limita a parametros, licencia y disponibilidad; no hay datos publicados de rendimiento de Nova Apex 1.7B en benchmarks estandar que permitan una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- La longitud de contexto no esta documentada, lo que impide planificar tareas de contexto largo.
- Los resultados de rendimiento (99,86% de precision, perplejidad 1,01) proceden unicamente del autor y no han sido verificados de forma independiente; la perplejidad de 1,01 es inusualmente baja y debe tratarse con cautela.
- El entrenamiento "zero-data" con verificadores ejecutables puede favorecer respuestas ajustadas a plantillas y formatos concretos, con riesgo de sobreajuste a los 14 dominios declarados y de degradacion fuera de ellos.
- Riesgo de alucinacion en preguntas abiertas o fuera de los dominios verificados, ya que el entrenamiento se centra en contratos programaticos.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso, lo que limita su uso en flujos agenticos.
- La licencia Apache 2.0 permite uso comercial, pero no hay garantias del autor sobre calidad en produccion.
- El modelo tiene una adopcion muy baja (133 descargas, 0 likes) y fue publicado en diciembre de 2026, por lo que carece de validacion comunitaria.
- No se especifica el tokenizador ni el tamano de vocabulario, lo que dificulta estimar costes de tokenizacion.

## Enlaces

- Hugging Face: https://huggingface.co/vishwanathtanmai/nova-apex-1.7b
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
