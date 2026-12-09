# theideaisthere/Qwen4-35B-A3B-Unbound-MLX-Serve-iQ4

## Resumen

Qwen4-35B-A3B-Unbound-MLX-Serve-iQ4 es un empaquetado cuantizado a 4 bits del modelo nokeepai/Qwen4-35B-A3B-Unbound, un fine-tune LoRA de rango 2 (fusionado a BF16) sobre el modelo base Qwen/Qwen4-35B-A3B. Lo publica el usuario theideaisthere en formato MLX Serve, orientado a inferencia nativa en Apple Silicon mediante la librería mlx-serve. El modelo combina arquitectura MoE con atención dispersa (QSA), hyper-connections, embeddings n-grama y una cabeza MTP (multi-token prediction) para decodificación especulativa, además de capacidad de visión (pipeline image-text-to-text).

El pack aplica una política de cuantización iQ-MLX calibrada con imatrix: 4 bits con grupo 64 para la mayoría de tensores y 505 overrides a 8 bits en componentes críticos (hyper-connections, proyecciones GDN linear_attn, shared expert, atención completa, indexer QSA y capas de entrada/salida). El resultado ocupa 45,99 GB en disco, con 22,95 GB residentes al cargar, gracias a que la tabla n-grama (23,04 GB) se mapea en memoria en lugar de residir en RAM.

Es relevante para desarrolladores que trabajen en Mac con Apple Silicon y necesiten un modelo de ~36.000 millones de parámetros totales con capacidades multimodales (texto e imagen), decodificación especulativa y un perfil "uncensored" derivado del fine-tune de nokeep. Su licencia Apache 2.0 facilita el uso comercial, aunque el etiquetado "uncensored" implica consideraciones adicionales de despliegue responsable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención dispersa (QSA), hyper-connections, embeddings n-grama y cabeza MTP; soporte de visión |
| Parámetros totales | 36.342.803.091 (~36,3 mil millones) |
| Parámetros activos | no disponible (etiquetado A3B sugiere ~3 mil millones activos, pero no confirmado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits grupo 64 (mayoría) con 505 overrides a 8 bits grupo 64; sidecar n-grama a 8 bits (g32); visión en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con sidecar `ngram_table.bin` |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B emplea una arquitectura MoE con atención dispersa (QSA, con un indexer dedicado), hyper-connections, proyecciones GDN `linear_attn`, un shared expert y embeddings n-grama empaquetados en un sidecar separado. Incluye además una cabeza MTP de 31 tensores que habilita decodificación especulativa. Sobre este base, nokeepai aplicó un fine-tune LoRA de rango 2 que se fusionó de vuelta a BF16 (113,65 GB, 33 shards). Según la model card, el LoRA modificó 337 de los 1.466 tensores (23,0%): los 80 routed experts al completo, 120 de 164 tensores del shared expert, 90 de 270 en GDN `linear_attn`, 40 de 66 en atención completa, 6 de 137 en PLE y el `lm_head`. Las hyper-connections (334 tensores), el indexer QSA (33) y la cabeza MTP (7) quedaron intactos.

La cuantización iQ-MLX usa una imatrix heredada del checkpoint Dark-Frost (725 entradas, 353.186 tokens) y un archivo de asignación uniforme a 4 bits/grupo 64, con 505 overrides a 8 bits en los componentes más sensibles. La conversión preserva la cabeza MTP byte a byte, por lo que la decodificación especulativa mantiene su tasa de aceptación. No se detalla en la información disponible la composición del dataset de entrenamiento del LoRA ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-turno, con modo de razonamiento configurable (el probe se ejecutó con `--reasoning high`).
- Comprensión de imágenes (pipeline image-text-to-text; tensores de visión en bf16).
- Decodificación especulativa mediante cabeza MTP (ratio 2,45 y 7,11 tokens por paso medidos).
- Razonamiento agéntico: 75 de 88 tareas agénticas superadas en el probe.
- Conformidad de formato del 99% y fidelidad del 100% (36/36) en el conjunto de prueba.
- Capacidad de "uncensored": el fine-tune relaja restricciones de rechazo del modelo base.
- Soporte multilingüe: no disponible en la información.
- Tool calling / function calling: no confirmado explícitamente en la información disponible.

## Casos de uso

- Asistentes locales en Mac: el pack está diseñado para mlx-serve sobre Apple Silicon, con 22,95 GB residentes, lo que permite ejecutarlo en equipos con 128 GB de memoria unificada (medido en M5 Max) y mantener conversaciones multi-turno sin depender de la nube.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede extraer y razonar sobre contenido de capturas, diagramas o páginas escaneadas en flujos de análisis documental.
- Automatización agéntica de tareas: con un 85,2% de éxito en 88 tareas agénticas y conformidad del 99%, es adecuado para pipelines que encadenan pasos y requieren salidas en formato estricto.
- Generación de contenido sin filtros editoriales: el perfil uncensored lo hace útil para escritura creativa, guiones o borradores donde los rechazos del modelo base resultan limitantes, siempre con revisión humana.
- Inferencia de baja latencia en local: con TTFT de 142 ms y 121,8 tok/s de decodificación, sirve para aplicaciones interactivas (chat, autocompletado) en estación de trabajo.
- Prototipado e investigación en cuantización: al compartir receta byte a byte con el pack Dark-Frost iQ4, permite comparar calidad entre checkpoints bajo la misma política de cuantización.
- Evaluación comparativa de modelos: su integración con llmprobe y mlx-serve facilita reproducir pruebas de capacidad, fidelidad y throughput en hardware Apple.

## Benchmarks y rendimiento

Mediciones del autor con llmprobe 0.6.18 sobre mlx-serve 26.12.2, Apple M5 Max de 128 GB, muestreo greedy, 2026-12-08:

| Métrica | Resultado |
|---|---|
| Tareas agénticas | 75/88 (85,2%) |
| Conformidad | 99% |
| Capacidad | 36/37 |
| Fidelidad | 100% (36/36) |
| Decodificación (mediana) | 121,8 tok/s |
| Prefill | 2.947,7 tok/s |
| TTFT | 142 ms |
| Ratio especulativo | 2,45 |
| Tokens por paso especulativo | 7,11 |
| Tokens/s predecibles / novedosos | 268,8 / 109,6 |
| Tiempo total | 18,3 min (1.929.701 tokens de entrada, 76.783 de salida) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria al cargar: 22,95 GB residentes; el sidecar `ngram_table.bin` (23,04 GB) se mapea en memoria, no se carga entero.
- Espacio en disco: 45,99 GB (22,06 GB de shards del tronco, 0,89 GB de visión, 23,04 GB de tabla n-grama).
- Hardware de referencia: Apple M5 Max con 128 GB de memoria unificada; no se han publicado mediciones en otras configuraciones.
- Encaje en GPU de consumo: no disponible; el formato MLX está orientado a Apple Silicon, no a CUDA.
- Despliegue: exclusivamente mediante mlx-serve (`mlx-serve --model theideaisthere/Qwen4-35B-A3B-Unbound-MLX-Serve-iQ4 --serve`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 142 ms, 121,8 tok/s de decodificación y 2.947,7 tok/s de prefill en el hardware de referencia.

## Comparativa con modelos similares

La información disponible solo permite comparar con los otros packs del mismo autor mencionados en la model card (Dark-Frost iQ4 y baseline 8 bits), sin datos numéricos de estos últimos más allá de que este pack es el líder de throughput entre los cuatro. No hay datos suficientes para comparar con alternativas de otros fabricantes.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-MLX-Serve-iQ4 | ~36,3 mil millones | no disponible | 85,2% agéntico; 121,8 tok/s | Apache 2.0 | Hugging Face (MLX) |
| Dark-Frost iQ4 (mismo autor) | no disponible | no disponible | misma receta de cuantización, sin cifras publicadas aquí | no disponible | no disponible |
| Baseline 8 bits (mismo autor) | no disponible | no disponible | sin cifras publicadas aquí | no disponible | no disponible |

## Limitaciones y advertencias

- Perfil "uncensored": el fine-tune relaja los rechazos del modelo base; requiere filtros y revisión humana en producción.
- Riesgo de alucinación inherente a modelos generativos; no se han publicado tasas de error factual.
- Longitud de contexto e idiomas soportados no documentados en la información disponible.
- Exclusivo para Apple Silicon vía mlx-serve; no hay soporte CUDA ni rutas de despliegue alternativas documentadas.
- El sidecar n-grama de 23 GB debe estar presente aunque se mapee en memoria; el repo completo exige ~46 GB de disco.
- El modelo base es un fine-tune comunitario (nokeepai) sobre Qwen4; la calidad depende de ese merge y no de un checkpoint oficial.
- Sin descargas ni likes en el momento de la consulta: ecosistema de validación muy limitado.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4 y del fine-tune.

## Enlaces

- Hugging Face: https://huggingface.co/theideaisthere/Qwen4-35B-A3B-Unbound-MLX-Serve-iQ4
- Modelo base del pack: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original: Qwen/Qwen4-35B-A3B (referenciado en la model card, sin URL directa en la información)
- Librería de inferencia: mlx-serve (referenciada, sin URL en la información)
- Herramienta de evaluación: llmprobe 0.6.18 (referenciada, sin URL en la información)
