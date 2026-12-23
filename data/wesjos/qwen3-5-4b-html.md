# wesjos/Qwen3.5-4B-HTML

## Resumen

Qwen3.5-4B-HTML es un ajuste fino (SFT) del modelo multimodal Qwen3.5-4B, publicado por el usuario wesjos en Hugging Face. Su particularidad es que sustituye las respuestas en Markdown por un sistema de componentes HTML semánticos con clases CSS propias (tarjetas, rejillas tipo bento, steppers, callouts, tablas y bloques de código), todo envuelto en un único elemento raíz `<div class="ai-view">`. El modelo acepta texto e imagen como entrada y devuelve HTML como salida.

El modelo base tiene 4.659.865.088 parámetros en bf16 (unos 8,68 GiB) y una arquitectura `Qwen3_5ForConditionalGeneration` de 32 capas, de las cuales 24 son de atención lineal y 8 de atención completa, con dimensión oculta de 2560. La ventana de contexto nativa es de 262.144 tokens, aunque las etiquetas del repositorio mencionan 80k de contexto. Se publica bajo licencia Apache 2.0 y soporta inglés y chino.

El autor lo describe como un experimento para explorar el uso de HTML en lugar de Markdown en modelos de lenguaje. La propia model card advierte de que el modelo está superado por una versión v2 (`wesjos/Qwen3.5-4B-HTML-v2`), que elimina los tokens HTML de la cadena de razonamiento, por lo que recomienda usar esta versión solo para comparaciones A/B. Además, incluye etiquetas think en el razonamiento, lo que el autor considera poco eficiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, 32 capas: 24 de atención lineal y 8 de atención completa; dimensión oculta 2560) |
| Parametros totales | 4.659.865.088 (4,66 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos (las etiquetas del repo indican 80k-context) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 9,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal con 32 capas que combina 24 capas de atención lineal y 8 de atención completa, con una dimensión oculta de 2560. Esta hibridación reduce el coste computacional en contextos largos manteniendo la capacidad de atención completa en una parte de las capas. El modelo acepta tanto texto como imagen (pipeline `image-text-to-text`) y genera HTML como salida.

El ajuste se realizó mediante SFT instructivo sobre el dataset `wesjos/mario-html-sft`, con 900 muestras durante 1,5 épocas. Según las gráficas de entrenamiento publicadas, la pérdida media de las últimas 5 iteraciones es de 0,8410 (mínimo de 0,6281 en el paso 55) y la perplejidad media de las últimas 5 iteraciones es de 2,319 (mínimo de 1,874 en el paso 55). La norma del gradiente alcanzó un pico de 1,0040 en el paso 4 durante el warmup y se estabilizó en torno a 0,3729 de media. No se documenta el uso de RLHF ni DPO.

La innovación principal es el contrato de salida: el modelo genera un único `<div class="ai-view">` raíz con componentes opcionales como `summary-card`, `card`, `grid`, `metric-group`, `stepper`, `callout`, `badge`, `table-container`, `feature-list` y `code-box`. El autor señala que incluye tokens HTML en la cadena de razonamiento (etiquetas think), lo que consume capacidad de cómputo en tareas que no requieren HTML.

## Capacidades

- Generación de texto con formato HTML estructurado en lugar de Markdown.
- Generación de código (el autor muestra un ejemplo de decoder transformer en Python con NumPy).
- Razonamiento y matemáticas paso a paso (ejemplos de comparación numérica y aritmética con steppers).
- Entrada multimodal: descripción de imágenes y respuesta visual (visual-question-answering).
- Generación de interfaces visuales (web design, visual UI) mediante componentes CSS predefinidos.
- Conversación multi-turno sin system prompt obligatorio (zero-system-prompt).
- Compatible con vLLM y con endpoints compatibles.
- Capacidades multilingües limitadas a inglés y chino.
- Modo de razonamiento con etiquetas think (según la model card).

## Casos de uso

- Generación de interfaces web prototipo: el modelo produce directamente HTML con clases CSS de un tema editorial, útil para generar maquetas de paneles de métricas o fichas de producto sin escribir el marcado a mano.
- Asistentes conversacionales con salida visual: al devolver componentes como tarjetas, callouts y steppers, el modelo permite construir chatbots cuyo frontend renderiza respuestas estructuradas sin parsear Markdown.
- Descripción de imágenes para catálogos: con entrada de imagen y salida HTML, puede generar fichas de especificaciones visuales a partir de una foto de producto.
- Explicaciones técnicas paso a paso: los steppers y bloques de código permiten generar tutoriales de programación o derivaciones matemáticas con formato consistente.
- Evaluación de razonamiento en contextos largos: la ventana de 262.144 tokens permite analizar documentos extensos y devolver un resumen estructurado en HTML.
- Comparativas A/B de formato de salida: el autor recomienda esta versión para comparar el impacto de HTML frente a Markdown frente a la versión v2.
- Generación de documentación interna: tablas y grids de métricas pueden servir para informes automáticos en paneles de control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB de pesos más overhead de activaciones y caché KV; se recomienda al menos 16 GB de VRAM para contexto moderado.
- GPU recomendadas: A100, H100 o L40S para producción con contexto largo; RTX 4090 (24 GB) para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 (24 GB) y, con cuantización a 8 bits o 4 bits (no publicada oficialmente), en GPUs de 12-16 GB.
- Opciones de despliegue: vLLM (el autor incluye un comando `vllm serve wesjos/Qwen3.5-4B-HTML`), transformers con safetensors y endpoints compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-HTML (este) | 4,66 B | 262.144 | texto+imagen → HTML | Apache 2.0 | Ajuste SFT sobre Qwen3.5-4B con salida HTML |
| Qwen/Qwen3.5-4B (base) | 4,66 B | 262.144 | texto+imagen | Apache 2.0 | Modelo base sin ajuste de formato HTML |
| wesjos/Qwen3.5-4B-HTML-v2 | no disponible | no disponible | texto+imagen → HTML | Apache 2.0 | Versión recomendada por el autor; elimina HTML del razonamiento |
| Modelos de 4B de la familia Qwen3 | no disponible | no disponible | texto | Apache 2.0 | Alternativas de texto sin salida HTML estructurada |

## Limitaciones y advertencias

- El autor marca explícitamente el modelo como superado por la versión v2; se recomienda usar v2 para trabajo nuevo.
- Incluye etiquetas think con tokens HTML en la cadena de razonamiento, lo que reduce la eficiencia en tareas que no requieren HTML.
- Entrenado con solo 900 muestras y 1,5 épocas, lo que limita la generalización y aumenta el riesgo de sobreajuste al formato.
- Idiomas soportados únicamente inglés y chino; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a un modelo de 4,66 B ajustado con datos escasos; no hay benchmarks publicados que lo cuantifiquen.
- El contrato de salida depende de clases CSS definidas en `webui/static/theme.css`; clases como `ai-view-header` no están en ese archivo y se renderizan con estilos por defecto.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-4B debe cumplir también su propia licencia.
- No se han publicado cuantizaciones oficiales (GGUF, AWQ, GPTQ); el despliegue en GPUs de consumo requiere cuantizar manualmente.
- El pipeline es `image-text-to-text`, pero no se documentan detalles sobre el codificador visual ni el preprocesado de imágenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wesjos/Qwen3.5-4B-HTML
- Versión v2 recomendada: https://huggingface.co/wesjos/Qwen3.5-4B-HTML-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/wesjos/mario-html-sft
