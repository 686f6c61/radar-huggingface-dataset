# TensorFold/Qwen4-35B-A3B-TFQ-4.60

## Resumen

Qwen4-35B-A3B-TFQ-4.60 es una cuantización del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por TensorFold mediante su codec propio TFQ (TFP6 v6). El checkpoint reduce el peso original en BF16 (113,6 GB) hasta unos 18,78 GB para los pesos MoE, manteniendo el texto activo en GPU en 21,68 GB, lo que permite ejecutar un modelo de 256 expertos enrutados (top-8) y torre de visión en GPUs de 24 GB o en Macs de 32-64 GB de memoria unificada.

El modelo base combina 40 capas de decoder con una arquitectura híbrida: 30 capas Gated DeltaNet y 10 capas de atención GQA completa con indexadores dispersos, además de 4-stream Hyper-Connections, una tabla PLE de n-gramas en la capa 1, torre de visión y un drafter MTP nativo. La cuantización TFQ 4.60 emplea 4,60 bpw con relleno water-filled SwiGLU-Jacobian MCKP para los expertos MoE, FP8 para la PLE y Q8_g64 affine para los pesos densos no-MoE.

La relevancia de esta ficha es doble: por un lado documenta una técnica de cuantización (TFQ/TFP6) que compite directamente con EXLR8 en la relación calidad/VRAM; por otro, permite evaluar si un modelo MoE multimodal de esta escala puede desplegarse en hardware de consumo con pérdida de calidad controlada, medida en KL frente al BF16 de referencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 30 capas Gated DeltaNet + 10 capas GQA completa con indexadores dispersos, 4-stream Hyper-Connections, torre de visión, drafter MTP |
| Parámetros totales | 24.485.178.003 (según safetensors); el nombre comercial indica 35B, discrepancia no aclarada en la información disponible |
| Parámetros activos | top-8 de 256 expertos enrutados + 1 experto compartido con compuerta (no se especifica el número exacto de parámetros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | TFQ TFP6 v6 (int8 nativo con FLAG_A8_HADAMARD, zero-LUT), FP8 E4M3 para PLE, Q8_g64 affine para no-MoE; variantes de la familia en 4.60, 4.05, 3.55, 3.00, 2.50 y 2.00 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 111,8 GB, 40 shards verificados con XXH64) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer híbrido con 40 capas de decoder: 30 capas Gated DeltaNet (atención lineal con estado recurrente) y 10 capas de atención GQA completa con indexadores dispersos. Incorpora 256 expertos enrutados con top-8 más un experto compartido con compuerta, 4-stream Hyper-Connections, una tabla PLE de n-gramas en la capa 1, una torre de visión de 27 capas y un drafter MTP nativo para decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La cuantización TFQ 4.60 aplica un esquema de relleno water-filled SwiGLU-Jacobian MCKP sobre los expertos MoE a 4,60 bpw (18,78 GB), FP8 E4M3 con escala oficial de Qwen (0x3BA8) para la PLE (20,48 GB, alojada en host o NVMe) y Q8_g64 affine para los pesos densos, de atención y de vocabulario (2,89 GB). Los routers, las normas y las proyecciones GDN in_proj_a/b se mantienen en BF16. El codec TFP6 v6 es un trellis int8 nativo con zero-LUT y puro ALU, con soporte de FLAG_A8_HADAMARD, y cubre diez tasas de bpw entre 3,5 y 6,0.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de visión de 27 capas.
- Generación de código, etiquetado como "coding" en los tags del repositorio.
- Soporte de decodificación especulativa mediante el drafter MTP nativo incluido en el repo.
- Capacidad de agentes y razonamiento multi-paso: no confirmada explícitamente en la información disponible.
- Tool calling / function calling: no confirmado en la información disponible.
- Capacidades multilingües: no disponible.
- Modo thinking explícito: no disponible.

## Casos de uso

- Despliegue local de un MoE multimodal en GPU de 24 GB: el checkpoint ocupa 21,68 GB de VRAM de texto, por lo que una RTX 3090 o 4090 puede ejecutar el modelo con la PLE en RAM de host, útil para prototipado sin clúster.
- Asistente de documentación técnica con imágenes: la torre de visión y el contexto conversacional permiten procesar capturas, diagramas o tablas junto con texto en un único flujo image-text-to-text.
- Generación de código en estación de trabajo: el etiquetado "coding" y el soporte de decodificación especulativa con MTP reducen la latencia en autocompletado y revisión de parches en local.
- Evaluación de cuantizaciones en investigación: la familia TFQ ofrece seis puntos de bpw con KL medido frente a BF16, lo que permite estudiar la curva calidad/VRAM en un mismo modelo sin cambiar de arquitectura.
- Servicio de chat multiusuario en Mac Studio de 64 GB: con la PLE en memoria unificada y el resto en GPU, se puede servir un modelo de 256 expertos en hardware Apple Silicon.
- Procesamiento por lotes de imagen y texto en pipelines de anotación: la combinación de visión y lenguaje permite clasificar y describir imágenes con un solo modelo, reduciendo la necesidad de dos modelos separados.
- Despliegue en entornos con presupuesto de VRAM ajustado: las variantes 3.00, 2.50 y 2.00 bpw (11,21-15,23 GB) permiten ejecutar el modelo en GPUs de 12-16 GB, a costa de mayor KL.

## Benchmarks y rendimiento

Los datos publicados son métricas de divergencia KL frente al BF16 de referencia (vocabulario 248.320, comparación FP64 vs BF16 gold), no benchmarks de tareas estándar como MMLU o HumanEval.

| Checkpoint | VRAM texto GPU | Texto + PLE | WT2 64×4K KL (Top-1 / Top-5) | WT2 16×2K KL (Top-1) | 40×4K 5-dominios KL (Top-1) |
|---|---:|---:|---:|---:|---:|
| TFQ 4.60 (este) | 21,68 GB | 42,16 GB | 0,028773 (93,18% / 99,876%) | 0,037067 (92,43%) | 0,018488 (95,26%) |
| TFQ 4.05 | 19,46 GB | 39,94 GB | 0,035108 (92,53% / 99,835%) | 0,043808 (91,76%) | 0,022252 (94,78%) |
| TFQ 3.55 | 17,45 GB | 37,93 GB | 0,045190 (91,70% / 99,736%) | 0,054813 (90,99%) | 0,028201 (94,29%) |
| EXLR8 K4 (4,00 bpw) | 21,84 GB | 42,32 / 62,80 GB | 0,034835 (92,56% / 99,82%) | 0,0430 (92,15%) | no disponible |
| EXLR8 K3 (3,00 bpw) | 17,81 GB | 38,29 / 58,77 GB | no disponible | 0,0887 (88,61%) | no disponible |
| EXLR8 bit250 (2,50 bpw) | 15,80 GB | 36,28 / 56,76 GB | no disponible | 0,1522 (84,74%) | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM de texto en GPU: 21,68 GB para TFQ 4.60 (18,78 GB MoE + 2,89 GB denso/atención/vocab); routers, normas y GDN in_proj_a/b en BF16.
- PLE: 20,48 GB en FP8 que se pueden alojar en RAM de host o NVMe sin ocupar VRAM de la GPU. Texto + PLE suma 42,16 GB; repo completo con MTP y visión, 44,44 GB.
- GPU recomendadas: 24 GB o más (RTX 3090, RTX 4090, A100 40 GB, H100). Macs de 32 o 64 GB de memoria unificada.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 de 24 GB para la variante 4.60; las variantes 3.00, 2.50 y 2.00 caben en GPUs de 12-16 GB.
- Opciones de despliegue: el repo declara `inference: false`; no se especifican integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible. El codec TFQ se distribuye a través del repositorio github.com/ashhart/TFQ.
- Latencia y throughput: no disponibles. El drafter MTP nativo (1,68 GB) puede habilitar decodificación especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (KL WT2 64×4K) | VRAM texto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TensorFold/Qwen4-35B-A3B-TFQ-4.60 | 24,49B (safetensors) | no disponible | 0,028773 | 21,68 GB | Apache-2.0 | Hugging Face |
| TensorFold/Qwen4-35B-A3B-TFQ-4.05 | 24,49B (safetensors) | no disponible | 0,035108 | 19,46 GB | Apache-2.0 | Hugging Face |
| EXLR8 K4 (4,00 bpw) | no disponible | no disponible | 0,034835 | 21,84 GB | no disponible | publicado |
| Qwen/Qwen4-35B-A3B (BF16) | 35B (nominal) | no disponible | referencia | 113,6 GB | Apache-2.0 | Hugging Face |

La comparación con modelos de otras familias (por ejemplo, otros MoE multimodales de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Discrepancia entre el nombre comercial (35B) y los parámetros reales en safetensors (24,49B); conviene verificar antes de dimensionar hardware.
- El repo declara `inference: false`; no se documenta compatibilidad con runtimes estándar como vLLM, llama.cpp u Ollama, lo que puede requerir el stack propio de TensorFold.
- La calidad se mide solo mediante KL frente a BF16; no hay benchmarks de tareas que confirmen el rendimiento en MMLU, HumanEval o GSM8K.
- La PLE (20,48 GB) debe residir en host o NVMe, lo que añade latencia y requiere gestión de memoria fuera de la GPU.
- Las variantes de menor bpw (3.00, 2.50, 2.00) tienen métricas de calidad aún en evaluación según la model card.
- Sesgos conocidos y riesgo de alucinación: no documentados en la información disponible; se heredan los del modelo base.
- Idiomas soportados no especificados; no se garantiza cobertura multilingüe más allá de la del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero al ser una cuantización de terceros conviene revisar los términos del modelo base y del codec TFQ.

## Enlaces

- Hugging Face: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-4.60
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante TFQ 4.05: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-4.05
- Variante TFQ 3.55: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-3.55
- Variante TFQ 3.00: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-3.00
- Variante TFQ 2.50: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-2.50
- Variante TFQ 2.00: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-2.00
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Codec TFQ: https://github.com/ashhart/TFQ
- Qwen (sitio oficial): https://qwenlm.github.io/
