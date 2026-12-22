# SharkQuant/Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-BF16

## Resumen

Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-BF16 es un modelo multimodal de tipo imagen-texto-a-texto publicado por SharkQuant, construido mediante un merge de tres vías sobre la arquitectura Qwen4-35B-A3B (MoE con 56,82 mil millones de parámetros totales y aproximadamente 3B activos por token). El checkpoint combina una base "Unbound v2.0" descensurada, el delta de razonamiento token-eficiente de ThinkingCap (BottleCap AI) y un adaptador de código quirúrgico procedente de Mako Pro, aplicados mediante una técnica de "dual delta-transplant" en FP32 con un único redondeo final a BF16.

El objetivo del modelo es ofrecer una base sin censura con razonamiento más compacto (alrededor de un 29% menos de tokens de salida según la model card) y capacidades de programación reforzadas, sin que los distintos deltas se solapen o se apilen doblemente. La ventana de contexto declarada es de 1M tokens nativos (1.048.576), lo que lo sitúa en la categoría de modelos de contexto largo con activación dispersa eficiente. La licencia es Apache 2.0, lo que facilita su uso comercial y su redistribución.

Su relevancia actual radica en dos aspectos: por un lado, demuestra una metodología de merge reproducible y auditable (26 de 33 shards quedan bit-exactos respecto a la base Unbound, con verificación SHA-256); por otro, al ser un checkpoint BF16 de 113,65 GB, sirve como punto de partida para generar cuantizaciones propias (GGUF, FP8, NVFP4, MLX, EXL3).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (qwen4_moe) con Gated DeltaNet, torre de visión y cabeza MTP |
| Parametros totales | 56.823.261.843 (56,82B) |
| Parametros activos | ~3B (denominación A3B) |
| Longitud de contexto | 1.048.576 tokens (1M nativos) |
| Tipos de cuantizacion | BF16 (checkpoint publicado); EXL3 6.08 / 5.08 / 4.08 bpw en repo companion; GGUF, FP8, NVFP4 y MLX mencionados como destino de conversión |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, BF16, 33 shards, repo de 113,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con aproximadamente 56,82B de parámetros totales y unos 3B activos por token. La model card menciona explícitamente proyecciones Gated DeltaNet (GDN), una torre de visión completa, una cabeza MTP (multi-token prediction) y tablas PLE de n-gramas, lo que indica una arquitectura híbrida con atención lineal/delta y componentes de predicción multi-token. El pipeline declarado es image-text-to-text, por lo que el modelo procesa imágenes y texto de entrada.

No se trata de un entrenamiento desde cero, sino de un merge de tres componentes calculado en FP32 con un único paso de redondeo a BF16:

- Base: `nokeepai/Qwen4-35B-A3B-Unbound` (v2.0), que aporta 26 de 33 shards sin modificar (verificados por SHA-256).
- Delta de razonamiento: `ThinkingCap − Stock Qwen4`, con 310 tensores editados repartidos en 7 shards reconstruidos, orientado a reducir tokens de salida (~29% menos) sin colapsar la profundidad del razonamiento.
- Delta de código: `Mako Pro − Swift`, limitado a 90 proyecciones Gated DeltaNet (`in_proj_qkv`, `in_proj_z`, `out_proj`), proveniente de una mezcla a pesos iguales de Fable 5, DeepSeek V4.1 Flash y Kimi K3 en su faceta de código.

La fórmula aplicada es `bf16(W_Unbound + (W_ThinkingCap − W_Stock) + (W_MakoPro − W_Swift))`. La auditoría de ortogonalidad reporta una similitud coseno media entre deltas de `|mean cos| ≤ 0.0010`, lo que respalda que los tres comportamientos actúan de forma independiente. No se dispone de datos sobre volumen de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en las etapas originales.

## Capacidades

- Generación de texto y razonamiento multi-paso con trazas de pensamiento más compactas (etiquetas think gestionadas por el delta ThinkingCap).
- Capacidades multimodales de entrada: procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de visión.
- Programación y edición de código reforzadas por el adaptador Mako Pro sobre proyecciones GDN.
- Razonamiento matemático y de lógica, heredado de la base Qwen4.
- Contexto largo de hasta 1M tokens, apto para documentos extensos y conversaciones multi-turno largas.
- Predicción multi-token (cabeza MTP) para acelerar la decodificación.
- Base descensurada ("Unbound"), orientada a reducir rechazos en dominios sensibles.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Capacidades de agente autónomo: no disponible explícitamente en la información proporcionada.
- Idiomas: no disponible.

## Casos de uso

- Asistente de programación en IDE: el delta de código sobre 90 proyecciones GDN mejora la generación y edición de código; con 1M de contexto puede cargar repositorios completos y mantener coherencia entre ficheros.
- Revisión de código en pipelines de CI/CD: el modelo puede analizar diffs y ficheros de configuración con contexto largo, señalando regresiones antes del merge.
- Análisis de documentación técnica extensa: gracias a la ventana de 1M tokens puede ingerir manuales, RFCs o normativas completas y responder preguntas cruzadas sin troceado agresivo.
- Atención al cliente multi-turno: la combinación de contexto largo y razonamiento compacto reduce el coste por conversación al emitir menos tokens de salida.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede extraer información de capturas, diagramas o formularios escaneados junto con texto asociado.
- Investigación y análisis sin filtros editoriales: la base Unbound permite estudiar comportamientos del modelo en dominios sensibles donde otros checkpoints aplican rechazos.
- Generación de cuantizaciones derivadas: al publicarse en BF16, es la referencia para producir GGUF, FP8, NVFP4 o MLX para despliegues con menos VRAM.
- Evaluación de técnicas de merge: la auditoría de ortogonalidad y los shards bit-exactos lo convierten en un caso de estudio reproducible para investigar delta-transplant.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente reporta métricas internas del merge: 26 de 33 shards bit-exactos, 310 tensores editados por ThinkingCap, 90 proyecciones GDN editadas por Mako Pro, similitud coseno media entre deltas `≤ 0.0010` y una reducción aproximada del 29% en tokens de salida atribuida a ThinkingCap. No hay cifras de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 114 GB solo para pesos, más overhead de KV cache y activaciones; en la práctica requiere múltiples GPU o nodos.
- GPU recomendadas para BF16: H100 80GB (2 unidades), A100 80GB (2 unidades) o H200; en una sola GPU de 80GB no cabe en BF16.
- Cuantizaciones para reducir huella: el repo companion EXL3 ofrece 6.08, 5.08 y 4.08 bpw, lo que reduce el peso a rangos aproximados de 40-45 GB, 35-40 GB y 28-32 GB respectivamente (estimación orientativa, no confirmada en la información).
- Consumer GPU: no cabe en BF16 en RTX 4090 (24 GB); con cuantización EXL3 4.08 bpw podría aproximarse a una RTX 4090 o RTX 5090, aunque el contexto de 1M exigiría offload o reducción de ventana.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama y TGI no están confirmados en la información, aunque el formato safetensors es compatible con vLLM/TGI y las cuantizaciones GGUF permitirían llama.cpp/Ollama.
- Latencia y throughput: no disponibles. La cabeza MTP y la activación de ~3B parámetros por token deberían favorecer el throughput frente a modelos densos de tamaño comparable, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-BF16 | 56,82B totales / ~3B activos | 1M | Apache 2.0 | Merge de tres vías, BF16, multimodal |
| nokeepai/Qwen4-35B-A3B-Unbound | ~56,8B / ~3B activos | 1M (heredado) | no disponible | Base descensurada sin los deltas de razonamiento ni código |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B | ~56,8B / ~3B activos | 1M (heredado) | no disponible | Aporta el delta de razonamiento token-eficiente |
| SharkQuant/Mako-Pro-Qwen4-35B-A3B-BF16 | ~56,8B / ~3B activos | 1M (heredado) | no disponible | Aporta el adaptador de código sobre Swift |

Las tres alternativas comparten la misma arquitectura base Qwen4-35B-A3B, por lo que la diferencia principal es qué deltas incorporan. No se dispone de benchmarks comparativos publicados que permitan ordenarlas por rendimiento.

## Limitaciones y advertencias

- Al ser un merge de deltas, el comportamiento final depende de la calidad de cada componente; no hay evaluación independiente publicada que valide la combinación.
- La base "Unbound" está descensurada, lo que incrementa el riesgo de generar contenido sensible o inapropiado en producción sin filtros adicionales.
- Riesgo de alucinación estándar en modelos de lenguaje; el contexto de 1M no elimina este problema y puede amplificar errores en documentos muy largos.
- La reducción del 29% en tokens de salida es una métrica reportada por el autor; no se ha verificado de forma independiente y podría afectar a la profundidad del razonamiento en tareas complejas.
- Idiomas soportados no disponibles: no se puede asumir un rendimiento multilingüe homogéneo, especialmente en castellano.
- La licencia Apache 2.0 permite uso comercial, pero las licencias de los modelos base (Unbound, ThinkingCap, Swift) no están detalladas en la información; conviene verificarlas antes de un despliegue comercial.
- El checkpoint BF16 de 113,7 GB exige hardware de gama alta; el despliegue en consumer GPU depende de cuantizaciones derivadas no incluidas en este repo.
- No hay confirmación explícita de soporte de tool calling ni de modos de agente, pese a que la arquitectura base podría soportarlos.
- El pipeline image-text-to-text implica que el modelo espera entradas multimodales; el uso solo de texto debe validarse en la práctica.

## Enlaces

- Hugging Face: https://huggingface.co/SharkQuant/Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-BF16
- Cuantizaciones EXL3 companion: https://huggingface.co/SharkQuant/Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-EXL3
- Base Unbound: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Base ThinkingCap: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Base Mako Pro: https://huggingface.co/SharkQuant/Mako-Pro-Qwen4-35B-A3B-BF16
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
