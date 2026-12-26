# sameerkharel/3D-RepairCritic-4B-v2.0-GSPO-GGUF

## Resumen

3D-RepairCritic-4B-v2.0-GSPO-GGUF es la distribucion cuantizada en formato GGUF del modelo sameerkharel/3D-RepairCritic-4B-v2.0-GSPO, un modelo multimodal de 4B parametros construido sobre la familia Qwen3.5 y afinado con tecnicas de aprendizaje por refuerzo (GRPO/GSPO) para actuar como critico de reparaciones en escenas 3D, con integracion declarada en Blender 5.2. Su funcion es evaluar si una escena 3D reparada por un agente de codigo contiene errores reales o si no requiere cambios, sirviendo de filtro entre la salida del agente y la aplicacion final del parche.

El repositorio incluye dos cuantizaciones (Q4_K_M de ~2,8 GB y Q8_0 de ~4,6 GB) junto con un proyector de vision BF16 obligatorio (Qwen3.5-4B.BF16-mmproj.gguf), lo que permite ejecutar el modelo en local con llama.cpp u Ollama con soporte de vision. Los metadatos del Hub declaran 4.326.350.848 parametros de pesos completos y un tamano total del repositorio de 8,1 GB.

Es relevante porque aplica refuerzo educativo con recompensas derivadas de telemetria y vision a un caso de uso de agentes sobre herramientas creativas, y porque los resultados publicados por el autor muestran una mejora medible frente a usar el modelo base como critico (5/11 escenas reparadas frente a 3/11) con proteccion de escenas limpias (0,0% de falsas alarmas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5 4B, con proyector de vision) |
| Parametros totales | 4.326.350.848 (según metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (~2,8 GB), GGUF Q8_0 (~4,6 GB); proyector de vision BF16-mmproj |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama), proyector mmproj GGUF BF16 |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-4B, un transformer multimodal con torre de vision, y el afinado se ha realizado con tecnicas de aprendizaje por refuerzo de grupo (GRPO y la variante GSPO, Group Sequence Policy Optimization, segun las etiquetas y el nombre del modelo). El autor no detalla el dataset de entrenamiento, el numero de tokens, la composicion de las recompensas ni si hubo fases adicionales de SFT o DPO; estos datos figuran como no disponibles.

La innovacion tecnica declarada es el uso de doble senal de evaluacion: por un lado vision directa sobre el render de la escena ("Image-Only F1") y, por otro, telemetria completa de la escena ("Full Telemetry F1"). El modelo se comporta como un critico de decisiones: recibe el estado de la escena y decide si aceptar, rechazar o repetir la reparacion. Segun la tabla de prueba publicada, con el modelo como critico el numero medio de turnos de reparacion baja a 1,17, frente a 1,92 cuando se usa el Qwen3.5-4B base sin afinar.

## Capacidades

- Evaluacion critica de escenas 3D y de propuestas de reparacion generadas por agentes de codigo.
- Analisis de imagen (render de la escena) mediante el proyector de vision incluido (mmproj BF16).
- Analisis de telemetria textual/estructurada asociada a la escena 3D.
- Generacion de texto conversacional en modo critico (etiqueta `conversational`), con temperatura recomendada de 0,0.
- Integracion con pipeline de agente multi-turno (el critico puede ser consultado en cada iteracion).
- Compatible con endpoints de servidor de llama.cpp (`llama-server`) y con Ollama mediante renderer y parser `qwen3.5`.
- Capacidades generales de codigo o razonamiento heredadas de Qwen3.5 no documentadas especificamente para este afinado.

## Casos de uso

- Reparacion automatizada de escenas en Blender: un agente de codigo propone parches y el modelo actua como critico que valida la escena renderizada mas la telemetria antes de aplicar el parche, evitando modificaciones innecesarias en escenas correctas.
- Validacion de pipelines de limpieza de activos 3D en produccion: el modelo clasifica si una escena mantiene defectos estructurales (solapamientos, normales invertidas, objetos huerfanos) tras una pasada de reparacion.
- Filtro de falsos positivos en herramientas de auto-reparacion: gracias a la tasa reportada de 0,0% de falsas alarmas, el modelo puede usarse para descartar propuestas de cambio sobre escenas sanas antes de ejecutarlas.
- Agente conversacional para artistas tecnicos: interfaz en local con llama.cpp u Ollama que recibe capturas de la vista de camara y las notas de telemetria para responder si una escena necesita atencion.
- Evaluacion comparativa de agentes de codigo para 3D: utilizar un critico afinado como juez reproducible (temperatura 0,0) para medir cuantos parches de un agente son realmente correctos.
- Prototipado en local sin GPU de datacenter: la cuantizacion Q4_K_M (~2,8 GB) y el proyector BF16 permiten ejecutar el critico con vision en una maquina de consumo, lo que facilita iterar sin coste de API.
- Automatizacion de QA de escenas antes de render final: consultar el modelo una vez por escena y bloquear el render si detecta defectos.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Metrica | Valor |
|---|---|
| Image-Only F1 | 94,2% – 97,5% |
| Full Telemetry F1 | 98,2% – 100,0% |
| False Alarms | 0,0% |

Prueba en vivo con Blender 5.2 (11 escenas rotas + 1 escena limpia trampa):

| Condicion | Escenas rotas reparadas | Escena limpia preservada | Turnos medios de reparacion |
|---|---|---|---|
| Agente de codigo sin critico | 3/11 (27,3%) | No | 1,0 |
| Agente + critico Qwen3.5-4B base | 3/11 (27,3%) | No | 1,92 |
| Agente + 3D-RepairCritic-4B-v2.0-GSPO | 5/11 (45,5%) | Si | 1,17 |

Los resultados se refieren a la prueba con el modelo completo (4B sin cuantizar segun la model card del repo base); no se han publicado resultados especificos para las cuantizaciones GGUF.

## Requisitos de hardware

- VRAM estimada: ~2,8 GB de pesos Q4_K_M mas el proyector de vision BF16 (tamano no detallado) mas el contexto activo; Q8_0 ocupa ~4,6 GB de pesos. En la practica, un presupuesto de 5-6 GB para Q4_K_M con imagen y 7-8 GB para Q8_0 es razonable.
- GPU de datacenter recomendadas: A100, H100, L40S para lotes concurrentes; GPU de consumo: RTX 4090, RTX 3090, 4080 Super y GPUs con 8 GB o mas para Q4_K_M.
- Cabe en GPU de consumo con Q4_K_M en GPUs de 8 GB o mas; tambien es viable en CPU con llama.cpp (latencia mayor).
- Despliegue: `llama-server -hf sameerkharel/3D-RepairCritic-4B-v2.0-GSPO-GGUF:Q4_K_M --port 8080`; Ollama con `FROM` de ambos ficheros GGUF, `RENDERER qwen3.5`, `PARSER qwen3.5` y `temperature 0.0`. Soporte de vLLM y TGI con vision no está confirmado para este paquete GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 3D-RepairCritic-4B-v2.0-GSPO-GGUF | 4,33B | No disponible | 94,2-97,5% Image F1; 98,2-100% Full Telemetry F1; 0,0% falsas alarmas | Apache 2.0 | GGUF en Hub, ejecutable en local |
| sameerkharel/3D-RepairCritic-4B-v2.0-GSPO (base BF16) | 4,33B | No disponible | Mismo informe; resultados de la prueba Blender 5.2 del autor | Apache 2.0 | Hub, pesos completos |
| Qwen3.5-4B base (usado como critico en la prueba del autor) | ~4B | No disponible | 3/11 escenas reparadas, 1,92 turnos, sin preservar escena limpia | Segun Qwen3.5 | Hub de Qwen |
| Otros modelos de critico 3D specializados | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay datos publicados que comparen este modelo con alternativas de terceros fuera de la prueba interna del autor.

## Limitaciones y advertencias

- La model card no documenta la longitud de contexto, los idiomas soportados ni la composicion del entrenamiento; estos datos son no disponibles.
- Los resultados mostrados provienen de una prueba interna del autor con 11 escenas rotas y 1 escena limpia; el tamano muestral es pequeno y conviene validar en escenas propias.
- El modelo esta disenado como critico de reparaciones de escenas 3D y puede dar respuestas poco utiles fuera de ese dominio.
- Requiere el proyector de vision Qwen3.5-4B.BF16-mmproj.gguf para funcionar con imagen; sin el, las senales de vision no estan disponibles.
- En escenarios de codigo el modelo puede alucinar acciones sobre herramientas; su salida debe interpretarse como recomendacion y no como ejecucion directa.
- La licencia Apache 2.0 permite uso comercial, pero las obligaciones de atribucion y el aviso de cambios deben respetarse.
- La prueba de Blender se realizo sobre la version 5.2; no hay evidencia de compatibilidad con versiones anteriores.
- La cuantizacion Q4_K_M introduce perdida de precision numerica; para decisiones sensibles se recomienda Q8_0 o el modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por terceros es inexistente.

## Enlaces

- Repo GGUF: https://huggingface.co/sameerkharel/3D-RepairCritic-4B-v2.0-GSPO-GGUF
- Repo base (pesos completos): https://huggingface.co/sameerkharel/3D-RepairCritic-4B-v2.0-GSPO
- Paper, blog, demo o repositorio adicionales: no disponible en la informacion proporcionada.
