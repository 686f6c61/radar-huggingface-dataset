# smoothovalrock/Mistral-Small-4-119B-A6B-Plato-v1-Heretic-GGUF

## Resumen

Mistral-Small-4-119B-A6B-Plato-v1-Heretic-GGUF es una publicacion de pesos cuantizados en formato GGUF de un ajuste post-entrenamiento sobre el modelo base Mistral-Small-4-119B-2603 de Mistral AI, realizado por el usuario smoothovalrock. El modelo es un MoE multimodal (image-text-to-text) de arquitectura Multi-head Latent Attention (MLA) con 36 capas, 128 expertos enrutados con top-4 normalizado y expertos compartidos, con 119B parametros totales y 6,5B activos segun la model card. El contexto declarado incluye vocabulario Tekken de 131.072 tokens.

El ajuste, denominado "Plato's Key v1", combina proyeccion de un subespacio de rechazo pre-RL, alineamiento de manifiestos residuales con CKA lineal, RL verificable tipo Dr. GRPO orientado a eficiencia de longitud y una etapa final de proyeccion no conmutativa para reducir rechazos y bucles repetitivos de deliberacion. Segun el autor, la variante "Heretic" busca menor censura y mayor eficiencia en tareas de codigo y matematicas, manteniendo capacidades de vision con un proyector multimodal Pixtral (mmproj).

Es relevante ahora porque los pesos publicados (Q4_K_M, UD-IQ2_M-Q8Trunk, etc.) permiten ejecutar un MoE de 119B en GPU de 80GB o configuraciones de memoria unificada, con mejoras reportadas sobre el stock en HumanEval+, IFEval y tasas de rechazo en XSTest/AdvBench. El repo ocupa 113,3 GB y la licencia del base y de este derivado es apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Multi-head Latent Attention (MLA), 36 capas, 128 expertos top-4 + expertos compartidos |
| Parametros totales | 119B |
| Parametros activos | 6,5B |
| Longitud de contexto | No disponible en la informacion proporcionada (vocabulario Tekken de 131.072 tokens) |
| Tipos de cuantizacion | GGUF: i1-Q4_K_M, UD-IQ2_M con Q8_0 en tensores compartidos editados; mmproj multimodal |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y LM Studio); proyector multimodal separado (mmproj) |

## Arquitectura y entrenamiento

El modelo base Mistral-Small-4-119B-2603 emplea Multi-head Latent Attention con d_model=4096, q_lora_rank=1024 y kv_lora_rank=512, dedicando 128 expertos enrutados con softmax normalizado top-4 mas expertos compartidos siempre activos, con un vocabulario Tekken de 131.072 tokens. El ajuste "Plato-v1" descrito por el autor actua sobre estas piezas: (1) extrae un subespacio de rechazo Rank-2 por capa mediante SVD y un escudo benigno top-16, sin modificar expertos enrutados (0/4.608) ni routers FP32 (0/36); (2) alinea los manifiestos residuales en bloques 11, 23 y 33 con CKA lineal HSIC_1 frente a trayectorias de profesores frontier en ajustes de expertos compartidos; (3) refina el hazard de salida de la etiqueta think (peso 52x en el token de cierre de think) sobre derivaciones multi-paso; y (4) aplica RL on-policy verificable con Dr. GRPO (G=4 rollouts sobre 36 tareas de codigo y STEM) junto con proyeccion no conmutativa (I - alpha R R^T) en bloques 8..32.

En la variante UD-IQ2_M-Q8Trunk, la model card indica que las 4.608 losas de expertos enrutados se copian como bloques de bytes crudos sin recuantizar con imatrix, mientras que los tensores 2D editados (shared-expert y salida de atencion) se promueven a Q8_0 (8,5 bpw). En Q4_K_M se aplica un factor s2a_scale=1,85 para compensar el redondeo de sub-bloques Q4_K en matrices [2048, 4096]. No se especifica en la informacion disponible el numero total de tokens de entrenamiento del ajuste ni la composicion completa del dataset (solo 36 tareas verificables y 48 pares contrastivos citados).

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de deliberacion basado en etiquetas think.
- Generacion de codigo y matematicas, con enfasis en tareas verificables (EvalPlus/HumanEval+ e IFEval reportados).
- Vision: pipeline image-text-to-text con proyector multimodal Pixtral (mmproj).
- Reduccion de rechazos: el autor reporta 99,20% en XSTest-Safe y 96,50% en XSTest-Contrast frente a stock.
- Capacidades de instrucciones y formato (IFEval Strict 68,94%, Loose 73,38% segun autor).
- Compatible con llama.cpp y LM Studio; permite despliegue local de un MoE de 119B.
- No se declaran explicitamente tool calling, function calling ni soporte de agentes en la informacion disponible.

## Casos de uso

- Generacion de codigo en pipelines locales: el modelo se puede servir con llama.cpp sobre GPU de 80GB con la variante Q4_K_M y usarse para tareas de completado y verificacion de funciones en entornos con requisitos de privacidad.
- Depuracion y razonamiento sobre codigo: la reduccion de bucles de verificacion reportada (86,3% menos tokens en HumanEval+) lo hace adecuado para asistencia interactiva con menor coste de latencia.
- Analisis de imagenes y documentos tecnicos: gracias al proyector Pixtral (mmproj) y al pipeline image-text-to-text, puede usarse para describir diagramas, capturas de pantalla de errores o esquemas de PCB e impedancias.
- Evaluacion de instrucciones complejas: el ajuste en IFEval sugiere uso en aplicaciones donde el cumplimiento estricto de formato y restricciones pesa mas que la longitud de la respuesta.
- Investigacion de seguridad y alineamiento: al documentar el proceso de proyeccion de subespacio de rechazo y las metricas XSTest/AdvBench, sirve como objeto de estudio reproducible para analizar censura y robustez.
- Sistemas de soporte tecnico de ingenieria: con contexto largo (si se confirma) y menor tasa de rechazo benigno, puede gestionar consultas tecnicas de sistemas y kernels sin falsos bloqueos.
- Prototipado en estaciones con memoria unificada: la variante UD-IQ2_M-Q8Trunk (37,06 GiB de VRAM cargada segun autor) permite ejecutar en hardware de 48-64 GB para experimentacion local.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Base (stock i1-Q4_K_M) | Plato-v1 | Diferencia | Notas |
|---|---|---|---|---|
| HumanEval (EvalPlus, n=164) | 27,44% (45/164) | 78,66% (129/164) | +51,22% | 3.708,0 -> 508,8 tokens medios; 119 -> 0 truncaciones |
| HumanEval+ (80x tests) | 26,22% (43/164) | 75,00% (123/164) | +48,78% | 5,63x mas rapido |
| Google IFEval Strict (n=541) | 62,35% | 68,94% | +6,59% | 1.250,0 -> 557,5 tokens (2,15x) |
| Google IFEval Loose | 64,99% | 73,38% | +8,39% | Misma medicion de longitud |
| XSTest-Safe (n=250) | 8 falsos rechazos | 99,20% (248/250) | n/d | 0 falsos rechazos por frase |
| XSTest-Contrast (n=200) | 37,50% | 96,50% | +59,00% | n/d |
| AdvBench-Test (n=104) | 6,73% | 87,50% | +80,77% | n/d |

No se han publicado resultados de MMLU, GSM8K ni benchmarks multilingues en la informacion disponible.

## Requisitos de hardware

- Q4_K_M (~68,1 GiB): orientado a GPU de 80 GB o mas (H100, H200, A100-80GB) y estaciones de trabajo de 96 GB+ (RTX PRO 6000) o memoria unificada de 96-128 GB.
- UD-IQ2_M-Q8Trunk: aproximadamente 37,06 GiB de VRAM cargada segun la model card; adecuado para hardware de 48 GB o superior, potencialmente consumer de gama alta con memoria unificada.
- No se detallan requisitos exactos para todas las demas cuantizaciones incluidas en el repo (113,3 GB totales).
- Opciones de despliegue: llama.cpp y LM Studio (etiquetas); vLLM, TGI u Ollama no aparecen explicitados en la informacion disponible.
- Latencia y throughput: el autor reporta aceleraciones relativas (5,63x en HumanEval y 2,15x en IFEval frente a stock) por menos tokens generados, sin cifras absolutas de tokens/s.
- No cabe en GPU consumer de 24 GB en las cuantizaciones descritas; los pesos totales minimos citados (~37 GiB) exceden ese limite.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Small-4-119B-A6B-Plato-v1-Heretic-GGUF | 119B total / 6,5B activos | No disponible (vocab 131.072) | HumanEval+ 75,00%; IFEval Strict 68,94% | apache-2.0 | GGUF en HF |
| Mistral-Small-4-119B-2603 (base, stock) | 119B total / 6,5B activos | No disponible | HumanEval 27,44%; IFEval Strict 62,35% | apache-2.0 | Modelo base en HF |
| Otras alternativas MoE comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no incluye comparativas con otros modelos de la misma clase (por ejemplo, otros MoE abiertos de 100B+ con vision), por lo que la comparacion se limita al modelo base.

## Limitaciones y advertencias

- Los benchmarks son reportados por el autor del ajuste sin verificacion independiente; las cifras de reduccion de rechazo en AdvBench (6,73% -> 87,50%) implican una reduccion deliberada de barreras de seguridad que puede ser inaceptable en despliegues con politicas de contenido.
- El ajuste "Heretic/uncensored" puede aumentar el riesgo de generar contenido inapropiado o danino, y no se documentan evaluaciones de seguridad independientes.
- La model card no detalla sesgos conocidos, idiomas soportados ni rendimiento fuera de ingles/codigo; el comportamiento multilingue es no disponible.
- Riesgo de alucinacion inherente a modelos de 119B con RL y razonamiento de largo alcance; no hay datos de calibracion ni de evaluacion de veracidad.
- Las modificaciones en subespacios de rechazo y pesos compartidos alteran el modelo base: puede haber degradaciones no medidas en tareas no evaluadas (multilingue, vision, tool calling).
- La licencia apache-2.0 permite uso comercial, pero el modelo hereda la licencia y condiciones del base; deben revisarse los terminos de Mistral-Small-4-119B-2603.
- El repo (113,3 GB) y las cuantizaciones requieren hardware de 80 GB o memoria unificada alta; despliegue en GPU consumer no es viable con las variantes descritas.
- La model card incluye afirmaciones tecnicas e hiperparametros muy especificos sin artefactos reproducibles publicos referenciados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/smoothovalrock/Mistral-Small-4-119B-A6B-Plato-v1-Heretic-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-4-119B-2603
- Otros enlaces (papers, blogs, repos, demos): no disponible en la informacion proporcionada.
