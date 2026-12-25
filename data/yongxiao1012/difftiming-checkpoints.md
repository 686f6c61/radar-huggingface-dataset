# yongxiao1012/DiffTiming-checkpoints

## Resumen

DiffTiming-checkpoints es un repositorio de puntos de control (checkpoints) de PyTorch para DiffTiming, un modelo de prediccion de temporizacion (timing prediction) fisicamente informado basado en difusion condicionada sobre grafos, orientado al diseno fisico de circuitos integrados (EDA/VLSI). Lo publica el usuario yongxiao1012 y se apoya en CircuitNet-N14 y CircuitNet-N28 como conjuntos de datos de referencia, asi como en el marco de difusion latente condicional de CLDRoute.

El repositorio no contiene un unico modelo, sino 277 ficheros `.pt` (2,14 GiB, 2,3 GB de tamano total del repo) que incluyen 14 checkpoints de preentrenamiento (VAE, LDM y SupCond para N14 y N28) y 263 checkpoints de modelos downstream: baselines, ablaciones, curvas de eficiencia de datos, validacion cruzada en tres pliegues, LOFO y cierres de fase. Su relevancia radica en que expone de forma reproducible el ecosistema completo de experimentos de un modelo de difusion aplicado a la prediccion de temporizacion en flujos de diseno fisico, un nicho donde la mayoria de artefactos no se publican.

Al tratarse de un repositorio de checkpoints y no de una model card de un modelo generativo de texto, no hay informacion sobre parametros, longitud de contexto, idiomas ni cuantizacion. Todo lo no documentado se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente condicionada con codificador de grafos (VAE + LDM + SupCond) sobre CircuitNet-N14 y N28; difusion con acondicionamiento fisico |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en precision nativa PyTorch (`.pt`) |
| Idiomas soportados | no disponible (modelo no linguistico; tarea de prediccion de temporizacion en circuitos) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`), con `SHA256SUMS.txt` y `CHECKPOINT_INDEX.json` para verificacion e indexado |

## Arquitectura y entrenamiento

La informacion disponible indica que DiffTiming emplea un esquema de difusion latente condicional aplicado a grafos de circuitos, con un codificador VAE, un modelo de difusion latente (LDM) y un modulo de condicionamiento supervisado (SupCond). El marco base de difusion latente condicional y los checkpoints base de 10K para N14/N28 proceden de CLDRoute (`kiranthorat/CLDRoute`) y no se duplican en este repositorio. Los datos derivados, las caracteristicas de N28, los datos de congestion de isla y las particiones se publican en el dataset asociado `yongxiao1012/DiffTiming-dataset`.

El entrenamiento se organiza en fases: preentrenamiento (N14 matched-4688, N28 con validacion cruzada de tres pliegues en las islas `zero-riscy-a`, `RISCY-a` y `RISCY-FPU-a`, y mapas de riesgo de la fase 4) y ajuste downstream (fase 5, Full-5069 V2, baselines externos de CircuitNet-GNN y Prerout-GNN, fases B/C, curvas de eficiencia de datos con 256/512/1024/2048 muestras, remuestreos balanceados `draw_r1`/`draw_r2`, validacion cruzada N28, LOFO y ablaciones). El numero de tokens de entrenamiento, la composicion exacta del dataset y el uso de RLHF/DPO no son aplicables ni estan disponibles. Quedan tres semillas de baseline `cond_full` pendientes de finalizar y anexar.

## Capacidades

- Prediccion de temporizacion (timing prediction) en diseno fisico de circuitos VLSI sobre los benchmarks CircuitNet-N14 y CircuitNet-N28.
- Generacion condicionada mediante difusion latente sobre representaciones de grafo del circuito.
- Modelado de congestion de isla y mapas de riesgo (fase 4, `phase4_risk_map`).
- Evaluacion comparativa frente a baselines de grafos (CircuitNet-GNN, Prerout-GNN).
- Experimentos de eficiencia de datos (regimenes de 256, 512, 1024 y 2048 muestras).
- Validacion cruzada en tres pliegues y validacion leave-one-family-out (LOFO) en N28.
- No dispone de capacidades linguisticas, de vision, de tool calling ni de razonamiento multi-paso en el sentido de los LLM.

## Casos de uso

- Investigacion academica en EDA: uso de los checkpoints de preentrenamiento (`pretrain/`) como punto de partida reproducible para experimentos de prediccion de temporizacion con difusion sobre CircuitNet-N14 y N28.
- Evaluacion comparativa de baselines: los checkpoints de `downstream/step3_p0_2_full5069_baselines` permiten reproducir la comparacion frente a CircuitNet-GNN y Prerout-GNN bajo el mismo protocolo de particiones.
- Estudios de eficiencia de datos: la suite `step4_p2_1_data_efficiency` (57 ficheros) sirve para analizar el rendimiento segun el volumen de muestras de entrenamiento (256 a 2048).
- Validacion de generalizacion entre familias de diseno: los checkpoints de `n28_lofo` (39 ficheros) permiten medir el comportamiento leave-one-family-out en N28.
- Ablaciones de componentes: la suite `step3_p1_2_v2_ablation` se emplea para aislar la contribucion del condicionamiento fisico y del modulo de difusion.
- Analisis de riesgo y congestion: los checkpoints `phase4_risk_map` se usan para estudiar la prediccion de mapas de riesgo en el flujo de diseno fisico.
- Integracion en pipelines de investigacion PyTorch: los ficheros `.pt` se cargan directamente en scripts de inferencia o evaluacion con `CHECKPOINT_INDEX.json` como indice de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 2,3 GB en total, pero se desconoce el tamano y la memoria de cada checkpoint individual.
- GPU recomendadas: no disponible; no se especifican requisitos de GPU ni VRAM en la model card.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga directa en PyTorch (los pesos son `.pt`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiffTiming-checkpoints (yongxiao1012) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face (repo de checkpoints) |
| CLDRoute (kiranthorat/CLDRoute) | no disponible | no disponible | no disponible | no disponible | Hugging Face (checkpoints base 10K N14/N28) |
| CircuitNet-GNN / Prerout-GNN (baselines) | no disponible | no disponible | no disponible | no disponible | Usados como baselines en este repo |

## Limitaciones y advertencias

- Es un repositorio de checkpoints y no un modelo listo para usar: no incluye informacion de parametros, configuracion de inferencia ni scripts de ejecucion en la model card.
- Los datos de arquitectura, tamano y requisitos de hardware no estan disponibles, lo que dificulta estimar costes de despliegue.
- El contenido del dataset derivado y de los datos de congestion de N28 se distribuye en otro repositorio (`yongxiao1012/DiffTiming-dataset`), por lo que la reproducibilidad depende de descargarlo y verificar su integridad.
- Hay tres semillas de baseline `cond_full` pendientes de finalizar, por lo que los resultados comparativos pueden estar incompletos.
- Aunque la licencia es Apache-2.0, los checkpoints base provienen de CLDRoute y los datos de CircuitNet tienen sus propias condiciones de atribucion; conviene revisar las licencias de esas fuentes antes de uso comercial.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto porque el modelo no es linguistico; las limitaciones relevantes son de validez experimental y de datos de entrenamiento.
- El uso previsto es la investigacion en EDA; no hay evidencia publicada de validacion en produccion ni de generalizacion a otros nodos de proceso distintos de N14/N28.

## Enlaces

- Hugging Face (checkpoints): https://huggingface.co/yongxiao1012/DiffTiming-checkpoints
- Dataset asociado: https://huggingface.co/datasets/yongxiao1012/DiffTiming-dataset
- Checkpoints base CLDRoute: https://huggingface.co/kiranthorat/CLDRoute
- Referencia CircuitNet (Chai et al., *CircuitNet: An Open-Source Dataset for Machine Learning in VLSI CAD Applications*): no disponible como enlace en la informacion proporcionada
