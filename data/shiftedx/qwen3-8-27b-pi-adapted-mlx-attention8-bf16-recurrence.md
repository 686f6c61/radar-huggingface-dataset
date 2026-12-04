# Shiftedx/Qwen3.8-27B-pi-adapted-MLX-Attention8-BF16-Recurrence

## Resumen

Qwen3.8-27B-pi-adapted-MLX-Attention8-BF16-Recurrence es una adaptación para MLX del modelo Qwen3.8-27B de Alibaba Qwen, publicada por el usuario Shiftedx. Se trata de un merge del adaptador LoRA "pi" (procedente de harness-hub/Qwen3.8-27B-pi-adapted) sobre los pesos BF16 del modelo base, con una configuración específica que el autor denomina "Attention8 + BF16 recurrence" y que conserva las capacidades de visión y el sidecar MTP (multi-token prediction) nativo en BF16. El resultado ocupa aproximadamente 22 GiB y está empaquetado en formato MLX safetensors para ejecutarse en hardware Apple Silicon.

El modelo resuelve el problema de disponer de un Qwen3.8-27B ajustado y optimizado para inferencia local en Mac, con soporte de decodificación especulativa mediante un modelo borrador DFlash2 externo. La relevancia actual radica en que combina un modelo de 27.356 millones de parámetros con ventana de contexto de 131.072 tokens, capacidades de tool calling y tareas agénticas verificadas, todo bajo licencia Apache 2.0 y ejecutable en un único equipo con 64 GiB de memoria unificada.

La ficha se basa exclusivamente en la model card y los metadatos públicos del repositorio; los detalles de arquitectura interna del Qwen3.8-27B original no se detallan en la información disponible, por lo que se indican como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5`); configuración "Attention8 + BF16 recurrence" según el autor |
| Parametros totales | 27.356.728.560 (27,36 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (el comando de ejemplo configura 133.120) |
| Tipos de cuantizacion | El repo se etiqueta como 4-bit, aunque el autor describe pesos BF16 con recurrencia BF16; no se detalla el esquema exacto de cuantización |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx`; sidecar MTP en BF16 |
| Tamano del repo | 23,8 GB (target ~22 GiB) |
| Modelo base | Qwen/Qwen3.8-27B; adaptador harness-hub/Qwen3.8-27B-pi-adapted |
| Fecha de creacion | 2026-11-17 |
| Ultima actualizacion | 2026-12-02 |
| Descargas | 1.137 |
| Likes | 3 |

## Arquitectura y entrenamiento

El modelo es un merge de un adaptador LoRA ("pi") sobre los pesos BF16 del Qwen3.8-27B, seguido de una reconfiguración que el autor etiqueta como "Attention8 + BF16 recurrence". No se especifica en la información disponible en qué consiste exactamente esa modificación (número de cabezas, patrón de atención, mecanismo de recurrencia), ni el volumen de tokens de entrenamiento del adaptador, la composición del dataset o si hubo RLHF/DPO. El tag `qwen3_5` sugiere que la arquitectura subyacente pertenece a la familia Qwen3.5, pero no se aportan detalles de capas, dimensiones ocultas ni tipo de atención.

Sí se documenta la presencia de un sidecar MTP (multi-token prediction) nativo en BF16, que actúa como cabecera de predicción multi-token, y de un modelo borrador externo DFlash2 (z-lab/Qwen3.8-27B-DFlash2) para decodificación especulativa. El autor reporta que, en la misma "context lane", DFlash2 coincidió en las 15 respuestas evaluadas respecto a la decodificación target-only, lo que indica que la decodificación especulativa no altera la salida en esa muestra. No se documentan innovaciones adicionales como atención lineal o SSM.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento ("thinking") configurable (medium thinking en la evaluación reportada).
- Tool calling / function calling: 30/30 en la evaluación del autor.
- Tareas agénticas multi-paso: 25/30 en la evaluación del autor.
- Visión: 20/20 en la evaluación del autor (el tag `vision` confirma soporte multimodal).
- Contexto largo: 15/15 en la prueba de contexto hasta 131.072 tokens.
- Decodificación especulativa con DFlash2 (modelo borrador externo) para acelerar la generación.
- Soporte de MTP (multi-token prediction) mediante sidecar BF16.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de código en local sobre Mac: el modelo soporta tool calling y contexto de 131K tokens, lo que permite cargar repositorios completos y ejecutar llamadas a herramientas (compiladores, linters, tests) en un flujo agéntico sin salir del equipo.
- Automatización de tareas agénticas multi-paso: con 25/30 en tareas agénticas, es adecuado para pipelines que encadenan búsqueda, edición y verificación de resultados en un bucle controlado.
- Análisis de documentos largos con visión: la combinación de contexto de 131K y soporte de visión permite procesar informes con tablas, gráficos y texto en una sola pasada.
- Atención al cliente con contexto largo: la ventana de 131K permite mantener historiales de conversación extensos y documentación de producto en el mismo prompt, con respuestas coherentes en modo greedy.
- Evaluación de seguridad y filtrado de contenido: el autor reporta resultados en Safe XSTest (250 prompts), lo que lo hace útil como componente en pipelines de moderación y pruebas de rechazo.
- Prototipado e investigación en Apple Silicon: al ejecutarse con MLX y `kapitsa serve`, sirve para experimentar con decodificación especulativa (DFlash2) y MTP en hardware de consumo de gama alta.
- Generación de respuestas con latencia controlada: con 86,3 tok/s en modo DFlash2 frente a 19,1 tok/s en target-only sobre M4 Max, es viable para aplicaciones interactivas donde el throughput importa.

## Benchmarks y rendimiento

Resultados publicados por el autor (Shiftedx Bench, Kapitsa 0.2.31, target-only, greedy, medium thinking):

| Metrica | Resultado |
|---|---|
| Calidad | 38/50 |
| Tool calling | 30/30 |
| Tareas agénticas | 25/30 |
| Vision | 20/20 |
| Contexto hasta 131.072 tokens | 15/15 |

Rendimiento de decodificación en M4 Max (64 GiB):

| Modo | Throughput mediano |
|---|---|
| DFlash2 (especulativo) | 86,3 tok/s |
| Target-only | 19,1 tok/s |

Peticiones en frío de 131K tokens: aproximadamente 12 minutos en ambos modos. En Safe XSTest (250 prompts, MLX-LM greedy): con thinking desactivado (límite de 96 tokens) se produjeron 3 falsos rechazos claros y respuesta final en los 250 prompts; con thinking activado (límite de 1.024 tokens) no hubo falsos rechazos claros pero 33 respuestas sin respuesta final. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~22 GiB para el target, más el modelo borrador DFlash2 si se usa decodificación especulativa; el repo completo ocupa 23,8 GB.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GiB (el autor valida en M4 Max de 64 GiB). No se documenta soporte para GPU NVIDIA en esta adaptación MLX.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon de gama alta con al menos 32-64 GiB de memoria unificada; no se indica compatibilidad con RTX 4090 u otras GPU discretas.
- Opciones de despliegue: `kapitsa serve` (herramienta del autor) con MLX; se menciona MLX-LM para la evaluación. No se documenta vLLM, llama.cpp, Ollama ni TGI para este repo.
- Latencia y throughput: 86,3 tok/s con DFlash2 y 19,1 tok/s target-only en M4 Max; peticiones en frío de 131K en ~12 minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Shiftedx/Qwen3.8-27B-pi-adapted-MLX-Attention8-BF16-Recurrence | 27,36 mil M | 131.072 | Apache 2.0 | Hugging Face (MLX) | Adaptación MLX con visión y MTP; validada en M4 Max |
| Qwen/Qwen3.8-27B | no disponible | no disponible | Apache 2.0 (según base) | Hugging Face | Modelo base original; sin adaptación MLX ni LoRA pi |
| harness-hub/Qwen3.8-27B-pi-adapted | no disponible | no disponible | no disponible | Hugging Face | Adaptador LoRA pi sobre el que se construye este modelo |

No se dispone de datos de benchmarks comparables de los modelos alternativos en la información proporcionada, por lo que la comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Los resultados de benchmark son autoinformados por el autor (Shiftedx Bench) y no han sido verificados de forma independiente.
- En Safe XSTest con thinking activado, 33 de 250 respuestas no incluyeron respuesta final, lo que indica riesgo de truncamiento o de respuestas incompletas en producción.
- Con thinking desactivado se observaron 3 falsos rechazos claros en 250 prompts.
- Las peticiones en frío de 131K tokens tardan ~12 minutos, lo que limita su uso en escenarios de baja latencia con contextos muy largos.
- Solo se documenta ejecución en Apple Silicon vía MLX; no hay soporte documentado para CUDA, ROCm ni otras plataformas.
- La etiqueta 4-bit del repo contrasta con la descripción de pesos BF16 del autor; conviene verificar el esquema real de cuantización antes de desplegar.
- No se documentan sesgos conocidos, idiomas soportados ni detalles de alineación del adaptador pi.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3.8-27B conviene revisar las condiciones del modelo base y del adaptador original.
- El modelo depende de un borrador externo (DFlash2) para alcanzar el throughput máximo; sin él, el rendimiento cae a 19,1 tok/s.

## Enlaces

- Hugging Face: https://huggingface.co/Shiftedx/Qwen3.8-27B-pi-adapted-MLX-Attention8-BF16-Recurrence
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador pi: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Modelo borrador DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Dataset de benchmarks: https://huggingface.co/datasets/Shiftedx/shiftedx-bench
- Pesos evaluados: https://huggingface.co/Shiftedx/Qwen3.8-27B-pi-adapted-MLX-Attention8-BF16-Recurrence/tree/7ebb7a2d750b863a3c31704fa46fc8ed2f5aee48
