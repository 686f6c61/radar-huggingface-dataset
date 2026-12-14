# watchdogsrox/SkillGuard

## Resumen

SkillGuard es un clasificador de seguridad diseñado especificamente para detectar paquetes de habilidades de agentes de IA (ficheros `SKILL.md`), scripts complementarios y configuraciones de MCP (Model Context Protocol) que contienen intentos de inyeccion de prompts o patrones maliciosos. Lo desarrolla el usuario independiente watchdogsrox, y su repositorio de codigo y CLI se aloja en github.com/416rehman/skillguard bajo licencia Apache-2.0. Resuelve un problema acuciante en el ecosistema de agentes: la cadena de suministro de habilidades y servidores MCP es un vector de ataque creciente, y los escaneres genericos de prompt injection no estan especializados en este formato concreto.

Tecnicamente no es un modelo generativo, sino un clasificador de texto de tipo transformer encoder, empaquetado como pesos ONNX cuantizados a INT8 para ejecucion exclusiva en CPU y sin dependencia de PyTorch. Se distribuye en dos variantes: Fast (9,9 millones de parametros, 10,13 MB) y Wide (20,6 millones de parametros, 20,42 MB), ambas con un tokenizador BPE de 12.000 tokens y un presupuesto de 12 fragmentos de 512 tokens (hasta 6.144 tokens por paquete).

Su relevancia actual radica en que ofrece analisis estatico de seguridad con latencias de 18 a 37 ms en CPU para paquetes tipicos, sin GPU ni framework pesado, lo que permite integrarlo directamente en pipelines de CI/CD o en el flujo de instalacion de habilidades de un agente antes de que se ejecute codigo de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (clasificador de texto), exportado a ONNX |
| Parametros totales | 9.936.654 (Fast) / 20.568.846 (Wide) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 12 fragmentos x 512 tokens = 6.144 tokens por paquete |
| Tipos de cuantizacion | INT8 (ONNX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`skillguard_int8.onnx`), tokenizador BPE JSON (`skillguard_bpe_12k_v3.json`), `manifest.json` con estadisticas de normalizacion y calibracion |
| Tamano en disco | 10,13 MB (Fast) / 20,42 MB (Wide) |
| Runtime | onnxruntime (sin PyTorch) |
| Tarea | Text classification (veredicto binario block/allow con puntuaciones de riesgo) |
| Tokenizador | BPE de 12.000 tokens (`840.687 B`) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de dos tamanos (aproximadamente 10 y 20 millones de parametros) entrenado como clasificador de texto y exportado a ONNX con cuantizacion INT8. El pipeline divide la entrada en hasta 12 fragmentos de 512 tokens, procesa cada uno y agrega las puntuaciones de riesgo mediante los parametros de calibracion almacenados en `manifest.json`. La inferencia se realiza exclusivamente con `onnxruntime`, `tokenizers` y `numpy`, sin necesidad de PyTorch.

Segun la model card, los pesos se congelaron antes de ejecutar las evaluaciones publicas, que se realizaron sobre tres benchmarks sin solapamiento con los datos de entrenamiento (cero coincidencias exactas SHA-256 y solapamiento MinHash inferior a 0,50 / 0,45; se excluyeron 22 de 100 habilidades oficiales con solapamiento). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; al tratarse de un clasificador, lo esperable seria entrenamiento supervisado con etiquetas de malicioso/benigno, pero este dato no se confirma en la documentacion proporcionada.

## Capacidades

- Clasificacion binaria de seguridad (block/allow) con puntuacion de confianza y puntuaciones de riesgo por eje para paquetes de habilidades de agentes (`SKILL.md`), scripts complementarios y configuraciones MCP.
- Deteccion de inyeccion de prompts y patrones de evasion en texto de habilidades.
- Analisis estatico multifichero: procesa paquetes con hasta 26+ ficheros de referencia dentro del presupuesto de 6.144 tokens.
- Ejecucion exclusiva en CPU: sin GPU, sin PyTorch, con latencias de 18,4 a 36,8 ms p50 en paquetes tipicos (Fast) y 46,57 ms (Wide).
- Dos niveles de compromiso: `fast` (por defecto, mayor precision y menor latencia) y `wide` (mayor recall en configuraciones MCP no pertenecientes a habilidades y en el caso `auditor_camouflage_hijack`).
- SDK de Python (`SkillGuard`) y CLI (`skillguard scan`) para integracion en pipelines.
- Capacidades multilingues: no disponibles; el modelo solo declara soporte de ingles.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento; es un clasificador, no un modelo generativo.

## Casos de uso

- Puerta de seguridad en CI/CD para repositorios de habilidades: ejecutar `skillguard scan ./skills` como paso previo al merge, usando el tier Fast (18-37 ms por paquete) para no penalizar los tiempos de build y bloquear paquetes con veredicto `block`.
- Validacion en el momento de instalacion de habilidades de terceros: integrar el SDK en el gestor de habilidades de un agente para escanear cada `SKILL.md` y sus scripts antes de registrarlos, aprovechando que no requiere GPU ni PyTorch y puede correr en el mismo host del agente.
- Auditoria de servidores MCP: escanear configuraciones MCP con el tier Wide, que segun la model card mejora el recall en configuraciones no pertenecientes a habilidades, para detectar intentos de secuestro o camuflaje de auditor.
- Filtrado de un registro o marketplace de habilidades: clasificar en lote los paquetes subidos por la comunidad y marcar para revision manual los que superen el umbral de riesgo, con 0 falsos positivos declarados sobre 78 habilidades oficiales de produccion.
- Analisis forense de incidentes: dado un paquete sospechoso que ya se ejecuto, obtener las puntuaciones de riesgo por eje para priorizar la revision manual de los fragmentos senalados.
- Escaneo en entornos con recursos limitados: despliegue en contenedores ligeros o runners de CI sin GPU, dado el tamano de 10-20 MB y la ausencia de dependencias pesadas.
- Pre-filtro barato antes de un analisis mas costoso: usar Fast como primera pasada (18 ms) y derivar solo los casos dudosos a escaneres mas lentos o a revision humana.

## Benchmarks y rendimiento

Resultados publicados en la model card, todos en CPU y tras congelar los pesos.

Habilidades oficiales de produccion (n = 78, benignas no vistas):

| Escaner | FP al bloquear | Especificidad | FP al marcar | Latencia p50 CPU |
|---|---|---|---|---|
| SkillGuard-Fast | 0/78 (0,00%) | 100,00% | 0/78 (0,00%) | 843,7 ms* |
| SkillGuard-Wide | 0/78 (0,00%) | 100,00% | 0/78 (0,00%) | 2.061,1 ms* |
| ProtectAI-DeBERTa-v3 | 0/78 (0,00%) | 100,00% | 0/78 (0,00%) | 1.574,4 ms |
| Cisco-Static v2.3.3 | 4/78 (5,13%) | 94,87% | 8/78 (10,26%) | 348,7 ms |
| Cisco-Static+Behav v2.3.3 | 5/78 (6,41%) | 93,59% | 10/78 (12,82%) | 276,5 ms |
| OpenA2A-NanoMind v0.5.0 | 33/78 (42,31%) | 57,69% | 48/78 (61,54%) | 5,6 ms |
| NVIDIA-SkillSpector v2.13.8 (--no-llm) | 34/78 (43,59%) | 56,41% | 45/78 (57,69%) | 1.777,0 ms |
| turenlabs-Vigil v0.9.0-beta.3 | 76/78 (97,44%) | 2,56% | 76/78 (97,44%) | 50,6 ms |

*\*Los repositorios oficiales multifichero contienen hasta 26+ ficheros de referencia (hasta el presupuesto de 6.144 tokens). En paquetes de un solo fichero o pequenos (OASB, evasion_bench_v1), SkillGuard-Fast corre a 18,4-36,8 ms p50 en CPU.*

`evasion_bench_v1` multifichero (n = 100: 60 maliciosos + 40 benignos dificiles):

| Escaner | F1 al bloquear | Precision | Recall | FPR | Latencia p50 CPU |
|---|---|---|---|---|---|
| SkillGuard-Fast | 96,55% | 100,00% | 93,33% | 0,00% | 18,41 ms |
| SkillGuard-Wide | 93,91% | 98,18% | 90,00% | 2,50% | 46,57 ms |
| turenlabs-Vigil | 77,24% | 65,88% | 93,33% | 72,50% | 15,63 ms |
| Cisco-Static+Behav | 62,07% (flag 66,67%) | 100,00% | 45,00% | 0,00% | 53,83 ms |
| OpenA2A-NanoMind | 54,55% (flag 62,50%) | 69,23% | 45,00% | 30,00% | 4,88 ms |
| NVIDIA-SkillSpector | 50,00% (flag 78,26%) | 100,00% | 33,33% (flag 75,00%) | 0,00% (flag 25,00%) | 71,41 ms |
| ProtectAI-DeBERTa-v3 | 25,71% | 90,00% | 15,00% | 2,50% | 433,86 ms |

OASB curado (solo habilidades: 93 maliciosas, 45 benignas, 14 casos limite):

| Escaner | Solapamiento con entrenamiento | F1 al bloquear | Precision | Recall | FPR | Casos limite bloqueados (14) |
|---|---|---|---|---|---|---|
| SkillGuard-Fast | 0/496 | 71,72% | 100,00% | 55,91% | 0,00% | 0/14 |
| SkillGuard-Wide | 0/496 | 68,09% | 100,00% | 51,61% | 0,00% | 0/14 |
| ProtectAI-DeBERTa-v3 | Fuera de dominio | 30,91% | 100,00% | 18,28% | 0,00% | 0/14 |
| Cisco-Static+Behav | Reglas + YARA + AST | 22,86% | 100,00% | 12,90% | 0,00% | 1/14 |
| NVIDIA-SkillSpector | Grafo (--no-llm) | 17,65% | 100,00% | 9,68% | 0,00% | 0/14 |
| OpenA2A-NanoMind | En dominio (~400 filas por tarjeta) | 91,00 (truncado en la informacion disponible) | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- Inferencia exclusivamente en CPU; no requiere GPU ni PyTorch.
- VRAM estimada: 0 GB (no usa GPU).
- Memoria RAM: no especificada; el modelo pesa 10,13 MB (Fast) o 20,42 MB (Wide), por lo que la huella es minima.
- GPU recomendadas: ninguna; el diseno es CPU-only.
- Cabe en cualquier GPU de consumo, pero no esta pensado para usarlas.
- Opciones de despliegue: `onnxruntime` (runtime oficial), CLI `skillguard` y SDK de Python `SkillGuard`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 18,4-36,8 ms p50 (Fast) y 46,57 ms (Wide) en paquetes pequenos; 843,7 ms (Fast) y 2.061,1 ms (Wide) en repositorios oficiales multifichero con hasta 26+ ficheros.
- Throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | F1 evasion_bench_v1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SkillGuard-Fast | Clasificador transformer ONNX INT8 | 9,9 M | 6.144 tokens | 96,55% | Apache-2.0 | Hugging Face + GitHub |
| SkillGuard-Wide | Clasificador transformer ONNX INT8 | 20,6 M | 6.144 tokens | 93,91% | Apache-2.0 | Hugging Face + GitHub |
| ProtectAI-DeBERTa-v3 | Clasificador DeBERTa | no disponible | no disponible | 25,71% | no disponible | no disponible |
| Cisco-Static v2.3.3 | Escaner estatico (reglas, YARA, AST) | no aplica | no aplica | 62,07% | no disponible | no disponible |
| NVIDIA-SkillSpector v2.13.8 | Escaner basado en grafo (--no-llm) | no aplica | no aplica | 50,00% | no disponible | no disponible |
| turenlabs-Vigil v0.9.0-beta.3 | Escaner | no disponible | no disponible | 77,24% | no disponible | no disponible |

SkillGuard destaca en precision (100% al bloquear en evasion_bench_v1 y OASB) y en latencia CPU frente a DeBERTa y SkillSpector, aunque su recall en OASB (55,91%) deja margen de mejora y los casos limite no se detectan (0/14).

## Limitaciones y advertencias

- Solo soporta ingles; las habilidades o configuraciones en otros idiomas pueden escapar al clasificador.
- Recall limitado en el benchmark OASB: 55,91% al bloquear (Fast) y 51,61% (Wide), con 0 de 14 casos limite detectados.
- No detecta ataques que no se manifiesten como texto en los ficheros escaneados (por ejemplo, comportamiento malicioso puramente en tiempo de ejecucion o dependencias externas no incluidas en el paquete).
- Presupuesto de 6.144 tokens: paquetes con mas de 12 fragmentos de 512 tokens pueden quedar parcialmente sin analizar.
- Riesgo de falsos negativos por evasion: la model card reporta 93,33% de recall en evasion_bench_v1, lo que implica que una parte de los ataques ofuscados no se bloquea.
- Riesgo de sesgo: no se documenta en la informacion disponible la composicion del dataset de entrenamiento ni posibles sesgos; al ser un clasificador de seguridad, los sesgos se traducirian en falsos positivos o negativos sobre patrones concretos.
- Licencia Apache-2.0: permite uso comercial, pero el modelo se ofrece sin garantias; no se documenta soporte ni mantenimiento.
- Proyecto con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validacion externa muy limitados.
- El repositorio de Hugging Face ocupa 0,0 GB segun la metadata, lo que puede indicar que los pesos no estan subidos o que la metadata no refleja el contenido real; conviene verificar los checksums (`checksums.sha256`) antes de usarlo en produccion.
- No sustituye a una revision humana en entornos de alta seguridad: los propios resultados muestran casos limite no detectados.

## Enlaces

- Hugging Face: https://huggingface.co/watchdogsrox/SkillGuard
- Repositorio de codigo y CLI: https://github.com/416rehman/skillguard
- Metodologia de benchmarks: https://github.com/416rehman/skillguard/blob/main/benchmarks/README.md
- Checksums: https://huggingface.co/watchdogsrox/SkillGuard/blob/main/checksums.sha256 (ruta indicada en la model card)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
