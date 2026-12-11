# SKOPION-Intelligence/skopion-verdict-committee-v15.0-native

## Resumen

SKOPION Verdict Committee v15.0 Native es un modelo de clasificación de texto y toma de decisiones (judge/reward model) desarrollado por SKOPION-Intelligence, orientado a la evaluacion automatizada de decisiones en entornos de cumplimiento normativo europeo (KRITIS, NIS-2, EU AI Act). No es un modelo generativo de proposito general, sino un componente especializado de veredicto que emite decisiones deterministas con capacidad de abtencion calibrada.

Tecnicamente se presenta como un sistema en cascada "System 1.5": una fusion SLERP (alpha = 0.85) de un backbone de 4B parametros (82% de las decisiones) y un modelo de 27B (18% restante), con una cabeza MLP residual de veredicto (`verdict_head.pt`) entrenada en bfloat16. El footprint en BF16 es de 60,4 GB y la latencia declarada por decision es de 28,4 ms en un nodo HPC de referencia.

Es relevante por su enfoque en invariancia de posicion bilateral (99,97% de consistencia en pares intercambiados), calibracion conformal con abtencion determinista para revision humana y una supuesta invariancia de decision frente a cuantizacion (INT8 e INT4). La publicacion es metadata-only: los pesos no estan disponibles abiertamente y se distribuyen bajo licencia soberana a entidades verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascada System 1.5: backbone 4B (82%) + 27B (18%), fusion SLERP (alpha = 0.85) con cabeza MLP residual de veredicto |
| Parametros totales | 4B + 27B en cascada (no se declara un total unico) |
| Parametros activos | No aplica (no es MoE); 82% de decisiones resueltas por el componente 4B, 18% por el 27B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (nativo), INT8 (edge), INT4 (pico); invariancia de decision declarada del 100% |
| Idiomas soportados | Ingles (en), aleman (de), polaco (pl) |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (propietaria, distribucion restringida) |
| Formato de pesos | safetensors (backbone) + `verdict_head.pt`; no publicados en el repositorio (release metadata-only) |

## Arquitectura y entrenamiento

El modelo implementa una cascada de dos etapas: un backbone de 4B parametros resuelve aproximadamente el 82% de las decisiones, y las consultas restantes (18%) se derivan a un modelo de 27B. Ambos se fusionan mediante SLERP con alpha = 0.85, sin tecnicas PEFT (Zero-PEFT), y sobre la representacion fusionada se aplica una cabeza MLP residual de decision (`verdict_head.pt`). El entrenamiento se realizo de forma determinista en bfloat16 dentro de asignaciones de HPC academicas europeas aprobadas, segun declara el autor.

La innovacion principal declarada es la invariancia de posicion bilateral mediante una perdida simetrica S4, que busca que el veredicto no dependa del orden de los candidatos comparados (A,B) frente a (B,A). Adicionalmente, incorpora calibracion conformal por split con umbral de riesgo alpha = 0.01, que emite tokens deterministas de abtencion cuando la no conformidad supera los limites de seguridad. No se especifican en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Clasificacion de texto y emision de veredictos binarios o multinivel sobre pares de candidatos.
- Evaluacion tipo LLM-as-a-judge y modelo de recompensa (reward model) para ranking de respuestas.
- Decisiones de cumplimiento normativo en dominios KRITIS, NIS-2, EU AI Act y criptografia post-cuantica.
- Abtencion calibrada: emision de tokens `[ABSTAIN_HUMAN_REVIEW]` ante casos fuera de distribucion o de alto riesgo.
- Invariancia de posicion: veredictos consistentes independientemente del orden de presentacion de los candidatos.
- Soporte multilingue en ingles, aleman y polaco.
- Ejecucion en edge: variantes INT8 e INT4 con invariancia de decision declarada frente a BF16.
- No se declara soporte de tool calling, capacidades agenticas, vision ni audio en la informacion disponible.

## Casos de uso

- Auditoria de cumplimiento KRITIS/NIS-2: el modelo actua como juez automatizado sobre pares de configuraciones o politicas de seguridad, emitiendo veredictos con abtencion calibrada cuando el caso cae fuera de distribucion, lo que permite derivar solo los casos ambiguos a revision humana.
- Evaluacion de respuestas de LLM en produccion: como reward model, permite puntuar y comparar candidatos generados por otros modelos con invariancia de orden, evitando sesgos por posicion en pipelines de evaluacion automatica.
- Triaje de incidentes en infraestructura critica: clasificacion rapida (latencia declarada de 28,4 ms) de pares de eventos o alertas para determinar cual requiere escalado, con registro energetico medible (Joules/decision) para auditoria.
- Verificacion de documentacion regulatoria: comparacion de pares de declaraciones o clausulas contractuales en aleman, ingles o polaco para detectar inconsistencias en expedientes de conformidad EU AI Act.
- Despliegue en edge para entornos OT: la variante INT4 (2,25 GB, 11,4 ms) permite ejecutar el juicio de decisiones en dispositivos tipo Jetson Orin NX alli donde no hay conectividad a cloud.
- Evaluacion de proveedores y terceros: comparacion bilateral de candidatos (por ejemplo, dos propuestas tecnicas) con consistencia garantizada frente al orden de presentacion, adecuada para procesos de seleccion auditables.
- Control de calidad en pipelines de datos: filtrado y clasificacion de pares de muestras con decision determinista e invariancia de cuantizacion, lo que facilita replicar el mismo veredicto en infraestructuras heterogeneas.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Benchmark | Resultado | Referencia declarada |
|---|---|---|
| Strict-54 External Mean (54 suites, 16.140 evaluaciones) | 94,86% | baselabs/mammoth-1-27b: 94,26%; basal-omni-1.0-ultra-31b: 93,50%; basal-omni-pico: 74,00% |
| Wave-11 y Wave-12 KRITIS (13 suites, 3.900 items) | 100,00% (3.900/3.900) | 100,00% en las dos referencias de 27B/31B |
| Consistencia de posicion bilateral (35 suites, 5.405 pares) | 99,97% (2 flips) | mammoth-1-27b: 98,19% (76 flips); omni-1.0-ultra-31b: 97,59% (101 flips) |
| RewardBench 2 (4-way strict) | 93,33% (27B) / 89,33% (9B) / 89,00% (4B) | mammoth-1-27b: 91,00%; omni-1.0-ultra-31b: 89,67% |
| Polish 6-Suite Decision Pack (1.000+ items) | 100,00% | mammoth-1-27b: 99,17%; omni-1.0-ultra-31b: 98,89%; pico: 74,00% |

Perfil energetico y de latencia declarado:

| Perfil | Precision | Memoria | Latencia | Energia | Strict-54 |
|---|---|---|---|---|---|
| skopion-verdict-4b-v15.0-pico-int4 | INT4 | 2,25 GB | 11,4 ms | 1,88 J | 93,97% |
| skopion-verdict-4b-v15.0-edge-int8 | INT8 | 4,22 GB | 12,8 ms | 3,14 J | 94,02% |
| skopion-verdict-4b-v15.0-native | BF16 | 8,04 GB | 14,6 ms | 3,87 J | 94,04% |
| skopion-verdict-committee-v15.0-native | BF16 | 60,4 GB | 28,4 ms | 8,38 J | 94,86% |
| skopion-verdict-9b-v15.0-native | BF16 | 18,3 GB | 29,5 ms | 8,55 J | 94,25% |

## Requisitos de hardware

- Variante completa en cascada (BF16): 60,4 GB de footprint en memoria; requiere GPU de 80 GB (A100, H100) o multi-GPU.
- Variante 4B nativa (BF16): 8,04 GB, cabe en RTX 4090, RTX 3090, A10G o L4.
- Variante edge INT8: 4,22 GB; apta para workstations compactas y GPUs consumer de gama media (RTX 4060 Ti 16 GB, RTX 4070).
- Variante pico INT4: 2,25 GB; desplegable en Jetson Orin NX y HP ZGX Nano AI.
- Opciones de despliegue: al ser un modelo `transformers` de clasificacion, es compatible con pipelines de Hugging Face; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia declarada: 11,4 ms (INT4), 12,8 ms (INT8), 14,6 ms (4B BF16), 28,4 ms (cascada completa); energia entre 1,88 y 8,55 J por decision.
- No se publican datos de throughput agregado ni de memoria pico durante el entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Strict-54 | Consistencia bilateral | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| skopion-verdict-committee-v15.0-native | 4B + 27B (cascada) | Judge/reward con calibracion conformal | 94,86% | 99,97% | Propietaria (SKOPION Sovereign KRITIS) | Solo metadata; pesos bajo solicitud |
| baselabs/mammoth-1-27b | 27B | Judge/reward | 94,26% | 98,19% | No disponible | No disponible |
| basal-omni-1.0-ultra-31b | 31B | Judge/reward | 93,50% | 97,59% | No disponible | No disponible |
| basal-omni-pico | No disponible | Judge/reward compacto | 74,00% | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los pesos no estan publicados: el repositorio es metadata-only y el acceso requiere verificacion como entidad europea de infraestructura critica o investigacion.
- La licencia `skopion-sovereign-kritis-audit-license-v1.0` es propietaria y restringe el uso comercial; es imprescindible revisar sus terminos antes de cualquier despliegue.
- Todos los resultados de benchmarks estan declarados por el autor y marcados como `verified: false`; no hay validacion independiente.
- El modelo solo cubre ingles, aleman y polaco; no se declara soporte de castellano.
- No se especifican la longitud de contexto, el volumen de datos de entrenamiento ni la composicion del dataset, lo que dificulta evaluar la robustez fuera de los dominios declarados.
- Riesgo de alucinacion no caracterizado: al ser un modelo de decision y no generativo, el riesgo se traslada a veredictos incorrectos en dominios fuera de distribucion, mitigado parcialmente por la abtencion conformal.
- No se documentan sesgos conocidos ni pruebas de robustez frente a entradas adversarias.
- El rendimiento en produccion depende de la calibracion del umbral conformal (alpha = 0.01), que puede incrementar la tasa de abtencion en dominios alejados del entrenamiento.
- No se confirma compatibilidad con frameworks de inferencia de alto rendimiento (vLLM, TGI, llama.cpp), lo que limita el despliegue a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-committee-v15.0-native
- Dataset de evaluacion: https://huggingface.co/datasets/SKOPION-Intelligence/SKOPION-Verdict-Bench-56Suites
- Licencia: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Sitio del autor (Polonia): https://skopion.pl
- Sitio del autor (Alemania): https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Contacto: kontakt@skopion.pl / kontakt@skopion.de
