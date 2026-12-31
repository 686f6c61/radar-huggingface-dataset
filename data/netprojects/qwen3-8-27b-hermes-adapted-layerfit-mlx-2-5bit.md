# netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-2.5bit

## Resumen

Qwen3.8-27B-hermes-adapted-LayerFit-MLX-2.5bit es una cuantización de precisión mixta de 2,5 bits del modelo harness-hub/Qwen3.8-27B-hermes-adapted, una adaptación del Qwen3.8-27B (familia Qwen3.5) orientada al agente Hermes y a tareas de programación. Lo publica netprojects (Paris Michalas) en formato MLX, pensado específicamente para Apple Silicon, y ocupa 11,5 GB en disco, lo que permite cargarlo en Macs de 16 GB de memoria unificada en configuración de "stretch".

La innovación principal es LayerFit, un procedimiento de búsqueda por capas que asigna presupuestos de bits distintos a cada bloque (MLP, atención, atención lineal, embeddings y cabeza de salida) en lugar de aplicar la misma precisión a toda la red. Según el autor, a igual tamaño de archivo, LayerFit 2.5-bit alcanza un 83,3 % de acuerdo top-1 con bf16 frente al 75,9 % de una cuantización estándar de 2,5 bits, y reduce la divergencia KL de 0,3877 a 0,1846 (un 52 % menos). El build conserva la torre de visión en bf16, mantiene 262K tokens de contexto e incluye la cabeza de predicción multi-token (MTP) del modelo en 4 bits para decodificación especulativa.

Es relevante ahora porque demuestra que un modelo de 27B con visión, contexto largo y capacidades de agente puede ejecutarse localmente en un Mac de 16 GB mediante cuantización mixta agresiva, algo que las cuantizaciones uniformes de 2-3 bits no consiguen sin degradar gravemente el razonamiento y el seguimiento de instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención lineal (familia Qwen3.5), cuantización mixta por capas LayerFit |
| Parametros totales | 27B (según nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | 2,5 bits mixto por capas (LayerFit); torre de visión en bf16; cabeza MTP en 4 bits |
| Idiomas soportados | no disponible (la model card menciona pruebas en inglés, otros idiomas, código, tool calls y matemáticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (compatible con mlx-lm, mlx-vlm y LM Studio) |

## Arquitectura y entrenamiento

El modelo base es harness-hub/Qwen3.8-27B-hermes-adapted, una adaptación del Qwen3.8-27B (etiquetado como qwen3_5) para el agente Hermes. La arquitectura combina bloques de atención estándar con bloques de atención lineal, e incluye una torre de visión para entrada image-text-to-text y una cabeza de predicción multi-token (MTP) que permite decodificación especulativa. Esta build no reentrena el modelo: cuantiza los pesos del modelo base con LayerFit, una búsqueda por capas que mide la sensibilidad de cada bloque (MLP, atención, atención lineal, embeddings y cabeza de salida) a baja precisión y reparte el presupuesto de bits donde más ayuda. La receta exacta de bits está en `layerfit-recipe.json` del repositorio.

Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO) no están disponibles en la información proporcionada. El autor indica que la receta de bits se encontró para el Qwen3.8-27B base y se volvió a comprobar sobre este modelo adaptado. La torre de visión se mantiene en bf16 para no degradar la entrada de imagen, y la cabeza MTP se conserva en 4 bits para que la decodificación especulativa siga siendo funcional.

## Capacidades

- Generación de texto y razonamiento en modo conversacional, con modo de pensamiento (etiquetas think) verificado en las pruebas del autor (2/2).
- Programación: el autor reporta 3/3 en pruebas de tool call y código.
- Matemáticas: 44/50 en GSM8K-50 con el modo de pensamiento desactivado.
- Entrada de imagen (image-text-to-text) mediante la torre de visión en bf16, la misma que la build de 4 bits.
- Tool calling y function calling, orientado al agente Hermes.
- Razonamiento multi-paso y uso como agente, según las etiquetas agent y harness-adapter.
- Decodificación especulativa mediante la cabeza MTP incluida en 4 bits.
- Capacidades multilingües: no disponibles de forma explícita; las pruebas del harness incluyeron pasajes en varios idiomas.

## Casos de uso

- Asistente de programación local en Mac: el modelo puede generar y revisar código con tool calling en un flujo de agente, ejecutándose íntegramente en un Mac de 16 GB sin enviar código a la nube.
- Agente autónomo con herramientas: gracias a las etiquetas agent y harness-adapter y al soporte de tool calling, puede encadenar llamadas a funciones en tareas multi-paso (búsqueda, edición de archivos, ejecución de comandos) en local.
- Análisis de documentos e imágenes en local: la torre de visión en bf16 permite describir o extraer información de capturas, diagramas y fotos junto con texto, con 262K tokens de contexto para documentos largos.
- Atención al cliente o chat multi-turno: la ventana de 262K tokens permite mantener conversaciones largas con historial extenso, aunque en 16 GB el autor recomienda prompts de unos pocos miles de tokens.
- Resolución de problemas matemáticos y razonamiento estructurado: el modo de pensamiento (etiquetas think) permite activar razonamiento extendido para problemas de varios pasos, con 44/50 en GSM8K-50 en modo sin pensamiento.
- Prototipado e investigación en Apple Silicon: sirve para evaluar cuantización mixta y decodificación especulativa con MTP en mlx-lm y mlx-vlm antes de decidir una build de mayor precisión (3, 4, 6 u 8 bits).
- Integración en LM Studio: al ser formato MLX estándar, puede cargarse directamente en LM Studio para uso interactivo en escritorio.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (harness propio, no benchmarks oficiales del modelo base):

| Prueba | Resultado |
|---|---|
| GSM8K-50, thinking off | 44/50 |
| Tool call y coding | 3/3 (pass) |
| Thinking | 2/2 (pass) |
| Entrada de imagen | misma torre de visión que la build de 4 bits (verificada allí) |

Comparación de la cuantización a igual tamaño:

| Configuración | Acuerdo top-1 con bf16 | Error (KL) |
|---|---|---|
| 2,5 bits estándar (mismos bits en cada capa) | 75,9 % | 0,3877 |
| LayerFit 2,5 bits | 83,3 % | 0,1846 (52 % menor) |

No se han publicado resultados de benchmarks oficiales (MMLU, HumanEval, etc.) del modelo base en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 11,5 GB en disco; el autor lo sitúa como build "stretch" para Macs de 16 GB, con la recomendación de cerrar otras aplicaciones y limitar los prompts a unos pocos miles de tokens.
- Para 16 GB, el autor sugiere `sudo sysctl iogpu.wired_limit_mb=12800` para permitir que la GPU use más memoria (efecto hasta reiniciar).
- GPU recomendadas: Apple Silicon exclusivamente (formato MLX); no está pensado para GPU NVIDIA.
- Otras builds del mismo modelo según memoria: 2 bits (9,1 GB, solo texto) para 16 GB; 3 bits (13,1 GB) para 24 GB; 4 bits (16,5 GB) para 32 GB; 6 y 8 bits para 48 GB o más.
- Despliegue: mlx-lm (texto), mlx-vlm (texto e imagen), LM Studio. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que no cargan pesos MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (LayerFit MLX 2.5-bit) | 27B | 262K | 2,5 bits mixto, 11,5 GB | Apache-2.0 | MLX / Apple Silicon |
| Mismo modelo, LayerFit MLX 3-bit | 27B | 262K | 3 bits, 13,1 GB | Apache-2.0 | MLX / Apple Silicon |
| Mismo modelo, MLX 6-bit | 27B | 262K | 6 bits | Apache-2.0 | MLX / Apple Silicon |
| harness-hub/Qwen3.8-27B-hermes-adapted (bf16) | 27B | 262K | bf16 | Apache-2.0 | Pesos completos |

No se dispone de datos de otros modelos de la misma categoría (27B con visión y contexto largo en formato MLX) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2,5 bits implica pérdida de calidad frente a bf16: el acuerdo top-1 con bf16 es del 83,3 %, no del 100 %; no es adecuada para tareas que exijan máxima fidelidad.
- En Macs de 16 GB es una build "stretch": requiere cerrar aplicaciones, limitar la longitud del prompt y ajustar el límite de memoria cableada de la GPU; con prompts largos o contexto de 262K puede haber presión de memoria.
- Solo funciona en Apple Silicon con MLX; no hay soporte para GPU NVIDIA ni para motores como vLLM o llama.cpp.
- El recuento de parámetros (27B) no está verificado y procede del nombre del modelo; no debe usarse para inferir tamaño de pesos ni VRAM.
- El modelo base es una adaptación de terceros (harness-hub) de Qwen3.8-27B; el autor de esta build no está afiliado a Alibaba Cloud, al equipo Qwen ni a harness-hub.
- Los resultados de benchmarks son del harness propio del autor (GSM8K-50, pruebas de tool call, código y thinking), no evaluaciones oficiales; pueden no ser comparables con otras publicaciones.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada; deben asumirse los del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero deben revisarse LICENSE y NOTICE del repositorio y las condiciones del modelo base.
- Idiomas soportados no documentados de forma explícita; el rendimiento fuera del inglés no está garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-2.5bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-hermes-adapted
- Build 2-bit: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-2bit
- Build 3-bit: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-3bit
- Build 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-4bit
- Build 6-bit: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-8bit
- Colección LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Web del autor: https://netprojects.com
