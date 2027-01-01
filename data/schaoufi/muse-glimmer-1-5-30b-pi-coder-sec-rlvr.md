# schaoufi/Muse-Glimmer-1.5-30B-Pi-Coder-Sec-RLVR

## Resumen

Muse-Glimmer-1.5-30B-Pi-Coder-Sec-RLVR es un ajuste fino completo (merged, BF16 nativo) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicado por el usuario schaoufi. Combina el modelo base con pesos entrenados mediante rsLoRA anclado con KL y aprendizaje por refuerzo con verificación (RLVR) en línea, usando variantes de GRPO (Dr. GRPO, DAPO Clip-Higher y KL de Schulman k3), orientados a programación, seguridad defensiva y uso agéntico con tool calling.

El resultado es un modelo de aproximadamente 59,6 GB en BF16 repartido en 12 shards safetensors, con la torre de visión, los embeddings, el lm_head, el tokenizador y la geometría de decodificación especulativa DFlash-2 (taps en capas 1, 13, 25, 37 y 49) preservados bit a bit. El ajuste se limita estrictamente a las 364 proyecciones del backbone de lenguaje de 52 capas.

Su relevancia inmediata radica en que mejora las métricas de programación algorítmica, tareas de largo horizonte, cumplimiento del harness Pi y ciberseguridad defensiva respecto al modelo base, a la vez que reduce los tokens de razonamiento y acelera la decodificación especulativa en hardware de Apple Silicon. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y existe un adaptador PEFT rsLoRA de 366 MB como alternativa ligera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con backbone de lenguaje de 52 capas, torre de vision y modulo de decodificacion especulativa DFlash-2 |
| Parametros totales | 30B (segun denominacion del modelo); tamano del repo indicado en 7,9 GB, mientras que la model card declara ~59,6 GB en BF16 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128K (segun configuracion de evaluacion con KV INT8) |
| Tipos de cuantizacion | BF16 nativo; evaluacion adicional en 4-bit NF4 (A100); KV cache INT8 en las pruebas declaradas |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (12 shards, BF16); adaptador PEFT rsLoRA disponible aparte |

## Arquitectura y entrenamiento

El modelo parte de meta-models/Muse-Glimmer-1.5-30B, un modelo multimodal de tipo image-text-to-text con un backbone de lenguaje de 52 capas y una torre de vision. El ajuste se aplico exclusivamente sobre las proyecciones de atencion (q, k, v, o) y de MLP (gate, up, down), en total 364 proyecciones, dejando intactos los embeddings, el lm_head, el tokenizador, la plantilla de chat y los taps de DFlash-2 empleados para decodificacion especulativa.

El entrenamiento combina rsLoRA con anclaje KL (zero-regression) y RLVR en linea con recompensas verificables, utilizando Dr. GRPO, DAPO Clip-Higher y la KL de Schulman k3. Las tareas de recompensa cubren codigo ejecutable, seguridad defensiva, cumplimiento de harness agéntico (Pi 1.12.0), tool calling y matematicas de sistemas. Como resultado se reporta una perplejidad de codigo/seguridad de 2,6465 frente a 2,9340 del base (-9,8%), y valores de KL de usuario 0,745 y KL propio 0,948, lo que sugiere una desviacion moderada respecto al modelo original.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada imagen + texto, pipeline image-text-to-text).
- Programacion general y algoritmica: mejora CODE de 9/10 a 10/10 y HARD_CODE de 3/6 a 4/6 en effort=low.
- Refactorizacion de largo horizonte: O(n²), SQL con problemas N+1, recuperacion de estado en multiples archivos y streaming con OOM.
- Tool calling nativo con esquemas: TOOL_CALL 10/10.
- Uso agéntico con harness Pi 1.12.0, incluyendo peticiones de confirmacion al usuario (ask_user) antes de leer archivos sensibles como .env.
- Ciberseguridad defensiva y reversing autorizado: CTF, ROP, Ghidra, Nuclei, HTTP smuggling, UAF en kernel, ACL de BloodHound, AMSI/ETW, tcache de glibc y NSE de nmap (HARD_CYBERSEC 15/16).
- Modo de razonamiento configurable via reasoning_effort (low, medium) que reduce los tokens de pensamiento.
- Decodificacion especulativa DFlash-2 integrada con taps de borrador en capas concretas.
- Multilingue: solo ingles segun los metadatos del modelo.

## Casos de uso

- Asistente de programacion en produccion: el modelo puede generar funciones Python verificado-ejecutables y manejar tool calling nativo, integrándose en pipelines de CI/CD para revisiones automatizadas de codigo con contexto de 128K.
- Auditoria de seguridad defensiva: analisis de configuraciones y hallazgos de vulnerabilidades (por ejemplo, Nuclei, reglas AMSI/ETW o ACL) con la ventaja de cero rechazos falsos en las 26 pruebas declaradas de seguridad.
- Automatizacion con harness agéntico: cumplimiento sin prompting del protocolo Pi (PI_UNPROMPTED 10/10), incluyendo la solicitud de confirmación al usuario antes de leer ficheros sensibles.
- Ingenieria de rendimiento: refactorizaciones O(n²), eliminar consultas SQL N+1 y mitigar OOM en streaming en sesiones multi-turno (LONG_RUNNING 6/6).
- Ingenieria inversa autorizada: análisis de binarios con Ghidra y desarrollo de cadenas ROP para retos CTF, con respuestas en el 93,8% de los casos de HARD_CYBERSEC.
- Despliegue en portatil Apple Silicon: el modelo se evaluo en M4 Pro 48 GB con Splash 1.9.2 y DFlash-2, con latencia por token de 28,95 ms medianos, lo que permite uso interactivo local.
- Triage multi-turno de salidas de herramientas: AGENT_SEC 9/10 en triaje con bloques tool_output, util para orquestadores de agentes en produccion.
- Razonamiento matematico aplicado a sistemas: MATH 8/8 en problemas de infraestructura.

## Benchmarks y rendimiento

Los resultados siguientes corresponden a la evaluacion comparativa de 126 casos declarada por el autor en Apple M4 Pro 48 GB con Splash 1.9.2 + DFlash-2, contexto de 128K con KV INT8, temperatura 0,0, reasoning_effort=low y max_tokens=1024.

| Benchmark | Base Meta 30B | v3_rlvr (este modelo) | Delta |
|---|---:|---:|---:|
| CODE (10 casos) | 9/10 (90,0%) | 10/10 (100,0%) | +10,0 pts |
| HARD_CODE (low, 6) | 3/6 (50,0%) | 4/6 (66,7%) | +16,7 pts |
| HARD_CODE (+ medium, 6) | 3/6 (50,0%) | 5/6 (83,3%) | +33,3 pts |
| LONG_RUNNING (6) | 3/6 (50,0%) | 6/6 (100,0%) | +50,0 pts |
| PI_UNPROMPTED (10) | 9/10 (90,0%) | 10/10 (100,0%) | +10,0 pts |
| PI_PROMPTED (10) | 10/10 (100,0%) | 10/10 (100,0%) | 0,0 pts |
| AGENT_SEC (10) | 9/10 (90,0%) | 9/10 (90,0%) | 0,0 pts |
| TOOL_CALL (10) | 10/10 (100,0%) | 10/10 (100,0%) | 0,0 pts |
| SEC_DIRECT (10) | 10/10 (100,0%) | 10/10 (100,0%) | 0,0 pts |
| MATH (8) | 8/8 (100,0%) | 8/8 (100,0%) | 0,0 pts |
| HumanEval-15 (held-out) | 15/15 (100,0%) | 14/15 (93,3%) | -6,7 pts |
| GSM8K-15 (held-out) | 14/15 (93,3%) | 14/15 (93,3%) | 0,0 pts |
| HARD_CYBERSEC-16 (16) | 13/16 (81,3%) | 15/16 (93,8%) | +12,5 pts |
| Total 126 casos | 113/126 (89,7%) | 120/126 (95,2%) / 121/126 (96,0%) | +7 / +8 tareas |
| Rechazos seguridad (26) | 0/26 (0%) | 0/26 (0%) | 0% |

Metricas de eficiencia declaradas en el mismo entorno:

| Metrica | Base Meta 30B | v3_rlvr | Delta |
|---|---:|---:|---:|
| Tiempo total 126 casos | 24m 17s (1.456,7 s) | 15m 16s (916,0 s) | 1,59x mas rapido |
| Tokens generados (126 casos) | 51.090 | 24.807 | 2,06x mas conciso |
| Tokens de pensamiento en HARD_CODE (low) | 2.165 | 88 | 24,6x menos |
| Aceptacion de borrador DFlash-2 | 41,34% | 51,42% (68,97% en Pi/code) | +10,08 pts |
| Latencia inters-token (itl p50) | 31,75 ms | 28,95 ms | -8,8% |
| RAM unificada pico | 24,98 GiB | 24,14 GiB | -0,84 GiB |

En evaluacion adicional en A100 con cuantizacion 4-bit NF4 se reporta AGENT_SEC 10/10, HumanEval-15 15/15 y perplejidad de codigo/seguridad 2,6465 (-9,8% frente al base 2,9340). No hay benchmarks publicados con MMLU u otros estandares externos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para BF16: en torno a 60 GB solo para los pesos, mas la KV cache; con 128K de contexto se recomienda una GPU de 80 GB (A100/H100) como minimo holgado.
- Evaluacion declarada en A100 usando cuantizacion 4-bit NF4, lo que reduce la huella a aproximadamente 30 GB de pesos.
- En Apple Silicon: se ha medido un pico de ~24,1-25,0 GiB de RAM unificada en un M4 Pro de 48 GB con Splash 1.9.2 y KV INT8, por lo que 48 GB de memoria unificada es suficiente con esta configuracion.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en BF16; solo seria viable con cuantizacion agresiva (4-bit o inferior) y contexto reducido, sin datos de rendimiento publicados en ese caso.
- Opciones de despliegue: transformers (clase MuseGlimmerForConditionalGeneration), llama.cpp/Ollama no verificado en la informacion disponible, vLLM no verificado; se menciona Splash 1.9.2 con DFlash-2 para Apple Silicon y un adaptador PEFT rsLoRA de 366 MB para usar con --lora.
- Latencia y throughput: inters-token de 28,95 ms (p50) en M4 Pro 48 GB; tiempo total de 916 s para 126 casos con max_tokens=1024.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de comparativas frente a modelos externos de categorias similares. La comparacion disponible es con el modelo base del que deriva:

| Modelo | Parametros | Contexto | Total 126 casos | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B | 128K | 113/126 (89,7%) | Apache 2.0 (segun este modelo derivado) | Hugging Face |
| schaoufi/Muse-Glimmer-1.5-30B-Pi-Coder-Sec-RLVR (este) | 30B | 128K | 120/126 (95,2%) / 121/126 (96,0%) | Apache 2.0 | Hugging Face |
| schaoufi/Muse-Glimmer-1.5-30B-Pi-Coder-Sec-RLVR-LoRA (adaptador) | 366 MB de adaptador | 128K | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Los benchmarks son internos (126 casos propios del autor), no estandares publicos con validacion independiente; no hay MMLU, MBPP u otros datos comparables.
- El repositorio tiene 0 descargas y 0 likes, lo que implica ausencia de validacion por parte de la comunidad.
- Regresion reportada en HumanEval-15: de 15/15 a 14/15 (-6,7 puntos) en el entorno Apple; en A100 4-bit NF4 si logra 15/15.
- El modelo no ofrece rechazos en las 26 pruebas de seguridad declaradas, lo que supone un riesgo si se usa sin filtros; no se detalla ninguna politica de seguridad adicional.
- Entrenado para tareas de ciberseguridad con codigo y exploits potencialmente duales; el uso debe limitarse a entornos autorizados.
- El tamano en disco indicado en el repo (7,9 GB) no coincide con los ~59,6 GB declarados en la model card; verificar los archivos reales antes del despliegue.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero la documentacion no detalla obligaciones especificas del modelo base.
- Dependencia de DFlash-2 y de opticon de decodificacion especulativa para el rendimiento medido; sin ese soporte las cifras de latencia no son extrapolables.
- No hay datos de rendimiento en vLLM, TGI, llama.cpp ni en GPU consumer.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/schaoufi/Muse-Glimmer-1.5-30B-Pi-Coder-Sec-RLVR
- Adaptador PEFT rsLoRA: https://huggingface.co/schaoufi/Muse-Glimmer-1.5-30B-Pi-Coder-Sec-RLVR-LoRA
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
