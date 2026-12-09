# ParamDev/llama-3.2-3b-random-14layer-json

## Resumen

`ParamDev/llama-3.2-3b-random-14layer-json` es un adaptador LoRA (QLoRA) sobre el modelo base `meta-llama/Llama-3.2-3B`, desarrollado por el usuario ParamDev. No se trata de un modelo de propósito general, sino de un checkpoint de control (ablación) dentro del estudio SynLoRA, cuyo objetivo es comparar la selección de capas guiada por un índice de sensibilidad (LSI) frente a una selección aleatoria de capas con el mismo presupuesto de parámetros. En concreto, este checkpoint entrena 14 de las 28 capas del transformer, elegidas de forma aleatoria, para la tarea de generación estructurada de JSON.

El modelo es relevante en el contexto de la investigación en fine-tuning eficiente: sirve como referencia experimental reproducible para validar si las estrategias de selección de capas aportan ventajas reales frente a una línea base aleatoria. Con 12.156.928 parámetros entrenables (una reducción del 50% frente a un QLoRA uniforme sobre las 28 capas) y un adaptador de solo 48,7 MB, demuestra que es posible alcanzar un 100% de tasa de aprobación en el AST de JSON en el conjunto de validación con un coste de entrenamiento muy contenido (pico de VRAM de 5,354 GB y ~2h 27m de entrenamiento).

Arquitectónicamente hereda todo del modelo base Llama 3.2 3B (transformer decoder-only denso), y el adaptador añade matrices de bajo rango en los módulos de atención y MLP de las capas seleccionadas. Su ámbito previsto es la reproducibilidad y el análisis comparativo, no el despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2 3B) con adaptador LoRA de selección de capas |
| Parametros totales | No disponible (modelo base Llama 3.2 3B; adaptador: 12.156.928 parámetros entrenables) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | Entrenado con cuantización 4-bit NF4 del modelo base; el adaptador se distribuye en safetensors (probablemente fp32/bf16) |
| Idiomas soportados | Inglés (según la model card) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `meta-llama/Llama-3.2-3B`, un transformer decoder-only denso de 3B parámetros. La innovación metodológica es la selección de capas: en lugar de aplicar LoRA a las 28 capas del modelo, se aplica únicamente a 14 capas elegidas aleatoriamente (50% del presupuesto de profundidad). Los módulos objetivo dentro de esas capas son `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, con rango `r = 16` y `lora_alpha = 32`. El modelo base se cuantiza en 4-bit NF4 durante el entrenamiento (QLoRA).

El entrenamiento se realizó durante 3 épocas sobre el dataset `suneeldk/text-json`, con batch efectivo de 8 (2 por dispositivo × 4 pasos de acumulación de gradiente), learning rate de 2e-4 y optimizador `paged_adamw_8bit`. El pico de VRAM fue de 5,354 GB y la duración total de ~8.828 segundos (~2h 27m). No se menciona en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación posteriores al fine-tuning supervisado.

## Capacidades

- Generación de texto autoregresiva heredada del modelo base Llama 3.2 3B.
- Generación de JSON estructurado: el adaptador está especializado en producir salidas JSON válidas (100% de tasa de aprobación en el AST de JSON en el conjunto de validación).
- Correspondencia semántica de claves: 100% en el conjunto de validación, según la model card.
- Razonamiento general limitado: 52,84% de precisión en MMLU 0-shot.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: solo inglés según la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en fine-tuning eficiente: servir como línea base de control en experimentos que comparen selección de capas guiada por LSI frente a selección aleatoria, permitiendo aislar el efecto de la estrategia de selección con un presupuesto de parámetros idéntico.
- Reproducibilidad de ablaciones: el checkpoint permite a otros investigadores replicar los resultados del estudio SynLoRA sin reentrenar, gracias a que el adaptador se distribuye en safetensors y la configuración de entrenamiento está documentada.
- Generación de JSON en entornos controlados: para tareas de extracción de campos estructurados a partir de texto en inglés donde se requiera una salida JSON validable, aunque con la advertencia de que es un checkpoint de investigación y no de producción.
- Docencia y formación: útil como ejemplo práctico de QLoRA con selección de capas, cuantización NF4 y evaluación mediante AST de JSON en cursos de fine-tuning.
- Benchmarking de metodologías de PEFT: comparar el coste (12,1M de parámetros entrenables, 48,7 MB de adaptador) frente al rendimiento en tareas estructuradas para justificar o descartar la selección aleatoria de capas.
- Prototipado rápido de pipelines de datos: para validar un pipeline de generación estructurada antes de invertir en un modelo mayor o en un fine-tuning completo, dado el bajo coste de entrenamiento (5,35 GB de VRAM pico).

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Pérdida de validación final | 0,4256 |
| Tasa de aprobación del AST de JSON (held-out) | 100,0% |
| Coincidencia semántica de claves (held-out) | 100,0% |
| MMLU 0-shot | 52,84% |

No se han publicado en la información disponible resultados comparativos frente a otros checkpoints del estudio SynLoRA ni frente a modelos de la misma categoría.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento requirió un pico de 5,354 GB con cuantización 4-bit NF4. La inferencia con el adaptador en bf16 sobre el modelo base de 3B requeriría del orden de 6-8 GB, aunque este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no especificadas en la model card. Por el tamaño del modelo base, cabría en GPUs consumer con suficiente VRAM (por ejemplo, RTX 3090/4090 de 24 GB) y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: probablemente sí, en modelos con 8 GB o más de VRAM, aunque no se confirma en la información disponible.
- Opciones de despliegue: la model card solo documenta el uso con `transformers` + `peft` (`PeftModel.from_pretrained`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros entrenables | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ParamDev/llama-3.2-3b-random-14layer-json | 12.156.928 | No disponible | JSON AST 100%, MMLU 52,84% | No disponible | Hugging Face (38 descargas) |
| Uniform QLoRA 28 capas (referencia del estudio) | ~24,3M (estimado, 2× el adaptador) | No disponible | No disponible en la información | No disponible | No disponible |
| Llama 3.2 3B (base) | 0 (sin adaptador) | No disponible | No disponible en la información | Licencia Llama 3.2 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación de rendimiento no puede completarse.

## Limitaciones y advertencias

- Checkpoint de investigación: el propio autor lo publica para reproducibilidad y análisis comparativo de ablaciones, no para uso en producción.
- Sesgos conocidos: no documentados en la información disponible; al heredar el modelo base Llama 3.2 3B, podría arrastrar los sesgos de este.
- Riesgo de alucinación: no evaluado en la información disponible; la especialización en JSON no garantiza la veracidad del contenido generado.
- Limitaciones de idioma: solo inglés según la model card.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada; además, el modelo base Llama 3.2 tiene su propia licencia que puede imponer restricciones adicionales al uso comercial.
- Sin datos de contexto: no se especifica la longitud de contexto efectiva del adaptador ni si el fine-tuning la modificó.
- Selección aleatoria de capas: al ser una ablación con capas elegidas al azar, el rendimiento puede ser menos estable o reproducible que una selección guiada, lo que limita su uso fuera del contexto experimental.
- Sin soporte documentado de tool calling ni de despliegue en servidores de inferencia de alto rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/ParamDev/llama-3.2-3b-random-14layer-json
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Dataset: https://huggingface.co/datasets/suneeldk/text-json
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios o demos adicionales.
