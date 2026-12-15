# wikimind/wikimind-chart-5M

## Resumen

ChartMind (5.1M) es un modelo minúsculo desarrollado por wikimind que transforma el perfil estadístico de una tabla de datos en una especificación de gráfico de 12 ranuras (tipo, columnas x/y/grupo, agregación, ordenación, paleta, tema, rejilla, leyenda, tamaño y opacidad). No procesa los valores brutos de la tabla, sino únicamente su perfil estadístico, de modo que un intérprete posterior dibuja la imagen con los datos reales y las cifras mostradas son siempre exactas.

Con 5,1 millones de parámetros y exportación a ONNX (float32 e int8), el modelo está pensado para ejecutarse en CPU o incluso en el navegador, lo que lo convierte en una alternativa muy ligera frente a los enfoques basados en LLM para la generación automática de visualizaciones. Su relevancia radica en la combinación de un tamaño mínimo, licencia Apache 2.0 y un mecanismo de decodificación restringida por gramática que garantiza el 100 % de especificaciones válidas.

La información pública disponible es escasa: la model card no detalla el pipeline de Hugging Face ni el formato de pesos exacto más allá de la exportación ONNX, y el repositorio aparece con un tamaño de 0,0 GB en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de conjunto de columnas con sesgo de atención relacional + decoder de punteros con decodificación restringida por gramática |
| Parametros totales | 5,1 M (según el nombre del modelo y la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | float32 e int8 (exportación ONNX) |
| Idiomas soportados | fr, en |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (float32 e int8); no se indica si hay safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder especializado: un encoder de conjunto de columnas con sesgo de atención relacional procesa el perfil estadístico de cada columna de la tabla, y un decoder de punteros genera la especificación del gráfico ranura a ranura. La decodificación está restringida por una gramática que define las combinaciones válidas de los 12 campos, lo que asegura que el 100 % de las especificaciones producidas sean sintácticamente válidas.

El entrenamiento se realizó exclusivamente sobre tablas sintéticas (series temporales, categorías, relaciones y distribuciones) anotadas por un experto basado en reglas. No se menciona el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable es la separación entre la generación de la especificación y el renderizado: el modelo nunca ve los valores crudos, por lo que no puede inventar cifras, y el intérprete posterior dibuja con los datos reales.

## Capacidades

- Generación de especificaciones de gráfico en 12 ranuras: tipo, columnas x/y/grupo, agregación, ordenación, paleta, tema, rejilla, leyenda, tamaño y opacidad.
- Decodificación restringida por gramática con el 100 % de especificaciones válidas.
- Procesamiento de perfiles estadísticos de tablas, no de valores brutos.
- Ejecución en CPU y en navegador mediante ONNX (float32 e int8).
- Soporte de tablas con series temporales, categorías, relaciones y distribuciones.
- Idiomas: francés e inglés (los identificadores de campos y etiquetas de la especificación).
- No se indica soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Generación automática de gráficos en herramientas de business intelligence: el modelo recibe el perfil estadístico de una tabla y devuelve la especificación del gráfico; el intérprete dibuja con los datos reales, garantizando cifras exactas sin que el modelo las manipule.
- Visualización en el navegador sin backend: al exportarse a ONNX int8 y ejecutarse en CPU o en el navegador, permite ofrecer sugerencias de gráfico en aplicaciones web ligeras sin enviar datos a un servidor.
- Asistentes de análisis exploratorio de datos: integrado en un cuaderno o IDE, sugiere el tipo de gráfico y las columnas x/y/grupo adecuadas a partir del perfil de la tabla, acelerando el análisis inicial.
- Generación de paneles en pipelines de datos: en un flujo ETL, el modelo puede producir especificaciones de gráfico para cada tabla de salida y alimentar un renderizador que genere informes automáticos.
- Educación y divulgación de visualización: al ser un modelo de 5,1 M de parámetros con licencia Apache 2.0, puede desplegarse en entornos docentes para enseñar cómo se elige un gráfico según la estructura de los datos.
- Prototipado rápido de dashboards: permite generar borradores de especificaciones de gráfico para varias tablas en segundos, que luego un analista revisa y ajusta antes de publicar.
- Integración en herramientas de hoja de cálculo: el modelo puede sugerir gráficos a partir del perfil estadístico de un rango seleccionado, ejecutándose localmente sin conexión.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un conjunto de validación sintético:

| Metrica | Valor |
|---|---|
| Especificaciones semánticamente válidas (modelo) | 1,000 |
| Especificaciones válidas según la gramática (aleatoria) | 0,240 |
| Especificaciones válidas (experto) | 0,966 |
| Acuerdo con el experto: tipo | 0,58 |
| Acuerdo con el experto: x | 0,72 |
| Acuerdo con el experto: y | 0,55 |
| Acuerdo con el experto: grupo | 0,80 |
| Renderizados exitosos | 0,96 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 y del orden de decenas de MB en int8, dado el tamaño de 5,1 M de parámetros.
- GPU recomendadas: no requiere GPU; está diseñado para CPU y navegador. Cualquier GPU consumer (RTX 4090, RTX 3060, etc.) es sobrada.
- Cabe en cualquier GPU consumer y también en CPU y en el navegador mediante ONNX.
- Opciones de despliegue: ONNX Runtime (CPU o WebAssembly/WebGPU en navegador); no se indican integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (generación de especificaciones de gráfico a partir de perfiles de tablas) con los que contrastar parámetros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Entrenado únicamente con datos sintéticos: el techo de calidad está acotado por el experto basado en reglas, con un acuerdo del 0,966 en validez semántica.
- Varios gráficos pueden ser válidos para una misma tabla, por lo que el acuerdo exacto con el experto (0,58 en tipo, 0,55 en y) es una cota inferior de la calidad.
- Riesgo de alucinación limitado en las cifras (el modelo no ve los valores brutos), pero puede proponer especificaciones subóptimas o poco habituales.
- Idiomas soportados limitados a francés e inglés.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; no se indican restricciones adicionales.
- El repositorio aparece con 0,0 GB y 0 descargas en el momento de la consulta, lo que sugiere que los artefactos pueden no estar publicados o que el modelo es muy reciente.
- No se detalla el pipeline de Hugging Face ni el formato de pesos exacto más allá de ONNX.

## Enlaces

- Hugging Face: https://huggingface.co/wikimind/wikimind-chart-5M
