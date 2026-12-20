# wsadwsad6779/fasterwam-v29-pod-backup

## Resumen

FasterWAM V29 Pod Backup es un repositorio de respaldo publicado por el usuario wsadwsad6779 que contiene el estado completo de una investigación sobre manipulación robótica condicionada por cantidad. El objetivo del proyecto es entrenar un modelo capaz de seleccionar, agarrar y transportar un número exacto de galletas (N) a una caja siguiendo una instrucción, un problema de control visuomotor con condicionamiento numérico. El repositorio ocupa 8,4 GB e incluye checkpoints de entrenamiento (base, LoRA de supervisión por pares y sondas específicas para N=4 y N=6), scripts de entrenamiento y evaluación, datos de episodios expertos y diagnósticos.

No se trata de un modelo de lenguaje generativo, sino de un artefacto de investigación en robótica (posiblemente basado en un transformer de política con encoder de texto T5/WanTextEncoder v3). El resultado principal documentado es negativo: el modelo colapsa a una media condicional y ancla su estrategia de conteo en 5 independientemente de la instrucción, con una tasa de acierto exacto del 0 % para N=6 y del 10 % para N=4. La relevancia actual es metodológica: documenta un caso de fallo de condicionamiento numérico y las salvaguardas necesarias (LoRA-only, supervisión por pares, sondas de un solo N) para diagnosticarlo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (política visuomotora con encoder de texto T5/WanTextEncoder v3; detalles del backbone no especificados) |
| Parámetros totales | No disponible (se menciona un action_expert de 558 M parámetros entrenable) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (las instrucciones de texto se codifican con T5; el repositorio está documentado en chino) |
| Licencia | No disponible |
| Formato de pesos | PyTorch `.pt` (checkpoints); embeddings en caché T5; datos en `.npz` |

## Arquitectura y entrenamiento

La documentación describe una política de manipulación condicionada por instrucción textual, con un módulo `action_expert` de 558 M parámetros y un encoder de texto T5 (WanTextEncoder v3) que genera embeddings para las instrucciones `move-{4,5,6}`. El entrenamiento se organiza en fases: una base `B12K_base` entrenada con mezcla de datos N=4 y N=6 durante 12 000 pasos (3,5 GB), una fase de supervisión por pares `L_pair` con LoRA (1,26 GB, 1500 pasos) y sondas de un solo N (`probe_N4only`, `probe_N6only`, 3,5 GB cada una). Los datos expertos constan de 72 episodios con una distribución bimodal perfecta: N=4 con 4 bloques y grip 0,342; N=6 con 6 bloques y grip 0,549.

Las innovaciones técnicas documentadas son de tipo metodológico más que arquitectónico: supervisión por pares (`L_pair`) para forzar la discriminación entre N=4 y N=6, restricción estricta a LoRA-only (se detectó y corrigió un fallo en el que `set_trainable` hacía entrenable el backbone de 558 M), y un `sstart clamp` para manejar diferencias en el número de frames entre los `.npz` de N=4 y N=6. No se documentan detalles sobre datos de preentrenamiento, RLHF/DPO ni técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Control visuomotor de manipulación robótica: selección, agarre y transporte de objetos a un contenedor.
- Condicionamiento por instrucción textual mediante embeddings T5 (`move-4`, `move-5`, `move-6`).
- Conteo de objetos: capacidad objetivo del proyecto, aunque el resultado documentado es que el modelo ancla su estrategia en 5 y no responde a la instrucción N.
- Evaluación multi-semilla (10-seed eval) mediante scripts de sonda (`_v3_eval_probe.py`, `_v3_eval_promptA.py`).
- Soporte de entrenamiento con LoRA y supervisión por pares.
- No se documentan capacidades de generación de texto, código, matemáticas, visión general, tool calling ni razonamiento multi-paso.

## Casos de uso

- Investigación sobre condicionamiento numérico en políticas robóticas: el repositorio sirve como caso de estudio reproducible de colapso a la media condicional, con checkpoints y diagnósticos que permiten replicar el análisis del punto de ruptura (BREAKPOINT=H4-partial).
- Reproducción de experimentos de supervisión por pares: los checkpoints `pair_l1500` y los scripts `_pair_train.py` permiten continuar la fase 3 y verificar si `exact==4` supera el 30 %.
- Diagnóstico de fallos de entrenamiento: los registros (`SUPERVISOR_PROGRESS` con 311 entradas, `POD_JOB_STATE`) y los diagnósticos JSON/MD documentan lecciones como el fallo de LoRA-only o el desajuste de plantillas de prompt.
- Desarrollo de sondas de un solo N: los checkpoints `probe_N4only` y `probe_N6only` permiten aislar el efecto de datos unimodales frente a la mezcla bimodal.
- Benchmarking de pipelines de evaluación robótica: el框架 `_b1a_eval_box.py` y los evaluadores de sonda pueden reutilizarse para medir exactitud posicional y de conteo en tareas de recogida.
- Archivado y recuperación de experimentos en entornos efímeros: el repositorio documenta un procedimiento de restauración tras la expiración de un pod (AutoDL), útil como plantilla de respaldo de investigación.

## Benchmarks y rendimiento

Los únicos resultados numéricos disponibles son métricas internas de la investigación, no benchmarks estándar:

| Métrica | Resultado |
|---|---|
| Exact match N=4 (base 4/6混训) | 10 % |
| Exact match N=5 (base 4/6混训) | 60 % |
| Exact match N=6 (base 4/6混训) | 0 % |
| Sonda N4 pura, 6k pasos | exact==4: 0/10; posición ≡ 5 |
| Señal N por embedding (cadena A) | 0,246× diferencia de plantilla (débil) |
| Propagación (cadena C) | 8,98 % |
| Evaluación L_pair (fase 3) | 23/30 episodios completados, resultado pendiente |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El checkpoint base ocupa 3,5 GB y los LoRA entre 1,26 GB y 3,5 GB en disco; la VRAM dependerá del backbone no especificado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama o TGI no aplican a este tipo de artefacto; el despliegue sería mediante PyTorch y los scripts del repositorio).
- Latencia y throughput: no disponibles.
- Nota operativa: el entrenamiento se ejecutó en un pod de AutoDL con ventana de expiración, lo que motivó el respaldo.

## Comparativa con modelos similares

No disponible. No se identifican en la información proporcionada modelos comparables de condicionamiento numérico en manipulación robótica ni alternativas de la misma categoría.

## Limitaciones y advertencias

- El resultado principal es un fallo: el modelo no responde a la instrucción de cantidad y ancla su estrategia en 5 (punto medio de la distribución bimodal 4/6).
- La supervisión por pares (`L_pair`) está en evaluación (23/30 episodios); su eficacia no está confirmada.
- El repositorio es un respaldo de emergencia con fecha de expiración del pod; puede contener artefactos incompletos o no verificados.
- No se especifican licencia, idiomas ni términos de uso; el uso comercial no está autorizado de forma explícita.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado: no hay evidencia de validación externa.
- Riesgo de sobreajuste a plantillas de prompt: se documenta un desajuste entre `move` y `transfer` que provocó evaluación fuera de distribución.
- Los datos de evaluación son de un único entorno simulado y un número reducido de episodios (10 semillas, 30 episodios), por lo que la generalización no está establecida.
- El contenido de la model card está en chino y contiene instrucciones operativas internas; no debe interpretarse como documentación de uso para terceros.

## Enlaces

- Hugging Face: https://huggingface.co/wsadwsad6779/fasterwam-v29-pod-backup
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
