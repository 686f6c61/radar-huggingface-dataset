# SpaceshipCreative/GLiDE-2B-hindsight-v2

## Resumen

GLiDE-2B-hindsight-v2 es un ajuste fino por LoRA del modelo base fastino/GLiDE-2B, desarrollado por SpaceshipCreative. Se trata de un modelo de decisión especializado en el bucle de memoria de agentes del sistema Hindsight, concretamente en la carga de trabajo System One (`/v1/systemone`). No es un modelo generativo de propósito general, sino un clasificador conversacional que decide qué información retener, refrescar o comparar dentro de una memoria de agente, con arquitectura derivada de la familia Qwen 3.5 (etiqueta `qwen3_5`) y pipeline `image-text-to-text`.

El modelo resuelve un problema concreto: la gestión aditiva de memoria en agentes que mantienen páginas de hechos actualizables. La versión v2 cierra las brechas de calibración y cobertura detectadas en v1 frente al modelo de referencia `hs-decide-1-flash`, mejorando de forma notable la detección de hechos nuevos (81,8% a 99,5%) y el refresco de páginas enciclopédicas (85,8% a 99,5%). Emplea 1.881.825.088 parámetros (aproximadamente 1,88B) y un contexto de entrenamiento de 8192 tokens.

Es relevante ahora porque se publica como checkpoint fusionado en bfloat16 listo para servir sin sobrecoste de adaptador, y porque la propia model card lo marca como versión archivada, sustituida por la familia AMMiE-2B (BF16, FP8 y NVFP4) con un motor de inferencia Triton/CUDA específico. Aun así, sigue siendo una referencia útil para entender el pipeline de decisión de Hindsight y como punto de comparación reproducible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen 3.5 (etiqueta `qwen3_5`), ajuste fino LoRA fusionado |
| Parámetros totales | 1.881.825.088 (~1,88B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (longitud de entrenamiento) |
| Tipos de cuantización | BF16 en el checkpoint publicado; adaptador LoRA PEFT (~65 MB) en subcarpeta `lora/` |
| Idiomas soportados | en, zh, es, fr, de, pt, ja, ko |
| Licencia | fastino-community (licencia `other`, enlazada en el repositorio) |
| Formato de pesos | safetensors (`model-00001-of-00001.safetensors`, `readout.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte de fastino/GLiDE-2B, un transformer de aproximadamente 1,88B parámetros con etiqueta de arquitectura `qwen3_5`. Sobre esa base se aplicó un ajuste fino LoRA (PEFT) orientado a tareas de decisión de memoria, que posteriormente se fusionó en un checkpoint bfloat16 con una diferencia máxima de probabilidad de 0.000000 respecto al adaptador original. El repositorio incluye además un archivo `decision_config.json` con temperatura calibrada de 0.95 y un subdirectorio `glide/` para carga mediante `Glide.from_pretrained(...)`.

El entrenamiento de v2 introduce varias innovaciones. Primero, 2.400 ejemplos de refresco de página multi-sección construidos exclusivamente desde `rajpurkar/squad_v2` `train` (442 artículos, disjuntos de validación), emparejando páginas de 2 a 6 párrafos con adiciones del mismo artículo (positivos) y negativos con solapamiento léxico duro al 50% y cruce aleatorio al 50%. Segundo, una pérdida auxiliar de compuerta `page_impact` asimétrica orientada a recall (`--impact-gate-weight 0.50`, `--impact-fn-weight 2.0`, penalizando 2× los hechos perdidos frente a refrescos falsos) con alineación directa de margen `argmax` (`--impact-margin-weight 0.25`). Tercero, ampliación del entrenamiento de recall: `keep_noul` de 800 a más de 3.000 ejemplos (incluyendo negativos conversacionales con relleno como "voila" o "Please continue"), 600 ejemplos listwise `COMPARE_INSTRUCTIONS` y 600 ejemplos de `rank` con pool largo de 20 a 36 candidatos. Se entrenó con `max_len=8192`, `lr=9e-5`, `label_smoothing=0.04` y calibración post-hoc de temperatura (T = 0.95) ajustada sobre el split de desarrollo retenido.

## Capacidades

- Clasificación de decisión conversacional orientada a memoria de agente (mantener, refrescar, comparar, descartar).
- Detección de hechos nuevos en páginas enciclopédicas con soporte multi-sección (2 a 6 párrafos).
- Refresco aditivo de páginas con compuerta asimétrica orientada a recall.
- Ranking listwise de candidatos de memoria (`rank`) con pools largos de 20 a 36 elementos.
- Comparación side-by-side mediante `COMPARE_INSTRUCTIONS` (interfaz `decision_rerank_interface.py`).
- Discriminación de relleno conversacional en tareas pointwise (`keep_noul`).
- Procesamiento de entrada imagen-texto según el pipeline declarado (`image-text-to-text`).
- Soporte multilingüe en en, zh, es, fr, de, pt, ja y ko.
- Integración directa con la pila Docker de Hindsight y con el endpoint `/v1/systemone`.
- No se documenta en la información disponible soporte explícito de tool calling ni de modo de razonamiento extendido.

## Casos de uso

- Memoria de agente a largo plazo en Hindsight: el modelo actúa como System One decidiendo qué hechos nuevos incorporar a las páginas de memoria del agente, con una tasa de detección de hechos nuevos del 99,5% en el conjunto de validación de 220 casos positivos.
- Refresco de bases de conocimiento enciclopédicas: con 99,5% en el benchmark de revisiones de Wikipedia (400 casos retenidos), es adecuado para pipelines que actualizan fichas de entidades a partir de revisiones incrementales sin reescribir la página completa.
- Deduplicación y control de ruido conversacional: los más de 3.000 ejemplos `keep_noul` con negativos de relleno permiten filtrar mensajes como "voila" o "Please continue" antes de escribir en memoria.
- Reranking de candidatos de memoria: los ejemplos `rank` con pools de 20 a 36 candidatos permiten ordenar recuperaciones largas antes de la escritura final en el almacén del agente.
- Evaluación comparativa de sistemas de memoria: sirve como baseline reproducible frente a `hs-decide-1-flash` (0,8B) en las 8 columnas del suite `benchmarks.hindsight.ai/models/decision`.
- Integración en pila Docker de agentes: el checkpoint fusionado permite desplegar sin sobrecoste de adaptador en la pila Hindsight, con `Glide.from_pretrained(...)` y configuración de temperatura ya calibrada.
- Investigación sobre calibración de clasificadores de decisión: el repositorio incluye `temperature_calibration.json`, `eval_history.json` y código de entrenamiento para reproducir el ajuste de temperatura post-hoc.

## Benchmarks y rendimiento

Resultados del suite `benchmarks.hindsight.ai/models/decision` (8 columnas, solo splits de validación y test retenidos, sin solapamiento con entrenamiento):

| Columna del benchmark | hs-decide-1-flash (0,8B) | GLiDE-2B-hindsight-v1 | GLiDE-2B-hindsight-v2 | v2 vs v1 | v2 vs hs-decide-1-flash |
|---|---|---|---|---|---|
| LoCoMo (200 preguntas, R@10 de ≤300) | 95,0 | 96,0 | 96,5 | +0,5 | +1,5 |
| LongMemEval (40 preguntas, R@10 de ≤300) | 100,0 | 97,5 | 97,5 (39/40) | 0,0 | −2,5 |
| Wikipedia revisions (400 casos retenidos) | 96,2 | 85,8 | 99,5 | +13,7 | +3,3 |
| Refreshes skipped (90 casos negativos) | 90,0 | 98,9 | 98,9 | 0,0 | +8,9 |
| New facts caught (220 casos positivos) | 97,3 | 81,8 | 99,5 | +17,7 | +2,2 |
| Dialogue NLI (verified_test, 400 pares) | 79,2 | 94,5 (según delta +15,3 de v1) | no disponible en el extracto | no disponible | no disponible |

El extracto de la model card se interrumpe en la fila de Dialogue NLI, por lo que los valores de v2 para esa columna y para las restantes no están disponibles en la información proporcionada. Los deltas de v1 frente a `hs-decide-1-flash` citados en el texto son +15,3 en Dialogue NLI, +19,0 en Reflect, +8,9 en Refreshes skipped y +18,0 o más en Decision Index.

## Requisitos de hardware

- VRAM estimada: en BF16, aproximadamente 3,8 GB solo para pesos (1,88B × 2 bytes), más overhead de activaciones y KV cache; el repositorio ocupa 3,9 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 con contexto moderado; A100, H100 o L40S para servir la pila completa de Hindsight junto con modelos complementarios.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090 con margen amplio en BF16; el adaptador LoRA (~65 MB) permite además servir sobre el base sin duplicar pesos.
- Opciones de despliegue: `transformers` con `Glide.from_pretrained(...)`, pila Docker de Hindsight (recetas en `github.com/SpaceshipCreative/hindsight-models`), y el motor AMMiE-2B-Inference-Engine para la generación sucesora (no aplicable a este checkpoint archivado). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles para este checkpoint. El motor AMMiE-2B-Inference-Engine reporta hasta 147,1K tok/s y 3,62 ms en la generación sucesora, pero esos números no son extrapolables a este modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLiDE-2B-hindsight-v2 | ~1,88B | 8192 | Decisión de memoria de agente (Hindsight System One) | fastino-community | Hugging Face, checkpoint fusionado BF16 + LoRA |
| GLiDE-2B-hindsight-v1 | ~1,88B | no disponible | Igual, versión previa | fastino-community | Hugging Face |
| hs-decide-1-flash | 0,8B | no disponible | Decisión de memoria de agente (referencia) | no disponible | no disponible |
| AMMiE-2B | ~2B (según nombre) | no disponible | Sucesor de la familia, con motor Triton/CUDA | no disponible | Hugging Face (BF16, FP8, NVFP4-QAD) |

En rendimiento, v2 supera a `hs-decide-1-flash` en LoCoMo (+1,5), Wikipedia revisions (+3,3), Refreshes skipped (+8,9) y New facts caught (+2,2), y queda por debajo en LongMemEval (−2,5). Frente a v1, la mejora es muy amplia en Wikipedia revisions (+13,7) y New facts caught (+17,7).

## Limitaciones y advertencias

- Modelo archivado: la propia model card lo marca como sustituido por AMMiE-2B; no recibirá actualizaciones y se recomienda migrar para producción.
- Es un modelo de decisión especializado, no un generador de propósito general; su uso fuera del bucle de memoria de Hindsight no está validado.
- Licencia `fastino-community` (categoría `other`): es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso comercial.
- Riesgo de alucinación en la clasificación de hechos: aunque la pérdida asimétrica penaliza 2× los hechos perdidos, el sesgo hacia recall puede producir refrescos falsos en dominios con solapamiento léxico alto no representado en entrenamiento.
- Cobertura de idiomas declarada (8 idiomas) pero sin benchmarks por idioma publicados; el rendimiento fuera del inglés no está cuantificado.
- Contexto de 8192 tokens: páginas o conversaciones más largas requieren truncado o segmentación, lo que puede degradar la decisión.
- LongMemEval muestra una ligera regresión frente a `hs-decide-1-flash` (97,5 frente a 100,0), lo que sugiere menor robustez en memoria de largo plazo pura.
- El extracto de benchmarks está incompleto; no se pueden verificar las columnas restantes (Dialogue NLI, Reflect, Decision Index) para v2.
- No se documenta soporte de tool calling, agentes multi-paso ni modo de razonamiento extendido, por lo que no debe asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SpaceshipCreative/GLiDE-2B-hindsight-v2
- Modelo base: https://huggingface.co/fastino/GLiDE-2B
- Versión previa v1: https://huggingface.co/SpaceshipCreative/GLiDE-2B-hindsight-v1
- Sucesor AMMiE-2B (BF16): https://huggingface.co/SpaceshipCreative/AMMiE-2B
- Sucesor AMMiE-2B (FP8): https://huggingface.co/SpaceshipCreative/AMMiE-2B-FP8
- Sucesor AMMiE-2B (NVFP4-QAD): https://huggingface.co/SpaceshipCreative/AMMiE-2B-NVFP4-QAD
- Motor de inferencia AMMiE-2B: https://github.com/SpaceshipCreative/AMMiE-2B-Inference-Engine
- Repositorio de recetas, Dockerfiles, benchmarks y entrenamiento: https://github.com/SpaceshipCreative/hindsight-models
- Modelo de embeddings complementario: https://huggingface.co/SpaceshipCreative/harrier-oss-v1-0.6b-hindsight-v1
- Modelo de embeddings Spaceship-Embed: https://huggingface.co/SpaceshipCreative/Spaceship-Embed
- Modelo de reranking Vetti-Rerank-1.5B: https://huggingface.co/SpaceshipCreative/Vetti-Rerank-1.5B
- Hindsight (sitio): https://hindsight.ai
- Hindsight (repositorio): https://github.com/hindsightai/hindsight
- Honcho (sitio): https://honcho.dev
- Honcho (repositorio): https://github.com/plastic-labs/honcho
- Suite de benchmarks de decisión: https://benchmarks.hindsight.ai/models/decision
- Script de evaluación: https://github.com/SpaceshipCreative/hindsight-models/blob/main/benchmarks/eval_decision_suite.py
- Licencia: https://huggingface.co/SpaceshipCreative/GLiDE-2B-hindsight-v2/blob/main/LICENSE
- Paper referenciado: arXiv:2611.26509
