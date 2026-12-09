# Noahship/AutoETL-Coder-7B-LoRA

## Resumen

AutoETL-Coder-7B-LoRA es un conjunto de adaptadores LoRA entrenados sobre el modelo base Qwen/Qwen2.5-Coder-7B-Instruct por el desarrollador Noahship. Su proposito es especializar un modelo de codigo de 7 mil millones de parametros en tareas de limpieza de datos tabulares mediante generacion de codigo Pandas, un nicho concreto dentro de los pipelines ETL (extract, transform, load). El entrenamiento se realizo con tecnicas de aprendizaje por refuerzo con recompensas verificables (RLVR), concretamente variantes de GRPO (Dr.GRPO) y una etapa de curriculum denominada Tree-Repair, todo ello en una unica GPU RTX 3090 de 24 GB.

El modelo resuelve un problema practico: la generacion de transformaciones Pandas correctas sobre tablas reales sucias, con filas de borde ocultas y contratos de ejecucion estrictos. La relevancia actual reside en que demuestra que es posible obtener mejoras sustanciales en una tarea de dominio especifico mediante RLVR sobre un modelo base abierto, sin necesidad de infraestructura de gran escala. El repositorio incluye cuatro adaptadores con distintos compromisos entre exactitud, diversidad y capacidad de reparacion en segundo turno.

El modelo base Qwen2.5-Coder-7B-Instruct aporta la arquitectura transformer y el conocimiento general de codigo; los adaptadores anaden la especializacion ETL. El contexto, la cuantizacion y el resto de especificaciones del modelo base no se detallan en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del base Qwen2.5-Coder-7B-Instruct); adaptadores LoRA sobre modulos de atencion y MLP |
| Parametros totales | 7B en el modelo base; adaptadores LoRA de ~77 MB cada uno en bfloat16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptadores exportados en bfloat16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA), libreria peft |

## Arquitectura y entrenamiento

Los adaptadores se aplican sobre Qwen2.5-Coder-7B-Instruct con una configuracion LoRA de r=16, lora_alpha=32, lora_dropout=0.0 y modulos objetivo q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. El entrenamiento se realizo con RLVR (aprendizaje por refuerzo con recompensas verificables) sobre tareas aisladas de ETL con Pandas en tablas sucias reales. El conjunto de entrenamiento consta de 390 tareas provenientes de 29 CSV de industrias disjuntas, y la evaluacion se hizo sobre 85 tareas ciegas estrictamente disjuntas a nivel de tabla, compuestas por 45 tablas sucias reales de BigDaMa/raha y 40 tablas de industrias reservadas, con filas de borde sucias ocultas fuera de la vista previa de 8 filas del prompt.

El repositorio contiene cuatro adaptadores con distintas etapas y metodos. El adaptador raiz corresponde a un curriculum de etapa 2 (Dr.GRPO seguido de Tree-Repair 4x2, paso 30). El adaptador drgrpo_s42 es una etapa 1 de Dr.GRPO (paso 45) con cosine anti-hack y KL=0.017. El adaptador drgrpo_s42_step25 es un checkpoint de bajo KL (paso 25). El adaptador tree_repair_4x2 es un adaptador de reparacion contrafactual. La innovacion tecnica destacable es el uso de reparacion multi-turno (2-turn) y de estrategias de best-of-4 ciego sin fuga de informacion (zero-leakage), asi como la combinacion multi-LoRA para diversidad.

## Capacidades

- Generacion de codigo Pandas para tareas de limpieza y transformacion de datos tabulares.
- Razonamiento multi-turno: el modelo puede corregir su propia salida en un segundo turno (protocolo 2-Turn), con mejoras notables de exactitud.
- Reparacion de codigo fallido mediante el adaptador especifico tree_repair_4x2.
- Manejo de contratos de ejecucion estrictos (contract pass) y robustez frente a fallos (zero-crash).
- Capacidad de best-of-4 ciego y de combinacion multi-LoRA para seleccionar la mejor salida.
- Capacidades generales de codigo heredadas del base Qwen2.5-Coder-7B-Instruct (no evaluadas de forma especifica en la informacion disponible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Limpieza automatizada de tablas en pipelines ETL: el modelo genera codigo Pandas que normaliza, deduplica y corrige filas sucias; su entrenamiento con tablas reales de BigDaMa/raha lo hace adecuado para datos con ruido tipico de produccion.
- Reparacion de transformaciones fallidas en produccion: usando el adaptador tree_repair_4x2 o el protocolo de 2 turnos, el modelo corrige codigo que lanza excepciones o incumple el contrato de salida, reduciendo la intervencion manual.
- Generacion de scripts de preprocesamiento para ciencia de datos: a partir de una vista previa de la tabla, el modelo produce codigo de limpieza que luego se valida contra el dataset completo, agilizando el trabajo exploratorio.
- Seleccion best-of-4 en entornos con presupuesto de computo: combinando varios adaptadores (drgrpo_s42, step25, tree_repair) se puede muestrear cuatro candidatos y elegir el que pase el contrato, alcanzando hasta un 78,8% de exactitud final.
- Integracion en un estudio ETL local: el repositorio incluye instrucciones para servir el modelo con un backend local (local-hf) mediante AutoETL Studio, util para equipos que quieren ejecutar todo en una sola GPU.
- Evaluacion de robustez de modelos de codigo: el conjunto de benchmarks ciegos y las pruebas de McNemar permiten comparar adaptadores y servir como referencia metodologica para experimentos de RLVR en dominios tabulares.
- Formacion y experimentacion con RLVR: al ser adaptadores pequenos (~77 MB) sobre un base abierto, sirven como punto de partida para reproducir el pipeline de refuerzo en una unica GPU de 24 GB.

## Benchmarks y rendimiento

Resultados sobre N=85 tareas ciegas completamente no vistas (45 de BigDaMa/raha + 40 de industrias reservadas), segun la model card:

| Modelo / protocolo | Turn-1 | Exact final | Industria (40) | BigDaMa/raha (45) | D3 dificil (47) | Contract pass | Zero-crash |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base Qwen2.5-Coder-7B (1 turno) | 34,1% | 34,1% | 37,5% | 31,1% | 19,1% | 55,3% | 57,6% |
| Base Qwen2.5-Coder-7B (2 turnos) | 34,1% | 37,6% | 45,0% | 31,1% | 25,5% | 55,3% | 61,2% |
| Adaptador raiz (2 turnos, una muestra) | 67,1% | 72,9% | 100,0% | 48,9% | 61,7% | 80,0% | 87,1% |
| Base + Best-of-4 ciego | 40,0% | 56,5% | 65,0% | 48,9% | 40,4% | 91,8% | 94,1% |
| drgrpo_s42 + Best-of-4 ciego | 70,6% | 76,5% | 100,0% | 55,6% | 63,8% | 97,6% | 100,0% |
| Multi-LoRA + Best-of-4 ciego | 70,6% | 78,8% | 100,0% | 60,0% | 68,1% | 98,8% | 100,0% |

Pruebas de significacion McNemar pareadas (N=85): el adaptador raiz a 2 turnos (72,9%) frente al base a 1 turno da +37/-4 (p=1,0e-7); frente al base a 2 turnos da +36/-6 (p=2,8e-6). El Multi-LoRA Best-of-4 (78,8%) frente al base Best-of-4 (56,5%) da +20/-1 (p=2,1e-5).

## Requisitos de hardware

- El entrenamiento se realizo integramente en una unica GPU RTX 3090 de 24 GB, lo que indica que el ajuste LoRA es viable en hardware de consumo.
- Para inferencia con el modelo base en bfloat16 se estima un requisito de VRAM en torno a 14-16 GB, aunque esta cifra no se detalla en la informacion proporcionada y debe considerarse orientativa.
- Los adaptadores son ligeros (~77 MB cada uno), por lo que el coste adicional de VRAM es minimo.
- GPU recomendadas: RTX 3090 (validada para entrenamiento), asi como A100, H100 o RTX 4090 para inferencia; no se especifican latencias ni throughput.
- Opciones de despliegue: peft + transformers (documentado), backend local-hf de AutoETL Studio (documentado); vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- No se proporcionan datos de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AutoETL-Coder-7B-LoRA | 7B (base) + LoRA | no disponible | ETL Pandas con RLVR | apache-2.0 | Hugging Face (0 descargas) |
| Qwen2.5-Coder-7B-Instruct | 7B | no disponible en la informacion | Codigo general | no disponible en la informacion | Hugging Face |
| Modelos ETL especializados alternativos | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye comparaciones con otros modelos especializados en ETL, por lo que la comparativa se limita al modelo base y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias

- El modelo esta especializado en tablas Pandas y tareas ETL; su rendimiento fuera de ese dominio no se ha evaluado y probablemente herede el del base sin mejoras.
- El rendimiento en tareas ciegas es del 72,9% en exactitud final con una sola muestra a 2 turnos, lo que implica que aproximadamente una de cada cuatro tareas no se resuelve correctamente.
- El rendimiento sobre tablas OOD de BigDaMa/raha es notablemente inferior (48,9% en el adaptador raiz) que sobre tablas de industria reservadas (100%), lo que sugiere sensibilidad a la distribucion de los datos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion externa de la comunidad.
- No se detallan sesgos conocidos, riesgos de alucinacion especificos ni limitaciones de idioma en la informacion proporcionada.
- La licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen2.5-Coder-7B-Instruct, que no se detalla en la informacion disponible.
- El protocolo de best-of-4 requiere multiples muestreos y, en el caso multi-LoRA, cargar varios adaptadores, lo que incrementa el coste de inferencia.
- No se especifican requisitos de contexto ni limites de longitud de entrada; las tareas se evaluan con una vista previa de 8 filas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Noahship/AutoETL-Coder-7B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Repositorio del autor (AutoETL-RL): https://github.com/Noahship
- Dataset BigDaMa/raha: no se proporciona enlace directo en la informacion disponible.
