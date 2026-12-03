# RMDWLLC/Jah-9.0

## Resumen

Jah 9.0 es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por RMDW LLC, presentado como su motor de IA "soberana" de pesos abiertos orientado a ciberseguridad de confianza cero, forense de incidentes e ingenieria de software empresarial multi-turno. El modelo se distribuye en formato nativo OCP MXFP4 con un total de 598.084.051.320 parametros (unos 598 mil millones) repartidos en 65 shards de safetensors que suman 332 GB en disco. Emplea una arquitectura hibrida de 64 capas con 136 expertos enrutados por capa MoE, enrutamiento top-8 mas un experto denso compartido, y atencion hibrida de ventana deslizante local combinada con atencion global.

La propuesta central del autor es ofrecer razonamiento de nivel frontier para seguridad defensiva y ejecucion de herramientas multi-turno sin sacar datos de la red del cliente, es decir, inferencia totalmente offline. Segun la model card, el modelo se ha post-entrenado internamente sobre hardware propio en tres etapas verificadas de RLVR (Reinforcement Learning with Verifiable Rewards) y trayectorias agenticas multi-turno. Declara una ventana de contexto nativa de 1 millon de tokens.

El modelo es relevante por su enfoque en dominios muy especificos (forense de incidentes, remediacion de vulnerabilidades, auditorias de IAM y Kubernetes, uso de herramientas empresariales) y por su empaquetado para despliegue en hardware de gama alta, incluyendo una variante MLX para Apple Silicon. No obstante, la mayor parte de las cifras de rendimiento provienen exclusivamente de la model card del autor y no de evaluaciones independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Mixture-of-Experts (64 capas, 136 expertos enrutados por capa MoE, top-8 activo + experto denso compartido, atencion local de ventana deslizante + atencion global) |
| Parametros totales | 598.084.051.320 (~598 mil millones) |
| Parametros activos | no disponible (top-8 de 136 expertos por capa; el numero exacto de parametros activos no se especifica) |
| Longitud de contexto | 1.000.000 tokens (ventana nativa, segun la model card) |
| Tipos de cuantizacion | MXFP4 nativo (OCP MXFP4); variante Q8-dense en el kit MLX; tag de 8-bit |
| Idiomas soportados | Ingles (en) |
| Licencia | open-weights-license (license: other, con LICENSE.md propio) |
| Formato de pesos | safetensors (65 shards, MXFP4); variante MLX para Apple Silicon |

## Arquitectura y entrenamiento

Jah 9.0 es un transformer MoE hibrido de 64 capas. Cada capa MoE contiene 136 expertos enrutados con enrutamiento top-8 mas un experto denso compartido, lo que reduce el coste computacional por token en comparacion con un modelo denso del mismo tamano total. La atencion combina ventanas deslizantes locales con atencion global, un patron habitual para extender el contexto hasta el millon de tokens declarado. Los pesos se distribuyen en formato nativo OCP MXFP4, lo que explica el tamano de 332 GB en disco para ~598B de parametros.

El post-entrenamiento se realizo, segun el autor, en tres etapas de RLVR (aprendizaje por refuerzo con recompensas verificables) sobre trayectorias agenticas multi-turno, con verificacion de ejecucion. La model card menciona dos iteraciones identificadas como `v2-rlvr` y `v4-agentic` (champion). No se detalla el volumen de tokens de preentrenamiento, la composicion del dataset, ni si hubo RLHF o DPO adicionales. Tampoco se documentan innovaciones como decodificacion especulativa en el modelo base, aunque el kit MLX si la menciona para inferencia en Apple Silicon.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento orientado a ciberseguridad defensiva: deteccion, respuesta a incidentes de ransomware, forense de compromiso de cuentas en Microsoft 365 y remediacion de vulnerabilidades OWASP/CWE.
- Auditorias de seguridad en la nube: IAM y RBAC de Kubernetes.
- Analisis de seguridad de memoria en C con verificacion bajo AddressSanitizer.
- Tool calling / function calling, con soporte declarado para entornos MCP (Model Context Protocol).
- Razonamiento agentico multi-paso y ejecucion de herramientas en entornos empresariales (forense SQL sobre SIEM, remediacion full-stack de AppSec).
- Generacion de codigo y tareas de ingenieria de software.
- Capacidad de contexto largo (hasta 1M tokens) para ingesta de logs, codigo y telemetria.
- "Disciplina de silencio" operativa: respuestas tecnicas directas sin relleno ni comentarios no solicitados (evaluado en la suite propia del autor).
- Capacidades multilingues: limitadas al ingles segun los metadatos.

## Casos de uso

- Forense de incidentes de seguridad: el modelo puede ingerir logs, telemetria de endpoints y trazas de SIEM en su ventana de hasta 1M tokens para reconstruir la linea temporal de un compromiso y proponer contencion, manteniendo todos los datos dentro del perimetro de la red.
- Respuesta a incidentes de ransomware: analisis de artefactos de endpoint y generacion de pasos de remediacion verificables, aprovechando su entrenamiento especifico en este dominio.
- Auditoria de IAM y RBAC de Kubernetes: revision de politicas y manifiestos para detectar privilegios excesivos o configuraciones inseguras, con salida directamente accionable.
- Remediacion de vulnerabilidades en codigo: identificacion y parcheo de fallos OWASP/CWE en repositorios, con soporte para validacion de parches ejecutables y pruebas bajo AddressSanitizer en codigo C.
- Agente de ingenieria de software multi-turno: integracion en pipelines internos donde el modelo encadena llamadas a herramientas (consulta a bases de datos, ejecucion de tests, edicion de codigo) sin exponer el codigo fuente a APIs externas.
- Asistente de operaciones sobre SIEM con SQL: traduccion de preguntas de analistas a consultas SQL sobre el SIEM y analisis de resultados en conversaciones multi-turno.
- Despliegue en entornos regulados o air-gapped: organizaciones que no pueden enviar datos a la nube pueden ejecutar el modelo en 4x RTX PRO 6000 Blackwell o en un Mac Studio de 512 GB, segun las cifras del autor.

## Benchmarks y rendimiento

Los datos siguientes provienen exclusivamente de la model card del autor. No se han publicado resultados de benchmarks independientes en la informacion disponible. Las evaluaciones se declaran deterministas (temperature=0.0) sobre suites propias bloqueadas.

| Suite (holdout del autor) | Tamano | Resultado Jah 9.0 | Referencia indicada |
|---|---:|---:|---|
| Locked Unseen Cyber-40 | 40 | 39/40 (97,5%) | Claude Opus 5.5: 38/40 (95,0%); Jah 8.0 (26B): 36/40 (90,0%) |
| Hard Adversarial Security-38 | 38 | 32/38 (84,2%) | v2-rlvr: 22/38 (57,9%) |
| Unseen Multi-Turn Enterprise Tool-Use-30 | 30 | 28/30 (93,3%) | v2-rlvr: 10/30 (33,3%) |
| Business & Coding Silence | 8 | 8/8 (100%) | v2-rlvr: 5/8 (62,5%) |

Desglose declarado dentro de las suites: 10/10 en Detection Engineering, 10/10 en Endpoint Ransomware IR, 10/10 en forense M365 BEC, 9/10 en parcheo de vulnerabilidades, 10/10 en Cloud IAM/K8s, 11/12 en CVEs de memoria en C verificados con ASan, 11/16 en AppSec, 10/10 en forense SQL SIEM, 5/5 en auditorias MCP y 13/15 en remediacion full-stack.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/disco: los pesos MXFP4 ocupan 332 GB en disco; el despliegue de referencia en GPU usa 4x NVIDIA RTX PRO 6000 Blackwell de 96 GB (384 GB en total), con SGLang SM120 Marlin y `--tp 4 --ep 4`.
- Apple Silicon: variante MLX ejecutable en un Mac Studio de 512 GB (M5 Ultra) con un RSS de 293 GB, usando Q8-dense y decodificacion especulativa.
- GPU consumer: no cabe en GPUs consumer convencionales (RTX 4090 de 24 GB, etc.) con los formatos documentados; no se mencionan cuantizaciones de menor precision que permitan reducir el footprint.
- Opciones de despliegue: SGLang (configuracion medida por el autor) y MLX nativo con servidor compatible con la API de OpenAI (kit `Jah-9.0-MLX`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido por el autor: 111,2 tok/s agregados en 4x RTX PRO 6000 Blackwell; 50,9 tok/s en tool calling, 36,4 tok/s en generacion de codigo y 24-36 tok/s en prosa en Mac Studio M5 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Jah 9.0 (RMDW LLC) | ~598B totales (MoE) | 1M | open-weights-license | Pesos abiertos en HF (332 GB) | Cifras de benchmark solo del autor |
| Claude Opus 5.5 | no disponible | no disponible | propietaria | API en la nube | Referencia citada por el autor: 38/40 en Cyber-40 |
| Jah 8.0 (RMDW LLC) | 26B | no disponible | no disponible | Pesos abiertos (familia anterior) | Referencia citada por el autor: 36/40 en Cyber-40 |

No se dispone en la informacion proporcionada de comparaciones con otros modelos abiertos de tamano similar (por ejemplo, familias MoE abiertas de ~500B) en parametros, contexto o rendimiento verificado de forma independiente.

## Limitaciones y advertencias

- Todos los resultados de benchmarks proceden de suites propias del autor, con graders propios y sin verificacion independiente; deben tratarse como afirmaciones del fabricante.
- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea limitado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente critico en dominios de seguridad donde una recomendacion erronea de remediacion puede tener consecuencias operativas.
- La licencia `open-weights-license` (license: other) se remite a un LICENSE.md propio; es imprescindible revisar sus terminos antes de cualquier uso comercial, ya que no es una licencia estandar tipo Apache o MIT.
- El footprint de 332 GB y la necesidad de 4x GPU de 96 GB o un Mac Studio de 512 GB limitan el despliegue a organizaciones con hardware de gama muy alta; no hay cuantizaciones ligeras documentadas.
- El numero de parametros activos no esta publicado, lo que dificulta estimar costes de inferencia y comparar eficiencia con otros MoE.
- No se documentan sesgos conocidos, composicion del dataset de entrenamiento ni proceso de alineacion mas alla del RLVR descrito, lo que reduce la auditabilidad del modelo.
- La fecha de creacion del repositorio (diciembre de 2026) y la referencia a "Claude Opus 5.5" deben contextualizarse; verificar la vigencia de los enlaces y artefactos antes de adoptar el modelo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RMDWLLC/Jah-9.0
- Variante MLX para Apple Silicon: https://huggingface.co/RMDWLLC/Jah-9.0-MLX
- Adaptador de post-entrenamiento (664 MB): https://huggingface.co/RMDWLLC/Jah-9.0-Adapter
- Pagina del producto: https://rmdw.ai/jah9
- Web de RMDW LLC: https://rmdw.ai
