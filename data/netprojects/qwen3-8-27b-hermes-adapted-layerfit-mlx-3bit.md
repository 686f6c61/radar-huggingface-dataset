# netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-3bit

## Resumen

Qwen3.8-27B-hermes-adapted LayerFit MLX 3-bit es una cuantización de precisión mixta del modelo harness-hub/Qwen3.8-27B-hermes-adapted, una adaptación del Qwen3.8-27B de Alibaba para el agente Hermes. La publica netprojects (Paris Michalas), un estudio independiente no afiliado a Alibaba Cloud ni al equipo Qwen, y está pensada específicamente para ejecutarse en Macs con Apple Silicon mediante el framework MLX. El modelo conserva la torre de visión en bf16 y una ventana de contexto de 262K tokens, y empaqueta la cabeza de predicción multi-token (MTP) del modelo original en 8 bits.

La innovación principal es LayerFit, una búsqueda por capas que asigna más bits a las partes del modelo que más sufren con cuantización agresiva (bloques MLP, atención, atención lineal, embeddings y cabeza de salida) y menos a las que toleran mejor la compresión, manteniendo el mismo presupuesto de tamaño que una cuantización uniforme de 3 bits. Según el autor, esto eleva la concordancia top-1 con el modelo bf16 del 84,3% al 88,7% y reduce el error KL un 38%.

El resultado ocupa 13,1 GB en disco, lo que lo hace viable en Macs de 24 GB de memoria unificada, un segmento donde un modelo de 28.206.101.232 parámetros en precisión completa sería inejecutable. Es relevante para desarrolladores que quieran probar un modelo de casi 28B con capacidades de agente, código y visión en hardware de consumo Apple sin renunciar a una ventana de contexto muy larga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (qwen3_5) con atención lineal, torre de visión y cabeza MTP; cuantización mixta por capas (LayerFit) |
| Parametros totales | 28.206.101.232 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | 3 bits mixto por capas (LayerFit); torre de visión en bf16; cabeza MTP en 8 bits. Existen builds 2, 2.5, 4, 6 y 8 bits del mismo modelo |
| Idiomas soportados | no disponible (la model card no enumera idiomas; el harness de evaluación incluye pasajes en inglés, otros idiomas, código, tool calls y matemáticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (mlx-vlm / mlx-lm); compatible con LM Studio |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Qwen3.5 con atención lineal, torre de visión y una cabeza de predicción multi-token (MTP) que permite decodificación especulativa usando el propio modelo como draft model. La adaptación hermes-adapted de harness-hub ajusta el modelo para el agente Hermes, orientado a tareas de agente y código. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

La contribución técnica de esta ficha es LayerFit: en lugar de aplicar el mismo número de bits a todas las capas, el autor mide la degradación de cada bloque (MLP, atención, atención lineal, embeddings y cabeza de salida) a baja precisión y reparte el presupuesto de bits donde más ayuda. La receta exacta está en `layerfit-recipe.json` dentro del repositorio. El autor indica que la receta se encontró sobre el Qwen3.8-27B base y se reverificó sobre este modelo adaptado. La torre de visión se mantiene en bf16 y la cabeza MTP en 8 bits para no degradar la decodificación especulativa.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 262K tokens.
- Razonamiento con modo thinking (etiquetas think) verificable y desactivable.
- Generación de código y tareas de programación; el build pasa la prueba de tool call y coding 3/3 según el autor.
- Tool calling y function calling, orientado al agente Hermes.
- Capacidades de agente y razonamiento multi-paso.
- Entrada de imagen (image-text-to-text) mediante la torre de visión conservada en bf16.
- Predicción multi-token (MTP) para decodificación especulativa con el propio modelo como draft.
- Capacidades multilingües: no detalladas en la model card; el harness de evaluación incluye pasajes en varios idiomas.

## Casos de uso

- Asistente de código en local para Mac: con 24 GB de memoria unificada se puede cargar el build de 13,1 GB y usarlo con mlx-lm o LM Studio para autocompletado, refactorización y explicación de código sin enviar datos a la nube.
- Agente autónomo con tool calling: la adaptación Hermes y el soporte de function calling permiten construir agentes que invocan APIs, ejecutan comandos y encadenan pasos multi-paso en local.
- Análisis de documentos largos con imagen: la ventana de 262K tokens y la torre de visión permiten procesar informes extensos con figuras, capturas o diagramas en una sola pasada.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo gracias a los 262K tokens, ejecutables en un Mac de 24 GB para prototipos o despliegues de pequeña escala.
- Evaluación de modelos en Apple Silicon: sirve como banco de pruebas para comparar cuantizaciones LayerFit frente a cuantizaciones uniformes con el mismo presupuesto de bits.
- Generación de código en pipelines de CI/CD: el soporte de tool calling y el modo thinking permiten integrarlo en tareas de revisión automática, generación de tests o corrección de parches.
- Investigación sobre decodificación especulativa: la cabeza MTP incluida permite experimentar con draft models sin descargar un modelo auxiliar separado.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (no verificados de forma independiente):

| Prueba | Resultado |
|---|---|
| GSM8K-50, thinking off | 45/50 |
| Tool call y coding | 3/3 (pass) |
| Thinking | 2/2 (pass) |
| Concordancia top-1 con bf16 (LayerFit 3-bit) | 88,7% |
| Concordancia top-1 con bf16 (3-bit uniforme) | 84,3% |
| Error KL (LayerFit 3-bit) | 0,0905 |
| Error KL (3-bit uniforme) | 0,1471 (38% mayor) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) del modelo base en la información disponible; el autor remite a la model card de harness-hub/Qwen3.8-27B-hermes-adapted para los resultados del publicador original.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 13,1 GB en disco para el build de 3 bits; el autor recomienda un Mac de 24 GB para dejar margen a macOS y prompts largos.
- Macs compatibles: 24 GB como objetivo principal; 16 GB solo con el build de 2 bits (9,1 GB, solo texto) o 2,5 bits (11,5 GB) en modo stretch.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada; no está pensado para GPUs NVIDIA.
- Cabe en GPU de consumo: sí, en Macs de 24 GB o más; en 16 GB requiere builds de menor precisión.
- Opciones de despliegue: mlx-vlm (visión y texto), mlx-lm (texto), LM Studio.
- Ajuste opcional de memoria: `sudo sysctl iogpu.wired_limit_mb=12800` para permitir que la GPU use más memoria (se pierde al reiniciar).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-hermes-adapted LayerFit MLX 3-bit (este) | 28,2B | 262K | 3 bits mixto, 13,1 GB | Apache-2.0 | Hugging Face, MLX/LM Studio |
| Qwen3.8-27B-hermes-adapted LayerFit MLX 4-bit | 28,2B | 262K | 4 bits, 16,5 GB | Apache-2.0 | Hugging Face, MLX/LM Studio |
| Qwen3.8-27B-hermes-adapted MLX 6-bit / 8-bit | 28,2B | 262K | 6/8 bits | Apache-2.0 | Hugging Face, MLX/LM Studio |
| harness-hub/Qwen3.8-27B-hermes-adapted (base) | 28,2B | 262K | bf16 | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3 bits introduce degradación respecto al bf16: el propio autor reporta un 88,7% de concordancia top-1, no el 100%.
- El modelo base es una adaptación no oficial de Qwen3.8-27B; netprojects no está afiliado a Alibaba Cloud, al equipo Qwen ni a harness-hub.
- No se detallan sesgos conocidos ni evaluación de alucinación en la model card; deben asumirse los del modelo base.
- Los idiomas soportados no están enumerados; el soporte multilingüe debe validarse empíricamente.
- En Macs de 16 GB el build de 3 bits no es viable; solo los builds de 2 y 2,5 bits, y el de 2 bits es solo texto.
- El uso comercial está permitido por Apache-2.0, pero conviene revisar LICENSE y NOTICE del repositorio por las condiciones de atribución.
- LayerFit es una marca registrada de NetProjects; la receta de bits es específica de este modelo y no es portable sin reverificación.
- Los benchmarks publicados son del autor y de tamaño reducido (GSM8K-50, pruebas 3/3 y 2/2), por lo que no constituyen una evaluación robusta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-hermes-adapted
- Build 2-bit: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-2bit
- Build 2.5-bit: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-2.5bit
- Build 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-4bit
- Build 6-bit: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-8bit
- Colección LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
