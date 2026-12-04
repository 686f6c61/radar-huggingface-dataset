# RenaissanceLabsEU/swedish-decision-qwen3-1.7b-mlx

## Resumen

Swedish Decision Qwen3-1.7B MLX es un ajuste fino mediante LoRA del modelo Qwen3-1.7B en cuantización de 4 bits, orientado a tareas estructuradas de decisión dentro de la administración pública sueca. Lo desarrolla Renaissance Labs, un laboratorio que publica en Hugging Face bajo el identificador RenaissanceLabsEU, y está pensado para clasificar casos administrativos en cinco categorías de decisión: suficiencia de la evidencia, incertidumbre, siguiente paso, aplicación de reglas y relevancia.

El modelo no genera texto libre para resolver la tarea, sino que puntúa logits de elección calibrados (opciones A–E) en un único pase hacia delante. Esa decisión de diseño busca una salida determinista y calibrable, con temperaturas escalares ajustadas sobre un split de calibración independiente. El resultado es un modelo pequeño (1.720.574.976 parámetros, 1,0 GB de repositorio) que cabe en memoria unificada de Apple Silicon y que se distribuye con licencia Apache-2.0.

Su relevancia actual radica en la combinación de tres factores: especialización lingüística en sueco, evaluación sobre holdouts congelados de agencias suecas reales y una calibración de probabilidades medida con métricas formales (ECE-10, Brier, NLL). Frente al zero-shot del modelo base, mejora la precisión global en 19,7 puntos porcentuales y reduce el error de calibración a la mitad, aunque queda por detrás de un encoder denso especializado en la tarea de relevancia semántica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3) con adaptador LoRA fusionado en pesos de 4 bits |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso max_seq_length=2048) |
| Tipos de cuantizacion | 4 bits (MLX); el adaptador LoRA se fusiona en pesos 4-bit |
| Idiomas soportados | Sueco (sv) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de `mlx-community/Qwen3-1.7B-4bit`, una versión cuantizada a 4 bits del transformer causal Qwen3 de 1,7 mil millones de parámetros. Sobre esa base se aplica un adaptador LoRA con `rank=8`, `num_layers=16` y 4.981.000 parámetros entrenables (0,289 % del total), que posteriormente se fusiona con `mlx_lm fuse` para producir pesos MLX de 4 bits autónomos. El entrenamiento se ejecutó en un Apple M5 con 32 GB de memoria unificada usando `mlx-lm`, con optimizador Adam, `lr=5e-5`, `batch_size=1`, acumulación de gradiente de 8 pasos, longitud máxima de secuencia de 2048, enmascarado de prompt y checkpointing de gradiente.

La mezcla de entrenamiento consta de 2.731 ejemplos de entrenamiento y 216 de validación. De ellos, 1.931/216 provienen de un split estratificado de `swedish-workflow-training-v1/train/combined-with-v1.jsonl`, excluyendo explícitamente todas las tareas de calibración y de holdout, y 800 son casos auxiliares de agencias suecas de `birgermoell/myndighetsbeslut` y `RenaissanceLabsEU/swedish-public-decisions-v1`. La selección del checkpoint se hizo estrictamente sobre `valid.jsonl` (la entropía cruzada de validación bajó de 14,841 a 0,134 en la iteración 250) antes de tocar ningún holdout congelado. La calibración se realizó con una temperatura escalar T = 1,166 ajustada solo sobre el split de calibración (`cal_nll` de 1,049 a 1,042, `cal_acc` = 53,6 %). No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Clasificación de decisiones administrativas en cinco tipos: `evidence_sufficiency`, `uncertainty`, `next_step`, `rule_application` y `relevance`.
- Puntuación calibrada de opciones discretas (A–E) mediante logits de elección en un único pase hacia delante, con temperatura escalar ajustada.
- Estimación de incertidumbre calibrada: ECE-10 de 0,080 y precisión selectiva del 78,8 % con confianza ≥ 0,70.
- Comprensión lectora en sueco de casos y documentos de agencias públicas.
- Razonamiento de un solo paso sobre reglas administrativas simples (comparaciones de fechas y umbrales numéricos), con limitaciones claras en cadenas de varios pasos.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información proporcionada.
- No se documenta modo de razonamiento explícito: el modelo entrenado es de tipo no-thinking y de un solo token de respuesta; la model card señala el chain-of-thought con etiquetas think como siguiente paso pendiente.

## Casos de uso

- Triaje de expedientes en agencias públicas suecas: el modelo clasifica si la evidencia aportada es suficiente (`evidence_sufficiency`, 78,1 % de acierto) antes de derivar el caso a un gestor humano, reduciendo el tiempo de revisión inicial.
- Señalización de incertidumbre en flujos de decisión automatizada: gracias a su ECE-10 de 0,080 y a la precisión selectiva del 78,8 % con confianza ≥ 0,70, puede actuar como filtro que solo emite decisión automática en casos de alta confianza y escala el resto a revisión.
- Enrutamiento al siguiente paso administrativo (`next_step`, 40,0 %): útil como sugerencia de borrador para el funcionario, no como decisión final, dado el margen de mejora del modelo en esta categoría.
- Preclasificación de relevancia documental en pipelines de recuperación: aunque rinde peor que un encoder denso especializado (33,9 % frente a 81,2 %), puede usarse como segunda señal o en despliegues donde no se disponga de un retriever dedicado.
- Asistencia a la aplicación de reglas con comparaciones simples de fechas y umbrales: el modelo acierta en el 40,0 % de los casos de `rule_application` y sirve para detectar y marcar casos que requieren verificación manual de plazos (`bedomningsdag > svarsfrist`).
- Prototipado e investigación sobre calibración en dominios administrativos: al ser un modelo pequeño con licencia Apache-2.0 y evaluación reproducible sobre holdouts congelados, es adecuado como línea base para experimentos de calibración y de ajuste fino con LoRA en otros idiomas o dominios.
- Despliegue local en estaciones de trabajo Apple Silicon: con 1,0 GB de pesos en 4 bits y entrenamiento validado en un M5 de 32 GB, puede ejecutarse en portátiles y equipos de sobremesa sin GPU dedicada para pruebas internas o entornos con requisitos de privacidad.

## Benchmarks y rendimiento

Resultados sobre el holdout congelado `swedish-decision-dataset-v1` (n = 532, 22 clústeres de agencias):

| Modelo | Precision | Delta pareado vs zero-shot (IC 95 %) | NLL | Brier | ECE-10 | Precision selectiva (conf ≥ 0,70) |
|---|---:|---|---:|---:|---:|---:|
| Qwen3-1.7B-4bit zero-shot (T = 8,00) | 34,0 % | — | 1,356 | 0,712 | 0,184 | 76,4 % (cobertura 20,7 %) |
| swedish-decision-saga-v1 (SagaEmbed) | 56,0 % | +42,1 % vs Saga ZS | 1,168 | 0,596 | 0,168 | 67,8 % (cobertura 58,5 %) |
| swedish-decision-qwen3-1.7b-mlx (T = 1,17) | 53,8 % | +19,7 pp [+9,1 %, +24,1 %] | 1,116 | 0,587 | 0,080 | 78,8 % (cobertura 19,5 %) |

Desglose por tipo de decisión (`swedish-decision-dataset-v1`, n = 532):

| Tipo de decision | Qwen3-1.7B zero-shot | swedish-decision-saga-v1 | swedish-decision-qwen3-1.7b-mlx | Delta vs zero-shot |
|---|---:|---:|---:|---:|
| evidence_sufficiency | 78,1 % | 70,5 % | 78,1 % | 0,0 pp |
| uncertainty | 12,4 % | 49,5 % | 78,1 % | +65,7 pp |
| next_step | 4,8 % | 40,0 % | 40,0 % | +35,2 pp |
| rule_application | 40,0 % | 37,1 % | 40,0 % | 0,0 pp |
| relevance | 34,8 % | 81,2 % | 33,9 % | -0,9 pp |
| Global | 34,0 % | 56,0 % | 53,8 % | +19,7 pp |

Holdout de agencia no vista `swedish-workflow-training-v1` (Elsäkerhetsverket, n = 88):

| Modelo | Precision global | evidence_sufficiency | uncertainty | relevance | next_step | rule_application |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3-1.7B-4bit zero-shot | 33,0 % | — | — | — | — | — |
| swedish-decision-qwen3-1.7b-mlx | 38,6 % (+5,7 pp) | 55,6 % | 55,6 % | 56,3 % | 16,7 % | 11,1 % |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0 GB de pesos en 4 bits, más overhead de contexto y activaciones; no se publica una cifra exacta de memoria pico.
- GPU recomendadas: el modelo está empaquetado en formato MLX, por lo que el destino natural son chips Apple Silicon (M1, M2, M3, M4, M5). El entrenamiento y la auditoría se realizaron en un Apple M5 con 32 GB de memoria unificada.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; no se documenta soporte para CUDA ni para GPUs NVIDIA en la información disponible.
- Opciones de despliegue: `mlx-lm` (librería declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El diseño de un solo pase hacia delante con salida de un token sugiere latencia baja, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (holdout principal) | ECE-10 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| swedish-decision-qwen3-1.7b-mlx | 1.720.574.976 | No disponible | 53,8 % | 0,080 | Apache-2.0 | Hugging Face (MLX) |
| swedish-decision-saga-v1 (SagaEmbed) | No disponible | No disponible | 56,0 % | 0,168 | No disponible | Hugging Face |
| Qwen3-1.7B-4bit (base, zero-shot) | 1.720.574.976 | No disponible | 34,0 % | 0,184 | Apache-2.0 | Hugging Face (MLX) |

El modelo se sitúa entre el encoder denso especializado y el zero-shot del modelo base: gana en calibración (ECE-10 de 0,080, el mejor de los tres) y en incertidumbre (+65,7 pp), pero pierde en relevancia semántica frente a SagaEmbed (33,9 % frente a 81,2 %). No se dispone de comparaciones con otros modelos generativos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Especializado exclusivamente en sueco y en el dominio de la administración pública sueca; su rendimiento fuera de ese ámbito no está evaluado.
- Razonamiento simbólico limitado: en `rule_application` se queda en el 40,0 % y en el holdout de agencia no vista cae al 11,1 %. La inspección de la matriz de confusión muestra colapsos de `no` a `yes` (40 errores) y de `record_no` a `record_yes` (40 errores) cuando las reglas exigen comparaciones de fechas o umbrales numéricos en varios pasos.
- Precisión global moderada (53,8 % en el holdout principal y 38,6 % en el de agencia no vista): no es apto para decisión automática sin supervisión humana.
- Riesgo de alucinación no cuantificado en la información disponible; el formato de salida restringido a opciones A–E reduce el riesgo de texto inventado, pero no lo elimina en tareas fuera de distribución.
- Cobertura de la precisión selectiva baja: el 78,8 % con confianza ≥ 0,70 se obtiene con solo el 19,5 % de cobertura, de modo que la mayoría de casos quedarían fuera del umbral de automatización.
- Licencia Apache-2.0, que permite uso comercial, pero sin garantías del autor y con la obligación habitual de conservar avisos de licencia.
- Formato MLX: no es directamente desplegable en infraestructura CUDA sin conversión previa, lo que limita su uso en servidores con GPU NVIDIA.
- El modelo es de tipo no-thinking y de un solo token de respuesta; no dispone de trazas de razonamiento explícitas, lo que limita la auditabilidad de las decisiones en contextos regulados.
- Fecha de creación del repositorio: 29 de noviembre de 2026, según los metadatos de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RenaissanceLabsEU/swedish-decision-qwen3-1.7b-mlx
- Organización Renaissance Labs: https://huggingface.co/RenaissanceLabsEU
- Modelo comparable swedish-decision-saga-v1: https://huggingface.co/RenaissanceLabsEU/swedish-decision-saga-v1
- Dataset swedish-public-decisions-v1: https://huggingface.co/datasets/RenaissanceLabsEU/swedish-public-decisions-v1
- Dataset myndighetsbeslut: https://huggingface.co/datasets/birgermoell/myndighetsbeslut
- Modelo base: https://huggingface.co/mlx-community/Qwen3-1.7B-4bit
