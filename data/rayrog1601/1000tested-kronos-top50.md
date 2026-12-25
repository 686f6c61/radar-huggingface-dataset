# rayrog1601/1000tested-kronos-top50

## Resumen
`rayrog1601/1000tested-kronos-top50` es un ajuste fino (continuación de preentrenamiento) de `NeoQuasar/Kronos-small`, un modelo de series temporales orientado a la predicción de velas de mercado (OHLCV) mediante tokenización discreta y un transformer autorregresivo. Lo publica el autor independiente `rayrog1601` dentro del experimento "1000tested", orientado a pronósticos transversales (cross-sectional) de criptoactivos en el universo de futuros perpetuos USDⓈ-M de Binance.

El experimento se entrenó sobre velas públicas de Binance Vision de julio de 2024 a mayo de 2026 en seis frecuencias (1m, 5m, 15m, 30m, 1h y 1d), con un periodo de desarrollo de junio a agosto de 2026 y un holdout de septiembre a noviembre de 2026 con contratos de Gate para evaluar transferencia. El resultado es negativo y el propio autor lo declara: en el horizonte de 10 días con velas diarias, el RankIC transversal en holdout fue de 0,1086 frente a 0,1410 del Kronos-small sin modificar. Las mejoras en desarrollo no persistieron.

Su relevancia es fundamentalmente metodológica: es un ejemplo documentado de fallo de selección en adaptación de modelos de series temporales financieras, con separación explícita de ventanas temporales, evaluación de transferencia entre exchanges y publicación de checkpoints sin datos ni credenciales de entrenamiento. El repositorio ocupa 0,1 GB y los checkpoints `best` y `final` son idénticos byte a byte, por lo que no representan ejecuciones independientes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo sobre tokens de velas (implementación Kronos; detalles internos no disponibles en la información proporcionada) |
| Parámetros totales | No disponible (hereda los de `NeoQuasar/Kronos-small`, no indicados) |
| Parámetros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo numérico de series temporales, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Librería | `kronos` (requiere la implementación upstream `shiyu-coder/Kronos`) |
| Modelo base | `NeoQuasar/Kronos-small`, revisión `901c26c1332695a2a8f243eb2f37243a37bea320` |
| Tokenizador | `NeoQuasar/Kronos-Tokenizer-base`, revisión `0e0117387f39004a9016484a186a908917e22426` (fijo) |
| Tamaño del repositorio | 0,1 GB |
| Checkpoints | `checkpoints/kronos_small_top50_best`, `checkpoints/kronos_small_top50_final` |
| Frecuencias de entrenamiento | 1m, 5m, 15m, 30m, 1h, 1d |

## Arquitectura y entrenamiento
El modelo parte de `NeoQuasar/Kronos-small` y aplica continuación de preentrenamiento sobre secuencias de velas de futuros perpetuos USDⓈ-M de Binance Vision. El flujo de trabajo, según la model card, requiere la implementación upstream de Kronos más su tokenizador fijo: las velas se codifican en tokens discretos mediante `KronosTokenizer` y el transformer modela la secuencia de tokens, generando pronósticos autorregresivos de velas futuras. La información disponible no detalla número de capas, dimensión oculta, mecanismo de atención ni longitud de contexto.

El corpus de entrenamiento cubre de julio de 2024 a mayo de 2026 en seis frecuencias; el desarrollo se evaluó de junio a agosto de 2026 y el holdout de septiembre a noviembre de 2026 se construyó con contratos de Gate, distintos del exchange de entrenamiento, para medir transferencia. No se indica en la información disponible si hubo RLHF, DPO u otras etapas de alineación, ni el número total de tokens de entrenamiento. El criterio de selección se fijó sobre RankIC transversal a 10 días con velas diarias: 0,1086 en holdout frente a 0,1410 del modelo base, por lo que el experimento se declara fallido y ambos snapshots (`best` y `final`) quedan como artefactos reproducibles del mismo estado.

## Capacidades
- Pronóstico de secuencias de velas de mercado (OHLCV) en múltiples frecuencias: 1m, 5m, 15m, 30m, 1h y 1d.
- Generación de pronósticos transversales (cross-sectional) sobre un universo de contratos, según el objetivo declarado del experimento.
- Trabajo con velas cerradas y preprocesado cronológico propio de la implementación upstream.
- Carga local sin ejecución remota de código (`local_files_only=True` en el ejemplo de la model card).
- No se documentan capacidades de texto, visión, audio, tool calling, agentes ni razonamiento multi-paso; es un modelo numérico de series temporales.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso
- Evaluación reproducible de fallos de ajuste fino: usar los checkpoints `best` y `final` junto con el modelo base para verificar que una mejora en desarrollo no se traslada a holdout, como ejercicio metodológico en investigación cuantitativa.
- Investigación en selección de modelos financieros: emplear la separación temporal (desarrollo junio-agosto 2026 frente a holdout septiembre-noviembre 2026) como plantilla para diseñar validaciones walk-forward con separación estricta entre ventanas.
- Estudios de transferencia entre exchanges: el holdout construido con contratos de Gate permite analizar la degradación de un modelo entrenado con datos de Binance cuando cambia la fuente de mercado.
- Benchmarking de modelos de series temporales: comparar el RankIC transversal a 10 días (0,1086 del ajuste frente a 0,1410 del base) con otras variantes de Kronos o modelos alternativos en el mismo protocolo.
- Reproducción de pipelines de tokenización de velas: servir como referencia práctica de integración de `KronosTokenizer` con revisión fijada y pesos locales, evitando deriva por actualizaciones del tokenizador.
- Docencia y formación en machine learning financiero: ilustrar con un caso real y publicado por qué no debe seleccionarse un modelo solo por métricas de desarrollo, incluyendo la advertencia de que el periodo de evaluación ya ha sido examinado.
- Auditoría de artefactos de investigación: comprobar la identidad byte a byte de los checkpoints publicados y verificar que el repositorio excluye datasets, historiales de operaciones y credenciales de entrenamiento.

## Benchmarks y rendimiento

| Métrica | `rayrog1601/1000tested-kronos-top50` | `NeoQuasar/Kronos-small` (base) |
|---|---|---|
| RankIC transversal, holdout, horizonte 10 días, velas diarias | 0,1086 | 0,1410 |
| MMLU | No disponible | No disponible |
| HumanEval | No disponible | No disponible |
| GSM8K | No disponible | No disponible |

No se han publicado resultados de benchmarks adicionales en la información disponible. El único dato cuantitativo es el RankIC transversal de holdout, en el que el ajuste queda por debajo del modelo base.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible (no se indican parámetros totales ni cuantizaciones).
- Tamaño del repositorio: 0,1 GB, lo que sugiere que la inferencia en precisión nativa es viable en GPU de consumo, aunque el dato de VRAM no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible.
- Opciones de despliegue: la única vía documentada es la implementación upstream `shiyu-coder/Kronos` con sus dependencias, cargando los pesos locales mediante `snapshot_download` y `Kronos.from_pretrained(..., local_files_only=True)`; el tokenizador debe cargarse desde `NeoQuasar/Kronos-Tokenizer-base` en la revisión indicada. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (RankIC holdout, 10d, 1d bars) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rayrog1601/1000tested-kronos-top50` | No disponible | No disponible | 0,1086 | MIT | Hugging Face, 0 descargas, 0 likes |
| `NeoQuasar/Kronos-small` | No disponible | No disponible | 0,1410 | MIT (según aviso de licencia del autor del ajuste) | Hugging Face, revisión `901c26c1332695a2a8f243eb2f37243a37bea320` |
| `NeoQuasar/Kronos-Tokenizer-base` | No disponible | No disponible | No aplica (tokenizador) | No disponible | Hugging Face, revisión `0e0117387f39004a9016484a186a908917e22426` |

No se dispone de datos en la información proporcionada para comparar con otros modelos de series temporales financieras de terceros.

## Limitaciones y advertencias
- El experimento falló su criterio de selección: el RankIC de holdout (0,1086) es inferior al del modelo base (0,1410) y las mejoras en desarrollo no persistieron. No debe preferirse este ajuste sobre `NeoQuasar/Kronos-small` con el protocolo evaluado.
- Los checkpoints `best` y `final` son idénticos byte a byte; los nombres indican etapas de entrenamiento, no ejecuciones independientes.
- El universo de entrenamiento es una selección histórica de contratos, no una clasificación vigente; los sesgos de selección y supervivencia de contratos no están cuantificados en la información disponible.
- Los experimentos son retrospectivos y los periodos de evaluación ya han sido examinados, lo que reduce su valor como evidencia de rendimiento futuro.
- Riesgo de sobreajuste a las condiciones de mercado de Binance en 2024-2026 y degradación al transferir a otros exchanges, evidenciado por el holdout con contratos de Gate.
- Los checkpoints estiman secuencias de velas; no ejecutan operaciones y no constituyen asesoramiento financiero. No se establece rentabilidad futura.
- La licencia MIT no concede derechos sobre datos de mercado de terceros (Binance, Gate); el uso de los datos subyacentes está sujeto a sus propios términos.
- El repositorio excluye datasets, historiales de operaciones y credenciales de entrenamiento, por lo que el entrenamiento no es auditable de extremo a extremo.
- El tokenizador debe mantenerse fijo en la revisión indicada; cambiarlo puede alterar el comportamiento del modelo.
- No hay información sobre sesgos demográficos (no aplica a un modelo numérico), pero sí sobre sesgos de mercado no medidos.
- El repositorio muestra 0 descargas y 0 likes, sin validación independiente por parte de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/rayrog1601/1000tested-kronos-top50
- Modelo base: https://huggingface.co/NeoQuasar/Kronos-small/tree/901c26c1332695a2a8f243eb2f37243a37bea320
- Tokenizador: https://huggingface.co/NeoQuasar/Kronos-Tokenizer-base
- Implementación upstream: https://github.com/shiyu-coder/Kronos
- Resultados del experimento: https://1000tested.ryumega.shop/
- Página de apoyo al proyecto: https://1000tested.ryumega.shop/support.html
