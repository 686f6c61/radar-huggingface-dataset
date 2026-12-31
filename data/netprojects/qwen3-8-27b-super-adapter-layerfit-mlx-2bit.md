# netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-2bit

## Resumen
Qwen3.8-27B-super-adapter-LayerFit-MLX-2bit es una cuantización de 2 bits en formato MLX del modelo harness-hub/Qwen3.8-27B-super-adapter, una fusión de los adaptadores de agentes de codificación pi, Hermes y OpenCode sobre la base Qwen3.8-27B. Lo publica netprojects (Paris Michalas, NetProjects) y está orientado a ejecución local en Apple Silicon, con un tamaño en disco de 9,1 GB que permite cargarlo en Macs de 16 GB.

La particularidad del build es LayerFit, una búsqueda de precisión por capa que reparte el presupuesto de bits entre los bloques MLP, atención, atención lineal, embeddings y cabeza de salida en lugar de aplicar la misma precisión a todas las capas. En el harness del autor, con el mismo tamaño de archivo, la concordancia Top-1 con bf16 sube del 68,1% al 76,5% y el error KL baja un 45% (de 0,6794 a 0,3721). El modelo es solo texto (torre de visión eliminada), conserva una ventana de 262K tokens y no incluye cabeza MTP en esta variante de 2 bits.

Es relevante porque demuestra que un modelo fusionado de 27B orientado a agentes y programación puede caber en portátiles Mac de 16 GB manteniendo una coincidencia razonable con el original en bf16, y porque el formato es MLX estándar, cargable con mlx-lm, mlx-vlm y LM Studio sin conversiones adicionales. A finales de 2026 acumula 650 descargas y 0 likes.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag de arquitectura: qwen3_5; transformer con bloques de atención lineal según la receta LayerFit) |
| Parametros totales | no disponible (etiqueta nominal 27B en el nombre; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | 2 bits mixta por capa (LayerFit); existen builds 2.5, 3, 4, 6 y 8 bits del mismo modelo |
| Idiomas soportados | no disponible (el harness de evaluación incluye inglés, otros idiomas, código, tool calls y matemáticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX, safetensors |

## Arquitectura y entrenamiento
El modelo es una cuantización de pesos de harness-hub/Qwen3.8-27B-super-adapter, que a su vez es la fusión de tres adaptadores de agentes de codificación (pi, Hermes y OpenCode) sobre Qwen3.8-27B. La model card no detalla la arquitectura interna más allá del tag qwen3_5 y de mencionar bloques de "linear-attention" entre los componentes analizados por LayerFit, junto con MLP, atención, embeddings y cabeza de salida.

El proceso de cuantización LayerFit mide cuánto sufre cada bloque del modelo al bajar a pocos bits y distribuye un presupuesto fijo de bits donde el impacto es mayor. La receta de bits empleada es la calculada por LayerFit para la base Qwen3.8-27B y revalidada sobre esta fusión; está publicada en el archivo `layerfit-recipe.json` del repositorio. El harness de evaluación usa solo pesos de lenguaje frente a la fusión bf16 del propio autor, con pasajes en inglés, otros idiomas, código, tool calls y matemáticas. No se indica en la información disponible qué datos de entrenamiento, RLHF o DPO se usaron para el modelo base ni el número de tokens.

## Capacidades
- Generación de texto solo de idioma natural y código: el build es text-only, con la torre de visión eliminada para ajustarse a 16 GB de memoria.
- Razonamiento en modo thinking: el propio autor reporta 2/2 pruebas de thinking superadas; no se especifican aquí los literales de etiquetas que usa la model card.
- Tool calling y function calling: reportado como pass en 2/3 pruebas de tool call y coding.
- Agentes de codificación para varios harness: al estar fusionados los adaptadores de pi, Hermes y OpenCode, el modelo está pensado para distintos entornos de agente.
- Contexto largo de hasta 262K tokens, adecuado para repositorios y conversaciones extensas.
- Matemáticas elementales: GSM8K-50 con thinking desactivado da 43/50 según el autor.
- Soporte multilingüe: no se documenta la lista de idiomas; el harness de evaluación cubre inglés y otros idiomas.

## Casos de uso
- Asistente de código local en un Mac de 16 GB: con 9,1 GB en disco y formato MLX estándar, se carga con mlx-lm o LM Studio sin conversiones, y los adaptadores de pi, Hermes y OpenCode permiten usarlo con distintos harness de agente sin reentrenar.
- Revisión de repositorios completos: la ventana de 262K tokens permite pasar grandes cantidades de contexto de código para detectar cambios o generar parches en un solo paso.
- Automatización con tool calling: las pruebas del autor muestran que el modelo emite tool calls y genera código de forma correcta en 2 de 3 pruebas; es utilizable en pipelines que invocan funciones o editores.
- Prototipado de agentes multi-paso: el modo thinking con 2/2 pruebas superadas lo hace apto para razonamiento encadenado en entornos de agente de codificación, siempre con la cautela de que la cuantización de 2 bits reduce la fidelidad frente a bf16.
- Resolución de problemas matemáticos y ejercicios: con GSM8K-50 en 43/50 sin thinking, sirve para asistencia educativa o verificación de cálculos simples en local.
- Uso sin conexión y confidencialidad de datos: al ejecutarse en Apple Silicon con MLX, no requiere enviar código ni conversaciones a servicios externos, lo que encaja en entornos con restricciones de privacidad.
- Escenarios de contexto extremo en portátil: la ventana de 262K permite resumir o consultar documentos largos, aunque en 16 GB conviene mantener prompts moderados según el propio autor.

## Benchmarks y rendimiento
Los únicos datos disponibles son los publicados por el autor de la cuantización, no por el publisher del modelo base:

| Prueba | Resultado |
|---|---|
| Concordancia Top-1 con bf16 (2 bits estándar, mismo tamaño) | 68,1% |
| Concordancia Top-1 con bf16 (LayerFit 2 bits) | 76,5% |
| Error KL (2 bits estándar) | 0,6794 |
| Error KL (LayerFit 2 bits) | 0,3721 (45% menor) |
| GSM8K-50 thinking off | 43/50 |
| Tool call y coding | 2/3 pass |
| Thinking | 2/2 pass |

El harness de evaluación cubre pesos de lenguaje frente a la fusión bf16 de harness-hub/Qwen3.8-27B-super-adapter, con pasajes en inglés, otros idiomas, código, tool calls y matemáticas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible; el autor remite a la model card del publisher para sus propias cifras.

## Requisitos de hardware
- VRAM/unified memory: 9,1 GB en disco; el autor lo indica como build para Macs de 16 GB, con la descarga como máximo un 60% de la memoria del sistema. Para el build 2.5 bits se explica que se puede forzar más memoria GPU con `sudo sysctl iogpu.wired_limit_mb=12800`, pero ese ajuste es para el stretch de 2.5 bits, no para este 2-bit.
- GPUs: diseño para Apple Silicon (MLX). No hay soporte de CUDA indicado; para NVIDIA habría que convertir a GGUF.
- Consumer GPU: cabe en Macs de 16 GB, 24 GB, 32 GB y superiores; no se reporta ejecución en GPUs NVIDIA consumer.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate --model netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-2bit --prompt "Hello"`), mlx-vlm (aunque el build es text-only) y LM Studio, todos con formato MLX estándar.
- Latencia y throughput: no disponibles.
- Alternativas del mismo autor: build 2.5-bit (11,5 GB, stretch para 16 GB), 3-bit (13,1 GB, 24 GB), 4-bit (16,5 GB, 32 GB), 6-bit y 8-bit para 48 GB o más.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | Contexto | Concordancia con bf16 / rendimiento reportado | Licencia |
|---|---|---|---|---|---|
| Este build (LayerFit MLX 2-bit) | MLX 2 bits | 9,1 GB | 262K | Top-1 76,5%, KL 0,3721; GSM8K-50 43/50 | Apache-2.0 |
| Qwen3.8-27B-super-adapter-LayerFit-MLX-2.5bit | MLX 2,5 bits | 11,5 GB | 262K | no disponible | Apache-2.0 |
| Qwen3.8-27B-super-adapter-LayerFit-MLX-4bit | MLX 4 bits | 16,5 GB | 262K | no disponible | Apache-2.0 |
| Qwen3.8-27B-super-adapter (bf16, publisher) | safetensors bf16 | no disponible | no disponible | referencia bf16 del harness | Apache-2.0 |

No se dispone de cifras de otros modelos de la misma categoría fuera de la familia LayerFit en la información proporcionada.

## Limitaciones y advertencias
- La cuantización de 2 bits reduce la fidelidad: incluso con LayerFit, la concordancia Top-1 con bf16 es del 76,5%, por lo que una cuarta parte de las predicciones de siguiente token difieren del original en el harness del autor.
- Sin capacidad de visión: la torre de visión se eliminó en este build; no puede procesar imágenes.
- Sin cabeza MTP: el autor indica que a 2 bits no ayuda y se omitió; no se debe esperar aceleración especulativa por esa vía.
- Idiomas: no se documenta cobertura multilingüe; el trabajo y las pruebas se centran en inglés, aunque el harness incluye otros idiomas.
- Riesgo de alucinación: no cuantificado; el modo thinking y el tool calling pueden fallar ocasionalmente (2/3 en tool call y coding según el autor).
- Licencia Apache-2.0 con archivos LICENSE y NOTICE; no se indican restricciones adicionales, pero es recomendable revisar el NOTICE al redistribuir.
- Memoria: en Macs de 16 GB hay que dejar margen para macOS y prompts largos; el autor cifra la descarga en un máximo aproximado del 60% de la memoria.
- Mantenimiento: es un build de terceros (NetProjects) no afiliado a Alibaba Cloud, al equipo Qwen ni a harness-hub; conviene validar contra la model card original del publisher.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-2bit
- Modelo base (fusión de adaptadores): https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Build 2.5-bit (stretch para 16 GB): https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-2.5bit
- Build 3-bit (24 GB): https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-3bit
- Build 4-bit (32 GB): https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-4bit
- Build 6-bit (48 GB o más): https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-6bit
- Build 8-bit (48 GB o más): https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-8bit
- Colección LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Web de NetProjects: https://netprojects.com
