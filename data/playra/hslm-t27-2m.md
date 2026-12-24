# playra/hslm-t27-2m

## Resumen

HSLM t27 (IGLA-HSLM) es un modelo de lenguaje experimental de 2,13 millones de parámetros con pesos ternarios, desarrollado por el usuario playra dentro del proyecto GOLDEN CHAIN / IGLA y escrito con el lenguaje t27/Zig. Su propósito es servir de banco de pruebas (*spec-first training pipeline*) para validar el flujo completo de entrenamiento, evaluación y generación de un LM de juguete: el propio README se genera automáticamente a partir de los artefactos de entrenamiento, de modo que cada métrica queda trazada hasta el log de ejecución.

Resuelve un problema de infraestructura más que de capacidad: demuestra un pipeline reproducible de un LM pequeño entrenado íntegramente en CPU (sin backend CUDA ni Metal), con verificación de integridad por SHA256, controles de ruido (contexto barajado) y evaluación determinista con semilla fija. El modelo en sí está entrenado sobre TinyStories con un vocabulario BPE de 729 tokens y una ventana de contexto de solo 27 tokens, lo que lo sitúa como artefacto de investigación, no como herramienta de producción.

Es relevante ahora por su enfoque de cuantización ternaria en un modelo diminuto (2,13 M parámetros) y por la documentación inusualmente exhaustiva de la metodología, los fallos detectados y las métricas comparadas contra líneas base n-gram (unigram y bigram). La última actualización del repositorio data del 18 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de 3 bloques (embed 243, FF 729), pesos ternarios |
| Parámetros totales | 2.130.138 (aprox. 2,13 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 27 tokens |
| Tipos de cuantización | Pesos ternarios (t27); no se detallan formatos de cuantización adicionales |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (specs); el dataset TinyStories tiene licencia CDLA-Sharing-1.0 |
| Formato de pesos | Checkpoints propios con manifiesto SHA256SUMS (ckpt_24000, ckpt_28000, train.cfg); no consta formato safetensors ni GGUF |
| Vocabulario | 729 tokens (HSLM BPE, marcador `<|endoftext|>`) |
| Tamaño del repositorio | 4,7 GB |

## Arquitectura y entrenamiento

El modelo es un transformer de 3 bloques con dimensión de embedding de 243 y capa feed-forward de 729, con pesos ternarios (el formato propietario t27). El entrenamiento se realizó sobre TinyStories, tokenizado a `train.tok` / `valid.tok`, alcanzando 28.000 pasos con checkpoints cada 100 pasos y evaluación cada 250. La ejecución final partió del checkpoint 25.400 y terminó limpia en el paso 28.000 con una pérdida de validación de 3,0885 nats y una pérdida de entrenamiento final de 3,0204. La ventana de contexto es de 27 tokens.

El pipeline es *spec-first*: el código del harness se genera a partir de especificaciones `.t27` compiladas con t27c y Zig (`zig build-exe`), y el README se regenera con `bin/tri gen readme` de forma fail-closed (una medición ausente bloquea la escritura). El entrenador es solo CPU, con una velocidad observada de 7,6 a 16,7 s/paso (causa desconocida, atribuida a carga térmica). No se documentan RLHF, DPO ni ajuste por preferencias. Entre las verificaciones aplicadas destacan: control de contexto barajado (la pérdida sube de 3,0885 a 8,6511, lo que confirma que el modelo lee la secuencia y no solo las frecuencias), reproducibilidad determinista con semilla 42 y hash `b026324c6904b2a9`, y ausencia de tokens fuera de vocabulario en 60 historias muestreadas.

## Capacidades

- Generación de texto en inglés dentro de una ventana de 27 tokens, con pérdida de validación de 3,0885 nats (perplejidad 21,94) sobre 243 ventanas.
- Modelado de siguiente token limitado a contexto corto; supera la línea base bigram en 0,82 nats (perplejidad 2,3× menor).
- Generación de historias cortas: en 60 muestras, 0 % de historias con repeticiones intensas, distinct-2 de 0,942 y 33 % de historias terminadas en EOS.
- Muestreo determinista reproducible (misma semilla produce los mismos IDs).
- Conducta condicionada por prompt a nivel de contexto vivo (4 de 4 prompts producen continuaciones únicas).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.
- Multilingüismo: no; solo inglés.

## Casos de uso

- Banco de pruebas de pipelines de entrenamiento: el modelo y su harness sirven para validar de extremo a extremo un flujo spec-first (spec `.t27` → binario Zig → evaluación y generación) antes de escalar a modelos mayores.
- Investigación sobre cuantización ternaria en el extremo inferior de escala: permite estudiar cómo se comportan 2,13 M de parámetros ternarios frente a líneas base n-gram con métricas documentadas y reproducibles.
- Reproducción de experimentos educativos: las instrucciones de `scripts/restore_hslm_tmp.sh`, `build/eval_hslm` y `build/generate_hslm` permiten reproducir el entrenamiento, la evaluación (last_loss 3,0885) y la generación en máquinas sin GPU.
- Control de calidad de métricas: su comparación explícita contra unigram (5,8069), bigram (3,9057) e interpolado (4,0714) lo convierte en un caso de estudio de evaluación con líneas base.
- Generación de historias cortas de juguete: dado su entrenamiento en TinyStories, produce fragmentos cortos en inglés con baja repetición (distinct-2 0,942), útil solo como demostración de muestreo.
- Auditoría de integridad de artefactos: el manifiesto `SHA256SUMS` (273 archivos presentes en HF, 407 entradas en git) documenta un flujo de verificación reutilizable en otros proyectos.

## Benchmarks y rendimiento

Evaluación con la misma vara de medir: 243 ventanas de 28 tokens, puntuadas en la última posición (nats, entropía cruzada).

| Modelo | last_loss | Perplejidad |
|---|---|---|
| HSLM ckpt_28000 (este modelo) | 3,0885 | 21,94 |
| Unigram (add-1) | 5,8069 | 332,57 |
| Bigram (backoff) | 3,9057 | 49,69 |
| Interpolado 0,8·bigram + 0,2·unigram | 4,0714 | 58,64 |
| Control con contexto barajado | 8,6511 | no disponible |

La pérdida completa en evaluación es 2,9997 sobre 243 ventanas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM: no se especifica; el modelo es CPU-only y de 2,13 M de parámetros, por lo que el tamaño de inferencia es muy inferior al gigabyte (el repositorio de 4,7 GB incluye múltiples checkpoints y artefactos, no solo el modelo).
- GPU: no requerida; el entrenador no tiene backend CUDA ni Metal, y el port a GPU figura como tarea abierta.
- Consumer GPU: cabe en cualquier GPU, aunque no está optimizado para ejecutarse en ella.
- Despliegue: binarios propios generados con Zig (`build/eval_hslm`, `build/generate_hslm`). No constan soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia observada: 5.393 ms para 30 tokens generados con seed 42 y temperatura 0,8 en CPU.
- Tiempo de entrenamiento total: 29.484,61 s (unas 8 h 11 min) para 28.000 pasos; velocidad de 7,6 a 16,7 s/paso.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información disponible. Los únicos puntos de referencia publicados son las líneas base estadísticas de la tabla de benchmarks (unigram y bigram), que no son modelos neuronales comparables en arquitectura.

| Referencia | Parámetros | Contexto | last_loss | Licencia |
|---|---|---|---|---|
| HSLM t27 (este modelo) | 2,13 M | 27 tokens | 3,0885 | Apache-2.0 |
| Bigram backoff | n/a | 2 tokens | 3,9057 | n/a |
| Unigram add-1 | n/a | 1 token | 5,8069 | n/a |

## Limitaciones y advertencias

- No se ha realizado evaluación de seguridad ni auditoría de sesgos.
- Riesgo de alucinación y pérdida de coherencia alta: la ventana de 27 tokens impide mantener un hilo largo, y la pérdida por posición no cae dentro de la ventana (solo la posición 0 es peor), con una meseta cerca de 3,09.
- El condicionamiento por prompt a nivel de nombre o palabra de contenido no está confirmado: en 50 prompts con nombre y 50 controles intercambiados, la tasa de continuaciones coherentes con el nombre fue del 34 % en ambos casos, sin ventaja del prompt.
- Vocabulario de 729 tokens y entrenamiento exclusivo en inglés: no apto para otros idiomas ni para texto fuera de TinyStories.
- Licencia: los specs son Apache-2.0, pero el corpus TinyStories tiene licencia CDLA-Sharing-1.0 y no se redistribuye públicamente pendiente de revisión legal; no se hace ninguna afirmación de compatibilidad de licencias, lo que debe tenerse en cuenta para uso comercial o redistribución.
- Los pesos se alojan en un repositorio de Hugging Face privado (ckpt_24000, ckpt_28000, train.cfg, SHA256SUMS), por lo que la disponibilidad pública del modelo puede no estar garantizada.
- Ejecución única de entrenamiento y entrenador solo CPU; la causa de la variabilidad de velocidad (7,6 a 16,7 s/paso) es desconocida.
- Nota de integridad: `ckpt_8000.state` tiene dos hashes válidos documentados (`9034e049` en HF frente a `e5bcdac0` migrado local), lo que exige atención al verificar artefactos.
- El mejor punto de evaluación no siempre coincide con un paso de checkpoint (eval 25.250 frente a una rejilla de 100 pasos).

## Enlaces

- Hugging Face: https://huggingface.co/playra/hslm-t27-2m
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información disponible.
