# TensorFold/Qwen4-35B-A3B-TFQ-Compact

## Resumen

Qwen4-35B-A3B-TFQ-Compact (identificador `TFQ-2.50`) es una cuantización del modelo multimodal Qwen4-35B-A3B desarrollada por TensorFold mediante su formato propietario TFQ (TensorFold Quantization), en su variante TFP6 v6. El modelo base, de arquitectura MoE con 40 capas decoder (30 Gated DeltaNet y 10 de atención GQA completa con indexadores dispersos), 256 expertos enrutados con top-8 más un experto compartido con compuerta, y una torre de visión de 27 capas, se comprime desde 113,6 GB en BF16 hasta 36 GB en el repositorio, reduciendo el peso de texto activo en GPU a 13,22 GB.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamaño y capacidades multimodales en hardware de consumo: la variante Compact está diseñada para caber en GPUs de 16 GB o en Macs de 36-48 GB, manteniendo el 87,36% de coincidencia Top-1 frente al modelo BF16 de referencia en la ventana de 64×4K según las métricas KL publicadas por el autor. Es, por tanto, una opción orientada a despliegue local con restricciones severas de VRAM, a costa de una degradación medible en la fidelidad de la distribución de salida.

El checkpoint conserva el pipeline `image-text-to-text`, incluye el drafter MTP nativo (1,68 GB) y la torre de visión (0,60 GB), y se distribuye bajo licencia Apache-2.0. La tabla de parámetros reales reportada por safetensors indica 24.485.178.003 parámetros, cifra que no coincide con la denominación comercial "35B" del modelo base, por lo que debe tratarse como dato a verificar contra la model card original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas decoder (30 Gated DeltaNet + 10 GQA completa con indexadores dispersos), 256 expertos enrutados top-8 + 1 experto compartido con compuerta, Hyper-Connections de 4 flujos, tabla PLE n-gram en capa 1, torre de visión de 27 capas, drafter MTP nativo |
| Parametros totales | 24.485.178.003 según safetensors (denominación comercial del base: 35B-A3B) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ TFP6 v6 (int8 con signo nativo, zero-LUT, FLAG_A8_HADAMARD) a 2,50 bpw para MoE; FP8 E4M3 para PLE; Q8_g64 affine para pesos no-MoE; routers, norms y GDN in_proj_a/b en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (TFQ TFP6 v6, 40 shards verificados XXH64) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina capas Gated DeltaNet (una variante de atención lineal con estado recurrente) con capas de atención GQA completa equipadas con indexadores dispersos, distribuidas en 40 capas decoder. La capa MoE utiliza 256 expertos enrutados con activación top-8 y un experto compartido adicional con compuerta, lo que resulta en aproximadamente 3B parámetros activos por token. Se añaden Hyper-Connections de 4 flujos, una tabla PLE (n-gram) en la primera capa, una torre de visión de 27 capas para entrada image-text-to-text y un drafter MTP nativo para decodificación especulativa.

El proceso de cuantización TFQ 2.50 aplica una asignación de bits water-filled basada en SwiGLU-Jacobian MCKP sobre los expertos MoE (10,33 GB), mantiene el PLE en FP8 E4M3 con la escala oficial de Qwen (20,48 GB, alojado en host RAM o NVMe sin ocupar VRAM discreta) y cuantiza los pesos densos, de atención y de vocabulario a Q8_g64 affine (2,89 GB). Los routers, las norms y las proyecciones GDN in_proj_a/b permanecen en BF16. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento y matemáticas (heredadas del modelo base, sin datos específicos publicados).
- Generación de código, con etiqueta `coding` en el repositorio.
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`, torre de visión de 27 capas).
- Decodificación especulativa mediante drafter MTP nativo incluido en el repositorio.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en GPU de 16 GB: la variante Compact está dimensionada para caber en 13,22 GB de VRAM de texto, por lo que puede ejecutarse en tarjetas consumer de 16 GB como la RTX 4060 Ti 16 GB o la RTX 5070, manteniendo el PLE en RAM del sistema.
- Asistente de código en estación de trabajo: la etiqueta `coding` y la ventana de contexto del modelo base permiten integrarlo en editores o pipelines de CI/CD para autocompletado y revisión, siempre que se acepte la pérdida de fidelidad del 12,6% en Top-1 respecto a BF16.
- Procesamiento de documentos con imagen: al conservar la torre de visión, puede emplearse para extracción de información de capturas, formularios o diagramas en entornos con recursos limitados.
- Prototipado e investigación en Mac Apple Silicon: con 36-48 GB de memoria unificada, el modelo completo (texto + PLE + visión + MTP) cabe en un Mac Studio o MacBook Pro de gama alta, permitiendo experimentación sin GPU dedicada.
- Generación aumentada por recuperación (RAG) en local: la arquitectura MoE con 3B activos ofrece un coste de inferencia por token bajo, adecuado para servir consultas sobre corpus privados en hardware de consumo.
- Evaluación comparativa de técnicas de cuantización: el repositorio publica métricas KL frente a BF16 y frente a la familia EXLR8, lo que lo convierte en un punto de referencia para estudiar el impacto de la cuantización extrema en modelos MoE multimodales.
- Despliegue en entornos con presupuesto de VRAM estricto: cuando no es posible alojar la variante TFQ 3.00 (15,23 GB), la 2.50 es la opción de mayor calidad que cabe en 16 GB según la tabla del autor.

## Benchmarks y rendimiento

Los datos publicados por el autor son métricas de divergencia KL frente al modelo BF16 de referencia, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). Se reproducen a continuación:

| Metrica | TFQ 2.50 (este modelo) | TFQ 3.00 | TFQ 4.05 | EXLR8 bit250 | EXLR8 K3 |
|---|---|---|---|---|---|
| VRAM texto GPU | 13,22 GB | 15,23 GB | 19,46 GB | 15,80 GB | 17,81 GB |
| Texto + PLE | 33,70 GB | 35,71 GB | 39,94 GB | 36,28 GB | 38,29 GB |
| KL WT2 64×4K (Top-1) | 0,109758 (87,36%) | 0,067833 (89,98%) | 0,035108 (92,53%) | no disponible | no disponible |
| KL WT2 16×2K (Top-1) | 0,130206 (86,54%) | 0,082105 (89,15%) | 0,043808 (91,76%) | 0,1522 (84,74%) | 0,0887 (88,61%) |
| KL 40×4K 5 dominios (Top-1) | 0,067948 (91,40%) | 0,042614 (93,08%) | 0,022252 (94,78%) | no disponible | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM de texto en GPU: 13,22 GB (10,33 GB MoE TFP6 v6 + 2,89 GB Q8_g64 denso/atención/vocabulario).
- VRAM total con PLE en host: 33,70 GB, de los cuales 20,48 GB de PLE pueden residir en RAM del sistema o NVMe.
- Repositorio completo (incluye MTP y visión): 35,98 GB.
- GPU recomendadas: cualquier GPU con 16 GB o más de VRAM; el autor indica compatibilidad con CUDA y Apple Silicon.
- Cabe en GPU consumer de 16 GB (por ejemplo RTX 4060 Ti 16 GB, RTX 5070, RTX 4080) y en Mac con 36-48 GB de memoria unificada.
- Opciones de despliegue: el autor referencia el repositorio TensorFold (github.com/ashhart/TensorFold) y TFQ (github.com/ashhart/TFQ); no se especifica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM texto | KL WT2 16×2K (Top-1) | Licencia |
|---|---|---|---|---|---|
| TensorFold/Qwen4-35B-A3B-TFQ-2.50 | 24,49B totales / 3B activos | no disponible | 13,22 GB | 0,130206 (86,54%) | Apache-2.0 |
| TensorFold/Qwen4-35B-A3B-TFQ-3.00 | 24,49B totales / 3B activos | no disponible | 15,23 GB | 0,082105 (89,15%) | Apache-2.0 |
| TensorFold/Qwen4-35B-A3B-TFQ-4.05 | 24,49B totales / 3B activos | no disponible | 19,46 GB | 0,043808 (91,76%) | Apache-2.0 |
| EXLR8 bit250 (publicado) | no disponible | no disponible | 15,80 GB | 0,1522 (84,74%) | no disponible |
| EXLR8 K3 (publicado) | no disponible | no disponible | 17,81 GB | 0,0887 (88,61%) | no disponible |

La comparativa se limita a la familia TFQ del mismo autor y a las referencias EXLR8 citadas en la model card, ya que no se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2,50 bpw introduce una degradación medible: la coincidencia Top-1 frente a BF16 cae al 86,54% en la ventana WT2 16×2K, con un KL de 0,130206, el peor de la familia TFQ salvo la variante 2.00.
- El PLE (20,48 GB) requiere RAM del sistema o NVMe, lo que añade latencia de acceso y dependencia del ancho de banda de host; no es un modelo puramente residente en VRAM.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones específicas para esta cuantización; los sesgos del modelo base no están documentados en la información disponible.
- Idiomas soportados no declarados: no es posible confirmar cobertura multilingüe más allá de lo que herede del base.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse que el modelo base Qwen4-35B-A3B mantenga la misma licencia y no imponga restricciones adicionales.
- El formato TFQ TFP6 v6 es propietario del autor; la interoperabilidad con runtimes estándar (llama.cpp, vLLM, TGI) no está confirmada, lo que puede limitar el despliegue en producción.
- La discrepancia entre el nombre comercial "35B" y los 24,49B parámetros reportados por safetensors debe resolverse antes de dimensionar infraestructura.
- El repositorio tiene 86 descargas y 1 like, con muy poca validación comunitaria; las métricas provienen únicamente del autor.

## Enlaces

- Hugging Face: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Compact
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante TFQ 4.60: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-4.60
- Variante TFQ 4.05: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-4.05
- Variante TFQ 3.55: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-3.55
- Variante TFQ 3.00: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-3.00
- Variante TFQ 2.00: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-2.00
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Qwen: https://qwenlm.github.io/
