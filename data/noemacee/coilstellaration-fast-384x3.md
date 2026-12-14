# noemacee/coilstellaration-fast-384x3

## Resumen
CoilStellaration Fast 384x3 es un modelo neuronal compacto en formato ONNX desarrollado por el usuario noemacee, diseñado específicamente para la pista `fixed_shape` del benchmark `proxima-fusion/coilstellaration-bench`, orientado al diseño de bobinas de stellarators en el contexto de la fusión nuclear. El modelo actúa como un sustituto rápido (surrogate) de física directa: en una sola pasada predice correcciones de Fourier para las bobinas y las corrientes asociadas, partiendo de una inicialización toroidal suave.

Con 1.043.632 parámetros, es un MLP residual de 3 capas ocultas de 384 unidades con activación SiLU, exportado mediante `jax2onnx`. Su relevancia radica en la velocidad de inferencia (0,174 ms por muestra en un solo núcleo de CPU con ONNX Runtime), lo que lo hace adecuado para bucles de optimización o cribado masivo de configuraciones de bobinas donde la evaluación con física directa sería prohibitivamente costosa.

El modelo se distribuye como un artefacto ONNX sin model card estándar de Hugging Face (sin licencia, idiomas ni pipeline declarados), orientado exclusivamente a una tarea numérica de ingeniería y no a tareas de lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP residual (ResNet-MLP) con activación SiLU, 384×3 (3 capas ocultas de 384 unidades) |
| Parametros totales | 1.043.632 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo numérico, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (exportado con `jax2onnx`) |

## Arquitectura y entrenamiento
El modelo es un MLP residual de tres capas ocultas de 384 unidades con activación SiLU que predice correcciones de Fourier para las bobinas (M=7, 15 modos) y las corrientes de bobina, partiendo de una inicialización de offset toroidal suave (`smooth_offset_init`, `d_mult=1.20`) con amortiguación espectral `0.6 / (1 + 0.15 k²)`.

Se destiló a partir de un profesor de física directa más grande (512×4) entrenado sobre fronteras de entrenamiento con mezcla convexa (50% blend) y aumentación por escalado del radio menor (1,0–1,45×). La función de pérdida combina distancia bobina-bobina punto-a-segmento sin aliasing con 96 puntos, error de campo Biot-Savart en rejilla 24×24 con Huber para acotar valores atípicos, y restricciones de curvatura y distancia bobina-plasma también en 24×24.

## Capacidades
- Predicción en una sola pasada de correcciones de Fourier (M=7, 15 modos) y corrientes de bobina para stellarators.
- Evaluación de factibilidad estricta y métricas de error de campo en la pista `fixed_shape`.
- Inferencia ultrarrápida (0,174 ms por muestra en 1 vCPU con ONNX Runtime).
- No soporta generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso
- Cribado masivo de configuraciones de bobinas: el modelo evalúa en 0,174 ms por muestra, lo que permite filtrar miles de candidatos antes de pasar los más prometedores a simulación de física directa.
- Optimización iterativa de bobinas: al ser diferenciable en origen (JAX) y exportable a ONNX, puede integrarse en bucles de optimización como aproximación rápida de la función objetivo.
- Benchmark `coilstellaration-bench` (pista `fixed_shape`): el modelo está diseñado explícitamente para esta tarea y puede usarse como línea base reproducible.
- Prototipado de pipelines de diseño de stellarators: permite validar rápidamente la lógica de inicialización (`smooth_offset_init`) y las restricciones antes de escalar a modelos de física directa.
- Evaluación comparativa de surrogates: sirve como referencia de bajo coste computacional frente a profesores más grandes (512×4) en estudios de destilación.
- Despliegue en entornos con recursos muy limitados: al ejecutarse en 1 vCPU con ONNX Runtime, es viable en dispositivos sin GPU para tareas de inferencia puntual.

## Benchmarks y rendimiento
Evaluación local del autor (`taskset -c 0`, 1 vCPU, ONNX Runtime, n=60):

| Metrica | Valor |
|---|---|
| Tiempo por muestra | 0,174 ms |
| Factibilidad estricta (global) | 0,2333 |
| Mean (global) | 0,3277 |
| Estrato loose (n=20) | 0,5500 (0,171 ms) |
| Estrato medium (n=20) | 0,1500 (0,178 ms) |
| Estrato tight (n=20) | 0,0000 (0,174 ms) |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware
- VRAM estimada: no aplica para ejecución en CPU; en GPU el modelo ONNX de ~1M parámetros ocupa unos pocos MB.
- GPU recomendadas: no disponible; el modelo está pensado para ejecución en CPU.
- Cabe en cualquier GPU consumer y en CPU de un solo núcleo (evaluado con `taskset -c 0`).
- Opciones de despliegue: ONNX Runtime (verificado por el autor); otros runtimes ONNX no confirmados.
- Latencia y throughput: 0,174 ms por muestra en 1 vCPU (aprox. 5.700 muestras/s en ese entorno).

## Comparativa con modelos similares
No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (surrogates neuronales para diseño de bobinas de stellarators).

## Limitaciones y advertencias
- Licencia no declarada: no se especifican términos de uso comercial; debe contactarse con el autor antes de un uso en producción.
- Rendimiento muy desigual por estrato: factibilidad estricta 0,5500 en loose pero 0,0000 en tight, lo que limita su uso en configuraciones exigentes.
- Modelo especializado y de dominio muy restringido: no es un modelo de lenguaje ni de propósito general.
- Sin model card estándar de Hugging Face: faltan metadatos de idiomas, pipeline y licencia.
- Riesgo de generalización limitada fuera de la distribución de entrenamiento (fronteras con blend del 50% y escalado de radio menor 1,0–1,45×).
- Al ser un surrogate destilado de un profesor, hereda los errores de aproximación del profesor en regímenes alejados de los datos de entrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria independiente.

## Enlaces
- Hugging Face: https://huggingface.co/noemacee/coilstellaration-fast-384x3
- Benchmark referenciado: `proxima-fusion/coilstellaration-bench` (no se proporciona URL directa en la información disponible)
