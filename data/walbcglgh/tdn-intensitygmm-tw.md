# walbcglgh/TDN-IntensityGMM-TW

## Resumen

TDN-IntensityGMM-TW es una familia de modelos de regresión tabular, empaquetados como ficheros ONNX autocontenidos, que implementan modelos empíricos de movimiento del terreno (ground-motion models, GMM) específicos para Taiwán. Desarrollado por el usuario de Hugging Face `walbcglgh`, el modelo predice la aceleración pico del terreno (PGA, en gal) y la velocidad pico del terreno (PGV, en cm/s) en una localización objetivo a partir de la magnitud, la profundidad focal y el epicentro de un terremoto, y de ahí deriva la intensidad sísmica de la escala CWA (Administración Meteorológica Central de Taiwán).

El modelo insignia se entrenó con 523.569 registros de estación procedentes de 1.181 terremotos en Taiwán entre 2020 y 2025, fusionando la red MEMS P-Alert con los informes de movimiento fuerte de la CWA. Se publican dos contratos de entrada en paralelo: la interfaz v1 original, que requiere 10 características precalculadas por el llamador, y la interfaz v2-preview, que acepta magnitudes físicas y calcula internamente distancia haversine, `lnR`, azimut, estandarización y transformación logarítmica. Es relevante para la comunidad de ingeniería sísmica y riesgo sísmico porque ofrece inferencia portable (cualquier entorno con `onnxruntime`, en Python, Rust o C++) sobre datos regionales densos de Taiwán, además de variantes de clasificación directa en 10 clases de intensidad.

La familia incluye variantes entrenadas solo con cada red (P-Alert, 478.846 registros; CWA, 44.723 registros) y un modelo site-aware que incorpora el índice de estación como variable de entrada. No hay datos disponibles sobre número de parámetros, arquitectura interna de la red ni longitud de contexto, ya que se trata de un modelo tabular de regresión y no de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal tabular para regresión (tarea `tabular-regression`); arquitectura interna no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular; sin ventana de contexto) |
| Tipos de cuantizacion | No disponible (ficheros ONNX en float32; la entrada/salida v2-preview es `float32`) |
| Idiomas soportados | zh, en (documentación y metadatos en chino tradicional de Taiwán e inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (librería `onnxruntime`) |
| Tarea | Predicción de PGA (gal) y PGV (cm/s); clasificación de intensidad CWA en 10 clases (variante CLF) |
| Entradas v1 | `features[N, 10]` (10 características precalculadas) |
| Entradas v2-preview | `M`, `depth`, `ev_lat`, `ev_lon`, `t_lat`, `t_lon` (float32 `[N]`); modelo site añade `station` (int64 `[N]`) |
| Salidas v2-preview | `PGA[N]` y `PGV[N]` en float32, en gal y cm/s, ya exponenciadas |
| Region | Taiwán (coordenadas y estaciones de Taiwán) |

## Arquitectura y entrenamiento

La model card describe la familia como modelos de aprendizaje automático para movimiento del terreno; no se detalla la arquitectura interna de la red (capas, activaciones, número de parámetros). Las predicciones de intensidad por regresión se obtienen prediciendo `log10(PGA)` y `log10(PGV)` y aplicando la exponenciación dentro del propio grafo ONNX, de modo que las salidas son directamente PGA en gal y PGV en cm/s; la intensidad CWA se deriva de una tabla de umbrales. Las variantes `IntensityCLF` implementan en cambio un softmax directo de 10 clases sobre la escala de intensidad de la CWA.

En cuanto a datos, el modelo insignia se entrenó con 523.569 registros de estación de 1.181 terremotos en Taiwán (2020–2025), combinando la red MEMS P-Alert y los informes de movimiento fuerte de la CWA. Existen variantes entrenadas solo con una red: P-Alert con 478.846 registros y CWA con 44.723 registros. Los ficheros v2-preview no son modelos reentrenados: son la misma red que su equivalente v1 con la ingeniería de características (distancia haversine, `lnR`, azimut, estandarización) y las transformaciones de salida movidas dentro del grafo ONNX. La diferencia relativa máxima frente a las salidas v1 es de 5,6e-6 (redondeo en float32) y de 1,0e-4 frente a los vectores de prueba incluidos en el repositorio.

## Capacidades

- Regresión de movimiento del terreno: predicción de PGA (gal) y PGV (cm/s) en una o varias localizaciones objetivo para un evento sísmico dado.
- Clasificación de intensidad sísmica CWA en 10 clases con probabilidades calibradas (variantes `IntensityCLF`), incluyendo mejor recuperación de intensidades altas poco frecuentes que el agrupado del resultado de regresión.
- Interfaz física (v2-preview): cálculo interno de distancia haversine, `lnR`, azimut, estandarización y transformación logarítmica a lineal.
- Broadcasting: un campo de evento de longitud 1 (`M`, `depth`, `ev_lat`, `ev_lon`) se emite frente a un array de objetivos de longitud N (`t_lat`, `t_lon`), lo que permite evaluar un terremoto en cientos de puntos en una sola llamada.
- Respuesta de sitio por estación: el modelo site-aware incorpora el índice de estación (945 estaciones más una ranura de desconocido) para aprovechar la respuesta local.
- Portabilidad: los ficheros ONNX se ejecutan en cualquier entorno compatible con `onnxruntime` (Python, Rust, C++).
- No dispone de capacidades de generación de texto, razonamiento general, código, visión, tool calling ni agentes; no es un modelo de lenguaje.

## Casos de uso

- Generación de ShakeMap regional en Taiwán: el modelo v2-preview permite evaluar un único evento sobre los 368 centros de municipio y distrito mediante broadcasting, produciendo un mapa de sacudida de forma rápida sin reimplementar la ingeniería de características.
- Evaluación de riesgo sísmico y escenarios: dada una magnitud, profundidad y epicentro hipotéticos, se obtiene PGA/PGV en ubicaciones de interés para estudios de vulnerabilidad estructural y planificación de emergencias.
- Sistemas de alerta temprana y estimación rápida de sacudida: integración del fichero ONNX en servicios de respuesta post-sísmica que necesitan una primera estimación de intensidad CWA por zona en milisegundos.
- Análisis de respuesta de sitio por estación: con `TDN-IntensityGMM-TW-site-524k-v2-preview.onnx` se puede estimar la amplificación local en las 945 estaciones conocidas, útil para estudios de microzonificación y validación de instrumentación.
- Aseguramiento y catástrofes: estimación de distribución de daños potenciales (intensidad esperada por municipio) para modelos de exposición y reaseguro, apoyándose en las probabilidades calibradas de la variante `IntensityCLF`.
- Investigación y calibración de GMM: las variantes por red (`-PAlert-479k-`, `-CWA-45k-`) permiten comparar el comportamiento de los datos MEMS densos frente a los informes de movimiento fuerte de la CWA en un pipeline reproducible.
- Integración en sistemas embebidos o de borde: al ser ONNX autocontenido y de tamaño reducido (repositorio de ~0,0 GB), puede desplegarse en un servicio C++ o Rust sin dependencias pesadas de Python.

## Benchmarks y rendimiento

Resultados en conjunto held-out reportados en la model card para el contrato v2-preview:

| Modelo | PGA R² | PGV R² | Intensidad exacta | Intensidad ±1 | n (held-out) |
|---|---|---|---|---|---|
| `TDN-IntensityGMM-TW-524k-v2-preview.onnx` | 0,782 | 0,739 | 0,766 | 0,984 | 82.282 |
| `TDN-IntensityGMM-TW-PAlert-479k-v2-preview.onnx` | 0,777 | 0,741 | 0,756 | 0,985 | 71.410 |
| `TDN-IntensityGMM-TW-site-524k-v2-preview.onnx` | 0,832 | 0,774 | 0,824 | 0,989 | 76.099 |

La model card menciona una sección de comparación con YuYu1015, pero los valores concretos de esa comparativa no están disponibles en la información proporcionada. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) por no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta al no publicarse el número de parámetros; los ficheros son ONNX float32 y el tamaño del repositorio completo figura como 0,0 GB, lo que indica huella muy reducida.
- GPU recomendadas: no se especifican en la model card; por la naturaleza del modelo (red tabular pequeña en ONNX) la inferencia es viable en CPU y en cualquier GPU compatible con `onnxruntime` (CUDA o ROCm).
- Cabe en GPU de consumo: sí, con toda probabilidad cabe en cualquier GPU de consumo (por ejemplo, series RTX 30/40/50), aunque no se publica un requisito mínimo concreto.
- Opciones de despliegue: `onnxruntime` en Python, Rust y C++ (única librería declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; la ejecución batch sobre 368 puntos (broadcasting) sugiere baja latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Aspecto | TDN-IntensityGMM-TW | TDN-IntensityCLF-TW | YuYu1015 |
|---|---|---|---|
| Tipo | Regresión tabular (PGA/PGV) | Clasificación 10 clases CWA | Modelo GMM citado en la model card |
| Datos de entrenamiento | 523.569 registros (P-Alert + CWA) | 523.569 registros (P-Alert + CWA) | No disponible |
| Salida | PGA (gal) y PGV (cm/s) | Probabilidades de intensidad | No disponible |
| Formato | ONNX (`onnxruntime`) | ONNX (`onnxruntime`) | No disponible |
| Licencia | Apache-2.0 | Apache-2.0 | No disponible |
| Contexto / parámetros | No aplica / no disponible | No aplica / no disponible | No disponible |
| Rendimiento | PGA R² 0,782 / PGV R² 0,739 (v2 merged) | No disponible | No disponible |

No hay información suficiente para una comparativa numérica detallada con YuYu1015 ni con otros GMM de Taiwán; los modelos comparables más directos son las propias variantes de la familia publicadas en el mismo repositorio (por red y site-aware).

## Limitaciones y advertencias

- Sesgos y representatividad: el modelo está entrenado exclusivamente con terremotos de Taiwán (2020–2025) y estaciones de P-Alert y CWA; las predicciones fuera de esa región o de ese periodo no están garantizadas.
- Riesgo de extrapolación: el rendimiento en magnitudes, profundidades o PGA/PGV extremos fuera del rango de entrenamiento no está documentado.
- Alucinación: no aplica en el sentido de generación de texto, pero sí existe el riesgo de predicciones internamente inconsistentes en zonas sin cobertura instrumental o con geometría inusual.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y conservación del aviso de licencia; no hay restricciones adicionales documentadas.
- Advertencia sobre el contrato de entrada: la versión v2-preview incluye la ingeniería de características en el grafo; la interfaz v1 requiere que el llamador calcule correctamente las 10 características o los resultados serán incorrectos. La diferencia entre ambos contratos es numéricamente despreciable (≤5,6e-6) solo si la ingeniería de características es equivalente.
- Discrepancia en la fecha: el repositorio figura como creado el 2026-10-13 y actualizado el 2026-12-14, con 0 descargas y 0 likes, lo que indica un modelo muy reciente y sin validación independiente de la comunidad.
- No se publican detalles de la arquitectura, parámetros ni proceso de entrenamiento (función de pérdida, validación, calibración), lo que limita la auditabilidad del modelo en producción.
- La intensidad CWA derivada por umbrales a partir de la regresión puede perder precisión en las clases altas frente a la variante `IntensityCLF`, que la model card recomienda explícitamente para ese caso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/walbcglgh/TDN-IntensityGMM-TW
- Página del autor: https://huggingface.co/walbcglgh
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios de código ni demos.
