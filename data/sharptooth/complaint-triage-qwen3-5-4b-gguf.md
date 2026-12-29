# Sharptooth/complaint-triage-qwen3.5-4b-gguf

## Resumen

`Sharptooth/complaint-triage-qwen3.5-4b-gguf` es un modelo derivado de `unsloth/Qwen3.5-4B` ajustado con QLoRA para clasificar reclamaciones financieras de consumidores en un JSON estricto con cinco campos: producto, subproducto, problema, urgencia y pista de regulación. Lo desarrolla el usuario Sharptooth como componente del proyecto de demostración `fintech-complaint-copilot`, y se distribuye en formato GGUF cuantizado a Q4_K_M, listo para servirse con `llama-server`.

El modelo parte de un corpus de narrativas del CFPB (Consumer Financial Protection Bureau) con etiquetas de urgencia generadas de forma semiautomática (reglas más Gemini), y aplica un ajuste supervisado ligero sobre el modelo base en bf16 antes de cuantizar con la matriz de importancia estándar de Unsloth. El resultado es un clasificador especializado de 4B parámetros con una ventana de contexto heredada del modelo base, pensado para ejecutarse en GPU de consumo y con latencias sub-segundo.

Su relevancia es acotada: no es un modelo generalista, sino una pieza de triaje para un flujo concreto de atención al cliente en fintech. La licencia Apache 2.0 y el formato GGUF facilitan su integración en entornos locales, aunque el propio autor advierte de que no debe usarse fuera del proyecto de demostración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B; detalles internos no disponibles) |
| Parametros totales | 4B (según el modelo base `unsloth/Qwen3.5-4B`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 2,8 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `unsloth/Qwen3.5-4B` en su revisión `3764fa359b9082ea5a1e4a5e3ac3aaf6e9671636`. Sobre esa base se aplicó un ajuste QLoRA en precisión NF4 con LoRA de rango 16, alpha 16 y dropout 0 en las capas de atención y MLP del modelo de lenguaje. El entrenamiento usó tasa de aprendizaje 2e-4 con decaimiento lineal, 20 pasos de calentamiento, batch efectivo de 1 x 8, una única época (750 pasos), pérdida calculada solo sobre la completion, sin empaquetado de secuencias y en bf16 sobre una RTX 3060 Laptop, con una duración aproximada de 90 minutos mediante Unsloth.

Los datos provienen de `Sharptooth/complaint-triage-data@a942636b39bcb0f2bdde1b6c08707d338257645d`, con 6.000 ejemplos de entrenamiento, 600 de validación y 600 de test, extraídos de narrativas del CFPB con etiquetas de urgencia plateadas (reglas más Gemini). El adaptador resultante (`Sharptooth/complaint-triage-qwen3.5-4b-lora`) se fusionó en el modelo base en bf16 y después se cuantizó a Q4_K_M con llama.cpp b13565 usando la matriz de importancia `unsloth/Qwen3.5-4B-GGUF@e87f176479d0855a907a41277aca2f8ee7a09523 imatrix_unsloth`. El prompt de sistema empleado es `prompts/triage_ft.md` con el modo de razonamiento desactivado.

## Capacidades

- Clasificación de reclamaciones financieras de consumidores en JSON estricto con los campos `product`, `sub-product`, `issue`, `urgency`, `regulation hint` y `customer_id`.
- Extracción de identificadores de cliente sintéticos con el formato `CUST-` seguido de seis dígitos, presentes en el 20 % de las narrativas de entrenamiento.
- Generación de salida restringida por esquema JSON (JSON-schema constrained) cuando se sirve con `llama-server`.
- Ejecución con el modo de razonamiento desactivado, lo que reduce latencia y verbosidad.
- Soporte de conversación de un solo turno orientada a tarea; no está pensado para diálogo multi-turno abierto.
- Capacidad multilingüe limitada al inglés, según la etiqueta `language: [en]`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni matemáticas avanzadas.

## Casos de uso

- Triaje automático de reclamaciones en un back-office fintech: el modelo recibe la narrativa del cliente y devuelve un JSON con producto, subproducto, problema, urgencia y pista regulatoria, listo para enrutar el ticket al equipo correspondiente.
- Enrutamiento previo a agentes humanos: al clasificar la urgencia y el producto en una sola llamada, permite priorizar colas de atención y asignar casos complejos a especialistas.
- Alimentación de pipelines de cumplimiento: la pista de regulación generada puede usarse como señal inicial para determinar si un caso requiere revisión normativa, siempre con validación humana posterior.
- Anonimización y trazabilidad: la extracción del `customer_id` sintético permite enlazar la clasificación con el registro del cliente en el sistema de demostración sin procesar texto libre adicional.
- Evaluación comparativa de clasificadores: sirve como línea base ajustada frente al Qwen3.5-4B original con 5-shot, útil para medir la ganancia real del ajuste en tareas de clasificación estructurada.
- Despliegue en local o en edge para prototipos: al estar en GGUF Q4_K_M y ocupar 2,8 GB, puede ejecutarse en una GPU de portátil (RTX 3060 Laptop) con latencia mediana de 0,86 s, adecuado para demos y pruebas de concepto.
- Generación de datos etiquetados para entrenamiento posterior: las salidas JSON pueden revisarse y reutilizarse como pseudoetiquetas en un bucle de mejora del clasificador.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test de 600 ejemplos, servidos con `llama-server` y con salida restringida por esquema JSON, medidos en una RTX 3060 Laptop:

| Modelo | Product F1 | Issue F1 | Urgency acc. | JSON válido | Latencia mediana |
|---|---|---|---|---|---|
| Qwen3.5-4B Q4_K_M, 5-shot | 0,775 | 0,307 | 0,710 | 1,000 | 1,01 s |
| Este modelo (ft-merged) | 0,826 | 0,448 | 0,845 | 1,000 | 0,86 s |

La métrica macro-F1 se calcula sobre las etiquetas gold. La exactitud de urgencia mide la concordancia con el etiquetador plateado (reglas más Gemini), no con anotación humana. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2,8 GB de pesos en Q4_K_M, más overhead de contexto y del servidor; en la práctica encaja en GPUs con 4 GB o más.
- GPU recomendadas: RTX 3060 Laptop (usada por el autor, con latencia mediana de 0,86 s), RTX 4060, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 4 GB de VRAM; también es viable en CPU con llama.cpp, aunque la latencia aumenta.
- Opciones de despliegue: `llama-server` (recomendado por el autor, con `scripts/start_model_server.sh` y la variable `TRIAGE_GGUF`), llama.cpp, Ollama y cualquier runtime compatible con GGUF; no se documenta compatibilidad con vLLM ni TGI.
- Latencia y throughput: latencia mediana de 0,86 s por petición en RTX 3060 Laptop con salida restringida por esquema JSON; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Product F1 / Issue F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (complaint-triage-qwen3.5-4b-gguf) | 4B | no disponible | 0,826 / 0,448 | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-4B Q4_K_M, 5-shot | 4B | no disponible | 0,775 / 0,307 | Apache 2.0 (según base) | GGUF en Hugging Face |
| Otros clasificadores de reclamaciones CFPB | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es frente al modelo base sin ajuste en modo 5-shot, donde el ajuste mejora el F1 de producto en 0,051 puntos, el de issue en 0,141 y la exactitud de urgencia en 0,135, además de reducir la latencia mediana de 1,01 s a 0,86 s.

## Limitaciones y advertencias

- El propio autor indica que el modelo no debe usarse fuera del proyecto de demostración.
- Las etiquetas de urgencia son plateadas (reglas más Gemini), por lo que la exactitud reportada mide concordancia con ese etiquetador y no con anotación humana; el rendimiento real en producción puede diferir.
- El modelo solo está entrenado y etiquetado para inglés; no se garantiza comportamiento en otros idiomas.
- La clasificación de issue tiene un F1 de 0,448, bajo en términos absolutos, lo que sugiere confusión entre categorías y limita su uso como clasificador autónomo sin revisión.
- Riesgo de alucinación en los campos de texto libre del JSON (pista de regulación, subproducto) no evaluado explícitamente; se recomienda validación por esquema y revisión humana.
- Sesgos heredados del corpus CFPB y del etiquetador plateado; no se documenta análisis de sesgo.
- La licencia Apache 2.0 permite uso comercial, pero la advertencia del autor sobre el alcance del proyecto debe respetarse.
- No se documenta la longitud de contexto efectiva ni el comportamiento con narrativas muy largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso comunitario ni mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sharptooth/complaint-triage-qwen3.5-4b-gguf
- Adaptador LoRA: https://huggingface.co/Sharptooth/complaint-triage-qwen3.5-4b-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/Sharptooth/complaint-triage-data
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- GGUF base con matriz de importancia: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
