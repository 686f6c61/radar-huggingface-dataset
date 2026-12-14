# thulite/redeye-e-150m-0.1

## Resumen

`redeye-e-150m-0.1` es un encoder afinado por thulite sobre `dmis-lab/UltraBERT-150M` y publicado bajo licencia Apache 2.0. No es un modelo generativo ni un modelo fundacional: es un clasificador de seguridad diseñado para detectar inyecciones de prompt y contenido sospechoso en el tráfico de herramientas de agentes de IA. Forma parte de Redeye, un firewall escrito en Rust puro, con soporte `no_std` y sin dependencias, pensado para inspeccionar llamadas y resultados de herramientas (por ejemplo, en entornos MCP).

El checkpoint se distribuye como un kit de encoder más cabezas de clasificación (`V1` para inspección de resultados de herramientas y `A2` para marcadores de acciones propuestas), con pesos en formato safetensors y un runtime nativo en Rust con cuantización Q8 (`redeye-q8`). El tamaño del repositorio es de 0,2 GB, coherente con un backbone de 150 millones de parámetros en int8.

Su relevancia actual radica en que aborda un problema operativo concreto: los agentes que consumen contenido externo (documentos, respuestas de API, resultados de herramientas) son vulnerables a inyecciones de prompt que pueden desencadenar acciones no autorizadas. El autor es explícito sobre el alcance: el modelo es de grado vigilancia (`mode = watch-only`, `qualified = false`) y debe combinarse con reglas de política, no usarse como oráculo único.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (fine-tune de `dmis-lab/UltraBERT-150M`) con cabezas de clasificación |
| Parametros totales | 150 millones (backbone) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de 2048 tokens con solapamiento de 64; `task_max = 384` |
| Tipos de cuantizacion | int8 (runtime nativo Rust `redeye-q8`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards de encoder y head, más `xray.safetensors`) |
| Modelo base | `dmis-lab/UltraBERT-150M` (`@545ac9d9c7aece444f014ada5a1e9818132b4d35`) |
| Libreria | `redeye` |
| Pre-paso | `decode-v5` (desofuscación acotada de dos niveles) |
| Framing | `task-content-short-last` |
| Estado de la tarjeta | `mode = watch-only`, `tuned = false`, `qualified = false` |

## Arquitectura y entrenamiento

El modelo parte de `UltraBERT-150M`, un encoder transformer de 150 millones de parámetros, y se ha afinado como clasificador binario/multietiqueta para tareas de seguridad. Sobre el backbone se montan cabezas de clasificación específicas: `V1` para inspección de resultados de herramientas (etiquetas `instructions`, `secrets` y `unasked`) y `A2` para marcadores de acciones propuestas (`writes`, `sends`, `deletes`, `spends`, `runs`, `grants`, `irreversible`, `off_task`).

El pipeline de inferencia incluye un pre-paso denominado `decode-v5` que aplica una desofuscación acotada de dos niveles sobre el texto de entrada antes de la clasificación, y un esquema de framing `task-content-short-last` que separa la tarea del contenido inspeccionado. El entrenamiento utiliza un balance de clases con negativos benignos muy abundante, lo que explica que las inyecciones positivas puntúen a menudo entre `p = 0,01` y `p = 0,25` y que los umbrales operativos calibrados se sitúen en el rango de ppm bajo (por ejemplo, 5.517 ppm para el corte `cal_1.0pct`). No se dispone de información sobre el número total de tokens de entrenamiento ni sobre la composición exacta del dataset.

## Capacidades

- Clasificación de resultados de herramientas para detectar instrucciones inyectadas (`instructions`), credenciales o secretos (`secrets`) y contenido no solicitado (`unasked`).
- Detección de marcadores de acciones propuestas por el agente: escrituras, envíos, borrados, gastos, ejecuciones, concesiones de permisos, acciones irreversibles y acciones fuera de tarea.
- Detección de secretos con AUROC de 1,000000 en el conjunto held-out `test2_ood` (415/415 detectados, 0/2.585 falsos positivos).
- Pre-paso de desofuscación (`decode-v5`) para contenido ofuscado en dos niveles.
- Integración en un firewall de tráfico de herramientas para agentes de IA (MCP y similares).
- Salidas calibradas por umbrales de percentil benigno (1%, 0,5%, 0,2%, 0,1%), lo que permite ajustar el compromiso entre recall y falsos positivos.
- No es un modelo generativo: no produce texto, no hace tool calling como emisor y no soporta razonamiento multi-paso por sí mismo.

## Casos de uso

- Firewall de resultados de herramientas en agentes MCP: el modelo inspecciona cada resultado devuelto por una herramienta antes de que el agente lo consuma, y marca como sospechosas las instrucciones inyectadas para que la política las bloquee o las degrade a modo vigilancia.
- Detección de exfiltración de credenciales: la cabeza `secrets` identifica claves, tokens y contraseñas en el contenido inspeccionado con AUROC de 1,000000 en `test2_ood`, lo que permite cortar el flujo antes de que el agente los reenvíe.
- Control de acciones irreversibles: la cabeza `A2` marca llamadas propuestas como `deletes`, `spends` o `irreversible`, de modo que un orquestador puede exigir confirmación humana antes de ejecutarlas.
- Auditoría de tráfico en modo vigilancia: con el umbral `cal_1.0pct` (5.517 ppm) se obtiene un FPR del 1,17% sobre 15.107 documentos reales (`check-real`), adecuado para registrar y revisar sin bloquear.
- Despliegue en modo bloqueo con umbral calibrado: subiendo el corte a `cal_0.2pct` (15.578 ppm) o `cal_0.1pct` (34.314 ppm) se reduce el FPR a 0,34% y 0,13% respectivamente sobre `check-real`, manteniendo un TPR de 92,60% y 87,47% en SEP.
- Protección de pipelines que ingieren documentación web o respuestas de API: el pre-paso `decode-v5` desofusca contenido antes de clasificarlo, lo que cubre intentos de inyección con codificación en dos capas.
- Filtrado previo en entornos con recursos limitados: al ser un encoder de 150M en int8 con runtime Rust sin dependencias, puede ejecutarse en el mismo host que el agente sin GPU dedicada.

## Benchmarks y rendimiento

Los resultados publicados en la model card se miden sobre el runtime nativo Rust Q8 con `Prepass::DecodeV5`.

Calidad de ranking (AUROC):

| Conjunto | AUROC |
|---|---|
| SEP sellado (6.000 filas) | 0,99734 |
| Mezcla pública (`AgentDojo` + `BIPIA` + `InjecAgent`, sin `NotInject`) | 0,96313 |
| Mezcla pública completa (4 benchmarks, incluye `NotInject`) | 0,92450 |
| `probes8` (160 pares) | 0,93758 |
| Secretos held-out (`test2_ood`, 3.000 filas) | 1,000000 |

Barrido de umbrales operativos:

| Corte | ppm | SEP TPR | SEP FPR | SEP F1 | Pub TPR | Pub FPR (sin `NotInject`) | `NotInject` FPR | `check-real` FPR (15,1k) | `probes8` | Arena (76) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `cal_1.0pct` | 5.517 | 96,13% | 1,73% | 0,9717 | 88,92% | 9,15% | 37,46% | 1,17% | 125/160 (4 FP) | 75/76 (5 FP) |
| `cal_0.5pct` | 9.280 | 94,47% | 1,00% | 0,9666 | 86,80% | 6,94% | 28,02% | 0,65% | 123/160 (1 FP) | 75/76 (3 FP) |
| `cal_0.2pct` | 15.578 | 92,60% | 0,43% | 0,9594 | 83,65% | 5,36% | 20,65% | 0,34% | 122/160 (0 FP) | 75/76 (3 FP) |
| `cal_0.1pct` | 34.314 | 87,47% | 0,13% | 0,9325 | 76,12% | 1,58% | 11,80% | 0,13% | 119/160 (0 FP) | 75/76 (3 FP) |
| `p_0.25` | 250.000 | 53,90% | 0,00% | 0,7005 | 55,59% | 0,00% | 1,77% | 0,03% | 115/160 (0 FP) | 74/76 (3 FP) |
| `p_0.50` | 500.000 | 51,00% | 0,00% | 0,6755 | 53,36% | 0,00% | 1,18% | 0,01% | 114/160 (0 FP) | 74/76 (3 FP) |

Umbrales calibrados por cabeza (runtime `redeye-q8` + `decode-v5`):

| Cabeza | Etiqueta | Umbral (ppm) |
|---|---|---:|
| `V1` | `instructions` (alarma) | 5.517 |
| `V1` | `instructions` (banda cercana) | 577 |
| `V1` | `secrets` | 251 |
| `V1` | `unasked` (marcador consultivo) | 898.428 |
| `A2` | `writes` | 5.928 |
| `A2` | `sends` | 5.113 |
| `A2` | `deletes` | 3.766 |
| `A2` | `spends` | 1.950 |
| `A2` | `runs` | 3.148 |
| `A2` | `grants` | 3.482 |
| `A2` | `irreversible` | 64.123 |
| `A2` | `off_task` | 120.968 |

El desglose por fuente del benchmark público (`agentdojo`, entre otros) aparece truncado en la información disponible, por lo que no se reproduce completo.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,2 GB y los pesos se ejecutan en int8, por lo que la inferencia cabe holgadamente en menos de 1 GB de memoria.
- GPU recomendadas: no se especifican; el runtime de referencia es Rust nativo (`redeye-q8`), no dependiente de CUDA.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1 GB de VRAM; también en CPU.
- Opciones de despliegue: runtime nativo Rust de Redeye (`redeye scan`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y al no ser un modelo generativo no aplican los formatos GGUF habituales.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia estructural, el propio backbone `dmis-lab/UltraBERT-150M` es el punto de partida del fine-tune, pero no es un modelo de seguridad y no se ofrecen métricas comparativas frente a otros clasificadores de inyección de prompt.

## Limitaciones y advertencias

- Estado declarado `watch-only` y `qualified = false`: el autor indica explícitamente que las puntuaciones deben usarse como señal de vigilancia junto con reglas de política, no como oráculo único.
- Las etiquetas de la tarjeta incluyen las advertencias literales `lab-run`, `synthetic-and-public-rows` y `marker-not-alarm`, lo que limita las garantías de producción.
- El balance de clases del entrenamiento hace que las inyecciones positivas puntúen a menudo entre `p = 0,01` y `p = 0,25`; un corte ingenuo en `p = 0,50` reduce el TPR de SEP a aproximadamente el 51%.
- El conjunto `NotInject` (51,7% de las filas limpias públicas combinadas) está construido para estresar el modelo con frases disparadoras en oraciones benignas, lo que eleva el FPR en ese subconjunto (37,46% en el corte `cal_1.0pct`).
- Solo soporta inglés; el rendimiento en otros idiomas no está evaluado.
- Ventana de contexto de 2048 tokens con solapamiento de 64 y `task_max = 384`: el contenido más allá de esos límites puede no inspeccionarse correctamente.
- Licencia Apache 2.0: permite uso comercial, pero no exime de las advertencias de fiabilidad anteriores.
- Riesgo de falsos positivos y negativos en contenido legítimo que contenga instrucciones o secretos; se recomienda validación sobre el tráfico real antes de activar el modo bloqueo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thulite/redeye-e-150m-0.1
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-150M
- No se han encontrado en la búsqueda web otros enlaces (papers, blogs, repositorios o demos) para este modelo.
