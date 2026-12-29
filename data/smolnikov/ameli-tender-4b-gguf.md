# smolnikov/Ameli-Tender-4B-GGUF

## Resumen

Ameli-Tender-4B v1.0 (GGUF) es un modelo especializado en la auditoría de avisos de contratación pública rusa (EIS, sistemas 44-FZ y 223-FZ), desarrollado por Smolnikov Research. Parte del modelo base Ameli-4B v1.0.1-soup y se distribuye en formato GGUF con cuantizaciones Q8_0, Q4_K_M y dos proyectores de visión (Q8_0 y BF16).

El modelo resuelve una tarea acotada: dado el texto estructurado de una licitación rusa, devuelve una tarjeta JSON estricta y anclada al texto de entrada con la clasificación de la ley aplicable, tipo de procedimiento, indicadores de barreras de entrada, puntuación `barrier_points` y nivel `barrier_level` (low/medium/high). La evaluación publicada en un conjunto OOD de 200 casos con `customer_inn` disjunto reporta un 100% en validez JSON, esquema, precisión de ley y de procedimiento, y una consistencia aritmética del 94,0% en Q8_0.

Es relevante porque combina un tamaño de 4.326.350.848 parámetros con soporte nativo de MTP (multi-token prediction), visión preservada y licencia Apache-2.0, lo que permite desplegarlo en hardware modesto o en GPU de consumo mediante `llama.cpp`. La model card documenta que el ajuste específico eleva la precisión en la tarea de licitación frente al modelo base sin ajustar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Ameli-4B v1.0.1-soup; GGUF con MTP nativo y proyector de visión) |
| Parámetros totales | 4.326.350.848 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la ficha; el ejemplo de despliegue usa `-c 32768` y la evaluación general `-c 49152` |
| Tipos de cuantización | Q8_0 (4,61 GB), Q4_K_M (2,88 GB); proyectores de visión Q8_0 (367 MB) y BF16 (676 MB) |
| Idiomas soportados | ruso (`ru`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del transformer más allá de que el modelo base es Ameli-4B v1.0.1-soup, con MTP nativo de 15 tensores preservados y capacidad de visión (el autor reporta un smoke test de visión 5/5 sobre Q8_0 y Q4_K_M). El checkpoint GGUF mantiene el proyector multimodal separado (`mmproj`), con variantes Q8_0 y BF16. La cuantización Q4_K_M emplea imatrix con embeddings, salida y capas SSM en Q6_K.

El ajuste se realizó exclusivamente sobre avisos públicos rusos del EIS (44-FZ y 223-FZ) más datos sintéticos de verificación documental: 1.428 ejemplos de entrenamiento (603 de `eis_44fz`, 565 de `eis_223fz`, 260 de `ru_doc_verify`) y 200 casos de evaluación OOD con `customer_inn` disjunto. El autor indica que la auditoría del conjunto de datos resultó ACCEPT, con 0 solapamientos entre particiones, 0 avisos y 0 datos privados o de clientes. No se informa del número total de tokens de entrenamiento, de la composición completa del dataset ni de si se empleó RLHF o DPO.

## Capacidades

- Clasificación de la ley de contratación aplicable (44-FZ frente a 223-FZ) y del tipo de procedimiento.
- Evaluación de indicadores de barrera de entrada estrictamente a partir del texto del aviso, con instrucción explícita de no inventar anexos ausentes.
- Cálculo de `barrier_points` y `barrier_level` (low/medium/high) con consistencia aritmética autoregresiva reportada del 94,0% en Q8_0.
- Generación de salida estructurada en JSON estricto, con 100% de validez y conformidad de esquema en el conjunto OOD evaluado.
- Capacidad de visión preservada (OCR de documentos rusos e ingleses, smoke test 5/5).
- Soporte de etiquetas think en el formato de razonamiento `deepseek` de `llama-server`.
- Capacidad conversacional y de generación de texto general heredada del modelo base.
- Capacidad de generación de código (HumanEval 73,8% en Q8_0; 78,0% en Q4_K_M) y seguimiento de instrucciones (IFEval prompt-strict 71,35% en Q8_0).
- Soporte de MTP nativo mediante decodificación especulativa en `llama.cpp` (`--spec-type draft-mtp`).

## Casos de uso

- Auditoría automática de avisos del EIS: procesar avisos 44-FZ/223-FZ y generar la tarjeta JSON de riesgo y barreras para triaje previo por el departamento jurídico. El esquema estricto y la precisión de clasificación de ley (100% en el conjunto OOD) lo hacen apto para integraciones donde se requiere salida parseable.
- Filtrado de barreras de entrada en un pipeline de licitaciones: aplicar el modelo a cada aviso descargado para descartar procedimientos con `barrier_level` alto antes de que un analista humano revise. La evaluación reporta 99,5-100% en flags y barrier_score según cuantización.
- Integración en un agente de procurement: exponer el modelo como herramienta detrás de un framework de agentes, donde el agente recupera avisos del EIS y llama al modelo para obtener el scorecard. Su capacidad conversacional y el soporte de tool calling del modelo base permiten el patrón multi-paso.
- Verificación documental con OCR: usar el proyector de visión para extraer datos de PDFs o escaneos de licitaciones rusas y pasar el texto extraído al modelo. La preservación de visión 5/5 en Q8_0 y Q4_K_M permite despliegue en una sola GPU.
- Despliegue en infraestructura modesta: con cuantización Q4_K_M (2,88 GB) más proyector Q8_0 (367 MB) se puede servir en una GPU de consumo o en CPU, con una precisión prácticamente idéntica a Q8_0 (diferencias de 0,5 puntos porcentuales).
- Extracción estructurada para bases de datos: poblar tablas con la clasificación de ley, procedimiento y nivel de barrera sin postprocesado heurístico, gracias al 100% de `json_valid` y `schema_ok`.
- Detección de requisitos discriminatorios en el pliego: usar los flags de barrera para generar alertas en paneles internos de cumplimiento, con la garantía de que el modelo no alucina anexos que no aparecen en el texto.

## Benchmarks y rendimiento

Evaluación OOD (`n = 200`, `customer_inn` disjunto, `llama-server`, `temperature=0.0`):

| Modelo / cuantización | Tamaño | `json_valid` | `schema_ok` | `law_acc` | `proc_acc` | `arith_ok` | `flags_acc` | `barrier_points` | `barrier_level` | Visión |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Ameli-Tender-4B v1.0 (Q8_0) | 4,61 GB | 100,0% | 100,0% | 100,0% | 100,0% | 94,0% | 100,0% | 100,0% | 100,0% | 5/5 |
| Ameli-Tender-4B v1.0 (Q4_K_M) | 2,88 GB | 100,0% | 100,0% | 100,0% | 100,0% | 93,5% | 99,93% | 99,5% | 99,5% | 5/5 |
| Ameli-4B v1.0.1-soup (Q4_K_M, base) | 2,88 GB | 98,5% | 85,5% | 98,5% | 11,5% | 0,0% | 27,5% | 33,0% | 31,0% | no disponible |

Retención general (Kaggle 2x T4, `llama-server`, `-c 49152`, `temperature=0.0`):

| Modelo / cuantización | IFEval prompt-strict (loose) | IFEval inst-strict (loose) | IFBench prompt-strict (loose) | IFBench inst-strict | HumanEval / HumanEval+ |
|---|---:|---:|---:|---:|---:|
| Ameli-Tender-4B v1.0 (Q8_0) | 71,35% (75,05%) | 78,42% (81,41%) | 19,00% (22,33%) | 21,22% | 73,8% / 69,5% |
| Ameli-Tender-4B v1.0 (Q4_K_M) | 69,69% (72,46%) | 77,70% (79,86%) | 20,67% (24,33%) | 22,97% | 78,0% / 72,6% |
| Ameli-4B v1.0.1-soup (Q4_K_M, base) | 73,01% | no disponible | 22,33% | no disponible | 78,7% / 72,0% |

El autor señala que Q4_K_M obtiene mejores resultados en IFBench y HumanEval+ que Q8_0 por cadenas think más cortas bajo límites fijados de tokens (8192/4096) en esa evaluación.

## Requisitos de hardware

- VRAM estimada: Q8_0 alrededor de 4,6 GB para pesos más overhead de contexto KV (con `-ctk q8_0 -ctv q8_0` y 32K de contexto se añaden varios cientos de MB a 1-2 GB según la configuración); Q4_K_M alrededor de 2,9 GB. Sumar 367 MB (proyector Q8_0) o 676 MB (BF16) si se usa visión.
- GPU recomendadas: cualquier GPU con 8 GB o más para Q8_0 con contexto medio; 6 GB para Q4_K_M sin visión; A100/H100 sobran para banyak throughput pero el tamaño del modelo hace que sea innecesario salvo despliegue en producción con muchas réplicas.
- Cabe en GPU de consumo: sí, RTX 3060 12 GB, RTX 4070, RTX 4090 y similares funcionan sin problemas con Q8_0 y visión; tarjetas de 8 GB limitan el contexto en Q8_0.
- Opciones de despliegue: `llama.cpp` (servidor `llama-server` con soporte de MTP y proyector de visión), Ollama (importando el GGUF), integración compatible con endpoints OpenAI al usar `llama-server`. vLLM y TGI no tienen soporte GGUF nativo, por lo que se requeriría otro formato no publicado en esta ficha.
- Latencia y throughput: no disponibles en la información proporcionada. El autor usa decodificación especulativa MTP (`--spec-type draft-mtp --spec-draft-n-max 3`) para acelerar, pero no publica cifras de tokens por segundo.
- Verificación de integridad: el repositorio incluye `sha256sums.txt` para validar los archivos descargados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tarea de licitación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ameli-Tender-4B v1.0 (Q8_0) | 4.326.350.848 | no disponible (se usa a 32K/49K) | 100% en 7 métricas categóricas y barrier_score; 94,0% arith_ok | Apache-2.0 | Hugging Face GGUF |
| Ameli-Tender-4B v1.0 (Q4_K_M) | 4.326.350.848 | no disponible | 100% en 6 métricas; 99,5-99,93% en flags/barrier | Apache-2.0 | Hugging Face GGUF |
| Ameli-4B v1.0.1-soup (base, Q4_K_M) | misma base | no disponible | 11,5% proc_acc, 0% arith_ok en la tarea específica | Apache-2.0 | Hugging Face GGUF |

No se dispone de datos sobre modelos comparables de otros desarrolladores especializados en licitaciones rusas 44-FZ/223-FZ en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en ruso (`ru`); no hay datos sobre su rendimiento en castellano u otros idiomas.
- La evaluación OOD se realizó con 200 casos y `customer_inn` disjunto, pero no hay validación en una distribución distinta de la del propio dominio (por ejemplo, avisos modificados por errores OCR o formatos del EIS distintos a los del dataset).
- El entrenamiento se realizó sobre 1.428 ejemplos; el tamaño reducido del conjunto puede limitar la generalización fuera de los tipos de procedimiento representados.
- La model card insiste en evaluar las barreras solo a partir del texto presente y no inventar anexos, lo que indica que el modelo puede alucinar ante avisos incompletos si no se le instruye debidamente o si los anexos no están incluidos en el prompt.
- El rendimiento de Q8_0 y Q4_K_M difiere en tareas generales (IFEval, IFBench, HumanEval+), aunque para la tarea de licitación ambas están muy próximas entre sí.
- El despliegue con MTP y formato de razonamiento `deepseek` depende de versiones de `llama.cpp` que soporten `--spec-type draft-mtp` y `--reasoning-format deepseek`.
- Licencia Apache-2.0: permite uso comercial sin restricciones relevantes, siempre que se conserve el aviso de licencia y atribución a Smolnikov Research (revisar `LICENSE` y `NOTICE`).
- No se publican datos de latencia ni throughput, ni análisis de sesgos más allá del dominio específico de contratación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smolnikov/Ameli-Tender-4B-GGUF
- Hub Ameli: https://huggingface.co/smolnikov/ameli
- Colección de modelos Ameli para ruso multimodal y agentes: https://huggingface.co/collections/smolnikov/ameli-russian-multimodal-agentic-models-6b16ce3c5dc8a72960567fc1
- Informe de evaluación: `benchmarks_tender.json` (incluido en el repositorio del modelo)
- Checksums: `sha256sums.txt` (incluido en el repositorio del modelo)
