# netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-3bit

## Resumen

Qwen3.8-27B-pi-adapted-LayerFit-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo harness-hub/Qwen3.8-27B-pi-adapted, una adaptación del Qwen3.8-27B de Alibaba para el agente de programación "pi". La publica netprojects (Paris Michalas) bajo licencia Apache-2.0 y está diseñada específicamente para ejecutarse en Macs con Apple Silicon de 24 GB de memoria unificada, ocupando 13,1 GB en disco.

La innovación principal es LayerFit, una búsqueda por capas que asigna presupuestos de bits no uniformes: mide la degradación de cada bloque (MLP, atención, atención lineal, embeddings y cabeza de salida) a baja precisión y concentra los bits donde más importa. Según la model card, esto eleva la coincidencia top-1 con el modelo bf16 del 84,5% (3 bits estándar) al 88,8%, y reduce el error KL un 38% (de 0,1435 a 0,0896) con el mismo tamaño.

El modelo conserva la torre de visión en bf16, soporta entradas de imagen y texto, mantiene un contexto de 262K tokens e incluye la cabeza de predicción multi-token (MTP) del modelo original cuantizada a 8 bits, lo que permite decodificación especulativa. Es relevante para desarrolladores que quieren ejecutar localmente un modelo de ~28.000 millones de parámetros con capacidades de agente y visión en hardware de consumo Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención lineal (familia Qwen3.5), multimodal imagen-texto; pesos en MLX |
| Parametros totales | 28.206.101.232 (~28,2 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | 3 bits con receta LayerFit por capa; torre de visión en bf16; cabeza MTP en 8 bits. Existen builds de 2, 2.5, 4, 6 y 8 bits del mismo modelo |
| Idiomas soportados | no disponible (la model card menciona pruebas en inglés, otros idiomas, código, tool calls y matemáticas, pero no enumera idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (compatible con mlx-lm, mlx-vlm y LM Studio) |

## Arquitectura y entrenamiento

El modelo base es harness-hub/Qwen3.8-27B-pi-adapted, una adaptación del Qwen3.8-27B (familia Qwen3.5) para el agente de programación pi. La arquitectura es un transformer multimodal con atención lineal en parte de sus bloques, torre de visión y cabeza de predicción multi-token (MTP). Esta ficha describe la cuantización, no el entrenamiento original: no se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

La aportación técnica de este build es LayerFit: en lugar de aplicar el mismo número de bits a todas las capas, se mide la sensibilidad de cada bloque (MLP, atención, atención lineal, embeddings y cabeza de salida) y se distribuye un presupuesto de tamaño fijo donde más reduce el error. La receta exacta está en `layerfit-recipe.json` del repositorio. La torre de visión se mantiene en bf16 para preservar la calidad de entrada de imagen, y la cabeza MTP se conserva a 8 bits para habilitar decodificación especulativa con `--draft-kind mtp` en mlx-vlm.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo "thinking" (etiquetas think), verificado en 2 de 2 pruebas según la model card.
- Generación de código y tareas de programación; el modelo base está adaptado para el agente pi.
- Tool calling y function calling (3 de 3 pruebas superadas según el autor).
- Capacidades de agente y razonamiento multi-paso.
- Entrada de imagen (pipeline image-text-to-text) con torre de visión en bf16.
- Matemáticas: 45 de 50 en GSM8K-50 con thinking desactivado.
- Decodificación especulativa mediante la cabeza MTP incluida.
- Capacidades multilingües: no detalladas; la model card solo indica que el harness de evaluación incluyó pasajes en inglés y otros idiomas.

## Casos de uso

- Asistencia de programación local en Mac: el modelo está adaptado para el agente pi y soporta tool calling, por lo que puede integrarse en flujos de edición de código, ejecución de comandos y revisión de parches directamente en un Mac de 24 GB sin conexión a la nube.
- Agente autónomo de múltiples pasos: con 262K tokens de contexto y soporte de function calling, puede mantener el estado de una tarea larga (búsqueda, lectura de ficheros, llamadas a herramientas) sin truncar el historial.
- Análisis de documentos e imágenes: al conservar la torre de visión, permite extraer información de capturas, diagramas o PDFs renderizados y responder preguntas sobre ellos en local.
- Automatización de atención al cliente con contexto largo: la ventana de 262K tokens permite incluir manuales o históricos de conversación extensos en el prompt sin recuperación externa.
- Prototipado e investigación en Apple Silicon: sirve para evaluar comportamientos de un modelo de ~28B con visión y agente en hardware de consumo, usando mlx-lm o LM Studio, antes de escalar a un despliegue mayor.
- Generación y revisión de código en pipelines locales: combinado con la decodificación especulativa MTP, reduce la latencia en tareas de autocompletado o generación de tests dentro de un IDE o script de CI ejecutado en el propio Mac.
- Evaluación de cuantizaciones: la receta LayerFit y el fichero `layerfit-recipe.json` permiten reproducir y comparar el impacto de distintas asignaciones de bits por capa.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantización (no del modelo base):

| Prueba | Resultado |
|---|---|
| GSM8K-50, thinking off | 45/50 |
| Tool call y coding | 3/3 (pass) |
| Thinking | 2/2 (pass) |
| Entrada de imagen | misma torre de visión que el build de 4 bits (verificado allí) |

Comparación de fidelidad frente a bf16 (harness del autor, solo pesos de lenguaje):

| Build | Coincidencia top-1 con bf16 | Error KL |
|---|---|---|
| 3 bits estándar | 84,5% | 0,1435 |
| LayerFit 3 bits | 88,8% | 0,0896 (38% menor) |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, etc.) del modelo base ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 13,1 GB en disco; pensado para Macs de 24 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (series M con 24 GB o más). No está pensado para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en Macs de 24 GB; existe un build de 2 bits (9,1 GB, solo texto) para 16 GB y un build de 2,5 bits (11,5 GB) como opción ajustada en 16 GB.
- Opciones de despliegue: mlx-vlm (imagen y texto), mlx-lm (texto), LM Studio; formato MLX estándar.
- Ajuste de memoria: el autor sugiere `sudo sysctl iogpu.wired_limit_mb=12800` para builds ajustados en 16 GB.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (LayerFit MLX 3-bit) | ~28,2B | 262K | Imagen-texto | Apache-2.0 | Hugging Face, MLX |
| harness-hub/Qwen3.8-27B-pi-adapted (bf16) | ~28,2B | 262K | Imagen-texto | Apache-2.0 | Hugging Face |
| Builds MLX 4/6/8 bits del mismo modelo | ~28,2B | 262K | Imagen-texto | Apache-2.0 | Hugging Face, MLX |

No se dispone de datos en la información proporcionada para comparar con modelos de otras familias de tamaño similar (por ejemplo, otras variantes de Qwen o Llama) en parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- Cuantización agresiva a 3 bits: aunque LayerFit mejora la fidelidad, la coincidencia top-1 con bf16 es del 88,8%, por lo que hay degradación medible frente al modelo original.
- El harness de evaluación del autor es limitado (GSM8K-50, 3 pruebas de tool calling, 2 de thinking); no sustituye a una evaluación completa.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo, puede producir contenido incorrecto, especialmente en modo thinking desactivado.
- Idiomas: no se detalla la cobertura; la model card solo menciona pruebas en inglés y "otros idiomas".
- Licencia Apache-2.0 permite uso comercial, pero el autor advierte de que no está afiliado a Alibaba Cloud, al equipo Qwen ni a harness-hub; conviene revisar LICENSE y NOTICE del repositorio.
- Requiere hardware Apple Silicon; no es desplegable en GPU NVIDIA con las herramientas indicadas.
- La marca LayerFit es una marca registrada de NetProjects.
- El modelo está adaptado para el agente pi; su comportamiento fuera de ese contexto puede diferir del Qwen3.8-27B original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Build de 2 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-2bit
- Build de 2,5 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-2.5bit
- Build de 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-4bit
- Build de 6 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-8bit
- Colección de builds LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
