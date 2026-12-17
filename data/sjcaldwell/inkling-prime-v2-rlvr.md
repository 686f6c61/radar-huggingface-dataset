# SJCaldwell/inkling-prime-v2-rlvr

## Resumen

Inkling-Prime v2 (RLVR) es un adaptador LoRA publicado por SJCaldwell sobre el modelo base `thinkingmachines/Inkling-2-Mini`, orientado a la orquestación de agentes de larga duración mediante un patrón de Recursive Language Model (RLM) y a tareas de programación multi-turno. El adaptador se ha entrenado específicamente para el agente `PrimeIntellect-ai/prime-agent` y se sirve de forma nativa con vLLM mediante `--enable-lora`, sin necesidad de fusionar pesos.

El checkpoint corresponde al paso 25 de la fase Stage 3b (RLVR multi-turno en línea) de un pipeline de post-entrenamiento que combina Dr. GRPO, CISPO y una penalización KL (`beta=0.005`) anclada a los pesos de un SFT previo. Los tensores LoRA (288 en total, `r=32`, `alpha=32`, solo en capas de atención) están remapeados a `base_model.model.model.llm.*` para compatibilidad directa con el servidor LoRA de vLLM.

Su relevancia radica en los resultados declarados por el autor sobre el benchmark `OOLONG-Pairs` a 32K de contexto: pasa del 47,31% del modelo base al 88,98%, con una reducción del 40% en llamadas a herramientas y del 45% en tiempo de pared mediano, sin degradación apreciable en `CodeQA` ni `BrowseComp-Plus`. El repositorio ocupa 0,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer `thinkingmachines/Inkling-2-Mini`; LoRA solo en atención, `r=32`, `alpha=32`, 288 tensores |
| Parametros totales | No disponible (depende del modelo base; el adaptador ocupa 0,1 GB en disco) |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | 131.072 tokens en la configuración de servicio declarada (`--max-model-len 131072`) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización aplicaría al modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), librería `peft` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 32 aplicado exclusivamente a las capas de atención del modelo base `thinkingmachines/Inkling-2-Mini`. Los 288 tensores del adaptador están remapeados al prefijo `base_model.model.model.llm.*` para que vLLM los cargue con `--enable-lora --max-lora-rank 32`. No se modifican las capas MLP ni los embeddings, lo que mantiene el coste de memoria adicional muy bajo (0,1 GB en disco).

El post-entrenamiento se estructura en tres fases. La Stage 1 y 2 (checkpoint `inkling-prime-v1`) aplican Dr. GRPO y CISPO multi-turno con KL `k1` sobre tareas de programación de Harbor (`TermGrade`, `Scale800`), auditorías RLM y limpieza de esquemas de herramientas en el primer turno, alcanzando un 0,0% de tasa de herramientas desconocidas en el turno 1. La Stage 3a es un SFT de arranque en frío con 27 trazas verificadas por ejecución, generadas por `thinkingmachines/Inkling-2-Small`, con eliminación de un andamiaje temporal de RLM mediante empalme exacto de prefijos TITO (`lr=1.5e-4`, 20 pasos), lo que elimina el busy-polling con `asyncio.sleep()` (de 20/20 a 0/20 en `OOLONG` y `OOLONG-Pairs`). La Stage 3b, que corresponde a este checkpoint, es RLVR multi-turno en línea con KL `k1` (`beta=0.005`) anclada a los pesos del SFT, Dr. GRPO y CISPO (`0.2/0.28`), `lr=2e-5`, `lag=1` y 32 episodios por paso (`8×4`) sobre una mezcla estratificada en 7 cubos: tareas sintéticas de RLM map-reduce (lineal, pares y multi-salto), entrenamiento de subagentes de profundidad 1 (`2/8`), control negativo de enrutamiento en línea (`1/8`) y retención de programación de Harbor (`2/8`).

## Capacidades

- Orquestación de agentes de larga duración con el patrón Recursive Language Model (RLM) sobre `prime-agent`.
- Programación multi-turno con uso de herramientas y esquemas de herramientas consistentes (0,0% de herramientas desconocidas en el turno 1 sobre 40 tareas).
- Razonamiento sobre contextos extensos: 131.072 tokens en servicio, con tareas de tipo map-reduce y multi-salto.
- Entrenamiento específico para subagentes de profundidad 1 y enrutamiento en línea entre subagentes.
- Generación de texto (`pipeline_tag: text-generation`).
- Compatibilidad nativa con vLLM mediante LoRA dinámico (`--enable-lora`), con parsers de herramientas y de razonamiento específicos de Inkling.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento: el autor configura `--reasoning-parser inkling` en vLLM, lo que indica soporte de etiquetas think, aunque no se detalla su comportamiento.

## Casos de uso

- Orquestación de agentes de investigación sobre corpus grandes: el adaptador está entrenado para el patrón RLM de `prime-agent`, de modo que puede descomponer consultas sobre documentos de millones de caracteres (como en `BrowseComp-Plus`, con unos 4,2M de caracteres y 100 documentos) en subtareas map-reduce ejecutadas por subagentes.
- Programación asistida en pipelines de CI/CD: el checkpoint conserva la retención de programación de Harbor (`2/8` de la mezcla de entrenamiento) y mantiene el 80,0% en `CodeQA`, por lo que es adecuado para tareas de edición de código con uso de herramientas en entornos de ejecución verificada.
- Auditoría y análisis de repositorios extensos: con 131K de contexto y entrenamiento en tareas de auditoría RLM, puede recorrer árboles de archivos y resumir hallazgos en varios turnos.
- Agentes de búsqueda y recuperación multi-salto: la mezcla de entrenamiento incluye tareas sintéticas de multi-hop research, útil para encadenar consultas y sintetizar respuestas con citas de documentos.
- Evaluación comparativa de agentes: el adaptador sirve como referencia reproducible para medir el efecto del RLVR multi-turno frente al modelo base y al checkpoint `v1` en `OOLONG-Pairs`, `OOLONG`, `CodeQA` y `BrowseComp-Plus`.
- Despliegue con LoRA dinámico en producción: al servirse con `--enable-lora` sobre una única instancia de `Inkling-2-Mini` en una H100, permite alternar entre el modelo base y el adaptador sin duplicar el peso completo del modelo.
- Control de coste en agentes: la reducción declarada del 40% en llamadas a herramientas y del 45% en tiempo de pared mediano en `OOLONG-Pairs` lo hace adecuado para flujos agénticos con presupuesto de latencia ajustado.

## Benchmarks y rendimiento

Evaluación declarada por el autor con el binario sin modificar de `prime-agent`, prompt de sistema literal, `--limit 10 --concurrency 4 --timeout 420`, servido en 1×H100 con vLLM a 131K de contexto:

| Benchmark (N=10 cada uno) | Base (`Inkling-2-Mini`) | `v1` | Stage 3a SFT | `v2-rlvr` (este modelo) |
|---|---:|---:|---:|---:|
| `OOLONG-Pairs` (32K, F1 $O(N^2)$) | 47,31% (420,0 s) | 64,47% (348,9 s) | 54,40% (250,6 s) | 88,98% (232,9 s) |
| `CodeQA` (~3,4M caracteres) | 80,0% (25,1 s) | 80,0% (32,3 s) | 80,0% (20,9 s) | 80,0% (33,5 s) |
| `BrowseComp-Plus` (100 docs, ~4,2M caracteres) | 90,0% (60% exacto) | 80,0% (80% exacto) | 80,0% (70% exacto) | 80,0% (70% exacto) |
| `OOLONG` (131K, $O(N)$) | 0,0% | 0,0% | 0,0% | 0,0% |
| Errores de herramienta / herramienta desconocida en turno 1 (40 tareas) | 0,42% / 2,5% | 0,0% / 0,0% | 0,0% / 0,0% | 0,0% / 0,0% |

Notas del autor: 10/10 resueltos en `OOLONG-Pairs` (+41,7 puntos sobre el base, +24,5 sobre `v1`), con reducción del 40% en llamadas a herramientas (231 → 138) y del 45% en tiempo de pared mediano (420,0 s → 232,9 s). `OOLONG` a 131K permanece en 0,0% en todos los checkpoints, lo que indica que el adaptador no resuelve esa tarea concreta. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB en disco; la VRAM de inferencia la determina el modelo base `Inkling-2-Mini` y la longitud de contexto configurada.
- Configuración de referencia del autor: 1×H100 con vLLM y `--max-model-len 131072`, lo que implica un consumo de VRAM elevado por la caché KV a 131K tokens.
- No se dispone de datos de VRAM exacta ni de requisitos para cuantizaciones del modelo base.
- Cabe en GPU de consumo solo si el modelo base y la longitud de contexto lo permiten; no hay datos en la información proporcionada para confirmar modelos concretos como RTX 4090.
- Despliegue recomendado: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules inkling-prime-v2-rlvr=SJCaldwell/inkling-prime-v2-rlvr --enable-auto-tool-choice --tool-call-parser inkling --reasoning-parser inkling --max-model-len 131072`.
- Otros motores (llama.cpp, Ollama, TGI) no están documentados para este adaptador en la información disponible.
- Latencia y throughput: no se publican cifras de throughput; sí los tiempos de pared medianos por tarea en la tabla de benchmarks (232,9 s en `OOLONG-Pairs`, 33,5 s en `CodeQA`, 70% de exactitud en `BrowseComp-Plus`).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Resultado `OOLONG-Pairs` | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `SJCaldwell/inkling-prime-v2-rlvr` (este) | LoRA sobre `Inkling-2-Mini` | Adaptador de 0,1 GB | 131K | 88,98% | Apache 2.0 | Hugging Face (0 descargas) |
| `SJCaldwell/inkling-prime-v2-ruler` | Checkpoint hermano (Episode-Level Agentic RULER) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| `SJCaldwell/inkling-prime-v1` | LoRA predecesor | No disponible | No disponible | 64,47% | No disponible | Hugging Face |
| `thinkingmachines/Inkling-2-Mini` | Modelo base | No disponible | 131K en servicio | 47,31% | No disponible | Hugging Face |
| `thinkingmachines/Inkling-2-Small` | Modelo base de mayor tamaño | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de parámetros, contexto ni benchmarks de los modelos base y hermanos en la información proporcionada, por lo que la comparación se limita a los resultados declarados por el autor.

## Limitaciones y advertencias

- El adaptador no resuelve `OOLONG` a 131K: el resultado es 0,0% en todos los checkpoints evaluados, incluido este.
- En `BrowseComp-Plus` el modelo base obtiene 90,0% frente al 80,0% de este adaptador, por lo que hay una pérdida de 10 puntos en esa tarea pese a la mejora en exactitud de respuesta (60% → 70%).
- Las evaluaciones son de N=10 por benchmark y las ha realizado el propio autor con el binario de `prime-agent`; no hay validación independiente.
- El adaptador está entrenado específicamente para el agente `PrimeIntellect-ai/prime-agent` y su prompt de sistema; su comportamiento fuera de ese entorno no está documentado.
- Al ser un LoRA de solo atención, no modifica MLP ni embeddings; capacidades que dependan de esas capas no se ven alteradas respecto al modelo base.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del adaptador.
- La licencia del adaptador es Apache 2.0, pero no se detalla la licencia del modelo base `Inkling-2-Mini`, que condiciona el uso comercial del conjunto.
- El repositorio no registra descargas ni likes, y el checkpoint corresponde a un paso intermedio (Step 25) de una fase de entrenamiento, no a un lanzamiento estable.
- La configuración de servicio a 131K de contexto exige hardware de gama alta (H100 en la referencia del autor) y no hay datos de cuantización para reducir requisitos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SJCaldwell/inkling-prime-v2-rlvr
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Predecesor `v1`: https://huggingface.co/SJCaldwell/inkling-prime-v1
- Checkpoint hermano `v2-ruler`: https://huggingface.co/SJCaldwell/inkling-prime-v2-ruler
- Código de entrenamiento y evaluación: https://github.com/SJCaldwell/inkling-prime-rl
- Agente `prime-agent`: https://github.com/PrimeIntellect-ai/prime-agent
