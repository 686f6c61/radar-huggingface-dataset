# SergioHC95/stellarcoil-v88-apex-fix

## Resumen

StellarCoil-V88-Apex-Fix es un modelo neuronal pequeño (4.426.113 parámetros en FP32 puro) publicado por SergioHC95 en Hugging Face, orientado a la generación de bobinas (coilsets) de stellarators para fusión por confinamiento magnético. Se apoya en el dataset y benchmark CoilStellaration, procedente de arXiv:2611.12689, y resuelve el problema de arranque en caliente (warm-start) de optimizadores numéricos de bobinas, una etapa costosa dentro del diseño de stellarators.

El modelo combina una red neuronal de warm-start con un método híbrido de optimización denominado Active-Set Dual-Woodbury Adjoint-Newton, según describe su model card. Se distribuye exclusivamente como grafo ONNX (`model.onnx`, 18,02 MiB) y declara entrenamiento sobre el 100 % del split `train` del dataset, sin exposición al split `eval`.

Es relevante ahora porque el diseño asistido por IA de configuraciones de fusión es un campo emergente, y este modelo reporta resultados competitivos frente a una línea base (`UP:coilnewton`, 4,57 M parámetros) en latencia y factibilidad estricta sobre el split `val_dev`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal con warm-start y optimizador híbrido Active-Set Dual-Woodbury Adjoint-Newton (detalle interno no disponible) |
| Parámetros totales | 4.426.113 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo numérico, no de texto) |
| Tipos de cuantización | FP32 puro; la model card indica 0 operaciones INT8 y 0 nodos Constant |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`, 18,02 MiB) |

## Arquitectura y entrenamiento

La model card describe el sistema como un «neural warm-start + Active-Set Dual-Woodbury Adjoint-Newton hybrid» en `fixed_shape`, con 4,43 M de parámetros (< 4,57 M). El grafo ONNX es de forma fija (`fixed_shape`) y FP32 puro, sin nodos Constant ni operaciones de cuantización INT8. No se detalla la arquitectura interna de la red (capas, dimensiones, funciones de activación) ni la formulación exacta del optimizador adjunto-Newton.

El entrenamiento se realizó estrictamente sobre el split `train` de `proxima-fusion/coilstellaration` (`no_eval_training = True`), con 0 % de exposición al split `eval` oficial. No se indica el número de tokens ni la composición detallada del dataset, ni si hubo RLHF o DPO (no aplica al tratarse de un modelo numérico de física). El autor cita Ewers et al., *CoilStellaration: A Dataset and Benchmark for Engineering-Aware Stellarator Coilset Generation* (arXiv:2611.12689) como origen del dataset y benchmark.

## Capacidades

- Generación de configuraciones de bobinas (coilsets) de stellarators como arranque en caliente para optimizadores numéricos.
- Optimización híbrida en la variante `fixed_shape` mediante Active-Set Dual-Woodbury Adjoint-Newton.
- Evaluación bajo métricas oficiales `metrics_utils_v2` con criterio de factibilidad estricta.
- Inferencia en CPU nativa x86_64 y proyección optimizada para Hugging Face.
- No dispone de capacidades de texto, visión, audio, tool calling, agentes ni multilenguaje: es un modelo numérico de dominio físico.
- No se documentan capacidades de razonamiento multi-paso ni decodificación especulativa.

## Casos de uso

- Arranque en caliente de optimización de bobinas en pipelines de diseño de stellarators: el modelo genera una configuración inicial de bobinas que el optimizador adjunto-Newton refina, reduciendo el número de iteraciones frente a una inicialización aleatoria. Es adecuado porque la model card reporta latencia de ~4,8-5,3 ms en proyección HF y 0,761× (4 hilos) / 0,849× (8 hilos) respecto a `UP:coilnewton`.
- Evaluación automática de factibilidad en producción: con una factibilidad estricta reportada de 0,9996 (2.539/2.540) sobre `val_dev`, el modelo puede usarse como filtro rápido para descartar configuraciones inviables antes de optimizadores costosos.
- Integración en entornos sin GPU: al ser un grafo ONNX de 18 MiB en FP32, se ejecuta en CPU x86_64 nativa, lo que permite desplegarlo en nodos de cálculo convencionales de un laboratorio.
- Reproducción de la línea base del benchmark CoilStellaration: permite a investigadores validar pipelines de evaluación con un modelo que respeta `no_eval_training` y publica la verificación previa al envío.
- Investigación de optimización híbrida neurona-mecánica: el esquema Active-Set Dual-Woodbury Adjoint-Newton puede servir como punto de partida para estudiar combinaciones de warm-start neuronal con optimizadores clásicos.
- Prototipado en entornos embebidos o de bajo consumo: los 4,43 M de parámetros y el formato ONNX permiten ejecución en dispositivos con recursos limitados, siempre que el runtime ONNX esté disponible.

## Benchmarks y rendimiento

Datos extraídos de la model card, evaluados con `metrics_utils_v2` oficial y ejecución nativa x86_64:

| Split / track | Factibilidad estricta | Puntuación media | Latencia nativa x86_64 / proyección HF |
|---|---:|---:|---|
| `fixed_shape` (`val_dev`, n = 2.540) | 0,9996 (2.539/2.540) | 0,9999 | 4 hilos: 0,761× vs `UP:coilnewton`; 8 hilos: 0,849× vs `UP:coilnewton` (~4,8-5,3 ms en proyección HF, frente a 6,30 ms de la referencia) |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval o GSM8K, no aplicables a este dominio) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra de la model card; con 4,426 M de parámetros en FP32 el peso del grafo es de 18,02 MiB, por lo que el requisito de memoria es del orden de decenas de MiB en CPU.
- GPU recomendadas: no disponibles; el autor reporta ejecución nativa en CPU x86_64.
- Cabe en GPU de consumo (RTX 4090, etc.) con gran margen, aunque el autor no documenta despliegue en GPU.
- Opciones de despliegue: runtime ONNX (onnxruntime) en CPU x86_64; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un grafo numérico).
- Latencia y throughput estimados: ~4,8-5,3 ms por inferencia en la proyección HF; 0,761× la latencia de `UP:coilnewton` con 4 hilos y 0,849× con 8 hilos. El throughput no se indica.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| StellarCoil-V88-Apex-Fix (`fixed_shape`) | 4.426.113 | no aplica | Factibilidad estricta 0,9996; media 0,9999 en `val_dev` (n = 2.540); ~4,8-5,3 ms proyección HF | apache-2.0 | Hugging Face (SergioHC95/stellarcoil-v88-apex-fix) |
| `UP:coilnewton` (línea base citada) | 4,57 M | no aplica | Referencia de latencia (1,0×); 6,30 ms en proyección HF | no disponible | no disponible |
| Alternativas adicionales de CoilStellaration | no disponible | no disponible | no disponible | no disponible | no disponible |

Los únicos datos comparativos presentes en la model card se refieren a `UP:coilnewton`; no se han publicado comparativas con otros modelos del benchmark en la información disponible.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en la variante `fixed_shape` de generación de coilsets de stellarators; no es un modelo de lenguaje y no puede cumplir tareas fuera de ese dominio.
- La latencia reportada es una «proyección HF» (4,8-5,3 ms), no una medición en el entorno oficial; conviene verificarla en el hardware objetivo.
- La factibilidad estricta es 2.539/2.540 en `val_dev`: existe al menos un caso no viable que el modelo no resolverá.
- No se documenta la arquitectura interna ni el esquema de entrenamiento (tokens, composición), lo que dificulta auditar sesgos o generalización fuera de la distribución del dataset.
- Sesgo conocido: el entrenamiento usa 100 % del split `train` de `proxima-fusion/coilstellaration` y ningún dato fuera de ese dominio; el rendimiento fuera de la distribución de stellarators del benchmark no está caracterizado.
- Riesgo de alucinación en el sentido literal no aplica; sin embargo, la red puede producir configuraciones de bobinas que violen restricciones de ingeniería (factibilidad no estricta) en casos no vistos.
- Licencia Apache 2.0 permite uso comercial, con las obligaciones habituales de atribución y aviso de cambios; no se han encontrado restricciones adicionales en la información disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el modelo procede de un único autor y no cuenta con validación comunitaria.
- No se documentan pruebas en el split `eval` oficial: la evaluación se limita a `val_dev`.

## Enlaces

- Hugging Face: https://huggingface.co/SergioHC95/stellarcoil-v88-apex-fix
- Dataset: `proxima-fusion/coilstellaration` (referenciado en la model card)
- Paper: arXiv:2611.12689 (Ewers et al., *CoilStellaration: A Dataset and Benchmark for Engineering-Aware Stellarator Coilset Generation*)
