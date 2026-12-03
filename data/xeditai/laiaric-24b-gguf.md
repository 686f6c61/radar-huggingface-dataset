# xeditai/laiaric-24b-GGUF

## Resumen

Laiaric-24B es un modelo de lenguaje especializado en extracción estructurada de texto a JSON, desarrollado por xeditai. Su tarea principal es convertir texto no estructurado (traza de errores, tickets de SDK, especificaciones de servicios) en JSON con forma de esquema, donde cada campo extraído incluye un `value` y un fragmento de `evidence` que cita el texto fuente. Está pensado como paso previo a un planificador o herramienta que consuma la salida, no como un modelo conversacional general.

El modelo base es Mistral Small 24B Instruct 2501, sobre el que se ha aplicado un ajuste fino con LoRA. La versión aquí descrita es la cuantización GGUF Q4_K_S "standalone" (13,55 GB), que ya lleva el adaptador fusionado. El repositorio incluye también un LoRA F16 GGUF (39,34 MB) para usar sobre el GGUF base compatible, y un adaptador PEFT en el repositorio principal.

La relevancia de este lanzamiento radica en su enfoque de evaluación: en una muestra equilibrada de 30 filas del conjunto S2, el ajuste eleva el F1 exacto de campo de 92,59% (Mistral base) a 99,17%, con ganancias de hasta +22,78 pp en tickets de bugs de SDK y +15,00 pp en esquemas no vistos. La validez de esquema y la precisión de evidencia alcanzan 1,0000. Los resultados son de vista previa (30 de 300 filas), lo que conviene tener en cuenta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (basado en Mistral Small 24B Instruct 2501) |
| Parámetros totales | 19.660.800 (dato de safetensors del repo PEFT; el modelo base es Mistral Small 24B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens en el perfil de servicio probado (no se especifica el máximo del modelo base) |
| Tipos de cuantización | Q4_K_S (standalone, 13,55 GB); LoRA F16 GGUF (39,34 MB); PEFT LoRA (base de entrenamiento fijada en 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors/PEFT (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Mistral Small 24B Instruct 2501, un transformer decoder-only, y se especializa mediante un ajuste fino con LoRA. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO adicionales. El adaptador PEFT se entrenó sobre una base fijada en 4 bits, y el LoRA resultante se puede aplicar sobre un GGUF Mistral Small 24B Instruct 2501 Q4_K_S compatible.

La innovación principal no está en la arquitectura, sino en el formato de salida y la metodología de evaluación. El modelo produce un sobre de respuesta restringido por esquema en el que cada campo tiene `value` y `evidence`, con `null` cuando el texto no declara el valor. La evaluación usa un conjunto S2 de 300 filas, del que se reportan 30 ejemplos balanceados en seis dominios (especificaciones de aplicación, triaje de fallos, configuraciones candidatas de agente, propuestas de hillclimbing de RL, tickets de bugs de SDK y esquemas generales no vistos). El despliegue probado usa llama.cpp b11836, un solo slot, 4.096 tokens de contexto, flash-attention y caché K/V en q8_0, con reparto de capas `-ts 7,6` sobre dos GPUs.

## Capacidades

- Extracción de texto a JSON guiada por esquema, con tipos y campos anulables.
- Citación de evidencia: cada campo extraído incluye un fragmento literal del texto fuente que lo respalda.
- Manejo de valores ausentes mediante `null` cuando el esquema lo permite (precisión y recall de nulos de 1,0000 en la muestra reportada).
- Extracción sobre dominios diversos: especificaciones de aplicación, triaje de fallos, tickets de bugs de SDK, configuraciones de agente y propuestas de RL.
- Generalización a esquemas no vistos (F1 de 1,0000 en la muestra de esquemas generales no vistos).
- Integración con la API compatible con OpenAI de llama.cpp y restricción mediante `response_format` con JSON Schema.
- Salida determinista con `temperature: 0` en el flujo recomendado.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo "thinking". El modelo está orientado a una única tarea de extracción.

## Casos de uso

- Triaje de trazas de error: enviar un stack trace y un esquema con `status_code` y `root_cause` para obtener JSON con evidencia citada; el modelo fue entrenado y evaluado específicamente en este dominio (F1 de 1,0000 en triaje de fallos).
- Procesamiento de tickets de bugs de SDK: extraer campos estructurados de tickets sin formato; es donde el ajuste logra la mayor ganancia (+22,78 pp frente al base), lo que lo hace adecuado para pipelines de soporte técnico.
- Normalización de especificaciones de servicios: convertir documentos de especificación en JSON con forma de esquema para alimentar validadores o generadores de configuración; el dominio de especificaciones de aplicación mantiene F1 de 1,0000.
- Paso de extracción previo a un planificador de agentes: usar la salida JSON como entrada estructurada de un planner o herramienta, con la ventaja de que cada campo lleva evidencia verificable antes de disparar acciones.
- Extracción sobre esquemas nuevos no vistos: el modelo generaliza a esquemas arbitrarios (F1 de 1,0000 en la muestra de esquemas generales), lo que permite usarlo como extractor genérico sin reentrenar por cada cliente.
- Despliegue local con requisitos moderados: el GGUF standalone Q4_K_S (13,55 GB) se ejecuta en dos RTX 3060 con un pico de 13.691 MiB sobre la línea base, adecuado para entornos on-premise sin GPUs de datacenter.
- Generación de propuestas estructuradas en bucles de RL: el dominio de propuestas de hillclimbing de RL pasa de 0,9333 a 1,0000, útil para serializar propuestas de hiperparámetros o configuraciones en pipelines automatizados.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 30 filas balanceadas del conjunto S2 (vista previa de 300 filas):

| Métrica | Mistral Small Q4_K_S | Base + LoRA F16 | Standalone Q4_K_S |
|---|---:|---:|---:|
| F1 exacto de campo | 0.9259 | 0.9917 | 0.9917 |
| Validez de esquema | 1.0000 | 1.0000 | 1.0000 |
| Precisión de evidencia | 1.0000 | 1.0000 | 1.0000 |
| Precisión de nulos | 0.9070 | 1.0000 | 1.0000 |
| Recall de nulos | 0.9512 | 1.0000 | 1.0000 |
| F1 de nulos | 0.9286 | 1.0000 | 1.0000 |
| Error de calibración esperado (↓) | 0.0390 | 0.0127 | 0.0099 |
| Throughput | 21,80 tok/s | 19,36 tok/s | 20,68 tok/s |

Desglose de F1 exacto de campo por dominio (cinco ejemplos por dominio):

| Dominio | Mistral | Base + LoRA | Standalone | Delta standalone |
|---|---:|---:|---:|---:|
| Especificaciones de aplicación | 1.0000 | 1.0000 | 1.0000 | 0,00 pp |
| Triaje de fallos | 1.0000 | 1.0000 | 1.0000 | 0,00 pp |
| Configuraciones candidatas de agente | 1.0000 | 0.9500 | 0.9500 | −5,00 pp |
| Propuestas de hillclimbing de RL | 0.9333 | 1.0000 | 1.0000 | +6,67 pp |
| Tickets de bugs de SDK | 0.7722 | 1.0000 | 1.0000 | +22,78 pp |
| Esquemas generales no vistos | 0.8500 | 1.0000 | 1.0000 | +15,00 pp |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El pico de memoria del perfil standalone fue de 13.691 MiB sobre la línea base sumando ambas GPUs, y superó las cuatro puertas de publicación según el autor.

## Requisitos de hardware

- VRAM estimada: el perfil probado con el GGUF Q4_K_S (13,55 GB) registró un pico de 13.691 MiB sobre la línea base entre dos GPUs, con contexto de 4.096 tokens, flash-attention y caché K/V en q8_0.
- GPU recomendadas: el autor validó el despliegue en dos RTX 3060 con reparto de capas `-ts 7,6`. Para el LoRA F16 sobre un GGUF base Mistral Small 24B Q4_K_S se necesita además el archivo base (el adaptador son solo 39,34 MB).
- Cabe en GPU de consumo: sí, en el perfil de dos RTX 3060 documentado. No se especifica si cabe en una única GPU de consumo.
- Opciones de despliegue: llama.cpp mediante `llama-server` (build b11836 en las pruebas), con endpoint compatible con OpenAI. El repositorio está etiquetado para llama.cpp; no se documentan despliegues con vLLM, TGI u Ollama.
- Latencia y throughput: 20,68 tok/s en el standalone Q4_K_S, 19,36 tok/s con el LoRA F16 sobre base y 21,80 tok/s en Mistral Small Q4_K_S sin ajuste. El throughput depende del perfil de servicio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 de campo (S2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Laiaric-24B standalone Q4_K_S | Mistral Small 24B (base) | 4.096 en perfil probado | 0.9917 | Apache 2.0 | GGUF en HF |
| Laiaric-24B LoRA F16 | Mistral Small 24B (base) | 4.096 en perfil probado | 0.9917 | Apache 2.0 | Adaptador GGUF + base |
| Mistral Small 24B Instruct 2501 Q4_K_S | 24B | no disponible | 0.9259 | no disponible | GGUF en HF |
| Laiaric-open 4.3B Q8_0 | 4,3B | no disponible | 0.9739 (informe de 60 filas) | no disponible | GGUF en HF |

La comparación con Laiaric-open 4.3B no es directa: el autor indica que la muestra y la configuración de servicio difieren de las ejecuciones del 24B, por lo que los números no son estrictamente equiparables.

## Limitaciones y advertencias

- Los resultados son de vista previa: 30 filas de un conjunto de 300, con selección balanceada en seis dominios. No deben tomarse como rendimiento definitivo en producción.
- El modelo está especializado en extracción a JSON; no se documentan capacidades conversacionales generales, tool calling ni razonamiento multi-paso.
- El dominio de configuraciones candidatas de agente empeora ligeramente en el standalone (−5,00 pp, de 1,0000 a 0,9500), por lo que conviene validar ese caso concreto.
- La salida debe validarse contra el esquema y la evidencia antes de disparar acciones; el propio autor lo advierte explícitamente.
- El contexto probado es de 4.096 tokens; no se especifica el máximo del modelo base ni el comportamiento con entradas más largas.
- No se documentan idiomas soportados ni sesgos conocidos.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo base es Mistral Small 24B y conviene revisar las condiciones de la licencia del base para el despliegue combinado.
- Riesgo de alucinación no cuantificado fuera de la muestra evaluada; el formato de evidencia mitiga el problema pero no lo elimina.

## Enlaces

- Repositorio GGUF: https://huggingface.co/xeditai/laiaric-24b-GGUF
- Repositorio PEFT: https://huggingface.co/xeditai/laiaric-24b
- Laiaric-open 4.3B: https://huggingface.co/xeditai/laiaric-open
- Baseline JSON (Mistral): https://huggingface.co/xeditai/laiaric-24b-GGUF/blob/main/benchmark-mistral-baseline.json
- LoRA JSON: https://huggingface.co/xeditai/laiaric-24b-GGUF/blob/main/benchmark-lora.json
- Standalone JSON: https://huggingface.co/xeditai/laiaric-24b-GGUF/blob/main/benchmark-standalone.json
