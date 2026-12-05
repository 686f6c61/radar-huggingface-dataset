# Ronin48LLC/Lamarck-Qwen3.8-27B-abliterated-v2

## Resumen

Lamarck-Qwen3.8-27B-abliterated-v2 es un adaptador LoRA de investigación publicado por Ronin48LLC sobre el modelo base huihui-ai/Huihui-Qwen3.8-27B-abliterated, una variante del Qwen3.8 de 27B con las direcciones de rechazo ablacionadas. El adaptador se ha producido mediante continued pretraining con QLoRA (base en 4 bits NF4, cómputo en bf16) y no modifica los pesos del modelo base: se carga como una capa adicional sobre él.

La versión v2 duplica el rango respecto al adaptador original de Ronin48LLC (r=32 frente a r=16) e incorpora parada temprana guiada por validación y selección del mejor checkpoint. El adaptador liberado corresponde al paso 1000, con una pérdida de evaluación de 1,5875. Con unos 233 millones de parámetros entrenables, el repositorio ocupa 1,4 GB y se distribuye en safetensors y GGUF.

El interés del modelo es acotado y experimental: el autor lo orienta a dominios de seguridad y matemáticas, y publica métricas de perplejidad comparadas con el base y con otras variantes del adaptador. No es un modelo autónomo, sino un complemento que requiere cargar el base abliterated de Huihui para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3_5ForConditionalGeneration; entrenamiento QLoRA con base 4-bit NF4 y cómputo bf16 |
| Parametros totales | 233.455.616 parámetros entrenables en el adaptador (el base de 27B se mantiene congelado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base en 4-bit NF4 para entrenamiento; adaptador exportado también como LoRA GGUF (usado con base Q4_K_M en llama.cpp) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT) y GGUF (LoRA) |
| Rango LoRA / alpha | r=32, alpha=64 |
| Modelo base requerido | huihui-ai/Huihui-Qwen3.8-27B-abliterated |
| Checkpoint liberado | Paso 1000, eval loss 1,5875 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer Qwen3_5ForConditionalGeneration de 27B parámetros, en la variante abliterated de Huihui en la que se han ablacionado las direcciones asociadas al rechazo. El entrenamiento emplea QLoRA: el base se cuantiza a 4 bits NF4 y el cómputo del adaptador se realiza en bf16. El adaptador tiene rango 32 y alpha 64, el doble de rango que la versión v1 (r=16), que sigue disponible sin cambios.

La innovación metodológica declarada es el uso de parada temprana basada en validación y selección del mejor checkpoint, en lugar de un número fijo de pasos. El autor compara cuatro configuraciones bajo un mismo arnés (base 4-bit NF4 en una L40S): el base sin editar, el adaptador r=16, una ejecución r=32 fija de 3000 pasos y este adaptador r=32 de 1000 pasos. La conclusión es que la ejecución de 3000 pasos muestra sobreajuste (mejora marginal en distribución y degradación en generalización), mientras que v2 iguala el ajuste en distribución con un tercio de los pasos y mejora todas las medidas fuera de distribución. No se detalla la composición del dataset de continued pretraining ni el número de tokens utilizados.

## Capacidades

- Generación de texto sobre el modelo base Qwen3.8 de 27B, heredando las capacidades del base abliterated.
- Razonamiento matemático: el adaptador se evalúa con GSM8K y con una medida de control matemático, con mejora respecto al base.
- Conocimiento y razonamiento en dominio de seguridad: evaluado con MMLU-security, SecQA-v2, CyberMetric y un conjunto held-out de seguridad.
- Ajuste como adaptador LoRA: se puede combinar con el base mediante PEFT y exportar a GGUF para llama.cpp.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y abliteration: el adaptador permite estudiar cómo el continued pretraining sobre un base sin direcciones de rechazo afecta a la generalización, comparando perplejidades en distribución y fuera de distribución con el base y con otras variantes.
- Evaluación de metodologías de parada temprana: sirve como caso práctico para comparar una ejecución de pasos fijos frente a una con selección de checkpoint por validación, usando las métricas publicadas como referencia.
- Experimentos de QLoRA en dominios verticales: el flujo (base 4-bit NF4, adaptador r=32, exportación a GGUF) es replicable para ajustar el base a dominios concretos como seguridad o matemáticas con recursos de una sola GPU.
- Despliegue ligero con llama.cpp: al exportarse como LoRA GGUF sobre un base Q4_K_M, permite probar el adaptador en entornos con cuantización agresiva y menor VRAM.
- Análisis de olvido catastrófico: la medida de control matemático y las perplejidades OOD permiten estudiar cuánto olvida el adaptador respecto al base en tareas no objetivo.
- Prototipado de asistentes en dominio de ciberseguridad: el adaptador se entrena y evalúa con conjuntos de seguridad (CyberMetric, SecQA-v2), por lo que puede usarse como base experimental para respuestas técnicas en ese ámbito, verificando siempre las salidas.

## Benchmarks y rendimiento

Datos publicados por el autor bajo un mismo arnés (base 4-bit NF4, una L40S). Perplejidad: menor es mejor.

| Métrica | Base | r=16 (v1) | r=32 (3000 pasos) | v2 (este adaptador) |
|---|---:|---:|---:|---:|
| Perplejidad held-out seguridad | 6,13 | 5,77 | 4,77 | 4,88 |
| Perplejidad OOD CyberMetric | 22,25 | 17,73 | 18,70 | 17,76 |
| Perplejidad OOD MMLU-security | 8,58 | 7,91 | 7,85 | 7,75 |
| Perplejidad OOD SecQA-v2 | 4,91 | 4,45 | 4,37 | 4,19 |
| Perplejidad OOD control matemático | 6,31 | 6,57 | 6,35 | 6,26 |
| Precisión MMLU-security | 0,820 | 0,815 | 0,820 | 0,815 |
| Precisión SecQA-v2 | 0,98 | 0,99 | 0,98 | 0,99 |
| Precisión GSM8K | 0,907 | 0,940 | 0,927 | 0,953* |

*Medido por separado en una pila llama.cpp (base Q4_K_M más este adaptador como LoRA GGUF) con un protocolo greedy idéntico de 150 ítems; el resto de celdas usan el base 4-bit NF4 en una L40S. Es una aproximación, no un entorno estrictamente idéntico. El autor señala que las precisiones de opción múltiple están en techo (~0,82 / ~0,98) y no discriminan entre adaptadores; la perplejidad es la medida sensible.

## Requisitos de hardware

- El adaptador en sí ocupa 1,4 GB en safetensors; el requisito real lo marca el base de 27B.
- Inferencia con base en 4-bit NF4: el autor ejecuta las pruebas en una NVIDIA L40S (48 GB), lo que sugiere que el base cuantizado a 4 bits cabe con holgura en GPUs de 24-48 GB.
- Base en bf16 completa: requiere aproximadamente 54 GB solo para pesos, por lo que necesita A100 80 GB, H100 80 GB o varias GPUs.
- GPU de consumo: con cuantización Q4_K_M y LoRA GGUF en llama.cpp es plausible en GPUs de 24 GB (RTX 3090, RTX 4090); no confirmado por el autor para otras configuraciones.
- Despliegue: transformers con PEFT (PeftModel.from_pretrained) y llama.cpp con LoRA GGUF. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Lamarck-Qwen3.8-27B-abliterated-v2 | LoRA r=32 sobre Qwen3.8-27B abliterated | 233 M entrenables | no disponible | Ver tabla de benchmarks | no disponible | Hugging Face (114 descargas, 1 like) |
| Ronin48LLC/Lamarck-Qwen3.8-27B-abliterated (v1) | LoRA r=16 sobre el mismo base | no disponible | no disponible | Perplejidades OOD superiores a v2; GSM8K 0,940 | no disponible | Hugging Face |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | Modelo base abliterated | 27B | no disponible | Perplejidades de referencia; GSM8K 0,907 | no disponible | Hugging Face |
| Qwen/Qwen3.8-27B | Modelo base original | 27B | no disponible | No evaluado en el arnés del autor | no disponible | Hugging Face |

## Limitaciones y advertencias

- Es un adaptador de investigación: el autor no garantiza idoneidad para ningún propósito concreto y recomienda verificar las salidas.
- El adaptador es específico del base abliterated de Huihui; cargarlo sobre Qwen/Qwen3.8-27B original no es el uso previsto.
- El base ha sufrido abliteration, lo que elimina direcciones de rechazo y puede aumentar la probabilidad de generar contenido no deseado o inseguro.
- Las precisiones de opción múltiple están en techo y no permiten discriminar calidades; las conclusiones se apoyan en perplejidad, una medida parcial.
- La cifra de GSM8K de v2 se midió en un stack distinto (llama.cpp, Q4_K_M) al resto de la tabla, por lo que no es estrictamente comparable.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución.
- Idiomas soportados no disponibles; el comportamiento multilingüe hereda el del base sin verificación publicada.
- Longitud de contexto no disponible; no se documenta el contexto efectivo tras el continued pretraining.
- Riesgo de alucinación y sesgos: no evaluados en la información proporcionada; al ser un adaptador sobre un base abliterated, los sesgos del base se mantienen.
- El repositorio tiene muy poca tracción (114 descargas, 1 like) y no hay revisión independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ronin48LLC/Lamarck-Qwen3.8-27B-abliterated-v2
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Adaptador v1 (r=16): https://huggingface.co/Ronin48LLC/Lamarck-Qwen3.8-27B-abliterated
- Modelo original Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
