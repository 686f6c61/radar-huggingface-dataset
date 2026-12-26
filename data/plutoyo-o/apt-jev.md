# plutoyo-o/APT-Jev

## Resumen

APT-Jev es un modelo de clasificación de texto de 4B parámetros especializado en detección de amenazas persistentes avanzadas (APT) y búsqueda de amenazas (threat hunting) a partir de logs de host, auditoría de sistema y comunicaciones de red. Lo desarrolla el usuario plutoyo-o sobre el modelo base OneJev1.6-4B de OmniJev, y está orientado a centros de operaciones de seguridad (SOC) y a la protección de infraestructuras críticas.

El problema que aborda es la similitud entre actividad legítima y maliciosa en entornos reales: un mismo binario de administración puede usarse para mantenimiento rutinario o para acceso anómalo, y la evidencia de un ataque queda dispersa entre registros de proceso, auditoría de identidades y telemetría de red. APT-Jev evalúa cada registro individualmente para decidir si tiene relevancia atacante, y puede combinarse con el framework APT-Jev Harness para correlacionar evidencia entre fuentes y, opcionalmente, pasar los casos a ALM-V1.0 para análisis en profundidad.

El modelo tiene 4.539.265.536 parámetros según los metadatos del Hub, un tamaño de repositorio de 9,1 GB en formato safetensors y licencia Apache 2.0. La model card declara idiomas chino (zh) e inglés (en), aunque el campo de idiomas del Hub figura como no disponible. Es relevante porque demuestra que un modelo de 4B puede ejecutarse en local con BF16 sobre una GPU NVIDIA y procesar decenas de log por segundo, evitando depender de APIs remotas de terceros para analizar telemetría sensible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo basado en Qwen3.5 (etiqueta `qwen3_5`); detalles finos no disponibles |
| Parametros totales | 4.539.265.536 (4,54B) según metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el uso documentado requiere BF16 |
| Idiomas soportados | según model card: zh y en; el campo de idiomas del Hub figura como no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, acompañado de `MODEL_SHA256SUMS` y carpeta `examples/`) |

Datos adicionales del Hub: ID `plutoyo-o/APT-Jev`, pipeline `text-classification`, librería `flide`, base `OmniJev/OneJev1.6-4B` (finetune), 30 descargas, 0 likes, creado el 2026-12-23 y actualizado el 2026-12-23.

## Arquitectura y entrenamiento

La arquitectura deriva de OneJev1.6-4B, un modelo de 4B parámetros etiquetado como `qwen3_5`, sobre el que se ha realizado un ajuste específico (finetune) para una tarea de clasificación binaria o de relevancia atacante sobre registros de log. El uso documentado es de inferencia en BF16 sobre una GPU NVIDIA en Linux x86-64, con Python 3.11, procesando un log por ejecución y devolviendo una línea JSON.

Los datos de entrenamiento no se detallan en la model card en cuanto a número de tokens ni composición exacta, pero se indica el origen: datos de ejercicios nacionales de defensa frente a APT, reconstrucciones de amenazas publicadas en informes, ejercicios multi-host y telemetría a gran escala de host y red. La evaluación se apoya en un benchmark de 20 escenarios complejos con millones de logs heterogéneos (procesos de endpoint, identidad y privilegios, auditoría de sistema, resolución DNS y conexiones de red), divididos en 15 escenarios de reproducción de informes de amenaza y 5 escenarios del rango Ludus. No se documenta en la información disponible si se emplearon RLHF o DPO.

Las innovaciones técnicas declaradas por el autor son tres: (1) clasificación a nivel de operación concreta en lugar de a nivel de nombre de herramienta, usando parámetros de llamada, objeto accedido, identidad y resultado; (2) mapeo de semántica de ataque entre fuentes (eventos Windows, syscalls de auditoría Linux, logs Zeek) a una decisión común; y (3) detección de pasos de intrusión poco frecuentes entre los que generan grandes volúmenes de registros similares.

## Capacidades

- Clasificación de logs de host, auditoría de sistema y red por relevancia atacante (etiqueta malicioso/benigno o similar a nivel de registro).
- Análisis de eventos Windows (campos de proceso y privilegios), syscalls de auditoría Linux y logs Zeek (dirección de comunicación y estado del servicio).
- Distinción entre uso legítimo y uso indebido de utilidades del sistema, integrando argumentos, objeto de acceso, identidad y resultado de la operación.
- Correlación de evidencia multiclase mediante el framework APT-Jev Harness, que encadena la salida del modelo con evidencia de múltiples fuentes.
- Compatibilidad con ALM-V1.0 como modelo de análisis en profundidad opcional para los casos arrojados por el Harness.
- Ejecución local sin API, sin claves y sin servicios externos, con salida JSON de una línea por log.
- Idiomas declarados: chino e inglés.
- No se documenta soporte de tool calling, razonamiento multi-paso autónomo, visión, audio ni modo de pensamiento (etiquetas think).

## Casos de uso

- Triaje de alertas en SOC: APT-Jev puntúa cada registro de log para priorizar los eventos sospechosos antes de que lleguen a un analista, reduciendo el volumen que debe revisarse manualmente con una tasa de falsos positivos declarada del 20,37% en el conjunto de 20 escenarios.
- Threat hunting sobre telemetría histórica: procesar millones de registros almacenados de Windows, auditoría Linux y Zeek para localizar eventos con relevancia atacante, con un throughput medido de unos 39,94 logs por segundo en local.
- Detección de uso indebido de herramientas legítimas (LOLBins): el modelo compara argumentos, objeto accedido e identidad en cada invocación de utilidades administrativas para señalar accesos anómalos que un análisis por nombre de proceso no distinguiría.
- Análisis de intrusión multipaso con APT-Jev Harness: encadenar las salidas del clasificador entre host y red para reconstruir la cadena de ataque y elevar los casos complejos a ALM-V1.0; en evaluación, la cobertura de pasos de ataque llega al 91,89% en el conjunto de umbral bajo.
- Operación en entornos de infraestructura crítica con requisitos de residencia de datos: la inferencia local en BF16 sobre una GPU NVIDIA evita enviar registros de seguridad a una API de terceros, algo relevante cuando la telemetría contiene identidades y datos de red sensibles.
- Filtrado previo de logs en un pipeline de SIEM: insertar APT-Jev antes del motor de correlación para descartar tráfico benigno y reducir coste de almacenamiento y de análisis posterior.
- Evaluación comparativa de proveedores: ejecutar el mismo benchmark (informes de APT reproducidos y escenarios Ludus) contra el modelo local y contra una API remota para obtener métricas reproducibles de recall, falsos positivos y latencia.

## Benchmarks y rendimiento

Evaluación sobre 20 escenarios complejos con millones de logs heterogéneos. Se compara con el modelo base OneJev1.6-4B y con un modelo de decisión de una empresa de seguridad no identificada, evaluado mediante API remota concurrente (los tiempos incluyen comunicación y reintentos).

Conjunto completo (20 escenarios):

| Modelo | Recall | Falsos positivos totales | Recall con FP <= 1% | Cobertura de pasos | Tiempo (ms/log) | Throughput (logs/s) |
|---|---:|---:|---:|---:|---:|---:|
| OneJev1.6-4B | 26,58% | 26,85% | 11,29% | 82,43% | 24,99 | 40,02 |
| Modelo de empresa de seguridad (no identificada) | 27,08% | 17,30% | 5,79% | 81,76% | ~330,42 | ~3,03 |
| APT-Jev | 81,62% | 20,37% | 51,23% | 85,14% | 25,04 | 39,94 |

Reproducción de amenazas APT (15 escenarios):

| Modelo | Recall | Falsos positivos totales | Recall con FP <= 1% | Cobertura de pasos | Tiempo (ms/log) | Throughput (logs/s) |
|---|---:|---:|---:|---:|---:|---:|
| OneJev1.6-4B | 39,85% | 27,50% | 22,95% | 84,43% | 34,55 | 28,94 |
| Modelo de empresa de seguridad (no identificada) | 41,80% | 22,75% | 2,77% | 78,69% | 335,63 | 2,98 |
| APT-Jev | 89,97% | 11,66% | 29,95% | 86,89% | 34,72 | 28,81 |

Rango Ludus (5 escenarios):

| Modelo | Recall | Falsos positivos totales | Recall con FP <= 1% | Cobertura de pasos | Tiempo (ms/log) | Throughput (logs/s) |
|---|---:|---:|---:|---:|---:|---:|
| OneJev1.6-4B | 21,05% | 26,52% | 8,08% | 73,08% | 20,21 | 49,49 |
| Modelo de empresa de seguridad (no identificada) | 20,94% | 14,57% | 8,31% | 96,15% | ~327,81 | ~3,05 |
| APT-Jev | 78,14% | 24,73% | 60,51% | 76,92% | 20,20 | 49,51 |

Notas de medición de la model card: el alcance de la evaluación corresponde a todos los logs maliciosos anotados; la medición de tiempos se hace sobre muestras ya puntuadas. La cobertura de pasos en Ludus cae de 96,15% (modelo remoto) a 76,92% en APT-Jev, y los falsos positivos totales en Ludus (24,73%) son peores que los del modelo base (26,52%) solo marginalmente, siendo el modelo remoto mejor en 14,57%. No hay benchmarks estándar de propósito general (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU NVIDIA con soporte BF16 en Linux x86-64 y Python 3.11, según la model card.
- VRAM estimada: no disponible de forma explícita. Para 4,54B parámetros en BF16, el peso bruto ocupa aproximadamente 9,08 GB (tamaño del repo: 9,1 GB), por lo que el mínimo práctico está en el orden de 10-12 GB de VRAM incluyendo overhead y activaciones, y valores mayores si se aumenta el tamaño de batch. Dado que no se publica la longitud de contexto ni el batch recomendado, la cifra exacta es una estimación.
- GPU recomendadas: no disponibles en la documentación. Por tamaño, encaja en GPUs de gama alta de consumo (por ejemplo RTX 4090/3090 de 24 GB) y en GPUs de datacenter (A100, H100) si se busca throughput más alto.
- Opciones de despliegue: inferencia local con la librería `flide` según el repositorio; no se documentan guías para vLLM, llama.cpp, Ollama o TGI, y el formato publicado es safetensors (no se distribuyen pesos GGUF).
- Latencia y throughput medidos: 25,04 ms por log y 39,94 logs/s en el conjunto completo; 34,72 ms/log (28,81 logs/s) en reproducción de amenazas APT y 20,20 ms/log (49,51 logs/s) en Ludus, en un entorno local en batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Recall (20 escenarios) | FP <= 1% recall | Licencia | Despliegue |
|---|---|---|---|---|---|---|
| APT-Jev | 4,54B | no disponible | 81,62% | 51,23% | Apache 2.0 | Local, safetensors + flide |
| OneJev1.6-4B (base) | 4B (según nombre) | no disponible | 26,58% | 11,29% | no disponible | Local |
| Modelo de empresa de seguridad (no identificado) | no disponible | no disponible | 27,08% | 5,79% | no disponible | API remota (~330 ms/log) |
| ALM-V1.0 | no disponible | no disponible | — (modelo de análisis complementario) | — | no disponible | no disponible |

No se dispone de datos de otros modelos de la categoría (por ejemplo, modelos generalistas de 7B/8B adaptados a clasificación de seguridad) en la información proporcionada, por lo que la comparativa se limita a los tres modelos de referencia del propio benchmark más ALM-V1.0.

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos; el dominio de entrenamiento (ejercicios nacionales de APT y reproducciones de informes públicos) condiciona la detección a la distribución de escenarios cubierta y no garantiza generalización a técnicas nuevas no representadas.
- Riesgo de alucinación: aunque la tarea es de clasificación por registro y la salida es JSON, el modelo puede marcar como maliciosos eventos legítimos con gran volumen de falsos positivos (20,37% en el conjunto global, 24,73% en Ludus), de modo que sus etiquetas no deben automatizar bloqueos sin revisión humana.
- La cobertura de pasos de ataque y, sobre todo, la recall con falsos positivos <= 1% (51,23% global, 60,51% en Ludus) muestran que en escenarios de baja tolerancia a FP se pierde la mitad o más de los registros maliciosos.
- Idiomas: la model card declara zh y en; no hay evidencia publicada de rendimiento en castellano ni en otros idiomas. El campo de idiomas del Hub está como no disponible.
- Longitud de contexto no documentada: si los logs son muy largos o embebidos en contextos extensos, el comportamiento no está cubierto por la documentación.
- Licencia Apache 2.0, que permite uso comercial; aun así, conviene confirmar las condiciones del modelo base OneJev1.6-4B y de ALM-V1.0 antes de integrarlo en producción.
- Requiere GPU NVIDIA con BF16: no hay soporte documentado para CPU, Apple Silicon ni cuantización GGUF, lo que limita su despliegue en entornos sin GPU.
- El entorno de ejecución se documenta para Linux x86-64 y Python 3.11; no se mencionan otras plataformas.
- Los benchmarks publicados son del propio autor y no incluyen comparación con modelos externos de código abierto de la misma categoría, por lo que la validación independiente está pendiente.
- La documentación de uso está parcialmente truncada en la información disponible (solo se ve el inicio del script de instalación), y el modelo se apoya en una librería poco común (`flide`), lo que puede añadir fricción de integración.
- Uso previsto: la entrada son registros de seguridad de infraestructuras críticas y datos de identidad de red; la inferencia local reduce la exposición, pero el almacenamiento de logs y las salidas JSON deben protegerse igualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/plutoyo-o/APT-Jev
- Modelo base: https://huggingface.co/OmniJev/OneJev1.6-4B
- APT-Jev Harness (repositorio de GitHub): https://github.com/plutoyow/APT-Jev-Harness
- ALM-V1.0: https://huggingface.co/axuhongbo/ALM-V1.0
