# vishwasp007/apim-planner-triage-0.5b-v2-orpo

## Resumen

`apim-planner-triage-0.5b-v2-orpo` es un modelo de lenguaje especializado de 0,5 mil millones de parametros, afinado a partir de `Qwen/Qwen2.5-Coder-0.5B-Instruct` por el autor `vishwasp007`. Se presenta como el "Adapter B" de una plataforma neuro-simbolica denominada `apim-slm-auditor`, orientada a la verificacion defensiva de cumplimiento en pasarelas de API (concretamente Azure APIM) durante ejecuciones nocturnas sobre entornos no productivos incluidos en una lista blanca.

El modelo resuelve dos tareas concretas mediante etiquetas de tarea (`[TASK:TRIAGE]` y `[TASK:PLAN]`): clasificar observaciones de comprobaciones de cumplimiento no destructivas en tres estados (`CONFIRMED_BLINDSPOT`, `BACKEND_MITIGATED`, `HARDENED_VERIFIED`) y emitir intenciones de verificacion tipadas y no destructivas con un esquema JSON GBNF que fuerza el razonamiento previo a la respuesta. No emite comandos de shell ni cargas de explotacion.

Su relevancia radica en el enfoque "CPU-first": el artefacto GGUF `Q5_K_M` calibrado con `llama-imatrix` ocupa unos 401 MiB, lo que permite inferencia en CPU sin GPU dedicada, algo poco habitual en modelos de seguridad. El repositorio incluye tambien el adaptador LoRA sin fusionar (unos 13 MiB) para quien quiera reproducir el ajuste o fusionarlo con el modelo base. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-Coder-0.5B-Instruct) con adaptador LoRA sobre capas 12..23 |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q5_K_M (calibrado con `llama-imatrix`); adaptador LoRA en safetensors |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA sin fusionar) y GGUF (Q5_K_M) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-Coder-0.5B-Instruct`, un transformer decoder-only de 0,5B parametros orientado a codigo. Sobre esa base se entrena un adaptador PEFT LoRA aplicado a las capas superiores 12..23, con rango `r=12` y `lora_alpha=24`. El adaptador resultante ocupa aproximadamente 13 MiB y se distribuye sin fusionar, de modo que el usuario puede cargarlo con PEFT o fusionarlo con el modelo base.

El ajuste emplea ORPO (Odds Ratio Preference Optimization), una tecnica de alineacion que combina el objetivo de modelado de lenguaje con una preferencia por respuestas correctas frente a incorrectas en un unico paso de entrenamiento, sin necesidad de una fase separada de RLHF. La model card no detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset; unicamente indica que el benchmark de evaluacion se realizo sobre 30 operaciones y 15 casos reales de triaje en bucle cerrado. Una innovacion destacable es el uso de un esquema JSON GBNF con enfoque "reasoning-first", que restringe la generacion a intenciones de verificacion tipadas (`INT_NOAUT`, `INT_HDRBP`, `INT_BOLA_`, `INT_SCOPE`, `INT_MASSA`, `INT_RATEL`, `INT_PII__`, `INT_CORS_`, `INT_CACHE`) e impide por construccion la emision de comandos o payloads.

## Capacidades

- Clasificacion de triaje de cumplimiento (`[TASK:TRIAGE]`): asigna observaciones no destructivas (codigos HTTP, cabeceras seguras, nombres de claves JSON) a `CONFIRMED_BLINDSPOT`, `BACKEND_MITIGATED` o `HARDENED_VERIFIED`, con un resumen de ingenieria accionable.
- Planificacion de verificacion (`[TASK:PLAN]`): genera intenciones tipadas y no destructivas bajo un esquema JSON GBNF que fuerza el razonamiento previo.
- Modelado de amenazas orientado a STRIDE y verificacion de cumplimiento de API.
- Generacion de texto conversacional en ingles.
- Inferencia en CPU mediante `llama.cpp` con el GGUF Q5_K_M.
- No soporta tool calling generico, vision, audio ni modos de razonamiento extendido mas alla del esquema GBNF; estas capacidades no se declaran en la informacion disponible.

## Casos de uso

- Verificacion nocturna de cumplimiento en Azure APIM: el modelo recibe observaciones de comprobaciones no destructivas sobre entornos de staging y las clasifica en los tres estados, permitiendo generar un informe diario de brechas sin intervencion humana.
- Triaje automatizado de hallazgos de seguridad: a partir de codigos HTTP y cabeceras, distingue entre mitigaciones reales en el backend y falsos positivos, reduciendo el ruido en las colas de revision.
- Planificacion de pruebas de verificacion: emite intenciones tipadas que un orquestador puede traducir a comprobaciones seguras, evitando que el modelo genere comandos directamente.
- Integracion en pipelines CI/CD de seguridad: al ocupar 401 MiB en Q5_K_M, puede ejecutarse en runners sin GPU y añadirse como paso de validacion en cada despliegue.
- Auditoria de configuracion de pasarelas: el modelo identifica patrones de exposicion (BOLA, scope, mass assignment, rate limiting, CORS, cacheo) a partir de metadatos de API y propone verificaciones acotadas.
- Asistente interno para equipos de plataforma: responde en ingles sobre modelado de amenazas STRIDE y cumplimiento, con un coste de inferencia muy bajo en CPU.
- Prototipado de plataformas neuro-simbolicas: sirve como componente SLM dentro de arquitecturas donde un modelo mayor planifica y este ejecuta el triaje fino.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `samples_heldout/` (30 operaciones y 15 casos reales de triaje en bucle cerrado):

| Modelo | Tamano | Especificidad endurecida (10) | Brechas en vivo encontradas | Precision de triaje (15) | Latencia media de plan |
|---|---:|---:|---:|---:|---:|
| `0.5B-AdapterB-v2-ORPO` | 401 MiB | 9/10 (90,0%) | 14 | 12/15 (80,0%) | 6,63 s |
| `Qwen0.5B-ZeroShot` | 469 MiB | 8/10 (80,0%) | 11 | 7/15 (46,7%) | 7,84 s |
| `Qwen1.5B-ZeroShot` | 1.065 MiB | 10/10 (100,0%) | 3 | 4/15 (26,7%) | 9,44 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para el GGUF; en CPU el Q5_K_M ocupa unos 401 MiB en disco y una huella de memoria similar en tiempo de ejecucion. El adaptador LoRA sin fusionar ocupa unos 13 MiB.
- GPU recomendadas: no disponibles; el modelo esta disenado para CPU. Cualquier GPU con al menos 1 GB de memoria libre puede ejecutarlo, pero no es el objetivo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna, aunque el caso de uso previsto es CPU.
- Opciones de despliegue: `llama.cpp` (formato GGUF), PEFT/Transformers con el adaptador LoRA, y potencialmente `Ollama` o `vLLM` si se convierte el GGUF o se fusiona el adaptador.
- Latencia y throughput: la model card reporta una latencia media de plan de 6,63 s en el entorno de evaluacion, lo que sugiere inferencia en CPU con recursos modestos. No se detalla el hardware exacto ni el throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `apim-planner-triage-0.5b-v2-orpo` | 494 M | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Especializado en triaje de cumplimiento APIM; 80% de precision en triaje |
| `Qwen/Qwen2.5-Coder-0.5B-Instruct` (zero-shot) | 494 M | no disponible | Apache 2.0 | Hugging Face | Modelo base sin ajuste; 46,7% de precision en triaje |
| `Qwen1.5B-ZeroShot` | 1.500 M aprox. | no disponible | Apache 2.0 | Hugging Face | Mayor especificidad (100%) pero mucho menor deteccion de brechas (3) y precision de triaje (26,7%) |

La comparativa se limita a los tres modelos reportados en la model card; no se dispone de datos de otros SLM especializados en seguridad de API para una comparacion mas amplia.

## Limitaciones y advertencias

- El modelo esta disenado exclusivamente para verificacion defensiva en entornos de desarrollo o staging incluidos en lista blanca; no debe usarse contra sistemas en produccion ni sin autorizacion.
- Solo soporta ingles; no se declaran capacidades multilingues.
- La longitud de contexto no esta documentada, lo que impide planificar cargas con observaciones extensas.
- Riesgo de alucinacion inherente a un modelo de 0,5B: puede clasificar incorrectamente observaciones ambiguas o inventar resumenes de ingenieria; se recomienda validacion humana en hallazgos criticos.
- La precision de triaje reportada es del 80% (12/15), por debajo de lo deseable para automatizacion completa sin supervision.
- El modelo no emite comandos ni payloads por construccion (esquema GBNF), lo que limita su utilidad fuera del flujo previsto.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni de validacion independiente.
- La licencia Apache 2.0 permite uso comercial, pero el autor restringe el uso a entornos de verificacion defensiva; conviene revisar las condiciones de la plataforma `apim-slm-auditor` si se integra en ella.
- Los benchmarks publicados son internos y de muestra pequena (30 operaciones, 15 casos), sin intervalos de confianza ni protocolo detallado.

## Enlaces

- Hugging Face: https://huggingface.co/vishwasp007/apim-planner-triage-0.5b-v2-orpo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- No se han encontrado en la informacion disponible enlaces adicionales a papers, blogs, repositorios o demos.
