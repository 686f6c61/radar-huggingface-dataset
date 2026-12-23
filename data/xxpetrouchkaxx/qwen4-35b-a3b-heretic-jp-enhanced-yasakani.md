# xxPetrouchkaxx/Qwen4-35B-A3B-Heretic-JP-Enhanced-YASAKANI

## Resumen

Qwen4-35B-A3B-Heretic-JP-Enhanced-YASAKANI es un ajuste fino en japonés del modelo base `yanauto/Qwen4-35B-A3B-Heretic` (a su vez derivado de `Qwen/Qwen4-35B-A3B`), publicado por el usuario `xxPetrouchkaxx`. Se trata de un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos, orientado a tareas de generación de texto, razonamiento y código en japonés e inglés.

La contribución principal del autor es un LoRA denominado "JP-Enhanced v6" aplicado sobre las capas 20 a 39 (las 20 capas finales del modelo) y fusionado en los pesos, entrenado con un conjunto de datos predominantemente japonés (creatividad literaria, instrucciones, matemáticas, código y conversación sintética). El modelo se distribuye en un formato propietario denominado YASAKANI (extensiones `.yskn` y `.yq4`), con cuatro niveles de cuantización (P1-v2 a P4-v2) más un archivo legado en formato Q8_32.

El modelo es relevante para la comunidad hispanohablante interesada en modelos abliterated (sin rechazo) y en ajustes finos de idiomas no ingleses, aunque su ecosistema de ejecución es muy específico (requiere el runtime YASAKANI) y su adopción es muy reducida (82 descargas, 0 likes en el momento de la consulta). La licencia Apache 2.0 permite uso comercial, pero el formato de pesos no es estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; detalles de capas y atención no disponibles |
| Parametros totales | 35B (según el nombre del modelo) |
| Parametros activos | 3B (según el nombre del modelo) |
| Longitud de contexto | Hasta 524.288 tokens (configuración `--max-ctx 524288` usada en benchmarks) |
| Tipos de cuantizacion | YASAKANI v2 `.yskn` en 4 niveles: P1-v2 (17,92 GiB), P2-v2 (16,59 GiB), P3-v2 (14,59 GiB), P4-v2 (10,84 GiB); legado `.yq4` Q8_32 (17,89 GiB) |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | YASAKANI `.yskn` (v2) y `.yq4` (legado Q8_32); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de `Qwen/Qwen4-35B-A3B` a través del modelo intermedio `yanauto/Qwen4-35B-A3B-Heretic`, que a su vez es una variante abliterated (con los mecanismos de rechazo eliminados). El autor no documenta en detalle la arquitectura interna (número de capas, dimensión de atención, estrategia de enrutamiento de expertos), pero sí indica que el ajuste fino se aplica sobre las capas 20 a 39 mediante LoRA, fusionado posteriormente en los pesos en formato Q8_32 antes de la conversión a YASAKANI v2.

El entrenamiento del LoRA "JP-Enhanced v6" utiliza ocho conjuntos de datos: `Aratako/Japanese-Creative-Writing-39.6k` (escritura creativa en japonés), `llm-jp/llm-jp-4.1-thinking-sft-data`, `llm-jp/magpie-sft-v1.0`, `KeisukeMiyamoto/SyntheticTalk-jp`, `CohereLabs/aya_dataset`, `llm-jp/llm-jp-instructions`, `sahil2801/CodeAlpaca-20k` y `google-research-datasets/mbpp`. No se documenta el número total de tokens de entrenamiento, la composición porcentual, ni si hubo fases de RLHF o DPO. La innovación técnica destacable es la integración con decodificación especulativa DFlash2 (borrador `q4_dflash2_q8.yskn` en Q8), que el autor exige que no se degrade al fusionar el LoRA.

## Capacidades

- Generación de texto en japonés e inglés, con entrenamiento específico en escritura creativa en japonés.
- Razonamiento con modo de pensamiento activable o desactivable mediante la plantilla de chat (`enable_thinking`).
- Generación de código, con entrenamiento sobre CodeAlpaca y MBPP; resultados de HumanEval de hasta 96,95% pass@1 en los niveles P1-v2 y P3-v2.
- Matemáticas en japonés (mgsm ja: 87-91% de acierto según el nivel).
- Seguimiento de instrucciones (IFEval prompt strict: 77,45-80,78%).
- Comprensión lectora en japonés (JSQuAD: EM 81,0-82,6%, F1 91,35-92,19%).
- Conocimiento general en japonés (JMMLU: 73,38-75,28%).
- Evaluación de calidad de respuesta abierta en japonés (ELYZA-tasks-100: 3,52-3,83 sobre 5).
- Compatibilidad con decodificación especulativa DFlash2 para acelerar la generación.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Generación de contenido creativo en japonés: el modelo se entrenó con `Japanese-Creative-Writing-39.6k` y alcanza 3,83/5 en ELYZA-tasks-100, lo que lo hace adecuado para redacción literaria, guiones y textos de marketing en japonés.
- Evaluación comparativa de cuantizaciones: los cuatro niveles P1-v2 a P4-v2 permiten medir el compromiso entre tamaño (10,84-17,92 GiB) y calidad (JMMLU 73,38-75,28%) en una misma GPU de 24 GB, útil para decidir qué nivel desplegar en producción.
- Asistencia de código en entornos con restricciones de contenido: al ser una variante abliterated, puede usarse en pipelines de generación de código donde los filtros de rechazo del modelo base interfieren con tareas legítimas (HumanEval 96,95% pass@1 en P1-v2 y P3-v2).
- Razonamiento matemático en japonés: con modo de pensamiento activado y `temperature=0.6`, logra 91% en mgsm ja (P3-v2), adecuado para tutores o asistentes educativos en japonés.
- Investigación sobre ajuste fino multilingüe: la combinación de datasets japoneses e ingleses y la técnica de LoRA en capas 20-39 sirve como referencia metodológica para otros ajustes de idiomas de bajos recursos.
- Despliegue en GPU de consumo con contexto largo: el nivel P4-v2 (10,84 GiB) cabe en una RTX 3090 de 24 GB con margen para el contexto de hasta 524.288 tokens, útil para procesar documentos largos en japonés.
- Evaluación de seguridad y sesgos en modelos abliterated: el modelo permite estudiar el efecto de eliminar los mecanismos de rechazo sobre benchmarks de instrucciones (IFEval) y calidad (ELYZA-tasks-100).

## Benchmarks y rendimiento

Resultados medidos en una NVIDIA GeForce RTX 3090 (24 GB) con YASAKANI 0.7.7, DFlash2 q8, `--max-ctx 524288`:

| Benchmark | Métrica | P1-v2 | P2-v2 | P3-v2 | P4-v2 |
|---|---|---|---|---|---|
| JSQuAD (PPL ↓, n=128) | PPL | 10,973 | 11,052 | 11,046 | 11,686 |
| Inglés y código (PPL ↓, n=32) | PPL | 2,607 | 2,601 | 2,620 | 2,656 |
| JMMLU (n=7.536) | Accuracy | 74,44% | 74,84% | 75,28% | 73,38% |
| JSQuAD val (n=500) | EM / F1 | 81,4% / 91,35% | 81,2% / 91,97% | 82,6% / 92,19% | 81,0% / 91,72% |
| IFEval (n=541) | prompt strict / inst strict | 79,11% / 85,01% | 80,78% / 85,85% | 77,45% / 83,93% | 77,45% / 84,29% |
| mgsm ja (n=100) | Accuracy | 90,0% | 88,0% | 91,0% | 87,0% |
| HumanEval (n=164) | pass@1 | 96,95% | 94,51% | 96,95% | 93,90% |
| ELYZA-tasks-100 (n=100) | Media 1-5 | 3,77 | 3,83 | 3,83 | 3,52 |
| Velocidad `bench --n 512` | tok/s (4 tareas) | 145,2 | 207,4 | 166,2 | 187,3 |
| Velocidad `bench --edit` | tok/s (3 tareas) | 447,2 | 456,8 | 461,1 | 477,0 |

Notas: P3-v2 obtiene el mejor JMMLU, JSQuAD EM/F1 y mgsm; P2-v2 el mejor IFEval prompt strict y la mayor velocidad en `bench --n 512`; P4-v2 la mayor velocidad en `bench --edit`. No hay comparación directa con modelos externos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 10,84 GiB (P4-v2) y 17,92 GiB (P1-v2) solo para los pesos; hay que añadir la caché KV para el contexto elegido (hasta 524.288 tokens) y el borrador DFlash2 q8.
- GPU recomendadas: RTX 3090 de 24 GB es la GPU usada en los benchmarks del autor; cualquier GPU con 24 GB o más (RTX 4090, A100, H100) es adecuada para los niveles P1-v2 a P3-v2; P4-v2 podría caber en GPUs de 16 GB si se reduce el contexto.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con los cuatro niveles; en GPUs de 16 GB solo P4-v2 con contexto reducido.
- Opciones de despliegue: exclusivamente el runtime YASAKANI (versión 0.7.7 usada en los benchmarks) con los formatos `.yskn` y `.yq4`; no hay versiones GGUF, safetensors ni soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 145,2-207,4 tok/s en `bench --n 512` y 447,2-477,0 tok/s en `bench --edit` con DFlash2 q8, greedy y pensamiento desactivado, medidos en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-JP-Enhanced-YASAKANI | 35B totales / 3B activos | 524.288 tokens | Apache 2.0 | YASAKANI `.yskn` / `.yq4` | 82 descargas, 0 likes |
| Qwen4-35B-A3B-Heretic (base) | 35B totales / 3B activos | no disponible | Apache 2.0 (heredada) | no disponible | no disponible |
| Qwen4-35B-A3B-Heretic-JP39-YASAKANI (versión anterior) | 35B totales / 3B activos | no disponible | Apache 2.0 | YASAKANI | no disponible |
| Qwen/Qwen4-35B-A3B (modelo original) | 35B totales / 3B activos | no disponible | Apache 2.0 | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no es posible establecer comparaciones de rendimiento.

## Limitaciones y advertencias

- Modelo abliterated: al eliminar los mecanismos de rechazo, puede generar contenido que otros modelos filtrarían; requiere moderación adicional en producción.
- Riesgo de alucinación no cuantificado: no se han publicado métricas de fidelidad factual ni de calibración.
- Idiomas limitados a japonés e inglés; el rendimiento en español u otros idiomas no está documentado.
- El formato de pesos YASAKANI es propietario y requiere un runtime específico; no es compatible con las herramientas estándar del ecosistema (transformers, llama.cpp, vLLM).
- El repositorio ocupa 83,6 GB y contiene cinco archivos de pesos con el mismo LoRA fusionado; es necesario descargar solo el nivel deseado.
- Adopción muy baja (82 descargas, 0 likes) y fecha de creación en diciembre de 2026; no hay validación independiente de los benchmarks publicados por el autor.
- Los benchmarks se midieron en una única RTX 3090 con configuración greedy en la mayoría de tareas; el rendimiento con muestreo o en otras GPU puede diferir.
- No se documenta el número de tokens de entrenamiento ni la composición exacta del dataset, lo que dificulta evaluar posibles sesgos o contaminación.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base abliterated puede heredar restricciones no documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/xxPetrouchkaxx/Qwen4-35B-A3B-Heretic-JP-Enhanced-YASAKANI
- Versión anterior: https://huggingface.co/xxPetrouchkaxx/Qwen4-35B-A3B-Heretic-JP39-YASAKANI
- Modelo base intermedio: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
