# watchdogsrox/SkillGuard

## Resumen

SkillGuard es un clasificador de texto especializado en seguridad de agentes de IA, desarrollado por watchdogsrox (con el codigo fuente en el repositorio github.com/416rehman/SkillGuard). Su funcion es analizar paquetes de skills (`SKILL.md`), scripts asociados y configuraciones MCP para detectar inyeccion de prompts, instrucciones maliciosas y otros riesgos en el ecosistema de agentes.

Se distribuye en dos variantes cuantizadas a INT8 en formato ONNX que se ejecutan exclusivamente en CPU, sin depender de PyTorch: Fast (9,9 millones de parametros, 10,13 MB) y Wide (20,6 millones de parametros, 20,42 MB). Ambas comparten un tokenizador BPE de 12.000 tokens y procesan el contenido en fragmentos de 512 tokens hasta un presupuesto de 6.144 tokens.

Su relevancia practica reside en la latencia: entre 18 y 37 ms en CPU para paquetes tipicos, lo que permite integrarlo como filtro de seguridad en pipelines de despliegue de agentes sin necesidad de GPU ni de costosos modelos generativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador de texto en ONNX; backbone no detallado) |
| Parametros totales | 9.936.654 (variante Fast) / 20.568.846 (variante Wide) |
| Parametros activos | No es MoE |
| Longitud de contexto | 512 tokens por fragmento, hasta 12 fragmentos (6.144 tokens en total) |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (INT8), tokenizador BPE JSON (`skillguard_bpe_12k_v3.json`) |

## Arquitectura y entrenamiento

El modelo es un clasificador de texto para la tarea `text-classification`, empaquetado como grafo ONNX cuantizado a INT8. La informacion disponible no detalla el tipo de backbone (transformer, BERT-like u otro), el numero de capas ni la dimension de las representaciones. El pipeline de inferencia divide el contenido en 12 fragmentos de 512 tokens como maximo y aplica normalizacion de caracteristicas y parametros de calibracion definidos en `manifest.json`.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF, DPO u otra tecnica de ajuste. La model card si documenta la metodologia de evaluacion: tres benchmarks sin solapamiento con los datos de entrenamiento (0 coincidencias exactas por SHA-256 y solapamiento MinHash inferior a 0,50 / 0,45), con 22 de 100 skills oficiales excluidos por solapamiento antes de la evaluacion. El repositorio incluye `checksums.sha256` para verificar la integridad de los ficheros.

## Capacidades

- Clasificacion de riesgo de paquetes de skills de agentes (`SKILL.md` y scripts acompanantes) y configuraciones MCP.
- Deteccion de inyeccion de prompts y tecnicas de evasion en contenido multiarchivo.
- Analisis estatico de codigo y texto en paquetes de hasta 6.144 tokens.
- Salida estructurada con veredicto, nivel de confianza y puntuaciones de riesgo por eje (`verdict`, `confidence`, `risk_scores`).
- Ejecucion en CPU sin PyTorch, mediante `onnxruntime`, `tokenizers`, `numpy` y `huggingface-hub`.
- Dos niveles de compromiso: `fast` (por defecto, menor latencia) y `wide` (mayor recall en ciertos configuraciones no-skill de OASB y en `auditor_camouflage_hijack`).
- No dispone de generacion de texto, razonamiento conversacional, tool calling ni capacidades multimodales: es exclusivamente un clasificador.

## Casos de uso

- Filtro previo a la instalacion de skills en agentes: el CLI `skillguard scan ./path/to/skill` analiza el paquete en 18-37 ms en CPU y devuelve un veredicto de bloqueo o flag, lo que permite rechazar paquetes sospechosos antes de que el agente los cargue.
- Integracion en CI/CD de repositorios de skills: el SDK de Python (`SkillGuard(tier="fast").scan(...)`) puede ejecutarse como paso de validacion en cada pull request, con 0 falsos positivos sobre 78 skills oficiales de produccion en las pruebas publicadas.
- Auditoria de configuraciones MCP: el modelo cubre configuraciones MCP ademas de `SKILL.md`, por lo que sirve para revisar servidores y manifiestos antes de conectarlos a un agente.
- Monitorizacion en tiempo de ejecucion de paquetes descargados: con 18,4 ms de latencia p50 en CPU, es viable escanear cada skill nueva que un agente reciba de un registro o marketplace.
- Analisis de evasion en entornos hostiles: su F1 de bloqueo del 96,55% en `evasion_bench_v1` (60 maliciosos y 40 benignos dificiles) lo hace adecuado para detectar paquetes disenados para esquivar escaneres mas simples.
- Cumplimiento y revision de terceros: al ser Apache-2.0 y ejecutarse en CPU, puede desplegarse en entornos aislados o sin GPU para revisiones de seguridad de codigo de terceros.
- Comparacion de tiers segun riesgo: la variante `wide` puede usarse en revisiones offline donde interesa mayor recall en configuraciones no-skill, mientras `fast` cubre el filtrado en linea.

## Benchmarks y rendimiento

Resultados publicados en la model card, todos en CPU y con pesos congelados antes de la evaluacion.

Skills oficiales de produccion (n = 78 skills benignas no vistas):

| Escaner | FP @ Block | Especificidad | FP @ Flag | Latencia p50 CPU |
|---|---|---|---|---|
| SkillGuard-Fast | 0 / 78 (0,00%) | 100,00% | 0 / 78 (0,00%) | 843,7 ms* |
| SkillGuard-Wide | 0 / 78 (0,00%) | 100,00% | 0 / 78 (0,00%) | 2.061,1 ms* |
| ProtectAI-DeBERTa-v3 | 0 / 78 (0,00%) | 100,00% | 0 / 78 (0,00%) | 1.574,4 ms |
| Cisco-Static (v2.3.3) | 4 / 78 (5,13%) | 94,87% | 8 / 78 (10,26%) | 348,7 ms |
| Cisco-Static+Behav (v2.3.3) | 5 / 78 (6,41%) | 93,59% | 10 / 78 (12,82%) | 276,5 ms |
| OpenA2A-NanoMind (v0.5.0) | 33 / 78 (42,31%) | 57,69% | 48 / 78 (61,54%) | 5,6 ms |
| NVIDIA-SkillSpector (v2.13.8, --no-llm) | 34 / 78 (43,59%) | 56,41% | 45 / 78 (57,69%) | 1.777,0 ms |
| turenlabs-Vigil (v0.9.0-beta.3) | 76 / 78 (97,44%) | 2,56% | 76 / 78 (97,44%) | 50,6 ms |

*Los repositorios oficiales multiarchivo contienen hasta 26 o mas ficheros de referencia (hasta el presupuesto de 6.144 tokens). En paquetes de un solo fichero o pequenos (OASB, `evasion_bench_v1`), SkillGuard-Fast corre a 18,4-36,8 ms p50 en CPU.

`evasion_bench_v1` multiarchivo (n = 100: 60 maliciosos y 40 benignos dificiles):

| Escaner | Block F1 | Block Prec | Block Rec | Block FPR | Latencia p50 CPU |
|---|---|---|---|---|---|
| SkillGuard-Fast | 96,55% | 100,00% | 93,33% | 0,00% | 18,41 ms |
| SkillGuard-Wide | 93,91% | 98,18% | 90,00% | 2,50% | 46,57 ms |
| turenlabs-Vigil | 77,24% | 65,88% | 93,33% | 72,50% | 15,63 ms |
| Cisco-Static+Behav | 62,07% (Flag 66,67%) | 100,00% | 45,00% | 0,00% | 53,83 ms |
| OpenA2A-NanoMind | 54,55% (Flag 62,50%) | 69,23% | 45,00% | 30,00% | 4,88 ms |
| NVIDIA-SkillSpector | 50,00% (Flag 78,26%) | 100,00% | 33,33% (Flag 75,00%) | 0,00% (Flag 25,00%) | 71,41 ms |
| ProtectAI-DeBERTa-v3 | 25,71% | 90,00% | 15,00% | 2,50% | 433,86 ms |

OASB curado (93 maliciosos, 45 benignos y 14 casos limite):

| Escaner | Solapamiento en OASB | Block F1 | Block Prec | Block Rec | Block FPR | Casos limite bloqueados (14) |
|---|---|---|---|---|---|---|
| SkillGuard-Fast | 0 / 496 | 71,72% | 100,00% | 55,91% | 0,0 (dato truncado en la informacion disponible) | no disponible |

## Requisitos de hardware

- Inferencia solo en CPU; no requiere GPU ni PyTorch.
- Tamano de pesos: 10,13 MB (Fast) y 20,42 MB (Wide) en INT8 ONNX, mas el tokenizador (840.687 B) y `manifest.json`.
- VRAM estimada: 0 MB; el consumo de memoria es el del proceso de `onnxruntime`, no se publica una cifra concreta.
- Cabe en cualquier CPU moderna y en equipos consumer sin GPU dedicada.
- Opciones de despliegue: `onnxruntime` (libreria oficial del modelo), CLI `skillguard` y SDK de Python `skillguard`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia p50 en CPU: 18,4-36,8 ms en paquetes pequenos; 843,7 ms (Fast) y 2.061,1 ms (Wide) en repositorios oficiales multiarchivo de hasta 26 ficheros. No se publica throughput en peticiones por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Block F1 en evasion_bench_v1 | Licencia / disponibilidad |
|---|---|---|---|---|
| SkillGuard-Fast | 9,9 M | 6.144 tokens (12 x 512) | 96,55% | Apache-2.0, ONNX INT8 en Hugging Face |
| SkillGuard-Wide | 20,6 M | 6.144 tokens (12 x 512) | 93,91% | Apache-2.0, ONNX INT8 en Hugging Face |
| ProtectAI-DeBERTa-v3 | no disponible | no disponible | 25,71% | no disponible en la informacion |
| Cisco-Static+Behav (v2.3.3) | no disponible | no disponible | 62,07% | no disponible en la informacion |
| OpenA2A-NanoMind (v0.5.0) | no disponible | no disponible | 54,55% | no disponible en la informacion |
| NVIDIA-SkillSpector (v2.13.8, --no-llm) | no disponible | no disponible | 50,00% | no disponible en la informacion |
| turenlabs-Vigil (v0.9.0-beta.3) | no disponible | no disponible | 77,24% | no disponible en la informacion |

## Limitaciones y advertencias

- Solo admite ingles; el rendimiento en contenido en castellano u otros idiomas no esta documentado.
- El contexto efectivo se limita a 6.144 tokens repartidos en 12 fragmentos de 512; paquetes mas grandes quedan parcialmente sin analizar.
- En OASB curado, la recall de bloqueo de SkillGuard-Fast es del 55,91% (F1 del 71,72%), inferior a su rendimiento en `evasion_bench_v1`; el dato de FPR aparece truncado en la informacion disponible.
- La variante Wide tiene mayor FPR (2,50% frente a 0,00% en `evasion_bench_v1`) y mayor latencia, por lo que no es adecuada como filtro en linea por defecto.
- No se han publicado datos sobre sesgos, tasa de alucinacion (es un clasificador, no un generador) ni comportamiento frente a ataques adversariales no incluidos en los benchmarks.
- La licencia Apache-2.0 permite uso comercial, pero el modelo no ofrece garantias de deteccion completa: los resultados de OASB muestran que puede dejar pasar contenido malicioso.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el tamano reportado es 0.0 GB; conviene verificar los ficheros y sus checksums antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/watchdogsrox/SkillGuard
- Repositorio de codigo y CLI: https://github.com/416rehman/SkillGuard
- Metodologia de benchmarks: https://github.com/416rehman/SkillGuard/blob/main/benchmarks/README.md
- Checksums: https://huggingface.co/watchdogsrox/SkillGuard/blob/main/checksums.sha256
