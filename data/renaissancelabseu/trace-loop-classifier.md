# RenaissanceLabsEU/trace-loop-classifier

## Resumen

`trace-loop-classifier` es un clasificador binario de texto desarrollado por Renaissance Labs (RenaissanceLabsEU) para detectar bucles de estancamiento y repeticion semantica en trayectorias de agentes que usan herramientas y en flujos de trabajo de agentes de programacion. Se construye sobre `distilroberta-base`, un transformer encoder de 82.119.938 parametros, y se distribuye bajo licencia Apache-2.0.

El problema que resuelve es concreto: los filtros basados en expresiones regulares y coincidencia exacta solo detectan repeticiones literales, y fallan cuando el agente reintenta con argumentos ligeramente modificados, oscila entre dos estados A-B-A-B o entra en bucles de disculpa y reformulacion del plan. Este modelo clasifica la trayectoria completa como `clean` (0) o `loop_or_stall` (1), complementando esos filtros en la curación de datos SFT y en la monitorizacion de rollouts de RL. La motivacion declarada es el issue `#12264` del proyecto Marin.

Su relevancia practica esta en el coste: con 82M de parametros y unos 18 ms por trayectoria en una GPU integrada Apple M5, ofrece una mejora sustancial de F1 frente a las heuristicas regex (0,9487 frente a 0,6102 en distribucion; 0,9933 frente a 0,4483 fuera de distribucion) a un coste computacional marginal dentro de un pipeline de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa destilado, `distilroberta-base`) para clasificacion de secuencias |
| Parametros totales | 82.119.938 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (`max_length=512`, `truncation_side="left"`) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF, INT8 ni INT4) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo de `distilroberta-base`, un encoder transformer de 6 capas y 82M de parametros con cabecera de clasificacion binaria. La entrada se formatea como lineas `[ROLE] contenido` (por ejemplo `[USER]`, `[ASSISTANT]`, `[TOOL]`) y se trunca a 512 tokens por la izquierda, de modo que siempre se conserva la cola de la trayectoria, que es donde se manifiestan los estancamientos.

El conjunto de entrenamiento consta de 1.346 trayectorias de entrenamiento, 209 de validacion y 217 de test en distribucion, extraidas de seis datasets de trazas con licencias permisivas: `open-thoughts/AgentTrove`, `Agent-Ark/Toucan-1.5M`, `openbmb/UltraData-SFT-Agent-2609`, `jupyter-agent/jupyter-agent-dataset`, `FineEnvs/SmolDataEnvs-sft` y `jedisct1/security-audits`. El test fuera de distribucion usa 500 trayectorias de `SWE-bench/SWE-smith-trajectories` y `Lego-X/LegoFlow-SWE`, nunca vistas durante el entrenamiento. Como los datasets naturales contienen pocos bucles semanticos etiquetados, los positivos de tipo `jitter_retry`, `ab_oscillation`, `apology_stall` y `doom_suffix` se inyectaron sinteticamente sobre trayectorias limpias reales.

El entrenamiento fue un fine-tune completo en fp32 con AdamW, `lr=3e-5`, warmup coseno, `batch_size=8` con `grad_accum=2` (lote efectivo 16) y 4 epocas, seleccionando el mejor checkpoint por F1 de validacion (0,9867, AUROC de validacion 0,9999). El coste total fue de 429,5 segundos (unos 7 minutos) en un Apple M5 con backend MPS. No se documenta uso de RLHF ni DPO; el modelo es un clasificador supervisado, no un generador.

## Capacidades

- Clasificacion binaria de trayectorias de agente: etiqueta `0` (`clean`) o `1` (`loop_or_stall`).
- Deteccion de estancamientos consecutivos exactos (repeticion de la misma accion 3-5 veces seguidas).
- Deteccion de reintentos con jitter: misma accion con argumentos o comentarios ligeramente modificados.
- Deteccion de oscilaciones A-B-A-B entre dos estados.
- Deteccion de bucles de disculpa y reformulacion circular del plan.
- Deteccion de repeticion de sufijo tipo doom loop en la cola del texto.
- Distincion de recuperaciones legitimas: un unico reintento seguido de exito se clasifica como `clean`.
- Procesamiento de trazas multi-turno con multiples roles y llamadas a herramientas.
- No soporta generacion de texto, tool calling, vision, audio ni razonamiento multi-paso; es exclusivamente un discriminador.

## Casos de uso

- Curacion de datasets SFT: filtrar trayectorias antes de incluirlas en el entrenamiento de un agente, descartando las que contienen bucles. El modelo aporta recall semantico que las regex no alcanzan (0,9024 frente a 0,4390 en distribucion), lo que reduce la contaminacion del dataset con comportamiento degenerado.
- Monitorizacion de rollouts de RL: puntuar cada trayectoria generada durante el entrenamiento por refuerzo y penalizar o descartar las que el clasificador marca como `loop_or_stall`, con un coste de unos 18 ms por trayectoria que permite evaluar lotes completos sin cuello de botella.
- Control de calidad en produccion de agentes de programacion: ejecutar el clasificador sobre las trazas de un agente desplegado (por ejemplo, uno que ejecuta tests y edita codigo) para detectar sesiones atascadas y disparar alertas o intervencion humana.
- Deteccion de fallos en pipelines CI/CD de agentes: integrar el modelo como paso de validacion que inspecciona las trazas de ejecucion de un agente de codigo y bloquea la fusion de cambios si la trayectoria muestra patrones de estancamiento.
- Investigacion sobre comportamiento de agentes: analizar a escala que proporciones de trayectorias contienen bucles y de que subtipo (`jitter_retry`, `ab_oscillation`, `apology_stall`, `doom_suffix`), para diagnosticar fallos de prompting o de diseno de herramientas.
- Filtrado combinado con heuristicas: desplegar el clasificador junto a un contador exacto de duplicados sobre la episodio completo (`spread_repeat >= 30%` o clasificador `>= 0.5`), configuracion que el propio autor recomienda para cubrir los bucles repartidos fuera de la ventana de 512 tokens.
- Enrutado de trazas para revision: usar la probabilidad del clasificador como senal para enviar solo las trayectorias sospechosas a revision manual o a un modelo mayor, reduciendo el coste de auditoria.

## Benchmarks y rendimiento

Resultados publicados en la model card. Test en distribucion (`test_id`, n = 217):

| Detector | F1 | Precision | Recall | Accuracy | AUROC | Latencia |
|---|---:|---:|---:|---:|---:|---:|
| Regex: estancamiento exacto consecutivo (>=3x) | 0,3762 | 1,0000 | 0,2317 | 0,7097 | 0,6159 | <0,1 ms |
| Regex: duplicado exacto disperso (>=30%) | 0,5487 | 1,0000 | 0,3780 | 0,7650 | 0,6890 | <0,1 ms |
| Regex: combinada (exacto o disperso) | 0,6102 | 1,0000 | 0,4390 | 0,7880 | 0,7195 | <0,1 ms |
| `trace-loop-classifier` | 0,9487 | 1,0000 | 0,9024 | 0,9631 | 0,9587 | 17,7 ms/traza (M5 MPS) |

Test fuera de distribucion (`test_ood`, n = 500, fuentes no vistas):

| Detector | F1 | Precision | Recall | Accuracy | AUROC | Latencia |
|---|---:|---:|---:|---:|---:|---:|
| Regex: estancamiento exacto consecutivo (>=3x) | 0,4266 | 1,0000 | 0,2711 | 0,6720 | 0,6356 | <0,1 ms |
| Regex: duplicado exacto disperso (>=30%) | 0,0769 | 1,0000 | 0,0400 | 0,5680 | 0,5200 | <0,1 ms |
| Regex: combinada (exacto o disperso) | 0,4483 | 1,0000 | 0,2889 | 0,6800 | 0,6444 | <0,1 ms |
| `trace-loop-classifier` | 0,9933 | 1,0000 | 0,9867 | 0,9940 | 0,9912 | 18,1 ms/traza (M5 MPS) |

Desglose OOD por subtipo (`test_ood`):

| Subtipo | Etiqueta real | Numero | Precision |
|---|---:|---:|---:|
| `clean` (trazas SWE reales no vistas) | 0 | 225 | 100,0% |
| `hard_neg_single_retry` (1 reintento y exito) | 0 | 50 | 100,0% |
| `exact_stall` (3-5 repeticiones consecutivas) | 1 | 54 | 100,0% |
| `jitter_retry` (reintentos con argumentos retocados) | 1 | 36 | 100,0% |
| `ab_oscillation` (ciclo A-B-A-B) | 1 | 42 | 100,0% |
| `apology_stall` (disculpa o reformulacion circular) | 1 | 40 | 100,0% |
| `doom_suffix` (cola repetida) | 1 | 50 | 100,0% |
| `real_loop` (repeticiones naturales en ejecuciones de 99 turnos de `LegoFlow-SWE`) | 1 | 3 | 0,0% |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para inferencia en fp32 (82M de parametros, unos 0,33 GB de pesos) y alrededor de 0,2 GB en fp16. El repositorio completo ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; no requiere A100 ni H100. Funciona en CPU sin problemas para lotes pequenos.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, asi como en GPU integradas Apple mediante MPS (el autor reporta 17,7-18,1 ms por trayectoria en un M5).
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, Text Embeddings Inference (el modelo lleva la etiqueta `text-embeddings-inference` y `endpoints_compatible`), y servidores de inferencia compatibles con la API de Hugging Face Endpoints. No se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: aproximadamente 17,7 ms por trayectoria en distribucion y 18,1 ms fuera de distribucion en Apple M5 con MPS, con truncacion a 512 tokens. El throughput escala de forma casi lineal con el tamano de lote al ser un encoder pequeno.

## Comparativa con modelos similares

No se dispone de una comparativa publicada con otros clasificadores de bucles de agentes. La referencia directa que proporciona el autor son las heuristicas regex, ya recogidas en la tabla de benchmarks. Frente a ellas, el modelo ofrece F1 de 0,9487 (ID) y 0,9933 (OOD) a cambio de una latencia de dos ordenes de magnitud superior (17,7 ms frente a <0,1 ms) y de una ventana limitada a 512 tokens.

| Alternativa | Tipo | Parametros | Contexto | F1 (ID / OOD) | Licencia | Disponibilidad |
|---|---|---:|---|---|---|---|
| `trace-loop-classifier` | Clasificador encoder | 82M | 512 tokens | 0,9487 / 0,9933 | Apache-2.0 | Hugging Face |
| Regex combinada (exacto o disperso) | Heuristica | no aplica | episodio completo | 0,6102 / 0,4483 | no aplica | implementacion propia |
| Otros clasificadores de bucles de agentes | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ventana de 512 tokens: los bucles repartidos a lo largo de un episodio largo, fuera de la cola final, no se detectan. En las 3 trazas naturales `real_loop` de `LegoFlow-SWE` (unas 99 interacciones de media) el modelo acerto 0 de 3. El autor recomienda combinarlo con un contador exacto de duplicados sobre el episodio completo.
- Positivos semanticos sinteticos: los subtipos `jitter_retry`, `ab_oscillation`, `apology_stall` y `doom_suffix` se inyectaron artificialmente sobre trayectorias limpias reales, por lo que los bucles semanticos del mundo real que no encajen en esas plantillas deben auditarse antes de usar el modelo como unico filtro.
- Idioma: entrenado principalmente con trazas en ingles; su comportamiento en trayectorias en castellano u otros idiomas no esta evaluado.
- Dominio: orientado a trazas de agentes de codigo y tool calling; no se ha validado en otros tipos de conversacion multi-turno.
- Precision perfecta en los conjuntos evaluados (1,0000), lo que puede reflejar un sesgo de construccion del conjunto de test (positivos sinteticos y negativos seleccionados) mas que un rendimiento real garantizado; conviene validar sobre datos propios.
- Riesgo de falsos positivos en flujos con reintentos legitimos repetidos o reformulaciones de plan justificadas; el umbral de 0,5 es una recomendacion del autor, no un valor calibrado universalmente.
- Licencia Apache-2.0: permite uso comercial y modificacion, pero el modelo base `distilroberta-base` tambien es Apache-2.0, por lo que no hay restricciones adicionales conocidas.
- No es un generador: no puede explicar por que una trayectoria se clasifica como bucle, solo emite la etiqueta y su probabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RenaissanceLabsEU/trace-loop-classifier
- Auditoria y shortlist de trazas agenticas: https://github.com/RenaissanceLabs-EU/datasets/blob/main/agentic-traces/SHORTLIST.md
- Open Agent Skills: https://skills.renaissancelabs.eu
- Laboratorio: https://renaissancelabs.eu
- Issue motivador en Marin: https://github.com/marin-community/marin/issues/12264
- Modelo base: https://huggingface.co/distilbert/distilroberta-base
