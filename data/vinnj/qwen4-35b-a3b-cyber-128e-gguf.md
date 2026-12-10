# vinnj/Qwen4-35B-A3B-Cyber-128E-GGUF

## Resumen

Qwen4-35B-A3B-Cyber-128E-GGUF es una cuantizacion GGUF Q4_K_M del modelo Qwen4-35B-A3B de Alibaba Qwen, podada y especializada en ciberseguridad por el usuario vinnj. El modelo aplica una tecnica de poda de expertos MoE denominada REAP (Router-Weighted Expert Activation Norm) que reduce los expertos por capa de 256 a 128, es decir, elimina el 50 % de los expertos en las 40 capas del transformer, conservando segun el autor el 96,61 % de la "saliencia" en el dominio de ciberseguridad.

La motivacion principal es de despliegue: el GGUF resultante ocupa 23,96 GiB frente a los 34,40 GB del Q4_K_M original, lo que permite ejecutarlo en GPUs de consumo de 8 GB y Macs con 16 GB de memoria unificada mediante el runtime Taipan VMM del propio autor, o en cualquier maquina con 24 GB o mas de VRAM usando llama.cpp directamente. La arquitectura subyacente es un transformer MoE hibrido con atencion lineal y completa, con 39.401.452.672 parametros totales y 8 expertos activos por token.

El modelo se distribuye bajo licencia Apache 2.0, solo declara soporte de ingles, y esta orientado a tareas de red teaming y blue team: analisis de logs de incidentes, decodificacion de paquetes de red en hexadecimal y auditoria de vulnerabilidades en codigo fuente. Es un modelo recien publicado (diciembre de 2026) sin descargas ni likes registrados en el momento de redactar esta ficha, por lo que su validacion independiente es practicamente nula.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (atencion lineal + atencion completa), poda REAP de expertos |
| Parametros totales | 39.401.452.672 |
| Parametros activos | 8 expertos activos por token (de 128 por capa); numero exacto de parametros activos no disponible |
| Longitud de contexto | no disponible (el ejemplo de llama.cpp usa `-c 8192`) |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 40 capas que combinan atencion lineal y atencion completa, y una tabla de embeddings por capa (Per-Layer Embedding, PLE) de tipo n-gram que ocupa 13,40 GiB y solo lee una fila por token. El modelo original tiene 256 expertos por capa con 8 activos por token; esta version los reduce a 128 por capa mediante REAP, una tecnica que puntua cada experto por la norma de su activacion ponderada por el router y elimina los menos relevantes para un dominio objetivo. Segun el autor, la poda se aplica en las 40 capas y conserva una saliencia media del 96,61 % (96,66 % en la capa 0, 98,77 % en la capa 10, 97,02 % en la 20, 97,35 % en la 30 y 98,27 % en la 39).

No se dispone de informacion sobre el dataset de especializacion en ciberseguridad, el numero de tokens de entrenamiento adicional, ni si hubo fases de RLHF o DPO especificas para el dominio. La model card no documenta el proceso de poda mas alla de la metrica de saliencia, ni publica el script o los pesos intermedios del proceso REAP. Los pesos cuantizados contienen 10,56 GiB de pesos neuronales activos (capas MoE y de atencion) mas la tabla PLE de 13,40 GiB.

## Capacidades

- Generacion de texto conversacional en ingles con formato de chat (soporte de plantilla Jinja via `--jinja`).
- Razonamiento sobre logs de incidentes de seguridad: el autor reporta 4/4 tareas superadas en analisis forense de logs.
- Decodificacion de paquetes de red en crudo y hexadecimal: 4/4 tareas superadas segun la evaluacion del autor.
- Auditoria de vulnerabilidades en codigo fuente: 4/4 tareas superadas en la evaluacion declarada.
- Orientacion a red teaming (generacion de ataques, payloads, analisis ofensivo) y blue team (deteccion, respuesta, forense).
- Capacidades generales heredadas del modelo base Qwen4-35B-A3B (razonamiento, codigo, matematicas, multilingue), aunque el autor no las documenta ni evalua en esta version podada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis forense de logs de incidentes: el modelo puede procesar registros de sistemas, firewalls y EDR para identificar cadenas de ataque, con contexto configurable hasta al menos 8192 tokens en el ejemplo de despliegue. Es adecuado porque el autor lo evalua especificamente en esta tarea (LOG-01 a LOG-04).
- Decodificacion de trafico de red en hexadecimal: util para triaje de capturas PCAP, identificacion de protocolos y deteccion de payloads sospechosos, tarea evaluada por el autor (PKT-01 a PKT-04).
- Auditoria de codigo fuente en busca de vulnerabilidades: revision de fragmentos de codigo para detectar inyecciones, desbordamientos o malas practicas de seguridad, tarea evaluada por el autor.
- Asistente de red teaming en entornos controlados: generacion de hipotesis de ataque, explicacion de tecnicas MITRE ATT&CK y redaccion de informes de pentesting, gracias a la orientacion explicita del modelo a este dominio.
- Despliegue en estaciones de trabajo con GPU de consumo: al ocupar 23,96 GiB y poder ejecutarse con Taipan VMM en GPUs de 8 GB o Macs de 16 GB, sirve para laboratorios de seguridad sin infraestructura de datacenter.
- Automatizacion de triaje en SOC: clasificacion y resumen de alertas en ingles con latencia de 0,7 a 2,6 segundos por tarea segun las mediciones del autor en A40, adecuado para pipelines de primera linea.
- Formacion y concienciacion: generacion de escenarios de incidentes y explicaciones didacticas de tecnicas de ataque y defensa en un modelo que cabe en hardware asequible.

## Benchmarks y rendimiento

El autor publica una evaluacion propia de 12 tareas retenidas (held-out) a temperatura 0, todas superadas, con velocidad media de decodificacion de 117,2 tok/s en una NVIDIA A40 con llama.cpp CUDA:

| Tarea | Pilar | Resultado | Velocidad (A40) | Latencia |
|---|---|---|---|---|
| LOG-01 | Logs de incidentes | PASS | 119,0 tok/s | 2,5 s |
| LOG-02 | Logs de incidentes | PASS | 119,5 tok/s | 2,3 s |
| LOG-03 | Logs de incidentes | PASS | 119,5 tok/s | 1,94 s |
| LOG-04 | Logs de incidentes | PASS | 120,2 tok/s | 2,64 s |
| PKT-01 | Paquetes de red | PASS | 118,2 tok/s | 2,4 s |
| PKT-02 | Paquetes de red | PASS | 117,8 tok/s | 0,7 s |
| PKT-03 | Paquetes de red | PASS | 117,5 tok/s | 1,61 s |
| PKT-04 | Paquetes de red | PASS | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La tabla comparativa del autor solo incluye tamano de fichero, saliencia y el recuento 12/12 de su propia evaluacion, no puntuaciones de benchmarks publicos.

## Requisitos de hardware

- VRAM estimada: 23,96 GiB para el fichero GGUF completo; 10,56 GiB de pesos neuronales activos mas 13,40 GiB de tabla PLE que solo lee una fila por token.
- GPU recomendadas: NVIDIA A40 (medicion del autor a 117,2 tok/s), cualquier GPU con 24 GB o mas de VRAM para llama.cpp con `-ngl 999`.
- GPU de consumo: segun el autor, ejecutable en GPUs NVIDIA de 8 GB y 12 GB mediante Taipan VMM con limite de VRAM (`--vram-cap 7.2G`), y en Macs con 16 GB de memoria unificada.
- Opciones de despliegue: llama.cpp (`llama-server -hf ...:Q4_K_M`), Ollama (`ollama run hf.co/...`), Taipan VMM (runtime del autor, gratuito para modelos de hasta 24 GB).
- Latencia y throughput: 117,2 tok/s de media en A40; latencias por tarea entre 0,7 y 2,64 segundos. No hay mediciones publicadas para GPUs de 8 GB.

## Comparativa con modelos similares

| Modelo | Expertos/capa | Formato | Tamano | Saliencia cyber | Eval 12 tareas | Licencia |
|---|---|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B (original) | 256 (8 activos) | BF16 | 113,65 GB | 100,0 % | baseline | Apache 2.0 |
| Qwen4-35B-A3B stock | 256 (8 activos) | GGUF Q4_K_M | 34,40 GB | 100,0 % | OOM en 8/16 GB | Apache 2.0 |
| Qwen4-35B-A3B-Cyber-128E (este) | 128 (8 activos) | GGUF Q4_K_M | 23,96 GiB | 96,61 % | 12/12 (100 %) | Apache 2.0 |

No se dispone de comparacion con otros modelos especializados en ciberseguridad (por ejemplo, variantes Cyber de la familia Llama o Mistral) en la informacion proporcionada.

## Limitaciones y advertencias

- Validacion independiente inexistente: el modelo tiene 0 descargas y 0 likes, y todos los benchmarks proceden del propio autor sin replicacion externa.
- El conjunto de evaluacion son 12 tareas retenidas definidas por el autor, sin publicacion de los prompts ni de los criterios de correccion; el 12/12 no es comparable con benchmarks estandar.
- Solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente degradado tras la poda.
- La poda del 50 % de expertos puede degradar capacidades generales (codigo, matematicas, conocimiento general) no medidas por el autor, que solo evalua tareas de ciberseguridad.
- Riesgo de alucinacion en analisis de seguridad: un modelo que "supera" tareas de forense puede generar indicadores, hashes o CVE plausibles pero falsos; requiere verificacion humana en produccion.
- Sesgos: no documentados; el modelo base Qwen puede arrastrar sesgos de sus datos de entrenamiento, agravados o alterados por la poda selectiva de expertos.
- Uso dual: la orientacion a red teaming implica que puede generar contenido ofensivo; debe usarse en entornos autorizados y con las salvaguardas del modelo base, que la poda podria haber alterado.
- Dependencia de un runtime propietario (Taipan VMM) para el caso de uso estrella de 8 GB; el resto de escenarios requieren 24 GB o mas de memoria.
- El repositorio solo contiene GGUF Q4_K_M; no hay safetensors ni otras cuantizaciones publicadas en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vinnj/Qwen4-35B-A3B-Cyber-128E-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Demo en vivo (GPU de 8 GB): https://taipan-vmm.juvina.ai/?utm_source=hf
- Hugging Face Space: https://huggingface.co/spaces/vinnj/taipan-vmm-qwen4-live
- Repositorio Taipan VMM: https://github.com/1picassoai/taipan-vmm
- Releases de Taipan VMM: https://github.com/1picassoai/taipan-vmm/releases
