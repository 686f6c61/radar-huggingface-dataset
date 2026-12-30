# shashankx86/Qwen4-35B-A3B-Qwen4-35B-A3B-GSQ-RCO-FORECASTER

## Resumen

`Qwen4-35B-A3B-Qwen4-35B-A3B-GSQ-RCO-FORECASTER` es un artefacto auxiliar publicado por el usuario `shashankx86` en Hugging Face: un predictor de uso de expertos (fichero XXQF1 v3) diseñado para acompañar al modelo MoE Qwen4-35B-A3B dentro del motor de inferencia `xxq`. No es un modelo generativo en sentido estricto, sino un componente de política de caché que estima, capa por capa, qué expertos se van a activar durante las siguientes 64 iteraciones de decodificación.

El objetivo es mejorar la gestión de memoria en sistemas que sirven un MoE de 35 000 millones de parámetros con 3 000 millones activos (según la nomenclatura A3B) y 256 expertos por capa en 40 capas. El predictor se usa exclusivamente para admisión, expulsión y colocación de expertos en la caché; los pesos del modelo base, el enrutamiento y las salidas generadas son idénticos bit a bit con o sin él, por lo que su uso es seguro y reversible.

Es relevante para desarrolladores que despliegan MoE grandes con memoria limitada: la model card reporta que la expulsión guiada por el pronóstico eleva la tasa de acierto en VRAM del 76,76 % al 81,59 % en una simulación de caché de 512k entradas, con un coste de CPU de 3,011 ms por ventana (máximo 4,97 ms) en C++ con instrucciones AVX2. El repositorio ocupa 0,0 GB y el fichero de pesos 7,75 MiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictor de uso de expertos para MoE; fichero plano FP32 en formato XXQF1 v3 (no es un transformer generativo) |
| Parametros totales | No disponible (fichero de 8 126 553 bytes en FP32 plano) |
| Parametros activos | No aplica (componente auxiliar) |
| Longitud de contexto | No aplica al predictor; predice un horizonte de 64 pasos de decodificación |
| Tipos de cuantizacion | Formato propio XXQF1 v3 en FP32; compatible con cuantizaciones del modelo base GGUF y EXL3 v3 (validado en GSQ-RCO IQ3_XXS GGUF) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | XXQF1 v3 (`.xxqf1`, plano FP32 con checksum SHA-256 embebido) |
| Modelo objetivo | Qwen4-35B-A3B: 40 capas × 256 expertos, hidden 2048, top-8 |
| Tamaño de fichero | 7,75 MiB (8 126 553 bytes) |
| SHA-256 | `333f272f1cc198a0f486f9c1cec5149fc3b0e8e3e2e7566eaf4b72c9e8103598` |
| Libreria | `xxq` |
| Coste en CPU | 3,011 ms/ventana de media, 4,97 ms máximo (C++ con AVX2, 1 000 ventanas) |

## Arquitectura y entrenamiento

El fichero contiene un modelo de predicción de activación de expertos que, dada la traza de decodificación del modelo Qwen4-35B-A3B, estima la probabilidad de uso de cada uno de los 256 expertos en cada una de las 40 capas para las siguientes 64 iteraciones. El formato XXQF1 v3 almacena los pesos en FP32 plano con un checksum SHA-256 embebido. El componente se ejecuta en CPU y su implementación de referencia es el `ExpertForecaster` en C++ con AVX2, que puede compararse con una referencia en NumPy (diferencia máxima absoluta de 2,86e-5 sobre 200 ventanas).

El entrenamiento se realizó sobre el corpus de trazas original de EXL3-v3 más trazas adicionales de `mtp=0` en GSQ-RCO GGUF. La validación cubre ambos tipos de traza: EXL3-v3 y GSQ-RCO. Los datos de entrenamiento y evaluación están publicados en el dataset `Qwen4-35B-A3B-GSQ-RCO-FORECASTER-DATASET` y se pueden procesar con la herramienta `xxq-forecast`. No se documenta en la información disponible el número de tokens, la composición exacta del corpus ni si se aplicó RLHF, DPO o cualquier otro ajuste por preferencias.

## Capacidades

- Predicción de uso de expertos capa por capa del modelo Qwen4-35B-A3B con un horizonte de 64 pasos de decodificación.
- Política de caché: admisión, expulsión y colocación de expertos en memoria GPU, con parámetros por defecto margen de admisión 0,05, presupuesto de intercambio 24 y umbral de intercambio 0,015.
- Compatibilidad con múltiples cuantizaciones del modelo base (GGUF y EXL3 v3); validado y recomendado para GSQ-RCO IQ3_XXS GGUF.
- Inferencia en CPU con bajo coste (milisegundos por ventana) mediante C++ y AVX2.
- Integración con el motor `xxq` mediante la opción `--forecaster`.
- No altera el modelo base: pesos, enrutamiento y salidas generadas son bit-idénticos con o sin el predictor.

## Casos de uso

- Servicio de inferencia con MoE grande y VRAM limitada: al predecir qué expertos se usarán en las próximas 64 iteraciones, permite cargar con antelación los expertos que van a ser necesarios y expulsar los que no, reduciendo fallos de caché a disco. En la simulación de 512k entradas la tasa de acierto sube del 76,76 % al 81,59 % y el fallo a disco baja del 5,49 % al 5,33 %.
- Despliegue con cuantización agresiva (IQ3_XXS GGUF): es el escenario validado y recomendado, por lo que el predictor está optimizado para trazas de cuantizaciones de bajo ancho de bit donde el coste de mover expertos entre memoria y disco es más relevante.
- Orquestación de caché multi-usuario: en un servidor que atiende varias peticiones concurrentes sobre el mismo Qwen4-35B-A3B, el predictor puede usarse para decidir qué expertos mantener en VRAM por sesión y cuáles mover a memoria del host.
- Ajuste de umbrales de política: desarrolladores que necesitan calibrar los parámetros (`admission margin`, `swap budget`, `swap threshold`) para distintos perfiles de carga pueden usar el predictor para simular el impacto de cada configuración antes de desplegarla.
- Investigación sobre políticas de caché en MoE: el predictor sirve como componente reutilizable en experimentos de serving de modelos con 256 expertos por capa, permitiendo comparar políticas de evicción basadas en pronóstico frente a políticas por defecto (LRU, LFU, etc.).
- Planificación de capacidad de GPU: al predecir las necesidades de memoria por ventana de decodificación, es útil para dimensionar el número de GPUs o el tamaño de la caché de expertos en cluster antes de producción.
- Integración en pipelines de benchmarking: el predictor forma parte de `xxq serve` y se puede usar junto con el dataset publicado para reproducir los experimentos de validación en entornos de CI.

## Benchmarks y rendimiento

La model card publica una tabla de validación. Los valores de wBCE son de error ponderado (cuanto menor, mejor); Top-8 y Top-16 indican la precisión de recuperación de los expertos más probablemente usados; FC es accuracy de caché.

| Suite | wBCE | Top-8 | Top-16 | FC@512 | FC@1024 |
|---|---:|---:|---:|---:|---:|
| Original EXL3-v3 val (16 prompts) | 0,099935 | 0,508936 | 0,698951 | 0,529235 | 0,703537 |
| Extra GSQ-RCO val1 (24 prompts, rows=1) | 0,089421 | 0,543011 | 0,726648 | 0,536116 | 0,706100 |
| Extra GSQ-RCO val2 (24 prompts, rows=1) | 0,089137 | 0,548327 | 0,732841 | 0,540762 | 0,710417 |
| Triple-blind test (8 prompts) | 0,099791 | 0,511448 | 0,696150 | 0,531513 | 0,698571 |

Métricas complementarias en validación original:

- BCE por horizonte: 0,08105 / 0,09937 / 0,11024 / 0,11824.
- AUC por horizonte: 0,95107 / 0,91920 / 0,89425 / 0,88153.
- Correlación de Pearson: 0,77110.
- Diferencia máxima absoluta C++ frente a referencia NumPy: 2,86e-5 sobre 200 ventanas.
- Simulación de caché de 512k: tasa de acierto en VRAM del 81,59 % con expulsión guiada por pronóstico frente al 76,76 % de la política por defecto.

## Requisitos de hardware

- VRAM adicional: no requiere VRAM para el predictor; el fichero pesa 7,75 MiB y se ejecuta en CPU.
- VRAM del modelo base: el predictor no modifica el tamaño del modelo Qwen4-35B-A3B, que en su cuantización IQ3_XXS GGUF ocupa aproximadamente el rango habitual de un MoE de 35B en 3-4 bits, aunque no se ofrece una cifra en la información disponible.
- CPU: implementación en C++ con instrucciones AVX2; coste de 3,011 ms/ventana de media y 4,97 ms máximo en 1 000 ventanas.
- GPU recomendadas: no aplica al predictor; para el modelo base depende de la cuantización y del motor `xxq`, sin datos concretos publicados.
- Cabe en GPU de consumo: sí, el predictor cabe en cualquier CPU moderna; para el modelo base no hay información disponible.
- Opciones de despliegue: motor `xxq` con soporte de XXQF1 v3; el modelo base puede servirse desde GGUF o EXL3 v3.
- Herramientas auxiliares: `xxq serve` con opción `--forecaster`; `xxq-forecast` para el dataset de trazas.

## Comparativa con modelos similares

No se han publicado resultados de benchmarks comparativos con otros predictores de uso de expertos en la información disponible. La única referencia interna es la comparación entre políticas de caché dentro del propio sistema (con y sin pronóstico).

| Modelo | Tipo | Licencia | Estado |
|---|---|---|---|
| Qwen4-35B-A3B-GSQ-RCO-FORECASTER | Predictor de uso de expertos | MIT | Publicado |
| Otros predictores de uso de expertos | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo es válido para Qwen4-35B-A3B; no se debe usar con otros modelos MoE ni con arquitecturas distintas.
- Entrenado específicamente para trazas de GSQ-RCO GGUF y EXL3 v3; otras cuantizaciones son compatibles a nivel de cargador pero requieren validación o ajuste fino, según la propia model card.
- No es un modelo generativo: no produce texto, código ni respuestas por sí solo.
- No modifica el modelo base, por lo que no se debe atribuir al predictor ningún cambio en la calidad de las salidas generadas.
- Requiere una versión de `xxq` con soporte XXQF1 v3; no funciona con otros motores de inferencia (vLLM, llama.cpp, etc. no están soportados de forma nativa).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de un artefacto muy reciente (creado el 2026-12-30) sin validación externa reportada.
- No se han publicado idiomas soportados ni datos de composición del dataset de entrenamiento; la reproducibilidad depende de las trazas publicadas por el autor.
- Licencia MIT en el predictor; el modelo base Qwen4-35B-A3B queda bajo su propia licencia Apache-2.0. El predictor no está afiliado al equipo de Qwen.
- Los resultados de mejora de caché provienen de simulaciones del autor; deben validarse en el entorno de producción concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shashankx86/Qwen4-35B-A3B-Qwen4-35B-A3B-GSQ-RCO-FORECASTER
- Dataset de trazas: https://huggingface.co/datasets/shashankx86/Qwen4-35B-A3B-GSQ-RCO-FORECASTER-DATASET
- Repositorio `xxq`: https://github.com/xxq-dev/xxq
- Herramienta `xxq-forecast`: https://github.com/xxq-dev/xxq-forecast
