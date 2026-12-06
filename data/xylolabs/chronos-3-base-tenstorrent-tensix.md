# Xylolabs/chronos-3-base-Tenstorrent-Tensix

## Resumen

chronos-3-base-Tenstorrent-Tensix es una versión cuantizada del modelo de series temporales amazon/chronos-3-base, adaptada específicamente para su ejecución sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole) mediante el stack tt-metal, ttnn y tt-forge. Lo publica Xylolabs, que también mantiene el código de cuantización (tensix-bfp-gptq) y el runtime de inferencia (tensix-runner). El problema que resuelve es el de llevar un modelo de forecasting de series temporales de propósito general a hardware NPU con formatos de coma flotante en bloque (BFP4 y BFP8), algo que no es posible con los pesos estándar en FP16 del modelo original.

El modelo hereda la tarea y la arquitectura del modelo base de Amazon: predicción de series temporales (pipeline `time-series-forecasting`), con una cabeza de cuantiles que produce 103 cuantiles y una mediana. El repositorio ocupa 1,8 GB y se distribuye en dos carpetas independientes (`bfp4/` y `bfp8/`), cada una con sus propios ficheros de licencia y aviso. Es relevante ahora porque demuestra una ruta práctica de despliegue de modelos de forecasting en silicio no-GPU, un nicho con muy pocas implementaciones publicadas.

La información disponible sobre el modelo base es limitada: la model card de esta versión cuantizada no detalla el número de parámetros, la longitud de contexto ni los idiomas del modelo original. Los datos que sí se conocen con certeza son los de la cuantización: formatos BFP4 y BFP8, calibración GPTQ con series sintéticas y validación parcial sobre Blackhole simulado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base amazon/chronos-3-base, orientado a series temporales) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BFP4 (bfloat4_b) y BFP8 (bfloat8_b); cabecera de cuantiles y resto en bf16 |
| Idiomas soportados | no disponible (modelo numérico de series temporales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas `bfp4/` y `bfp8/`) |

## Arquitectura y entrenamiento

El modelo base amazon/chronos-3-base es un modelo de forecasting de series temporales. La model card de esta versión cuantizada no describe la arquitectura interna del base (tipo de encoder, número de capas, dimensión oculta), pero sí revela detalles estructurales: existen bloques de encoder con proyecciones de atención y de feed-forward, y una cabeza de cuantiles que emite 103 cuantiles. La validación menciona los bloques 0 y 23 del encoder, lo que sugiere al menos 24 bloques.

El proceso de cuantización es el elemento diferencial. Se aplica GPTQ con calibración sobre series sintéticas generadas por el propio exportador (receta `chronos3-synthetic-v1`, licencia CC0-1.0). En la carpeta `bfp4/`, las proyecciones de atención del encoder se almacenan en bfloat8_b y las proyecciones de feed-forward en bfloat4_b; la cabeza de cuantiles y el resto de tensores permanecen en bf16. En `bfp8/`, tanto atención como feed-forward usan bfloat8_b. Las matrices listadas en `quant4.json` se guardan como valores bf16 sobre su rejilla BFP4 o BFP8, y el resto de tensores se convierten de FP16 (formato del base) a bf16.

## Capacidades

- Predicción de series temporales univariantes y multivariantes (el CSV de entrada admite columna `value` y columna opcional `series_id`).
- Generación de una distribución predictiva completa: 103 cuantiles por paso, además de la mediana del pronóstico.
- Forecasting con horizonte configurable mediante el parámetro `--horizon` del runtime.
- Ejecución sobre NPU Tenstorrent Tensix (Blackhole) a través de tt-metal, ttnn y tt-forge.
- Dos niveles de precisión seleccionables (BFP4 y BFP8) según el compromiso entre fidelidad y coste computacional.
- Soporte de tool calling, agentes, visión, audio y razonamiento multi-paso: no disponible (no es un modelo de lenguaje).
- Capacidades multilingües: no aplica.

## Casos de uso

- Pronóstico de demanda en retail: el modelo genera la distribución completa de 103 cuantiles, lo que permite planificar stock con intervalos de confianza explícitos en lugar de una única predicción puntual; el horizonte se ajusta por invocación.
- Predicción de carga en infraestructura: con series identificadas por `series_id`, se pueden procesar en lote múltiples métricas de servidores o sensores y obtener bandas de cuantiles para dimensionar capacidad y alertas.
- Forecasting financiero de series de precios o volúmenes: la salida cuantílica permite construir escenarios de riesgo (percentiles altos y bajos) sin reentrenar; encaja en pipelines donde la latencia importa y se dispone de NPU Tenstorrent.
- Mantenimiento predictivo industrial: series de sensores de vibración o temperatura se alimentan como CSV y el modelo produce pronósticos con intervalos, útiles para disparar mantenimiento antes de fallos.
- Despliegue en entornos de borde con aceleradores Tenstorrent: al estar cuantizado a BFP4/BFP8, reduce el peso en memoria (903 MiB por carpeta) y permite ejecutar forecasting en hardware no-GPU donde no hay CUDA.
- Investigación en cuantización de bajo bit: sirve como referencia reproducible para estudiar el impacto de BFP4 frente a BFP8 en modelos de series temporales, con métricas PCC publicadas para dos bloques del encoder.
- Generación de features temporales en pipelines de ML: los cuantiles pronosticados pueden alimentar modelos posteriores (clasificadores de anomalías, sistemas de decisión) como variables derivadas.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de la cuantización respecto al modelo base en CPU, no benchmarks de forecasting (MASE, SMAPE, etc.).

| Prueba | Formato | Resultado |
|---|---|---|
| PCC encoder bloque 0 (Blackhole/ttsim vs base CPU) | bfp4 | 0.999991 |
| PCC encoder bloque 23 (Blackhole/ttsim vs base CPU) | bfp4 | 0.999992 |
| PCC de los 103 cuantiles y la mediana del pronóstico | bfp4 | > 0.99 |
| Comprobación de rejilla (lectura exacta en host y DRAM) | bfp4 y bfp8 | correcta |
| Comprobación de capas | bfp8 | solo rejilla, sin comparación con base |

No se han publicado resultados de benchmarks de calidad de pronóstico en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Blackhole (arquitectura Tensix). La validación se hizo con el simulador ttsim v1.16.0, no consta validación en silicio físico en la información disponible.
- Memoria: cada carpeta pesa 903 MiB (1,8 GB el repo completo con ambas); el consumo en DRAM del dispositivo no se especifica.
- GPU: no aplica; el modelo está empaquetado para Tensix y no se documenta ejecución en CUDA.
- CPU: se usa x86_64 como referencia para las salidas de comparación, no como destino de producción.
- Despliegue: runtime tensix-runner (`tensix-runner forecast <carpeta> --input FILE.csv --horizon H`), sobre el stack tt-metal/ttnn/tt-forge.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Hardware | Licencia | Validación publicada |
|---|---|---|---|---|
| chronos-3-base-Tenstorrent-Tensix (este) | BFP4 / BFP8 | Tenstorrent Blackhole | Apache 2.0 | PCC > 0.99 en bfp4 (2 bloques, simulado) |
| amazon/chronos-3-base | FP16 | CPU/GPU | Apache 2.0 | no disponible en esta ficha |
| Otras cuantizaciones de chronos-3-base | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otras alternativas cuantizadas para Tensix ni sobre métricas comparables de forecasting en la información proporcionada.

## Limitaciones y advertencias

- La validación de fidelidad en `bfp4/` se limita a dos bloques del encoder (0 y 23) y se realizó en Blackhole simulado (ttsim), no en hardware físico.
- La carpeta `bfp8/` solo pasó la comprobación de rejilla; no hay comparación de capas ni de cuantiles frente al modelo base.
- No se publican métricas de calidad de pronóstico (error, cobertura de intervalos), por lo que el impacto de BFP4 en la precisión real del forecasting es desconocido.
- El modelo está atado al ecosistema Tenstorrent; no es portable a GPU sin reconvertir los pesos.
- No hay datos sobre sesgos, idiomas ni comportamiento fuera de dominio; el modelo base tampoco los detalla en esta ficha.
- Riesgo de alucinación: no aplica en el sentido de texto, pero sí existe riesgo de pronósticos poco fiables fuera de la distribución de entrenamiento del base.
- Licencia Apache 2.0 permite uso comercial, pero cada carpeta incluye su propio LICENSE y NOTICE que deben conservarse; la calibración usa datos sintéticos CC0-1.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/chronos-3-base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/amazon/chronos-3-base
- Revisión del base usada: https://huggingface.co/amazon/chronos-3-base/tree/82143e8cca0640097599f53020829e66423e1f20
- Código de cuantización (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq/tree/4316383
- Runtime de inferencia (tensix-runner): https://github.com/XylolabsInc/tensix-runner
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/chronos-3-base-Tenstorrent-Tensix/blob/main/LICENSE
