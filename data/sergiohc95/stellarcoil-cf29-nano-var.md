# SergioHC95/stellarcoil-cf29-nano-var

## Resumen

StellarCoil-CF29-Nano-Var es un generador de bobinas para stellarators de fusión, desarrollado por SergioHC95, que opera sobre el conjunto de datos y benchmark CoilStellaration. Se trata de un modelo ultracompacto de 21.043 parámetros en FP32 puro (sin nodos Cast, sin nodos Constant y sin operaciones de cuantización INT8), que toma dos pistas o variantes ("fixed_shape" y "variable_shape") en una única pasada para producir configuraciones de bobinas compatibles con requisitos de ingeniería.

El modelo resuelve una tarea muy especializada: la generación de coilset de stellarator que cumpla restricciones de viabilidad física e ingeniería, evaluada con las métricas oficiales DESC (`metrics_utils_v2`). Fue entrenado exclusivamente sobre el split `train` de `proxima-fusion/coilstellaration`, sin exposición al split `eval`, lo cual refuerza la validez de sus resultados en datos fuera de distribución (OOD) del conjunto `constellaration`.

Su relevancia radica en que demuestra que un modelo de tamaño nano (68 KiB en ONNX) puede competir con y superar ligeramente a una alternativa de referencia (`UP:coillean-nano`, +0,60 pp en OOD) en una tarea física altamente técnica, con ejecución nativa más rápida en `x86_64` (0,674–0,930× el tiempo de la línea base en los 4 hilos probados). Difiere de los LLM convencionales: no es un modelo de lenguaje, sino un generador especializado embebible en pipelines de diseño de stellarators.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de 13 nodos, dos pistas ("fixed_shape, variable_shape"), pasada única |
| Parametros totales | 21.043 (FP32 puro, 0 nodos Constant, 0 ops INT8) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo se distribuye en FP32 puro) |
| Idiomas soportados | no disponibles (modelo de física, no de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`, 68 KiB, SHA-256 prefijo `035b68df`) |

## Arquitectura y entrenamiento

StellarCoil-CF29-Nano-Var es una red neuronal ultracompacta de 13 nodos con 21.043 parámetros, diseñada específicamente para generar coilest de stellarator en una sola pasada y con dos pistas (`fixed_shape` y `variable_shape`). El artefacto se distribuye como grafo ONNX de 68 KiB en FP32 puro, sin nodos Cast, sin nodos Constant y sin operaciones de cuantización INT8, lo que minimiza el sobrecoste de ejecución y facilita el despliegue nativo en `x86_64`.

El entrenamiento se realizó íntegramente sobre el split `train` del conjunto `proxima-fusion/coilstellaration`, con la bandera `no_eval_training = True`: cero exposición al split oficial `eval`. El autor reporta verificación sobre datos OOD estrictamente no vistos (`constellaration`) y comparaciones de velocidad en 4 configuraciones de hilos en `x86_64`. No se detallan en la información disponible la composición del dataset, el número de tokens (no aplica directamente a este tipo de modelo) ni la presencia de RLHF o DPO; el benchmark de referencia es CoilStellaration, descrito en Ewers et al. (arXiv:2611.12689).

## Capacidades

- Generación de coilest de stellarator en dos pistas: `fixed_shape` (forma fija) y `variable_shape` (forma variable), en una sola pasada.
- Producción de configuraciones evaluables con las métricas oficiales de DESC `metrics_utils_v2`.
- Tarea especializada de optimización física orientada a restricciones de ingeniería (viabilidad estricta reportada de 0,2620 en `variable_shape` OOD).
- Ejecución nativa en `x86_64` y portabilidad a entornos ONNX.
- Modelo embebible de 68 KiB apto para integración en pipelines locales.
- No dispone de capacidades de generación de lenguaje, visión ni tool calling: se trata de un modelo numérico de dominio físico.

## Casos de uso

- Diseño automatizado de bobinas de stellarator: el modelo genera en una sola pasada coilest candidatos que luego se evalúan con las métricas DESC `metrics_utils_v2`, reduciendo el coste del bucle de optimización clásico.
- Exploración rápida de configuraciones en investigación: con 21.043 parámetros y 68 KiB, se pueden lanzar miles de generaciones por lotes para filtrar regiones prometedoras antes de simulaciones físicas de mayor fidelidad.
- Integración en pipelines de CI/CD de física computacional: al ser un ONNX de 68 KiB y ejecutarse en `x86_64`, se puede empaquetar en tests de regresión que verifiquen la viabilidad de coilest generados por cada nueva versión del código.
- Estudio de transferencia OOD en fusión: su entrenamiento verificable sin `eval` lo hace útil como línea base para medir generalización sobre conjuntos `constellaration` no vistos.
- Prototipado embebido en entornos con recursos muy limitados: no requiere GPU y cabe en memoria caché CPU, por lo que sirve para demos y validaciones en portátiles o máquinas modestas.
- Docencia y reproducción de resultados: el benchmark CoilStellaration (arXiv:2611.12689) y la evaluación con `metrics_utils_v2` permiten reproducir comparaciones frente a `UP:coillean-nano` en un entorno modesto y rápido.

## Benchmarks y rendimiento

| Split / Pista | Viabilidad estricta | Puntuación media | Velocidad nativa `x86_64` |
|---|---:|---:|---|
| `variable_shape` (OOD no visto, `constellaration`, n=1.000) | 0,2620 | 0,3891 | 0,674–0,930× frente a `UP:nano` (4/4 hilos) |

El autor reporta además una mejora de +0,60 pp en OOD frente a `UP:coillean-nano`, y ejecución nativa más rápida que la línea base en las cuatro configuraciones de hilos probadas. Los datos corresponden a la evaluación con las métricas oficiales DESC `metrics_utils_v2` declaradas en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; es un modelo ONNX de 68 KiB en FP32 puro que funciona en CPU.
- GPU recomendadas: no disponible; el autor reporta ejecución nativa en `x86_64` sin mencionar GPU.
- Cabe en cualquier equipo consumer (portátiles, mini-PC) por su tamaño de 21.043 parámetros y 68 KiB.
- Opciones de despliegue: ONNX Runtime nativo (verificado en `x86_64`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo numérico de dominio físico.
- Latencia y throughput: la model card solo aporta comparativas de tiempo relativo (`0,674–0,930×` frente a `UP:nano` en 4/4 hilos de `x86_64`); no se publican valores absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StellarCoil-CF29-Nano-Var | 21.043 | no disponible | Viabilidad 0,2620 / Puntuación 0,3891 en `variable_shape` OOD | Apache-2.0 | ONNX 68 KiB en Hugging Face |
| `UP:coillean-nano` | no disponible | no disponible | Línea base de referencia a la que supera en +0,60 pp OOD y 0,674–0,930× en tiempo | no disponible | no disponible |

No se han identificado en la información proporcionada otros modelos comparables en la misma categoría de generación de coilest para stellarators más allá de la línea base `UP:coillean-nano` y del benchmark CoilStellaration (arXiv:2611.12689).

## Limitaciones y advertencias

- Modelo de dominio muy específico (generación de coilest para stellarator); no es un modelo de lenguaje ni un asistente general.
- La viabilidad estricta reportada es baja (0,2620 en `variable_shape` OOD), por lo que los coilest generados deben validarse con métricas DESC antes de su uso en diseño real.
- Riesgo de trabajar fuera de distribución: el rendimiento fuera de `constellaration` no está documentado más allá del que la model card indica.
- No se han publicado datos de sesgo ni de composición del dataset de entrenamiento; la licencia Apache-2.0 permite uso comercial, pero no hay información sobre patentes o derechos de terceros en los datos.
- La información pública es muy limitada (0 descargas y 0 likes en Hugging Face, sin pipeline declarado ni idiomas); conviene documentar el contexto de evaluación antes de adoptarlo en producción.
- Se trata de un artefacto de un único autor y su reproducibilidad depende de la versión del ONNX y del entorno `x86_64`; no hay tests publicados de regresión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SergioHC95/stellarcoil-cf29-nano-var
- Paper de referencia: Ewers et al., *CoilStellaration: A Dataset and Benchmark for Engineering-Aware Stellarator Coilset Generation*, arXiv:2611.12689
- Dataset: proxima-fusion/coilstellaration (Hugging Face)
