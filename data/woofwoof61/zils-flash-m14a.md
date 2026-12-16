# woofwoof61/zils-flash-m14a

## Resumen
`zils-flash-m14a` es un modelo de decisión publicado por el usuario `woofwoof61` en Hugging Face, construido como fine-tune de `Qwen/Qwen3.5-9B` y orientado al pool `d3-flash` de la subred Zils 127. La model card es mínima: se limita a declarar la licencia Apache-2.0, el modelo base y las etiquetas `decision-model`, `zils` y `d3-flash`, sin detallar el proceso de entrenamiento ni los datos utilizados. El repositorio ocupa 16,8 GB y declara 8.392.695.024 parámetros en los metadatos del Hub, coherente con el tamaño de un modelo denso de 9B en precisión de 16 bits.

Su relevancia es limitada y muy específica: se trata de una variante derivada de un modelo base de la familia Qwen3.5-9B, publicada con fines de evaluación dentro de un pool concreto de una subred. No hay evidencia publicada de benchmarks, idiomas soportados ni detalles de arquitectura más allá de lo que hereda del modelo base, por lo que cualquier uso en producción debería partir de la evaluación independiente del checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B; detalles específicos no disponibles) |
| Parametros totales | 8.392.695.024 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
El modelo es un fine-tune de `Qwen/Qwen3.5-9B`, por lo que hereda la arquitectura transformer densa del modelo base. Los metadatos del Hub confirman 8.392.695.024 parámetros y un repositorio de 16,8 GB, consistente con pesos en bfloat16/float16 sin cuantizar.

No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas de este fine-tune. La model card únicamente indica que se trata de un "d3-flash decision body" para el pool `d3-flash` de la subred Zils 127, sin más detalle sobre el procedimiento de ajuste. Tampoco se documenta si se aplicaron técnicas como decodificación especulativa, attention lineal o modos de razonamiento extendido.

## Capacidades
- Generación de texto y razonamiento: heredadas del modelo base Qwen3.5-9B, aunque no documentadas específicamente para este checkpoint.
- Código y matemáticas: capacidades presumibles del modelo base, no verificadas en la model card.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas (el campo de idiomas del Hub está vacío).
- Capacidades especiales (modo thinking, visión, audio): no documentadas.
- Rol declarado: modelo de decisión dentro del pool `d3-flash` de la subred Zils 127.

## Casos de uso
- Evaluación dentro del pool `d3-flash` de Zils subnet 127: el caso de uso explícito de la model card; el modelo actúa como "decision body" en ese entorno concreto.
- Punto de partida para fine-tuning adicional: al estar bajo Apache-2.0 y derivar de Qwen3.5-9B, puede servir como base para ajustes específicos, siempre que se valide su comportamiento frente al modelo original.
- Experimentación con modelos de decisión: útil en investigación sobre políticas de decisión o enrutado dentro de subredes, dado el etiquetado `decision-model`.
- Despliegue en entornos con transformers: al publicarse en formato safetensors y con `library_name: transformers`, se puede cargar con la librería estándar para pruebas de inferencia.
- Comparación frente al modelo base: permite medir el efecto del fine-tune respecto a Qwen3.5-9B en tareas de decisión, aunque requiere construir el conjunto de evaluación.
- Integración en pipelines experimentales compatibles con endpoints: la etiqueta `endpoints_compatible` sugiere compatibilidad con despliegues gestionados tipo Inference Endpoints, aunque no hay documentación de configuración recomendada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16/fp16: aproximadamente 17-18 GB solo para pesos, más overhead de activaciones y KV cache (en torno a 20-24 GB en total según longitud de contexto).
- VRAM estimada en cuantización 8 bits: aproximadamente 9-10 GB de pesos; en 4 bits, en torno a 5-6 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para bf16 con contexto moderado; GPUs consumer de 16 GB solo con cuantización de 8 bits o inferior.
- Cabe en GPU consumer: sí, en RTX 4090/3090 con bf16 y contexto contenido, o en GPUs de 16 GB si se cuantiza.
- Opciones de despliegue: transformers (soporte nativo declarado); vLLM, TGI, llama.cpp u Ollama no están documentados para este checkpoint, aunque podrían funcionar convirtiendo pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-flash-m14a | 8,39B | No disponible | Apache-2.0 | Hugging Face (0 descargas, 0 likes) | Fine-tune de Qwen3.5-9B para Zils subnet 127 |
| Qwen/Qwen3.5-9B (base) | ~9B | No disponible en la información | Apache-2.0 (según el modelo derivado) | Hugging Face | Modelo base oficial; documentación y benchmarks propios |
| Otros fine-tunes de Qwen3.5-9B | ~9B | Variable | Variable | Hugging Face | No disponibles en la información proporcionada |

## Limitaciones y advertencias
- Ausencia total de documentación sobre entrenamiento, datos y evaluación: no es posible verificar el comportamiento del modelo más allá de lo que hereda del base.
- Riesgo de alucinación: no evaluado; al ser un fine-tune sin benchmarks publicados, no hay garantías de fidelidad factual.
- Idiomas soportados no declarados: no se puede asumir cobertura multilingüe sin validación empírica.
- Longitud de contexto no especificada: debe comprobarse en la configuración del checkpoint antes de usarlo con contextos largos.
- Licencia Apache-2.0: permite uso comercial, pero la model card remite a LICENSE y NOTICE para atribuciones upstream de Qwen; es obligatorio revisar y conservar esas atribuciones.
- Repositorio con 0 descargas y 0 likes: no hay señales de adopción ni de validación por parte de la comunidad.
- Etiqueta `decision-model` sin especificación: el propósito exacto del modelo dentro del pool `d3-flash` no está documentado, lo que limita su uso fuera de ese contexto.
- No se publican cuantizaciones oficiales: cualquier despliegue en hardware limitado requerirá conversión propia y validación de calidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/woofwoof61/zils-flash-m14a
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
