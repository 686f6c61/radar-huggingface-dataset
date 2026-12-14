# zcheng256/OPSD-SDPO-v22-Qwen2.5-14B-checkpoints

## Resumen

OPSD-SDPO-v22-Qwen2.5-14B-checkpoints es un repositorio de adaptadores LoRA (formato PEFT) entrenados sobre el modelo base Qwen/Qwen2.5-14B-Instruct, publicado por el usuario zcheng256. Se trata de un archivo de recuperación ("full recovery archive") de un experimento denominado seed42 A-F1/B-F1, con evaluación realizada únicamente sobre la semilla 1001. El repositorio contiene checkpoints intermedios en los pasos 0, 25, 50, 75 y 100, subidos a medida que se persistieron durante el entrenamiento.

El modelo base Qwen2.5-14B-Instruct es un transformer denso de 14.000 millones de parámetros desarrollado por Alibaba Qwen, con una ventana de contexto nativa de 131.072 tokens y soporte multilingüe. Los adaptadores LoRA aquí publicados no modifican la arquitectura del modelo base, sino que añaden pesos de bajo rango entrenados con alguna variante de optimización de preferencias (las siglas SDPO del nombre sugieren una variante de DPO, aunque la model card no detalla el algoritmo).

La relevancia de este repositorio es limitada fuera del contexto del experimento original: tiene 0 descargas y 0 likes, el tamaño del repositorio es de 1258,2 GB (lo que sugiere que contiene múltiples checkpoints completos o artefactos de recuperación pesados), y la model card no documenta datos de entrenamiento, hiperparámetros, resultados de evaluación ni detalles del método. Se trata, por tanto, de un artefacto de investigación de trazabilidad interna más que de un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-14B-Instruct) con adaptadores LoRA (PEFT) |
| Parámetros totales | 14.000 millones (modelo base); parámetros del adaptador LoRA no disponibles |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (heredada del modelo base Qwen2.5-14B-Instruct) |
| Tipos de cuantización | No disponible en la información proporcionada (los adaptadores PEFT se cargan sobre el base en fp16/bf16 o cuantizado según el runtime) |
| Idiomas soportados | No disponibles en la model card (el modelo base Qwen2.5 soporta más de 29 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El repositorio aloja adaptadores LoRA sobre Qwen2.5-14B-Instruct, un transformer decoder-only denso de 14B parámetros con atención completa, RoPE y ventana de contexto de 131.072 tokens. Los adaptadores PEFT congelan los pesos del modelo base e insertan matrices de bajo rango en las capas de atención y MLP, lo que permite ajustar el modelo con un coste de memoria y cómputo muy inferior al fine-tuning completo.

La model card describe el contenido como un "full recovery archive" del experimento seed42 A-F1/B-F1, con evaluación únicamente sobre la semilla 1001. Se suben checkpoints en los pasos 0, 25, 50, 75 y 100 cuando se persisten realmente; la card advierte explícitamente que un paso planificado no constituye un checkpoint existente. Los uploads de LoRA tienen prioridad y las verificaciones de integridad remotas se ejecutan de forma independiente al entrenamiento y la evaluación. No se publican cuerpos de datos ni credenciales. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otra técnica de alineación (el nombre "SDPO" sugiere una variante de optimización de preferencias, pero no se confirma).

## Capacidades

- Generación de texto en el modelo base Qwen2.5-14B-Instruct, con capacidades de razonamiento, código y matemáticas heredadas del base.
- Soporte de tool calling / function calling heredado del modelo base Qwen2.5-Instruct.
- Capacidad de agentes y razonamiento multi-paso heredada del base.
- Capacidades multilingües del modelo base (más de 29 idiomas según la documentación de Qwen2.5), aunque la model card de este repositorio no las enumera.
- Las capacidades específicas inducidas por los adaptadores LoRA no están documentadas en la información disponible.

## Casos de uso

- Investigación en optimización de preferencias: el repositorio sirve como archivo reproducible de checkpoints intermedios (pasos 0/25/50/75/100) para analizar la evolución del entrenamiento con SDPO sobre Qwen2.5-14B-Instruct, permitiendo comparar el comportamiento del modelo en cada paso.
- Evaluación comparativa de adaptadores LoRA: al cargar cada checkpoint con PEFT sobre el base, se pueden medir diferencias de rendimiento entre pasos de entrenamiento en tareas de generación, razonamiento o código, usando la semilla de evaluación 1001 documentada.
- Reproducción de experimentos: los manifiestos por checkpoint permiten verificar la integridad de los artefactos y reproducir el pipeline de evaluación del autor en entornos de investigación.
- Fine-tuning posterior sobre el adaptador: los checkpoints LoRA pueden servir como punto de partida para nuevos ajustes de preferencias o instrucciones sobre Qwen2.5-14B-Instruct sin partir del modelo base.
- Análisis de estabilidad del entrenamiento: los checkpoints intermedios permiten estudiar si el entrenamiento con SDPO converge, diverge o presenta inestabilidad en los pasos 25-100, algo relevante para quien investigue variantes de DPO.
- Integración en pipelines de evaluación de alineación: el adaptador puede cargarse en vLLM o en el stack de transformers/PEFT para ejecutar benchmarks de alineación (p. ej. evaluaciones de preferencias) sobre el base Qwen2.5-14B-Instruct.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base Qwen2.5-14B-Instruct: aproximadamente 28-30 GB en fp16/bf16; unos 9-10 GB en cuantización de 4 bits (GPTQ/AWQ/GGUF Q4).
- Los adaptadores LoRA añaden un consumo de VRAM marginal (del orden de cientos de MB a unos pocos GB según el rango y las capas adaptadas; no disponible en la información proporcionada).
- GPU recomendadas: A100 40/80 GB, H100 80 GB para fp16; RTX 4090 (24 GB) viable con cuantización de 4 bits o 8 bits; GPUs consumer de 24 GB o más con cuantización.
- Cabe en GPU consumer: sí, con cuantización de 4 bits en GPUs de 12-24 GB (p. ej. RTX 3090/4090, RTX 4070 Ti Super).
- Opciones de despliegue: transformers + PEFT (carga del adaptador sobre el base), vLLM (con soporte de LoRA), TGI, llama.cpp/Ollama solo si se fusiona el adaptador y se convierte a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Nota: el repositorio ocupa 1258,2 GB, por lo que el almacenamiento necesario para descargar todos los checkpoints es muy elevado; conviene descargar solo el checkpoint de interés.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OPSD-SDPO-v22-Qwen2.5-14B-checkpoints (este) | 14B base + LoRA | 131.072 | Apache 2.0 | Hugging Face (0 descargas) | Archivo de checkpoints de investigación; sin benchmarks publicados |
| Qwen/Qwen2.5-14B-Instruct | 14B | 131.072 | Apache 2.0 | Hugging Face (ampliamente usado) | Modelo base; benchmarks públicos de Qwen2.5 |
| Adaptadores DPO/LoRA sobre Qwen2.5-14B (comunidad) | 14B base + LoRA | 131.072 | Variable (según autor) | Hugging Face | Múltiples repositorios comunitarios; calidad variable y sin evaluación estandarizada |
| Qwen2.5-7B-Instruct | 7B | 131.072 | Apache 2.0 | Hugging Face | Alternativa más ligera del mismo family; menor coste de VRAM |

## Limitaciones y advertencias

- La model card no documenta datos de entrenamiento, hiperparámetros, método exacto (SDPO no se define) ni resultados de evaluación; no es posible verificar la calidad del ajuste.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en octubre de 2026; no hay evidencia de uso comunitario ni validación externa.
- El tamaño del repositorio (1258,2 GB) indica que contiene múltiples checkpoints pesados; descargar todo el repositorio es inviable en la mayoría de entornos.
- Riesgo de alucinación: heredado del modelo base Qwen2.5-14B-Instruct; los adaptadores de preferencias pueden alterar la calibración sin que se documente.
- Sesgos conocidos: no disponibles en la información proporcionada; se heredan los del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no documenta si los datos de entrenamiento del adaptador imponen restricciones adicionales.
- La evaluación se realizó únicamente sobre la semilla 1001, lo que limita la generalización de cualquier conclusión sobre el rendimiento del adaptador.
- No se publican cuerpos de datos ni credenciales, pero tampoco se detalla la procedencia de los datos de entrenamiento, lo que dificulta auditar posibles sesgos o contaminación.
- Para producción, se recomienda usar el modelo base Qwen2.5-14B-Instruct oficial o adaptadores con evaluación pública documentada, no este archivo de checkpoints.

## Enlaces

- Hugging Face: https://huggingface.co/zcheng256/OPSD-SDPO-v22-Qwen2.5-14B-checkpoints
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Repositorio Qwen2.5 (GitHub): https://github.com/QwenLM/Qwen2.5
- Documentación PEFT: https://huggingface.co/docs/peft
