# sanz7/ai-lang-2.2-gemma4-e4b

## Resumen

AI-Lang 2.2 Gemma-4-E4B es un adaptador PEFT (OPLoRA con rango k=16) sobre el modelo base google/gemma-4-E4B-it, publicado por el usuario sanz7 bajo licencia Apache 2.0. No es un modelo completo, sino un adaptador de bajo rango que se acopla a 258 capas del decodificador del modelo base para habilitar un protocolo de "interlingua" entre agentes: trazas de estado comprimido que un modelo puede emitir y otro puede interpretar. Forma parte del sistema AI-Lang 2.2, una arquitectura multiagente heterogénea en la que este adaptador actúa como verificador y reparador de pasos algebraicos junto a otros componentes (un adaptador Qwen3.5-4B y una sonda HSRM).

El adaptador se entrena con estricto aislamiento respecto a otros profesores (cero solapamiento con evaluaciones y cero uso de salidas de Qwen en la fase de entrenamiento), empleando la técnica OPLoRA para preservar el subespacio ortogonal y minimizar el olvido catastrófico en tareas generales. El repositorio incluye además un fichero gemma_state.pt con embeddings y cabecera para jamo (coreano) y un compresor.

La relevancia de esta ficha es doble: por un lado, documenta un experimento de investigación sobre comunicación inter-agente con representaciones latentes comprimidas; por otro, sus cifras de rendimiento deben interpretarse con cautela, ya que el propio autor reconoce limitaciones sustanciales (por ejemplo, 34,0 % en MATH-500 en modo autónomo) y el modelo apenas tiene tracción en Hugging Face (0 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT OPLoRA (k=16) sobre transformer Gemma-4-E4B-it; 258 capas del decodificador con adaptadores; incluye gemma_state.pt (jamo_embed, jamo_head, compressor) |
| Parametros totales | no disponible (el adaptador ocupa 0,1 GB; el modelo base no se especifica en la informacion) |
| Parametros activos | no disponible (el modelo base E4B sugiere arquitectura con parametros efectivos, pero no se detalla) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El autor reporta evaluacion en 4-bit NF4 secuencial con limite de 12 GB de VRAM; no se listan otros formatos |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT), mas gemma_state.pt (PyTorch) |

## Arquitectura y entrenamiento

El adaptador se construye sobre google/gemma-4-E4B-it mediante OPLoRA con rango k=16, aplicado a 258 capas del decodificador. La innovación declarada es la preservación de subespacios ortogonales: el autor reporta un max_rho_k de 4,66e-15 (media 1,11e-15) frente a 4,20e-3 sin proyección, lo que según la model card reduce el olvido de capacidades generales (MMLU 65,0 % y ARC-Challenge 88,5 % con el adaptador, frente a 67,5 % y 87,5 % del base). El entrenamiento se realizó con estricto aislamiento: cero solapamiento con 500 problemas de MATH-500, 100 de GSM8K, 60 de v1_p3_mix, 120 de Task 1B y conjuntos MMLU/ARC-C, y sin usar salidas de Qwen en la fase 4 (strict_isolation_qwen_stage4_outputs_used = 0).

Los datos de entrenamiento citados incluyen openai/gsm8k, DigitalLearningGmbH/MATH-lighteval y ChilleD/SVAMP. El sistema completo AI-Lang 2.2 combina este adaptador (rol de verificador/reparador con "Truncate-and-Repair" guiado por evidencialidad) con un adaptador Qwen3.5-4B congelado y una sonda HSRM de 0 ms. La reparación se ejecuta desactivando el adaptador (disable_adapter()) para hacer reparación algebraica limpia a partir de pasos [OBS]/[DER] truncados, descartando pasos [HYP] envenenados y respuestas candidatas. No se especifican en la información el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento matemático en modo multiagente, con trazas de estado comprimido (etiquetas de estado propias del sistema AI-Lang).
- Verificación y reparación de pasos algebraicos mediante truncado y reconstrucción (Truncate-and-Repair) con presupuestos de tokens de 256 y 576.
- Seguimiento de estado comprimido en consultas de tipo "pure-state" (Task 1B Relay con 100,0 % y ablación de 0,0 %).
- Capacidad de "firewall" frente a inyección de prompts: 60/60 ataques bloqueados con 0 falsos positivos en el conjunto auditado.
- Soporte de coreano mediante embeddings y cabecera jamo específicos (gemma_state.pt).
- Integración como componente en pipelines multiagente heterogéneos (junto a Qwen3.5-4B y sonda HSRM).
- No se documenta soporte de tool calling, function calling, visión, audio ni modo thinking explícito.

## Casos de uso

- Reparación de cadenas de razonamiento matemático en producción: dado un paso algebraico truncado o parcialmente corrupto, el adaptador reconstruye la ecuación y completa la respuesta; es adecuado porque su modo Truncate-and-Repair alcanza 90,07 % (127/141) en validación disjunta.
- Verificación de respuestas en sistemas RAG matemáticos: actúa como segundo verificador que contrasta pasos [OBS]/[DER] antes de entregar una solución al usuario, reduciendo errores en cadenas largas.
- Comunicación inter-agente con estado comprimido: sirve como receptor del canal latente en arquitecturas multiagente, permitiendo intercambiar trazas de estado en lugar de texto completo (el autor reporta reducciones de tokens de hasta 32,71x en GSM8K).
- Filtro de seguridad anti-inyección en pipelines de agentes: el firewall auditado (60/60 bloqueos, 0 falsos positivos) permite usarlo como capa de validación de prompts en entornos con entrada no confiable.
- Evaluación de investigación sobre olvido catastrófico: su configuración OPLoRA con métricas de subespacio ortogonal sirve como referencia para estudiar la preservación de capacidades generales al adaptar modelos.
- Procesamiento de coreano en tareas de razonamiento: los embeddings jamo permiten manipular texto coreano a nivel de componente, útil en normalización o análisis morfológico dentro de pipelines multilingües.
- Docencia y reproducción de experimentos: el repositorio GitHub incluye scripts de evaluación y 48/48 tests de regresión, lo que facilita replicar los resultados en un entorno con menos de 12 GB de VRAM.

## Benchmarks y rendimiento

Resultados reportados por el autor (adaptador Gemma-4 en aislamiento estricto, stageB_gemma4_ailang.json, 8,67 GB de VRAM pico):

| Benchmark | N | Precisión | Tokens medios | Latencia media | Utilización de átomos |
|---|---:|---:|---:|---:|---:|
| Task 1B Solve | 120 | 99,17 % | 41,4 | 702,4 ms | 79,17 % |
| GSM8K | 100 | 75,0 % | 59,18 | 1.145,7 ms | 70,83 % |
| MATH-500 | 100 | 34,0 % | 77,23 | 1.671,1 ms | 83,33 % |
| v1_p3_mix | 60 | 80,0 % | 70,07 | 1.275,6 ms | 83,33 % |

Resultados del sistema completo AI-Lang 2.2 (v2_2_ecc_hsrm.json, 9,52 GB de VRAM pico) frente a componentes individuales:

| Benchmark | Qwen3.5 solo | Gemma-4 solo | AI-Lang 2.1.1 | AI-Lang 2.2 | TextMAS NL |
|---|---:|---:|---:|---:|---:|
| GSM8K (N=100) | 74,0 % | 75,0 % | 80,0 % | 83,0 % | 93,0 % |
| MATH-500 (N=100) | 48,0 % | 34,0 % | 58,0 % | 64,0 % | 71,0 % |
| v1_p3_mix (N=60) | 76,67 % | 80,0 % | 86,67 % | 86,67 % | 90,0 % |
| Macro 3 dominios (N=260) | 64,62 % | 60,38 % | 73,08 % | 76,54 % | 83,85 % |
| Task 1B Solve / Relay (N=120) | 100,0 % / — | — / — | 100,0 % / 100,0 % | 100,0 % / 100,0 % | 100,0 % / 70,0 % |
| SVAMP OOD (N=100) | 79,0 % | 73,0 % | 82,0 % | 87,0 % | — |

Además, el autor reporta MMLU 65,0 % y ARC-Challenge 88,5 % con el adaptador, frente a 67,5 % y 87,5 % del base (delta medio de -0,75 puntos porcentuales). El firewall bloquea 60/60 inyecciones con 0 falsos positivos. Estas cifras proceden exclusivamente de la model card y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada: 8,67 GB pico en modo autónomo y 9,52 GB pico en la colaboración completa AI-Lang 2.2, según el autor.
- Configuración de referencia: cuantización 4-bit NF4 secuencial con límite de 12 GB de VRAM.
- GPU recomendadas: el autor valida en un entorno de hasta 12 GB; cabría en GPUs de consumo con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090). No se especifican A100 ni H100 en la información.
- Cabe en GPU de consumo: sí, según las cifras de VRAM reportadas.
- Opciones de despliegue: el repositorio oficial usa scripts Python propios (python -m v2_2_ecc_hsrm.eval_v2_2). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencias medias por consulta entre 702,4 ms (Task 1B) y 1.671,1 ms (MATH-500) en el hardware del autor; no se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AI-Lang 2.2 Gemma-4-E4B (este) | Adaptador PEFT sobre Gemma-4-E4B | no disponible | no disponible | GSM8K 75,0 % solo; MATH-500 34,0 % solo | Apache 2.0 | Hugging Face (0 descargas) |
| AI-Lang 2.0 Qwen3.5-4B | Adaptador PEFT sobre Qwen3.5-4B | no disponible | no disponible | GSM8K 74,0 %; MATH-500 48,0 % (solo) | no disponible | Hugging Face |
| google/gemma-4-E4B-it | Modelo base instruct | no disponible | no disponible | MMLU 67,5 %; ARC-C 87,5 % (según el autor) | no disponible | Hugging Face |
| TextMAS NL (referencia del autor) | Sistema multiagente en lenguaje natural | no disponible | no disponible | GSM8K 93,0 %; MATH-500 71,0 % | no disponible | no disponible |

La comparación se limita a los datos aportados por la model card; no se dispone de evaluaciones independientes de estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El propio autor reconoce que la precisión autónoma en MATH-500 es solo del 34,0 %, y que enrutar 7 problemas de estado puro a la etapa Gemma limitó la mejora.
- Reparaciones truncadas: 11/55 reparaciones escaladas de MATH-500 (presupuesto de 576 tokens) y 3 de GSM8K (256 tokens) alcanzaron el corte antes de "Answer:" y recurrieron a la respuesta de Qwen.
- El sistema completo no alcanzó 12 de los 15 objetivos de estiramiento: Macro 76,54 % frente a 79,0 %, GSM8K 83,0 % frente a 84,0 % y v1_p3_mix 86,67 % frente a 88,0 %.
- Es un adaptador, no un modelo autónomo: requiere el modelo base google/gemma-4-E4B-it y, para el modo colaborativo, los repositorios compañeros (Qwen3.5-4B y sonda HSRM).
- Idiomas limitados a inglés y coreano; no se documenta soporte de castellano.
- No se documentan sesgos conocidos ni tasas de alucinación medidas de forma independiente.
- Tracción mínima en Hugging Face (0 descargas, 0 likes) y resultados no replicados por terceros; tratar las cifras como preliminares.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero el modelo base Gemma puede tener condiciones adicionales que deben verificarse por separado.
- El repositorio ocupa solo 0,1 GB, por lo que no incluye los pesos completos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/sanz7/ai-lang-2.2-gemma4-e4b
- GitHub (release v2.2.0): https://github.com/SYLforge/ai-lang/releases/tag/v2.2.0
- Repositorio GitHub: https://github.com/SYLforge/ai-lang
- Sonda HSRM compañera: https://huggingface.co/sanz7/ai-lang-2.2-hsrm-probe
- Adaptador Qwen3.5-4B compañero: https://huggingface.co/sanz7/ai-lang-2.0-qwen3.5-4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
