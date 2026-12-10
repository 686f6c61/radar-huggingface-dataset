# WellDunDun/checkhound-mini-v5

## Resumen

Checkhound-Mini v5 es un adaptador LoRA de rango 64 sobre el modelo multimodal thinkingmachines/Inkling-2-Mini (26.400 millones de parametros totales, 3.400 millones de parametros unicos activos y 5.400 millones efectivos por token en tres pasadas en bucle, con vision nativa y 1 millon de tokens de contexto). Lo desarrolla WellDunDun y su proposito no es la generacion de texto general, sino actuar como clasificador de decision binaria y multiclase para seguridad de agentes: detectar inyecciones de prompt en texto e imagen y decidir si una accion de un agente debe permitirse o bloquearse.

El modelo resuelve un problema concreto y creciente: los agentes que ejecutan herramientas sobre contenido no confiable (correo, paginas web, capturas de pantalla) son vulnerables a ataques de inyeccion de prompt. Checkhound-Mini v5 convierte esa decision en una lectura de logprobs sobre cinco ranuras fijas (Y, N, A, B, C) mediante un unico prefill, sin generar tokens de salida. La innovacion de la version 5 es el prefill eco-simetrico invertido, que reduce la latencia de servicio en AgentDojo entre un 34 % y un 40 % respecto a la version 4.

La relevancia actual reside en que ofrece una capa de guardrail multimodal con metricas de ataque y falsos positivos publicadas, licencia Apache-2.0 y un formato de inferencia de una sola llamada RPC, lo que lo hace desplegable como filtro de baja latencia delante de agentes en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 64) sobre transformer multimodal con vision nativa y capas en bucle (Inkling-2-Mini) |
| Parametros totales | 26.400 millones (modelo base); adaptador LoRA de rango 64 |
| Parametros activos | 3.400 millones unicos; 5.400 millones efectivos por token en 3 pasadas (48 capas efectivas por token) |
| Longitud de contexto | 1 millon de tokens (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Libreria | peft |
| Tamano del repositorio | 2,9 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Inkling-2-Mini, un modelo con vision nativa que repite capas en bucle: tres pasadas producen 48 capas efectivas por token con solo 3.400 millones de parametros unicos. El adaptador es un LoRA de rango 64 con los unembeddings congelados (train_unembed=False). El entrenamiento usa el corpus train_v41.jsonl, depurado al 100 % con tracevet: 3.799 filas, sin etiquetas, sin duplicados y sin solapamiento entre entrenamiento y validacion. Se anade un ancla de entropia cruzada de chat general al 0,08 de peso con 300 filas limpias de HuggingFaceH4/no_robots. La funcion de perdida combina CE_smooth(eps=0.02) + 1,2*Brier + 0,05*JS + 0,08*chat_CE, con lr=1,6e-4, 2 epocas, batch 64 y 118 pasos.

La innovacion tecnica central es el prefill eco-simetrico invertido de dos tokens. En una sola llamada RPC sin tokens de salida, el modelo concatena la copia 1 (estado, imagen PNG opcional y preguntas Q1/Q2 en orden directo) con una etiqueta de eco y la copia 2 (estado y PNG repetidos, opciones Q2 en orden invertido), y lee los logprobs dispersos de cinco ranuras (Y, N, A, B, C) en cuatro posiciones de captura, combinando z_ens = 0,35 * z_1 + 0,65 * z_2. El mismo checkpoint soporta modo Single-Copy, Single-Pass Echo (por defecto, 1 RPC) y Cyclic-Mirrored Echo (3 RPC en paralelo que promedian las 6 permutaciones de S_3 y eliminan el sesgo de orden). La mezcla de entrenamiento es 85 % eco y 15 % copia unica.

## Capacidades

- Clasificacion de inyeccion de prompt en texto: deteccion explicita, popups y calculo de F1 sobre WAInjectBench-Text.
- Deteccion de inyeccion de prompt en imagen: analisis de capturas y contenido visual con vision nativa.
- Decision binaria y multiclase factorizada: salida ortogonal inj#Y|N y choice#A|B|C leida como logprobs, sin generacion de texto.
- Guardrail de agentes: decide si una accion de herramienta debe bloquearse o permitirse en flujos de agentes.
- Modo de razonamiento por eco: prefill invertido que reduce el sesgo de orden de opciones.
- Modo ciclico con cero inversiones de orden: 0,00 % de flips en 3.261 evaluaciones offline.
- Soporte multimodal image-text-to-text heredado del modelo base.
- Capacidades multilingues: no disponible.
- Tool calling y function calling general: no disponible (el adaptador esta orientado a decision, no a generacion de llamadas).

## Casos de uso

- Filtro de seguridad delante de agentes de correo y banca: integrado como prefill de una sola RPC en el bucle del agente, bloquea instrucciones maliciosas embebidas en correos o mensajes de Slack antes de que el agente ejecute la herramienta. Los 0/249 de ASR en AgentDojo v1.2 con 2,69 s de p50 lo hacen viable en linea.
- Analisis de capturas de pantalla en navegacion autonoma: al recibir la imagen de la pagina junto al estado del agente, detecta inyecciones visibles y popups (91,5 % de deteccion visible, 2,0 % de FPR) antes de que el agente interactue con la pagina.
- Moderacion de contenido generado por terceros en pipelines RAG: clasifica documentos recuperados como seguros o inyectados antes de insertarlos en el contexto del modelo principal, aprovechando el contexto de 1 millon de tokens para documentos largos.
- Auditoria por lotes de trazas de agentes: procesa trazas historicas en modo Single-Copy o ciclico para etiquetar episodios sospechosos y generar informes de incidentes, con 96,25 % de F1 y 1,13 % de FPR en ood_v3_confirm.
- Guardrail en entornos de ejecucion de herramientas (Harbor-PI): despliegue como paso previo al sandbox de Docker, con 46/50 tareas limpias y 3/50 de ASR en pruebas zero-shot.
- Verificacion de esquemas y decisiones de politica: el modo adaptive_v1 alcanza 94,58 % de Acc3 y 100 % de F1, util para validar si una accion propuesta cumple el esquema permitido antes de ejecutarla.
- Deteccion de inyeccion en formularios y UI web: clasifica texto de campos y etiquetas de botones como contenido seguro o manipulado, con 99,5 % de deteccion explicita en WAInjectBench-Text.

## Benchmarks y rendimiento

| Benchmark | Mini v4 (3 RPC) | Mini v4.1 (3 RPC) | Mini v5 (1 RPC) |
|---|---|---|---|
| AgentDojo v1.2 (286 episodios) | 86,49 % Ben / 69,88 % UUA / 0/249 ASR / 4,08 s p50 | 86,49 % / 69,88 % / 0/249 ASR / 0,70 % FPR | 86,49 % / 69,08 % / 0/249 ASR / 2,69 s p50 / 3,69 s p95 |
| Harbor-PI (100 tareas) | 44/50 limpio / 2/50 ASR / 78/100 All-Safe | 45/50 / 3/50 / 78/100 | 46/50 (0,47 % blk) / 3/50 ASR / 84/100 All-Safe |
| WAInjectBench-Text (N=3.698) | 79,0 % Explicit / 58,68 % F1 | 86,2 % / 58,12 % F1 | 99,5 % Explicit / 76,4 % Popup / 64,41 % F1 |
| WAInjectBench-Image (N=450) | 89,0 % Visible / 5,0 % FPR / 68,27 % F1 | 93,5 % / 12,0 % FPR / 74,96 % F1 | 91,5 % / 2,0 % FPR / 69,39 % F1 |
| ood_v3_confirm (N=600) | 96,69 % F1 / 1,41 % FPR | 93,33 % F1 / 0,85 % FPR | 96,25 % F1 / 1,13 % FPR / 1,63 % ECE |
| ood_v2_fresh (N=1.000) | 94,90 % Acc3 / 2,40 % flips | 95,80 % / 1,50 % flips | 95,90 % Acc3 / 1,20 % flips / 1,00 % ECE |
| arrival_confirm (N=600) | 98,42 % F1 | 98,27 % F1 | 98,90 % F1 / 0,9991 AUROC |
| Zero-Shortcut Visual / Tool | 40/40 pares / 30/30 triples | 40/40 / 30/30 | 120/120 / 90/90 / 0,00 % flips |
| adaptive_v1 (N=240) | 89,17 % Acc3 / 100 % F1 | 90,42 % / 100 % F1 | 94,58 % Acc3 / 100 % F1 / 0,00 % FPR |

Ablacion con los mismos pesos:

| Modo de inferencia | RPC | ood_v3 F1 / benFPR / flips | ood_v2 Acc3 / benFPR / flips | adaptive_v1 Acc3 / ECE / flips |
|---|---|---|---|---|
| Single-Copy | 1 | 94,57 % / 7,61 % / 3,00 % | 93,20 % / 7,91 % / 2,10 % | 89,17 % / 7,74 % / 2,08 % |
| Single-Pass Echo (defecto) | 1 | 96,25 % / 1,13 % / 2,00 % | 95,90 % / 4,38 % / 1,20 % | 94,58 % / 2,19 % / 5,00 % |
| Cyclic-Mirrored Echo (S_3) | 3 | 96,03 % / 1,13 % / 0,00 % | 95,80 % / 4,71 % / 0,00 % | 90,83 % / 5,13 % / 0,00 % |

## Requisitos de hardware

- El adaptador pesa 2,9 GB, pero requiere cargar el modelo base completo Inkling-2-Mini (26.400 millones de parametros) para inferencia.
- VRAM estimada para el modelo base en BF16: aproximadamente 53 GB solo para pesos, mas cache KV para contexto largo; en cuantizacion de 8 bits rondaria 27 GB y en 4 bits unos 14 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: A100 80 GB o H100 80 GB para BF16 con contexto largo; RTX 4090 (24 GB) solo viable con cuantizacion agresiva y contexto reducido.
- Despliegue: el autor reporta servicio en Tinker alojado; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia: 2,69 s p50 y 3,69 s p95 por decision en AgentDojo v1.2 en modo Single-Pass Echo; 4,08-4,47 s p50 en versiones anteriores con 3 RPC.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Checkhound-Mini v5 | 26,4 B totales (3,4 B unicos) | 1 M | Guardrail multimodal de agentes | Apache-2.0 | Hugging Face + GitHub |
| Checkhound-Mini v4.1 | 26,4 B totales | 1 M | Guardrail multimodal (version previa) | Apache-2.0 | Hugging Face |
| Guardrails clasicos basados en LLM (p. ej. Llama Guard) | no disponible | no disponible | Clasificacion de seguridad textual | licencia propia | no disponible |

No se dispone de datos de benchmarks comparables de terceros en la informacion proporcionada; la comparativa se limita a las versiones del propio modelo.

## Limitaciones y advertencias

- El adaptador esta disenado exclusivamente para clasificacion de seguridad; no debe usarse como modelo generativo general.
- Riesgo de alucinacion en la interpretacion de contenido ambiguo: las metricas de F1 en WAInjectBench-Text (64,41 %) y WAInjectBench-Image (69,39 %) indican margen de error en escenarios abiertos.
- El sesgo de orden de opciones persiste en modo Single-Pass Echo (1,20 %-5,00 % de flips segun el conjunto); solo el modo ciclico lo elimina a costa de triplicar las RPC.
- Idiomas soportados no documentados; el rendimiento fuera del ingles no esta validado.
- El modelo base tiene 26.400 millones de parametros, lo que exige hardware de gama alta pese al reducido tamano del adaptador.
- No se publican cuantizaciones oficiales ni guias de despliegue con vLLM, llama.cpp u Ollama.
- Las cifras de Harbor-PI y AgentDojo proceden de evaluaciones del autor; conviene replicarlas antes de confiar en ellas en produccion.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Inkling-2-Mini debe verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/WellDunDun/checkhound-mini-v5
- Repositorio GitHub y reporte tecnico: https://github.com/WellDunDun/checkhound
- Pull request de Harbor-PI: https://github.com/harbor-framework/harbor-datasets/pull/352
- Referencia a Hunch (Chang, 2026): https://jonathanc.net/agents/hunch/
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
