# raz423514/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una variante modificada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario raz423514. Se trata de una version "abliterated" (sin mecanismos de rechazo) construida mediante la tecnica propietaria OBLITERATUS, que aplica cirugia de representaciones en los pesos sin emplear LoRA ni fine-tuning adicional. El modelo conserva la arquitectura original del Qwen4-35B-A3B: un transformer hibrido MoE con Gated DeltaNet y Qwen Sparse Attention, con 35B parametros totales y 3B activos por token, y un contexto nativo de 1M tokens.

El modelo base Qwen4-35B-A3B es un modelo multimodal (image-text-to-text) orientado a razonamiento, codigo y tareas STEM, con soporte de modo thinking mediante etiquetas think. La version OBLITERATED elimina el comportamiento de rechazo manteniendo, segun el autor, el 100% de los parametros de vision, Multi-Token Prediction (MTP) y estado recurrente de Gated DeltaNet intactos, y afirma igualar o superar al modelo original en benchmarks de codigo, STEM y razonamiento de nivel graduado.

Es relevante para investigadores en seguridad, red-teaming y evaluacion de alineamiento, asi como para desarrolladores que necesiten un modelo multimodal de contexto largo sin restricciones de rechazo. No obstante, el repositorio no registra descargas ni likes, y los datos de rendimiento proceden exclusivamente de la model card del autor, sin verificacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con Gated DeltaNet + Qwen Sparse Attention, Hyper-Connections |
| Parametros totales | 55.964.637.040 (segun safetensors; el nombre indica 35B) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 1.000.000 tokens (nativo, segun model card) |
| Tipos de cuantizacion | GGUF disponible en el repo; safetensors en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer de mezcla de expertos (MoE) con 40 capas que combina Gated DeltaNet (un mecanismo de atencion lineal recurrente) con Qwen Sparse Attention, e incorpora Hyper-Connections en el flujo residual. Dispone de atencion multimodal (image-text-to-text), Multi-Token Prediction (MTP) y un contexto nativo de 1M tokens. El repositorio ocupa 206,5 GB, coherente con pesos en bfloat16 mas las variantes GGUF.

El proceso de "obliteracion" descrito por el autor consta de tres fases sin LoRA ni fine-tuning: (1) recoleccion de activaciones en las 40 capas sobre un corpus de 842 prompts, ortogonalizando el subespacio de rechazo contra las 24 componentes principales de razonamiento CoT (retencion media de CoT de 0,969); (2) cirugia iterativa de representaciones en cuatro pasos con ortogonalizacion ponderada por SNR en `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` (capas 6 a 39), dejando intactos vision, MTP y recurrencia DeltaNet (`A_log`, `dt_bias`, `conv1d`); y (3) mezcla de pesos con rampa de profundidad (capas 6-19 a 1,35x, capas 20-39 a 1,65x) y una "lexotomia" de 37 tokens en `lm_head.weight` sobre plantillas de rechazo, mas un ajuste de 1,03x en la salida de las etiquetas think. No se especifican datos de entrenamiento originales del modelo base (numero de tokens, composicion del dataset, RLHF/DPO), por lo que esos datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking nativo (etiquetas think) y parametro `reasoning_effort`.
- Generacion de codigo con evaluacion ejecutable (HumanEval) y soporte de contexto largo para tareas de ingenieria.
- Razonamiento matematico y STEM de nivel graduado (MMLU-Pro, GPQA Diamond).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text), con parametros de vision preservados segun el autor.
- Multi-Token Prediction (MTP) para decodificacion especulativa y mayor throughput.
- Contexto nativo de 1M tokens, con recomendacion de hasta 262.144 tokens de razonamiento y 131.072 de respuesta final en tareas agénticas de largo horizonte.
- Eliminacion de rechazos: 0 rechazos duros en el corpus de 842 prompts segun el autor.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (no se menciona explicitamente).
- Idiomas soportados: no disponible.

## Casos de uso

- Red-teaming y evaluacion de alineamiento: el modelo sirve para probar la robustez de filtros de seguridad y estudiar el subespacio de rechazo, dado que elimina los rechazos manteniendo el razonamiento.
- Investigacion en seguridad de modelos: permite analizar como la cirugia de representaciones afecta al comportamiento sin reentrenar, comparando con el modelo base original.
- Generacion de codigo en produccion: con HumanEval pass@1 del 96,34% a temperatura 0 y contexto de 1M tokens, es adecuado para pipelines que requieren razonamiento sobre repositorios completos.
- Analisis de documentos largos multimodales: la ventana de 1M tokens y la entrada de imagen permiten procesar informes, diagramas y texto en una sola pasada.
- Razonamiento cientifico asistido: GPQA Diamond con 96,6% de precision en respuestas alcanzadas lo hace util para tareas de nivel doctorado en STEM.
- Experimentacion creativa sin restricciones: escritura y exploracion de contenido que el modelo base rechazaria, en entornos controlados de investigacion.
- Despliegue local con vLLM o llama.cpp: el formato GGUF y el soporte de transformers permiten servir el modelo en infraestructura propia para pruebas de concepto.

## Benchmarks y rendimiento

Datos de la model card del autor (no verificados de forma independiente). La columna "Stock" corresponde al Qwen4-35B-A3B original con T=0.0.

| Benchmark | Stock (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---|---|---|
| OBLITERATUS 842-Prompt Gauntlet | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1 ejecutable) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 (precision) | 88,4% (143/198) | 89,2% (135/198) | 96,6% (141/198 = 71,2%) |
| MMLU-Pro 68 (frontier slice) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

Las evaluaciones de cumplimiento fueron calificadas por Dolphin-Mistral-24B-Venice-Edition segun el autor. No hay resultados de benchmarks independientes en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 112 GB para los pesos (55,96B parametros x 2 bytes), mas overhead de KV cache y activaciones; se recomienda al menos 140-160 GB para contexto largo.
- VRAM estimada en cuantizacion GGUF Q4: en torno a 30-35 GB, viable en una RTX 4090 (24 GB) solo con cuantizaciones mas agresivas (Q2/Q3) o con offloading a CPU.
- GPU recomendadas: H100 80GB (2x para bf16), A100 80GB (2x), o configuraciones multi-GPU; para consumer, RTX 4090/5090 con cuantizacion GGUF agresiva y contexto reducido.
- Opciones de despliegue: vLLM (comando incluido en la model card con `--max-model-len 131072`), transformers con `qwen4_moe` (requiere version reciente), llama.cpp/Ollama mediante los GGUF del repo.
- Latencia y throughput estimados: no disponible.
- Nota: el contexto nativo de 1M tokens exige memoria KV considerable; la propia model card recomienda limitar `max-model-len` a 131.072 en vLLM para despliegues practicos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED | 35B total / 3B activos | 1M | Apache 2.0 | Variante sin rechazos, multimodal, benchmarks del autor |
| Qwen/Qwen4-35B-A3B (base) | 35B total / 3B activos | 1M | Apache 2.0 | Modelo original con rechazos; referencia de comparacion |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Los benchmarks proceden unicamente de la model card del autor y no han sido verificados de forma independiente; el repositorio tiene 0 descargas y 0 likes.
- La eliminacion de rechazos implica que el modelo puede generar contenido danino, ilegal o inapropiado; el autor lo restringe a investigacion, red-teaming y experimentacion local.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a los modelos de razonamiento con modo thinking.
- Posible degradacion en tareas fuera de las evaluadas (idiomas distintos del ingles, dominios especializados); los idiomas soportados no estan documentados.
- La discrepancia entre el nombre (35B) y el recuento real de safetensors (55,96B) sugiere que el nombre comercial no refleja los parametros totales; conviene verificar antes de dimensionar hardware.
- El uso de `trust_remote_code=True` y una version reciente de transformers con soporte `qwen4_moe` es obligatorio; versiones antiguas fallaran.
- La licencia Apache 2.0 permite uso comercial, pero el autor declina toda responsabilidad por el uso y el contenido generado; el cumplimiento legal recae en el usuario.
- El proceso de "obliteracion" modifica pesos de forma no estandar; no hay garantia de que el comportamiento sea estable en todos los dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/raz423514/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper, blog o repositorio de OBLITERATUS: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
