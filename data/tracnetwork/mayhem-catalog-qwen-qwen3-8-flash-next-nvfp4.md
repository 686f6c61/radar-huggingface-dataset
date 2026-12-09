# TracNetwork/mayhem-catalog-Qwen-Qwen3-8-Flash-Next-NVFP4

## Resumen

RadixArk Qwen3.8-Flash-Next-NVFP4 es una versión cuantizada en NVFP4 del modelo multimodal Qwen/Qwen3.8-Flash-Next, un Mixture-of-Experts híbrido con arquitectura transformer que combina atención dispersa QSA, capas GDN (gated delta network) e inyección de n-gramas PLE. La cuantización la ha realizado TracNetwork (checkpoint publicado originalmente por RadixArk) mediante NVIDIA Model Optimizer, aplicando la receta NVFP4 W4A4 exclusivamente a los expertos enrutados de las 48 capas MoE del modelo principal.

El modelo base declara aproximadamente 180B parámetros totales en BF16 (360 GB), mientras que el checkpoint safetensors cuantizado contiene 119.602.003.859 parámetros y ocupa 135,3 GB en el repositorio, lo que supone una reducción de tamaño de unas 2,7 veces. Mantiene una longitud de contexto de hasta 262K tokens y acepta entradas de texto, imagen y vídeo, generando únicamente texto.

Su relevancia actual radica en que permite servir un MoE multimodal de gran tamaño en hardware NVIDIA Blackwell (GB300 y B300) con SGLang y el backend de GEMM FP4 de FlashInfer/CUTLASS, preservando la precisión de referencia en tareas de razonamiento matemático según las evaluaciones publicadas por el autor. Es un candidato privado de publicación, no un modelo de producción estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: GDN + atención dispersa QSA, multi-hyperconnection streams, inyección de n-gramas PLE; MoE multimodal con 48 capas decoder, 512 expertos enrutados por capa (top-10) + experto compartido, 1 capa MTP |
| Parametros totales | 119.602.003.859 (checkpoint cuantizado); ~180B en BF16 según la model card del autor |
| Parametros activos | no disponible (top-10 de 512 expertos enrutados por capa, sin cifra oficial de parámetros activos) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 W4A4 (E2M1, group size 16, escalas de bloque FP8 E4M3, escalas globales FP32, activaciones NVFP4 dinámicas) solo en expertos enrutados; tablas de embeddings PLE en FP8 E4M3 de Qwen3.8-Flash-Next-FP8; resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | other (se remite a los términos del modelo fuente Qwen/Qwen3.8-Flash-Next) |
| Formato de pesos | safetensors (cuantizados con ModelOpt; sin GGUF publicado) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con 48 capas decoder, 512 expertos enrutados por capa con enrutamiento top-10 más un experto compartido, y una capa MTP (multi-token prediction). La arquitectura combina mecanismos poco habituales: capas GDN (gated delta network) junto a atención dispersa QSA, multi-hyperconnection streams y una técnica de inyección de n-gramas denominada PLE. El contexto máximo es de 262K tokens y la entrada admite texto, imagen y vídeo.

Esta ficha corresponde a un proceso de post-training quantization, no a un reentrenamiento. Se cuantizaron únicamente los expertos enrutados de las 48 capas MoE principales (proyecciones fusionadas `gate_up_proj` y `down_proj`, 294.912 entradas de tensor) a NVFP4 W4A4. Permanecen en BF16 y byte-idénticos al modelo fuente la atención, QSA, GDN, mHC, expertos compartidos, routers, embeddings, LM head, visión y los 31 tensores MTP. Las tablas de embeddings PLE usan las versiones FP8 del revision Qwen3.8-Flash-Next-FP8 (128 shards F8_E4M3 con escala escalar por tabla, dequantizadas a BF16 en carga). La calibración se hizo con 128 artículos de cnn_dailymail (config 3.0.0, split train, semilla 1234, truncados a 512 tokens), capturando activaciones de entrada de bloques MoE desde serving SGLang real (solo prefill, 62.139 filas por capa) y escalas de activación por máximo sobre 8 lotes muestreados con semilla por parte. No hay metadatos de cuantización de KV-cache. La herramienta empleada fue nvidia-modelopt v0.46.0 (snapshot `87c9f8cf`).

## Capacidades

- Generación de texto y razonamiento multi-paso, con resultados declarados en GSM8K y AIME26.
- Comprensión de imagen y vídeo como entrada (pipeline image-text-to-text), con salida exclusivamente textual.
- Razonamiento matemático de competición y resolución de problemas de varios pasos.
- Codificación y tareas agénticas, según el caso de uso declarado por el autor (chat, coding, agentic systems, multimodal reasoning).
- Contexto largo de hasta 262K tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Decodificación especulativa implícita mediante la capa MTP del modelo base.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento matemático asistido: el modelo alcanza 97,27 en GSM8K completo y 98,75 pass@1 en AIME26 según el autor, por lo que es adecuado para tutores o verificadores de problemas con cadena de razonamiento larga.
- Sistemas agénticos de múltiples pasos: el contexto de 262K tokens y la capa MTP permiten mantener historiales extensos de herramientas y observaciones en un único contexto, si bien el autor advierte que las generaciones agénticas largas tienden a alargarse respecto a BF16.
- Análisis de documentos con imágenes: al aceptar entradas de imagen y texto, puede procesar informes escaneados, capturas o diagramas junto a preguntas textuales en un mismo prompt.
- Procesamiento de vídeo para descripción y resumen: la entrada de vídeo permite generar descripciones textuales o extraer información de secuencias, con salida en texto.
- Evaluación de serving NVFP4 en Blackwell: sirve como checkpoint de referencia para medir throughput y latencia de un MoE de ~120B parámetros cuantizado a 4 bits en GB300/B300 con SGLang.
- Generación de código en pipelines internos: el caso de uso declarado incluye coding, aunque no se han publicado benchmarks específicos de código en la información disponible.
- Investigación sobre cuantización post-training: los informes de auditoría incluidos (estructura, escalas, igualdad byte a byte de 1.562 tensores y 118,4 GB) lo convierten en un caso de estudio reproducible de la receta NVFP4 de ModelOpt.

## Benchmarks y rendimiento

| Eval | Protocolo | Referencia BF16 | NVFP4 (este checkpoint) |
|---|---|---|---|
| GSM8K | completo 1319, t0.6 / top-p 0.95 / max 8192 | 97,12–97,50 (rango de tres ejecuciones sobre revisión anterior) | 97,27 (stop 98,86, err 0) |
| AIME26 | 30 problemas x 8, t1.0 / max 130k | 100 (240/240) | 98,75 pass@1 (majority@8 100, stop 99,17) |

Notas del autor: las ejecuciones BF16 de referencia se registraron sobre una revisión anterior del mismo modelo y las diferencias de pesos entre revisiones no están establecidas, por lo que la comparación es indicativa. El resultado de AIME26 se midió sobre la revisión previa del checkpoint, cuyos pesos solo difieren en las tablas de embeddings PLE. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 135,3 GB en disco; con overhead de activaciones, KV-cache y buffers de serving se recomienda un mínimo de 2 GPU con 192 GB en total (por ejemplo, 2x B300) para el despliegue indicado con `--tp 2` y `--mem-fraction-static 0.80`.
- GPU recomendadas: NVIDIA Blackwell, validado en GB300 y B300. No hay soporte declarado para Hopper, Ada ni Ampere.
- Cabe en GPU de consumo: no, ni siquiera con cuantización NVFP4, dado el tamaño del checkpoint y la ausencia de kernels FP4 en GPUs consumer.
- Opciones de despliegue: SGLang con soporte del modelo `qwen4_exp`, cuantización `modelopt_fp4` y backend `flashinfer_cutlass`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Configuración de serving recomendada: `--tp 2`, `--page-size 64`, `--mamba-scheduler-strategy extra_buffer`, `--mamba-track-interval 64`, `--chunked-prefill-size 4096`, `--max-running-requests 36`, `--context-length 262144`, `--allow-auto-truncate`, puerto 30000.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| RadixArk Qwen3.8-Flash-Next-NVFP4 (esta ficha) | 119,6B en checkpoint (~180B BF16) | 262K | NVFP4 W4A4 en expertos enrutados | other (hereda del fuente) | Blackwell (GB300/B300) |
| Qwen/Qwen3.8-Flash-Next (BF16) | ~180B | 262K | BF16 | según modelo fuente | no disponible |
| Qwen/Qwen3.8-Flash-Next-FP8 | no disponible | 262K | FP8 E4M3 (tablas PLE) | según modelo fuente | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación de rendimiento entre ellos.

## Limitaciones y advertencias

- Sesgos: el modelo base se entrenó con datos de internet que contienen lenguaje tóxico y sesgos sociales; puede amplificarlos y devolver respuestas tóxicas ante prompts tóxicos.
- Alucinación: el autor advierte de respuestas inexactas, con omisión de información clave o con texto irrelevante o redundante, incluso ante prompts no ofensivos.
- Idiomas: no se especifica la cobertura lingüística del modelo fuente en la información disponible.
- Licencia: la licencia es "other" y se remite a los términos de Qwen/Qwen3.8-Flash-Next; es obligatorio revisar esa licencia antes de cualquier uso comercial.
- Madurez: el checkpoint se describe como candidato privado de publicación (candidate release) y la versión es NVFP4 candidate 1.0, sin garantías de estabilidad.
- Degradación en generaciones largas: el autor señala que las generaciones agénticas largas tienden a ser más extensas que en BF16, lo que afecta a coste y latencia en producción.
- Dependencia de hardware y software: requiere NVIDIA Blackwell y una build de SGLang con soporte `qwen4_exp`; no hay rutas de despliegue alternativas documentadas.
- Sin cuantización de KV-cache: no se incluyen metadatos de cuantización de caché, por lo que la memoria de contexto a 262K puede ser elevada.
- Comparaciones de benchmarks indicativas: las referencias BF16 proceden de revisiones anteriores del modelo y no son estrictamente equivalentes.
- Advertencia de integridad: el autor publica auditorías que pasan sobre este checkpoint exacto (294.912 tensores enrutados, 1.562 sin cambios, 31 MTP; 221.184 escalas finitas positivas entre 2,13e-05 y 448,0; igualdad byte a byte de 1.562 tensores y 118,4 GB), pero no se aportan verificaciones independientes.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/TracNetwork/mayhem-catalog-Qwen-Qwen3-8-Flash-Next-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Checkpoint original del autor: https://huggingface.co/RadixArk/Qwen3.8-Flash-Next-NVFP4
- Revisión FP8 del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- NVIDIA TensorRT Model Optimizer: https://github.com/NVIDIA/TensorRT-Model-Optimizer
- Dataset de calibración cnn_dailymail: https://huggingface.co/datasets/abisee/cnn_dailymail
