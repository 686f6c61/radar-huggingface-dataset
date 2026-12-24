# SZLHOLDINGS/salad-chaski-frontier-9b-op1-r11

## Resumen
salad-chaski-frontier-9b-op1-r11 es un adaptador LoRA (etiqueta `szl-kind:adapter`) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-9B. Pertenece al programa interno "salad-chaski-frontier-9b-op1", una escalera de variantes orientadas a razonamiento con abstención (*abstention-aware frontier program*) sobre el mismo backbone de 9B. El repositorio ocupa 0,1 GB, contiene 29 ficheros y un único fichero de pesos, y sus pesos se distribuyen en safetensors dentro del subdirectorio `final/`, no en la raíz del repo.

Según la propia model card, esta revisión (`r11`) está marcada como **rung histórico de frontera**: ha sido superada (*superseded*) y se conserva solo por trazabilidad de linaje. La revisión operativa vigente en la auditoría de 2026-12-06 era `SZLHOLDINGS/salad-chaski-frontier-9b-op1-r20-shrink25`. El artefacto registra 0 descargas, algo esperado en artefactos internos de linaje, herramientas, canarios y repositorios históricos.

Para un desarrollador externo, el interés es limitado: no hay benchmarks publicados, no se documentan datos de entrenamiento ni composición del dataset, y el uso práctico depende del modelo base Qwen3.5-9B más el adaptador PEFT cargado desde la subcarpeta `final/`. Su relevancia ahora es de trazabilidad interna del "estate" de SZLHOLDINGS (doctrina *measured truth*, con auditoría de modelo a nivel de estate).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.5-9B (no se detalla en la card la arquitectura interna del adaptador) |
| Parametros totales | No disponible para el adaptador; modelo base Qwen3.5-9B (9B nominales) |
| Parametros activos | No disponible (no es MoE, según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT en subcarpeta `final/`) |

Otros datos del repositorio: 29 ficheros, 1 fichero de pesos, tamaño 0,1 GB, `pipeline_tag: text-generation`, creado el 2026-11-23, actualizado el 2026-12-24, auditoría `szl-audit:2026-12-21`.

## Arquitectura y entrenamiento
El artefacto es un adaptador de tipo PEFT/LoRA sobre `Qwen/Qwen3.5-9B`, con la carga prevista mediante `peft.PeftModel.from_pretrained(..., subfolder="final")`. La ficha del autor no ofrece detalles sobre rango del adaptador, módulos objetivo, hiperparámetros de entrenamiento, número de tokens vistos, composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. Tampoco documenta innovaciones técnicas propias (decodificación especulativa, atención lineal, etc.).

La única información de proceso disponible es contextual: el adaptador pertenece al programa `salad-chaski-frontier-9b-op1` descrito como "abstention-aware frontier program", y existen recetas de linaje y veredictos de evaluación en los receipts de `SZLHOLDINGS/wave-logs` (programa ouroboros), no incluidos en esta ficha. La card advierte explícitamente que la revisión `r11` está superada por `r20-shrink25`.

## Capacidades
- Generación de texto (pipeline declarado `text-generation`) sobre el modelo base Qwen3.5-9B.
- Orientación declarada a razonamiento con abstención (*abstention-aware*), es decir, comportamiento entrenado para declinar respuestas cuando no hay base suficiente; no se documenta metodología ni métricas.
- Capacidades heredadas del modelo base (código, matemáticas, multilingüismo, tool calling): **no verificadas ni documentadas** en esta card; dependen íntegramente de Qwen3.5-9B.
- No se documentan modo thinking, visión, audio, soporte de agentes ni multi-step reasoning específicos del adaptador.
- Carga: requiere especificar `subfolder="final"`; una llamada a la raíz del repositorio falla según la propia card.

## Casos de uso
- Trazabilidad de linaje interno: conservar la revisión `r11` como eslabón auditable de la escalera `salad-chaski-frontier-9b-op1`, comparándola con `r20-shrink25` en experimentos reproducibles.
- Reproducción de evaluaciones internas del estate: cargar el adaptador con PEFT sobre Qwen3.5-9B y reproducir los veredictos registrados en los receipts de `SZLHOLDINGS/wave-logs`.
- Estudios de abstención y calibración: usar el adaptador como checkpoint intermedio en experimentos sobre cuándo un modelo de 9B debe declinar responder frente a alucinar.
- Base para *delta-merging*: al ser un LoRA de 0,1 GB, permite aplicar o fusionar el delta sobre el modelo base en pipelines de experimentación con transformers y PEFT.
- Canarios de regresión: mantener el artefacto como referencia congelada en pruebas de que los cambios de infraestructura (carga por subcarpeta, versiones de PEFT/transformers) no rompen la reproducibilidad.
- Auditoría de gobernanza: usar la card y los stamps (`szl-audit:2026-12-21`) como ejemplo de ficha unificada generada por auditoría automática en un catálogo de modelos internos.
- No se recomienda su uso en atención al cliente, generación de código en producción ni despliegue con requisitos de SLA mientras no existan evaluaciones publicadas y la revisión operativa vigente es otra (`r20-shrink25`).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La card menciona veredictos de evaluación en `SZLHOLDINGS/wave-logs`, pero no incluye números (MMLU, HumanEval, GSM8K ni equivalentes).

## Requisitos de hardware
- VRAM estimada: no disponible de forma específica. El adaptador pesa 0,1 GB; debe añadirse la memoria del backbone Qwen3.5-9B en el tipo elegido (el backbone de 9B en bf16 razonablemente requiere del orden de 18-20 GB de VRAM, cálculo orientativo no documentado en la card).
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño del backbone, un modelo de 9B en cuantización de 4-8 bits es apto para GPUs consumer de 24 GB (por ejemplo, RTX 4090/3090), pero es una inferencia de categoría, no un dato publicado.
- Cabe en GPU consumer: previsiblemente sí con cuantización del modelo base; no confirmado en la card.
- Opciones de despliegue: carga documentada con `transformers` + `peft` (subfolder `final/`); no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, ni existen pesos GGUF publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Relación | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| salad-chaski-frontier-9b-op1-r11 (este) | Adaptador LoRA sobre Qwen3.5-9B | 9B (base) + LoRA 0,1 GB | No disponible | apache-2.0 | HF, 0 descargas, subcarpeta `final/` |
| Qwen/Qwen3.5-9B | Modelo base | 9B | No disponible en esta ficha | No indicada en esta ficha | HF |
| SZLHOLDINGS/salad-chaski-frontier-9b-op1-r20-shrink25 | Revisión operativa vigente de la misma escalera | 9B (base) + LoRA | No disponible | apache-2.0 (según catálogo del autor) | HF |

No se dispone de datos de rendimiento para comparar ninguno de los tres; no se identifican alternativas externas comparables documentadas en la información proporcionada.

## Limitaciones y advertencias
- Estado explícitamente histórico: la card indica que `r11` está *superseded* por `r20-shrink25`; no debe usarse como artefacto operativo.
- Sin benchmarks ni evaluaciones numéricas publicadas: no hay evidencia cuantitativa de rendimiento ni de mejora frente al modelo base.
- Sin documentación de datos de entrenamiento: se desconocen composición del dataset, número de tokens y posibles sesgos introducidos por el adaptador.
- Riesgo de alucinación no evaluado; la orientación "abstention-aware" es una declaración de programa, no un resultado medido.
- Idiomas soportados no disponibles; capacidades multilingües no confirmadas.
- Carga frágil: el adaptador está en la subcarpeta `final/`; cualquier integración debe pasar `subfolder="final"`, y la comanda de `AutoModelForCausalLM.from_pretrained` sobre la raíz falla.
- Licencia apache-2.0 declarada para el adaptador, pero la licencia y condiciones del modelo base Qwen3.5-9B deben verificarse por separado antes de uso comercial.
- Artefacto interno con 0 descargas y sin comunidad: no hay soporte, issues ni mantenimiento previsible.

## Enlaces
- Hugging Face (adaptador): https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-9b-op1-r11
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Revisión operativa vigente de la escalera: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-9b-op1-r20-shrink25
- Índice del estate: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Logs y receipts de auditoría (referenciados en la card): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Organización en GitHub: https://github.com/szl-holdings
