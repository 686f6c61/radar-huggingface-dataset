# Xylolabs/Ornith-1.5-9B-EXL3-8.0bpw

## Resumen

Ornith-1.5-9B-EXL3-8.0bpw es una cuantización en formato EXL3 (cuantización de precisión mixta de 8,0 bits por peso de media) del modelo base ornith-ai/Ornith-1.5-9B, publicada por Xylolabs y pensada para su uso con el motor de inferencia ExLlamaV3 (librería exllamav3 y servidor TabbyAPI). El modelo es de tipo text-generation y conversacional, con sesgo hacia despliegues en GPU NVIDIA donde el modelo original en BF16 resulta demasiado grande o lento.

El checkpoint cuantizado ocupa aproximadamente 10,42 GB en dos ficheros safetensors, frente a los metadatos del Hub que indican 5.208.984.960 parámetros de pesos completos, lo que implica que el modelo base es un transformer denso de ~5,2B parámetros que se comercializa con la etiqueta "9B" (nombre comercial del modelo base). La cuantización aplica 8,0 bpw de media y reduce las capas de visión elegibles a 6 bpw, una decisión que indica que el modelo base incluye componentes de visión aunque la cuantización se oriente a generación de texto.

Su relevancia inmediata es de tipo práctico: ofrece un checkpoint listo para servirse con ExLlamaV3 en GPUs de 24 GB o superiores, con una pérdida de calidad medida mediante divergencia KL frente a BF16 muy baja (KL media de 0,000619 y acuerdo top-1 del 98,93% según los benchmarks publicados por el autor de la cuantización). La licencia es MIT con términos base Apache-2.0, lo que facilita el uso comercial, aunque el modelo base no está documentado en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base etiquetado como qwen3_5 en los tags del Hub); el detalle de arquitectura del modelo base no está disponible |
| Parametros totales | 5.208.984.960 (metadatos del Hub; el nombre comercial indica "9B") |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3, 8,0 bpw de media; 6 bpw en capas de visión elegibles |
| Idiomas soportados | no disponible (campo de idiomas vacío en el Hub) |
| Licencia | MIT (con términos base Apache-2.0 en LICENSE.base) |
| Formato de pesos | safetensors (EXL3), dos ficheros: model-00001-of-00002.safetensors y model-00002-of-00002.safetensors |

## Arquitectura y entrenamiento

El modelo se distribuye como cuantización EXL3 del checkpoint ornith-ai/Ornith-1.5-9B (revisión 489cb97981), realizada por Xylolabs. EXL3 es el formato de cuantización de precisión mixta propio de ExLlamaV3, que asigna distintos números de bits por peso según la sensibilidad de cada capa; en este caso se emplea 8,0 bpw de media y 6 bpw en las capas de visión que el cuantizador considera elegibles. El resultado son dos ficheros safetensors que suman 10,428 GB. Los tags del Hub incluyen "qwen3_5", lo que apunta a una familia de arquitectura Qwen 3.5 en el modelo base, pero la información disponible no detalla número de capas, tipo de atención, ventana de contexto ni si el modelo base es multimodal completo o solo incorpora un codificador visual.

No consta información sobre los datos de entrenamiento: número de tokens, composición del dataset, uso de RLHF, DPO u otras etapas de alineamiento, ni innovaciones técnicas del modelo base. Tampoco se documenta si el base soporta adaptadores o capas específicas de visión. La única innovación medida y publicada en esta ficha es la calidad de la cuantización: el autor ha ejecutado ExLlamaV3 1.7.5 sobre NVIDIA H200 con 80 ventanas de WikiText-2, 40 de chat y 40 held-out, obteniendo divergencias KL frente a BF16 de 0,000773 (WikiText-2), 0,000650 (chat) y 0,000435 (held-out), con una KL media de 0,000619 y un acuerdo top-1 medio del 98,93%. Esa KL media es el único dato cuantitativo de referencia.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline_tag: text-generation, tag: conversational).
- Los tags del Hub apuntan a una familia con componente de visión (qwen3_5) y el cuantizador ha aplicado 6 bpw a capas de visión, lo que sugiere capacidad de entrada visual, aunque no se detalla en la información disponible.
- Capacidad de razonamiento y de código: no disponible (no se documenta).
- Capacidad multilingüe: no disponible (el campo de idiomas está vacío en el Hub).
- Tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Modo de razonamiento explícito: no disponible (la model card no menciona etiquetas think ni cadena de pensamiento).
- Se ejecuta dentro del ecosistema ExLlamaV3, con integración documentada con TabbyAPI para servir el modelo como endpoint compatible con la API de OpenAI.

## Casos de uso

- Servicio de Texto y Chat autoalojado: desplegue el checkpoint con TabbyAPI (ExLlamaV3) detrás de un endpoint compatible con la API de OpenAI para la aplicación de chatienta propietaria. El checkpoint de 10,4 GB se sirve en una GPU de 24 GB con KV caché disponible para conversaciones largas, y la baja divergencia KL (0,000619) asegura que la calidad conversacional sea casi idéntica al modelo base en BF16.
- Integraciones de chat en aplicaciones de desarrollo: el modelo puede servir como backend conversacional de IDEs o agentes internos, aprovechando el pipeline text-generation y la carga rápida desde safetensors EXL3 en un único servidor TabbyAPI.
- FIne-tuning mínimo en producción: aunque el checkpoint no está pensado para reentrenamiento, su baja deriva frente a BF16 lo hace válido como referencia de regresión para evaluar cambios de prompts, plantillas de chat o adaptadores sobre el modelo base sin necesidad de levantar una instancia en BF16.
- Pruebas de calidad de cuantizaciones: los ficheros BENCHMARKS.md y accuracy-by-size.csv que acompaña el autor permiten reproducir comparativas de KL y top-1 para decidir entre distintas tasas (6,0, 8,0 bpw) en entornos con memoria GPUs limitada.
- Investigación en inferencia cuantizada: el modelo sirve como caso de estudio para medir el impacto de EXL3 con BPW mixto (8 bpw general y 6 bpw en visión) en tareas de chat y de ventana deslizante, con métricas públicas de referencia.
- Despliegue en clústeres de GPUs NVIDIA: al vivir dentro de ExLlamaV3, puede instalarse en nodos con H100/H200 o A100 para servir tráfico de generación de texto con baja latencia y throughput alto sin compilar nada adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u similares) en la información disponible. Los únicos datos publicados son las métricas de fidelidad de la cuantización frente al modelo en BF16, ejecutadas con ExLlamaV3 1.7.5 en NVIDIA H200:

| Quant | Ficheros | Tam. (GB) | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Mean top-1 |
|---|---|---:|---:|---:|---:|---:|---:|
| Xylolabs EXL3 8.0 bpw | model-00001-of-00002.safetensors, model-00002-of-00002.safetensors | 10,418216 | 0,000772891 | 0,000649978 | 0,000434743 | 0,000619204 | 98,9331 % |

No hay comparativa con otras cuantizaciones del mismo modelo en la información proporcionada, aunque el CSV incluido (accuracy-by-size.csv) permite ampliar el estudio.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 10,42 GB en disco; junto con caché KV y buffers de ExLlamaV3, se recomienda un mínimo de 14-16 GB de VRAM, y con comodidad 24 GB. Cabe en una RTX 3090, RTX 4090 o RTX 5090, y en GPUs profesionales de 24 GB o más.
- GPUs recomendadas: NVIDIA H100/H200 y A100 (las pruebas oficiales se ejecutaron en H200); en consumo, RTX 3090/4090, RTX A6000, RTX 5000 Ada o superiores.
- Opciones de despliegue: TabbyAPI (integración recomendada y documentada con start.sh), ExLlamaV3 directamente, o cualquier servidor que cargue EXL3 (por ejemplo, entorno con librería exllamav3). No es compatible con llama.cpp ni Ollama porque el formato es EXL3, no GGUF.
- Latencia y throughput estimados: no disponible en la información proporcionada; el autor no publica tiempos, solo calidad de cuantización. Puede esperarse un rendimiento similar a la tasa de un transformer denso de ~5,2B en EXL3, pero sin datos concretos no debe citarse.

## Comparativa con modelos similares

No se han documentado modelos comparables en la información disponible. El bloque de tags incluye "qwen3_5", lo que sugiere como familia de referencia Qwen 3.5, y un ID de modelo base ornith-ai/Ornith-1.5-9B; sin embargo, no hay datos de parámetros activos, contexto u otros benchmarks que permitan una comparación técnica fidedigna. Lo único comparable son cuantizaciones alternativas del mismo modelo base (por ejemplo, variantes EXL3 de 6 bpw o de menor tamaño, no disponibles en el Hub según la información consultada).

| Modelo | Parametros | Contexto | Benchmarks de tarea | Licencia | Disp. |
|---|---|---|---|---|---|
| Xylolabs/Ornith-1.5-9B-EXL3-8.0bpw | 5,21B (pesos metadatos; nombre "9B") | no disponible | no disponibles (solo KL/top-1 de cuantización) | MIT | Hugging Face |
| ornith-ai/Ornith-1.5-9B | no disponible | no disponible | no disponible | MIT | Hugging Face |
| Otros cuantizaciones EXL3 del mismo base | no disponible | no disponible | no disponible | MIT | no disponible |

## Limitaciones y advertencias

- La degradación por cuantización es medible pero pequeña: KL media de 0,000619 y acuerdo top-1 del 98,93% frente a BF16. En tareas de código o de razonamiento largo, la pérdida puede ser más evidente que en los benchmarks de WikiText-2 y chat; conviene validar en el dominio propio.
- El campo de idiomas está vacío en el Hub: no se confirma el soporte multilingüe, por lo que no debe asumirse español u otros idiomas sin pruebas.
- La ventana de contexto no está documentada; no puede dimensionarse la gestión de conversaciones largas ni el tamaño de KV caché en producción.
- No se documentan capacidades de tool calling, agentes o modo razonamiento; no deben usarse como requisito de producto sin propias pruebas.
- Las capas de visión se cuantizan a 6 bpw (menor precisión que el resto). Si el modelo base incorpora entrada visual, la calidad de percepción podría ser distinta a BF16 y no está evaluada.
- El repo no está exento de limitaciones de licencia: la licencia MIT indicada se conjuga con términos base Apache-2.0 recogidos en LICENSE.base, LICENSE y NOTICE; es necesario revisar NOTICE y mantener los textos de atribución para uso comercial.
- La cuantización solo es compatible con el ecosistema ExLlamaV3/EXL3; cualquier cambio de motor (llama.cpp, vLLM, Ollama) requerirá otro formato del mismo modelo base.
- El modelo base declara "base_model" a ornith-ai/Ornith-1.5-9B pero su model card no está en la información consultada; datos como contexto, entrenamiento y benchmarks deben obtenerse de esa ficha antes de adoptarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-EXL3-8.0bpw
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B (revisión citada: 489cb97981)
- TabbyAPI (servidor recomendado): https://github.com/theroyallab/tabbyAPI
- ExLlamaV3 (librería exllamav3): no enlazada explícitamente en la información disponible
- Ficheros de benchmarks y CSV del autor: BENCHMARKS.md y accuracy-by-size.csv dentro del repositorio de la cuantización
- Licencias: LICENSE, LICENSE.base y NOTICE en el repositorio de la cuantización
