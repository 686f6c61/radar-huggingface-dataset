# wesjos/Qwen3.5-4B-HTML-GGUF

## Resumen

Qwen3.5-4B-HTML-GGUF es una cuantización en formato GGUF del modelo wesjos/Qwen3.5-4B-HTML, un ajuste fino del Qwen3.5-4B de Alibaba que ha sido entrenado para responder con HTML semántico en lugar de Markdown. En vez de devolver texto plano, el modelo genera un árbol de componentes HTML (bento grids, tarjetas de métricas, steppers, callouts, badges) envuelto en un único elemento raíz `<div class="ai-view">`. El autor lo describe explícitamente como un experimento para observar qué ocurre al sustituir Markdown por HTML como formato de salida de un LLM.

El modelo conserva las capacidades multimodales del Qwen3.5-4B original (pipeline image-text-to-text) y su modo de razonamiento nativo, e incorpora un proyector de visión separado (mmproj) para procesar imágenes. La arquitectura es híbrida: 32 bloques con 24 capas de atención lineal y 8 de atención completa, más una cabeza MTP (multi-token prediction) en el bloque 32, con un tamaño de capa oculta de 2560 y una ventana de contexto nativa de 262.144 tokens.

La relevancia actual del modelo es acotada y experimental: el propio autor advierte que la generación de tokens HTML dentro del flujo de razonamiento resulta poco eficiente, ya que el modelo consume capacidad de cómputo en decidir cómo estructurar el HTML. Está pensado para desarrolladores que quieran experimentar con interfaces generativas renderizadas directamente desde la salida del modelo, no como un modelo de propósito general.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (24 capas de atención lineal + 8 de atención completa) con cabeza MTP; arquitectura GGUF `qwen35` |
| Parametros totales | 4.326.350.848 (4,33 B); el autor cita 4,66 B en bf16 para el modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | Q8_0 (MOSTLY_Q8_0) y Q4_K_M (MOSTLY_Q4_K_M); proyector de visión en BF16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en safetensors bf16 |
| Capa oculta | 2560 |
| Tamaño del repo | 8,1 GB |
| Descargas | 1.318 |
| Fecha de creación | 13 de octubre de 2026 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B y emplea una arquitectura transformer híbrida en la que la mayoría de los bloques (24 de 32) usan atención lineal, mientras que 8 bloques mantienen atención completa. Esta combinación busca reducir el coste computacional en contextos largos manteniendo la capacidad de recuperación de información a larga distancia. Se añade una cabeza de predicción multi-token (MTP) en el bloque 32, técnica que permite generar varios tokens por paso y acelera la decodificación. El tamaño de capa oculta es de 2560.

El ajuste fino se realizó sobre el dataset wesjos/mario-html-sft, orientado a la generación de HTML semántico con un contrato de salida cerrado. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor señala como limitación conocida que el modelo genera tokens HTML también dentro de su flujo de razonamiento (etiquetas think), lo que reduce la eficiencia en cualquier tarea porque parte del cómputo se dedica a decidir la estructura HTML en lugar de resolver el problema.

## Capacidades

- Generación de texto estructurado como HTML semántico con un contrato de salida definido (raíz `<div class="ai-view">` y componentes anidados).
- Razonamiento nativo con flujo de pensamiento visible (etiquetas think colapsables en la interfaz).
- Procesamiento de imágenes mediante el proyector de visión mmproj (pipeline image-text-to-text).
- Generación de código dentro de bloques `code-box` con cabecera y título.
- Razonamiento matemático y aritmético paso a paso, presentado con steppers y callouts.
- Generación de tablas mediante `table-container` y `modern-table`.
- Generación de tarjetas de métricas, badges de estado, listas de características y grids de dos o tres columnas.
- No se documenta soporte explícito de tool calling ni function calling.
- No se documenta soporte explícito de agentes multi-paso más allá del razonamiento interno.
- Capacidades multilingües limitadas a inglés y chino.

## Casos de uso

- Interfaces generativas renderizadas en el navegador: el modelo devuelve HTML directamente consumible, de modo que una aplicación puede inyectar la respuesta en el DOM y mostrar tarjetas, grids y callouts sin transformación intermedia.
- Paneles de métricas y dashboards ad hoc: ante una consulta de datos, el modelo produce `metric-group` con `metric-card` etiquetadas, adecuado para prototipos de paneles generados dinámicamente.
- Explicaciones didácticas paso a paso: el componente `stepper` permite presentar procedimientos aritméticos o algorítmicos en pasos numerados, útil en herramientas educativas.
- Descripción de imágenes con formato de ficha: con el proyector mmproj cargado, el modelo convierte una imagen en una ficha HTML con grid de desglose, útil para catalogación visual o accesibilidad.
- Generación de documentación técnica con bloques de código: el `code-box` con título y cabecera facilita incrustar ejemplos de código en documentación autogenerada.
- Prototipado rápido de UI editorial: el tema editorial del WebUI incluido en el repo base permite experimentar con respuestas con formato de artículo sin escribir CSS.
- Sistemas de respuesta con avisos jerarquizados: los callouts info/warning/success/danger permiten clasificar visualmente advertencias en asistentes de soporte o sistemas de alertas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: aproximadamente 2,6 GB en disco para los pesos, más overhead de contexto; con 65.536 tokens de contexto configurados en el ejemplo del autor se requiere margen adicional de KV cache.
- VRAM estimada para Q8_0: aproximadamente 4,3 GiB en disco para los pesos.
- Proyector de visión: 0,63 GiB adicionales en BF16 si se carga `--mmproj` para entrada de imagen.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más para Q4_K_M con contexto moderado; Q8_0 requiere 12 GB o más para contextos amplios.
- GPU recomendadas: RTX 4090, RTX 3090, RTX 4070 Ti para uso local; A100 o H100 para despliegues con contexto largo y concurrencia.
- Opciones de despliegue: llama.cpp mediante `llama-server` (comando de ejemplo del autor con `-ngl 99 -fa on -c 65536`); también compatible con Ollama y otros frontends que consuman GGUF.
- Parámetros de muestreo recomendados por el autor: temperature 1.0, top_p 0.95, top_k 20, min_p 0.0, presence_penalty 1.5, repeat_penalty 1.0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-HTML-GGUF (este) | 4,33 B | 262.144 | HTML semántico | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-4B (base) | 4,66 B (bf16) | 262.144 | Texto/Markdown | Apache 2.0 | Safetensors en Hugging Face |
| Qwen3.5-4B-HTML (fuente) | 4,66 B (bf16) | 262.144 | HTML semántico | Apache 2.0 | Safetensors + WebUI en Hugging Face |

La comparativa se limita a las variantes del mismo linaje, ya que la información proporcionada no incluye datos de rendimiento frente a otros modelos de la misma categoría. El modelo base Qwen3.5-4B es la alternativa natural si se busca salida en texto plano o Markdown con mayor eficiencia de tokens; la versión HTML en safetensors es preferible si se necesita el WebUI incluido y precisión bf16.

## Limitaciones y advertencias

- El propio autor reconoce que la generación de tokens HTML dentro del flujo de razonamiento reduce la eficiencia, ya que el modelo dedica cómputo a estructurar el HTML en lugar de resolver la tarea.
- El modelo está diseñado para un contrato de salida cerrado; desviarse de él o pedir salida en texto plano puede producir resultados inconsistentes.
- Solo soporta inglés y chino; no se documenta castellano ni otros idiomas.
- No se documenta soporte de tool calling ni function calling, lo que limita su uso en pipelines de agentes que dependan de invocación de herramientas.
- Riesgo de alucinación inherente a los modelos de 4 B de parámetros, especialmente en tareas de conocimiento factual y matemáticas complejas.
- El ajuste fino sobre un dataset específico (mario-html-sft) puede haber degradado capacidades generales del modelo base; no se aportan evaluaciones que lo cuantifiquen.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye como experimento sin garantías de calidad en producción.
- El tamaño del repo (8,1 GB) incluye varias cuantizaciones y el proyector de visión; conviene descargar solo el archivo necesario.
- No se han publicado benchmarks que permitan validar el rendimiento frente al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wesjos/Qwen3.5-4B-HTML-GGUF
- Modelo base del ajuste fino: https://huggingface.co/wesjos/Qwen3.5-4B-HTML
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de ajuste fino: wesjos/mario-html-sft (referenciado en la model card)
