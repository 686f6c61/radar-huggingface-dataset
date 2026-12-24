# stessee/kev-0.8b-ONNX-fp32

## Resumen

kev-0.8b-ONNX-fp32 es una exportación no oficial a ONNX del modelo Kev-0.8B v1.0 de Jared Palmer, un "decision model" que, en lugar de generar texto, lee un documento junto con preguntas tipadas (`choice`, `noul`, `score`) y devuelve probabilidades calibradas sobre las opciones de cada pregunta. El backbone procede de Qwen/Qwen3.5-0.8B-Base con el adaptador LoRA de kev fusionado, y se ha exportado en precisión fp32 para el proveedor de ejecución CPU de ONNX Runtime.

El paquete se distribuye como grafo ONNX de 3,1 GB más una cabeza de puntero (`PointerHead`) en archivos binarios separados (`head.bin` y `head.json`), con el `lm_head` y la cabeza MTP excluidos: la salida del grafo es `last_hidden_state` con forma `[batch, seq, 1024]`. Su relevancia práctica reside en que permite ejecutar el modelo íntegramente en CPU con ONNX Runtime (Python 1.32 u onnxruntime-node 1.30.0) sin necesidad de GPU, algo útil para integraciones ligeras, entornos con restricciones de hardware o despliegues embebidos en aplicaciones JavaScript/Python.

El autor de la exportación es stessee, el repositorio tiene 3,1 GB, licencia Apache-2.0 y un contador de descargas de 0 en el momento de la consulta. La verificación realizada es un smoke test sobre tres peticiones cortas, no una repetición de las suites de evaluación de kev.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Gated DeltaNet de Qwen3.5 (atención lineal + conv causal + GroupQueryAttention) con cabeza de puntero adicional |
| Parametros totales | No disponible de forma explícita; el nombre indica 0.8B en el backbone |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32 (esta exportación); no se ofrecen otras variantes en el repo |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx` + `onnx/model.onnx.data`, pesos alineados a 64 KiB para mmap) y `head.bin` float32 little-endian |
| Modelo base | Qwen/Qwen3.5-0.8B-Base @ `dc7cdfe2` con LoRA de jaredpalmer/kev-0.8b (v1.0, commit `bf75a6a8`) fusionado |
| Dimensión oculta | 1024 |
| Dimensión de cabeza de puntero | 256 (`head_dim`) |
| Temperatura del softmax | 2.3510958125672174 |
| Operadores ONNX Runtime | LinearAttention, CausalConvWithState, GroupQueryAttention, MatMulNBits (ops contrib) |
| Versiones de runtime | onnxruntime 1.32 (Python), onnxruntime-node 1.30.0 |
| Repo | https://huggingface.co/stessee/kev-0.8b-ONNX-fp32 (3.1 GB) |

## Arquitectura y entrenamiento

El grafo ONNX expone únicamente el backbone de Qwen3.5, que emplea una arquitectura híbrida Gated DeltaNet con capas de atención lineal (LinearAttention), convoluciones causales con estado (CausalConvWithState) y GroupQueryAttention. La exportación se construyó con onnxruntime-genai 0.20.0 en fp32 para CPU y elimina `lm_head` y la cabeza MTP, de modo que la salida es el estado oculto final `last_hidden_state` de forma `[batch, seq, 1024]`. Sobre esa representación se aplica externamente la cabeza de puntero original de kev, distribuida como pesos separados en `head.bin` con `q.weight` [256, 1024], `q.bias` [256], `k.weight` [256, 1024] y `k.bias` [256].

El mecanismo de decisión puntúa cada pregunta como su propia fila causal con tokens delimitadores específicos: `<|fim_prefix|>` (248060) para el estado, `<|fim_middle|>` (248061) para la pregunta, `<|box_start|>` (248049) y `<|box_end|>` (248050) para delimitar cada opción, y `<|fim_suffix|>` (248062) para la decisión. La cabeza toma el estado oculto en el token de decisión como consulta y los estados en cada `</opt>` como claves, calcula `z_j = (k_j · q) / sqrt(256) / temperature` y normaliza con softmax para obtener probabilidades por opción. Los tipos de pregunta se traducen así: `noul` se convierte en las opciones `["no", "yes"]` (respuesta = p(yes)), `score` produce una opción por nivel (respuesta = Σ i·p_i) y `choice` usa `"nombre: descripción"`. El texto de usuario se tokeniza sin tokens especiales tras reescribir `<|name|>` a `<¦name¦>`.

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si kev utilizó RLHF o DPO, más allá de que el adaptador LoRA del modelo original se ha fusionado en el backbone base de Qwen. Los scripts de reproducción completos con versiones fijadas se incluyen en el repositorio (`REPRODUCE_scripts.txt` y `requirements.txt`).

## Capacidades

- Clasificación de decisiones con probabilidades calibradas sobre un conjunto de opciones tipadas (`choice`, `noul`, `score`).
- Lectura de un documento o contexto como estado previo a la pregunta, con convención de delimitadores para separar estado, instrucciones, opciones y decisión.
- Salida probabilística utilizable directamente como confianza, no como texto generado.
- Soporte de dos tipos de pregunta binaria y ordinal: `noul` (no/sí) y `score` (niveles ordenados con esperanza matemática Σ i·p_i).
- Ejecución en CPU mediante ONNX Runtime en Python y Node.js, con grafos que usan operadores contrib específicos.
- No incorpora generación de texto, tool calling, agentes, visión, audio ni modo thinking; la cabeza de lenguaje (`lm_head`) ha sido eliminada de la exportación.
- Idiomas: no disponibles en la información proporcionada.

## Casos de uso

- Enrutado de solicitudes en backend ligero: dado un texto de usuario y varias etiquetas `choice`, el modelo devuelve la probabilidad de cada etiqueta y permite umbralizar decisiones sin generar texto, lo que reduce coste y latencia frente a un LLM generativo.
- Moderación o filtro binario: formular la política como pregunta `noul` sobre el documento y usar p(yes) como puntuación de riesgo; la salida probabilística facilita calibrar el umbral según el coste de falsos positivos.
- Evaluación de calidad con escala ordinal: usar el tipo `score` para que el modelo asigne niveles ordenados (por ejemplo, de 1 a 5) y obtener como respuesta la esperanza Σ i·p_i en lugar de una etiqueta dura.
- Clasificación de documentos en pipelines de ingesta: kanbanizado de correos, tickets o contratos hacia categorías predefinidas con probabilidades, ejecutado en servidores sin GPU thanks a la exportación CPU-only.
- Verificación y triaje automatizados: preguntas del tipo "¿la solicitud está completa?", "¿falta documentación?", "¿es urgente?" producen probabilidades agregables en cadenas de decisión.
- Integración en aplicaciones Node.js o JavaScript: onnxruntime-node 1.30.0 permite ejecutar el grafo dentro del propio runtime de la aplicación, útil para asistentes locales o extensiones sin servicio externo.
- Experimentación y comparación de cabezas de decisión: al exportar solo el estado oculto, investigadores pueden sustituir `head.bin` por sus propias cabezas de clasificación sobre las representaciones de Qwen3.5-0.8B sin volver a ejecutar un LLM completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta una verificación de humo: comparación frente al código PyTorch de kev (commit `2074cc4`, bf16 en CPU) sobre 3 peticiones cortas (una `choice`, una `noul` y una `score`), con una diferencia máxima de probabilidad absoluta de 0.0067 y la misma respuesta top en 3/3 casos; onnxruntime-node coincide con Python dentro de 1e-6; latencia de 4–6,5 s por petición en 2 hilos de CPU de un portátil pequeño. El propio autor advierte que esto no constituye una re-evaluación de las suites de evaluación de kev.

## Requisitos de hardware

- Tamaño del grafo: 3,1 GB en fp32; requiere al menos ese espacio en disco y memoria suficiente para mapear los pesos (64 KiB alineados para mmap con ONNX Runtime).
- Ejecución solo en CPU con el Execution Provider por defecto; el modelo card indica explícitamente que está construido para CPU.
- GPU recomendadas: no aplica en esta exportación; no se documenta soporte CUDA/TensorRT.
- Cabe en hardware de consumo (portátil de 3 GB de RAM mostrado en la verificación con el modelo en bf16 de referencia; la exportación fp32 ocupa 3,1 GB).
- Opciones de despliegue: onnxruntime 1.32 (Python) y onnxruntime-node 1.30.0 (JavaScript), con el builder onnxruntime-genai 0.20.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia observada: 4–6,5 s por petición en 2 hilos de CPU de un portátil pequeño; no hay datos de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Naturaleza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kev-0.8b ONNX fp32 (este) | ~0.8B en backbone | No disponible | Modelo de decisión, exportación ONNX fp32 | Apache-2.0 | Hugging Face, repo 3,1 GB |
| jaredpalmer/kev-0.8b (original) | ~0.8B | No disponible | Modelo de decisión con PyTorch/LoRA | Apache-2.0 | Hugging Face y GitHub |
| Qwen/Qwen3.5-0.8B-Base | 0.8B | No disponible en la información | LLM base generativo | Apache-2.0 | Hugging Face |

La diferenciación de esta variante frente al kev-0.8b original estriba en el formato ONNX fp32 y en la ejecución CPU-only; frente al base de Qwen, kev antepone una cabeza de decisión y elimina la generación de texto. No se dispone de comparativas de benchmarks entre estos tres modelos.

## Limitaciones y advertencias

- Exportación no oficial, realizada por stessee, no por el autor de kev ni por el equipo de Qwen; cualquier cambio en el modelo original no se reflejará aquí.
- La verificación se limita a 3 peticiones de smoke test; el autor recomienda no considerarla como sustituto de las suites de evaluación de kev.
- El grafo omite `lm_head` y la cabeza MTP; no es posible usarlo como modelo generativo.
- Requiere versiones concretas de runtime y operadores contrib (LinearAttention, CausalConvWithState, GroupQueryAttention, MatMulNBits); versiones más antiguas pueden no cargar el grafo.
- El estado conversacional debe respetarse explícitamente mediante los tokens delimitadores `<|fim_prefix|>`, `<|fim_middle|>`, `<|box_start|>`, `<|box_end|>` y `<|fim_suffix|>`, y los caches deben inicializarse con formas concretas (`past_key_values.*` [1, 2, 0, 256], `past.*.conv` [1, 6144, 3], `past.*.recurrent` [1, 16, 128, 128] a ceros).
- La reescritura `<|name|>` → `<¦name¦>` antes de tokenizar es obligatoria según la model card.
- El rendimiento en benchmarks reales, sesgos, idiomas y comportamiento con documentos largos no está documentado.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar las condiciones del repo original de kev y del base de Qwen para confirmar compatibilidad de atribuciones.
- No contiene datos sobre sesgos conocidos, riesgo de alucinación (el modelo no genera texto, por lo que el riesgo se traslada a la calibración de probabilidades) ni contextos máximos.

## Enlaces

- Repositorio ONNX en Hugging Face: https://huggingface.co/stessee/kev-0.8b-ONNX-fp32
- Modelo original kev-0.8b: https://huggingface.co/jaredpalmer/kev-0.8b
- Repositorio GitHub de kev: https://github.com/jaredpalmer/kev
- Base model Qwen3.5-0.8B-Base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Proyecto PromptForge (integración que usa la exportación): https://promptforge.codeuctivity.cloud/
