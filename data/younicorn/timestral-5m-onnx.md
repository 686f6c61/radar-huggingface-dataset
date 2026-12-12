# Younicorn/timestral-5m-ONNX

## Resumen

Timestral-5m-ONNX es la conversión a formato ONNX del modelo mistralai/Timestral-5M, publicada por el usuario Younicorn. Se trata de una exportación de grafos ONNX con pesos externos, pensada para su carga directa en cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js). El repositorio agrupa varias precisiones en un mismo espacio mediante la convención de nombres `onnx/{componente}_{precision}.onnx`.

El modelo base es un modelo de series temporales de Mistral AI, no un modelo de lenguaje: los benchmarks publicados en la model card son métricas de previsión (MASE sobre los conjuntos M4-hourly y Tourism-monthly), lo que sitúa el modelo en la categoría de forecasting, no en la de generación de texto. El nombre "5M" sugiere un tamaño del orden de 5 millones de parámetros, aunque este dato no se confirma explícitamente en la información disponible.

La relevancia de esta publicación es fundamentalmente práctica: ofrece una vía de despliegue en producción mediante ONNX Runtime con dos precisiones (bf16 y q8bf16) y mediciones concretas de velocidad y VRAM sobre una RTX 4070 Ti. El repositorio no incluye los grafos float32 de referencia, y las variantes que perdían calidad fueron descartadas por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de series temporales; arquitectura del base no detallada) |
| Parámetros totales | no disponible (el nombre indica "5M", sin confirmación explícita) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16, q8bf16 (8 bits en pesos con cómputo bf16) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | mistral-modified-mit |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base mistralai/Timestral-5M en los datos proporcionados: no se detalla si emplea transformer, SSM, arquitectura híbrida u otra aproximación para series temporales, ni se especifican datos de entrenamiento, número de tokens, composición del dataset ni procesos de ajuste (RLHF, DPO u otros).

Lo que sí documenta la model card es el proceso de exportación: se generan grafos ONNX por componente y precisión, con los pesos almacenados en ficheros externos junto a cada grafo. Los grafos float32 actúan como referencia de la que se derivan las demás precisiones, pero no se publican. Las variantes que perdían calidad respecto a la referencia fueron eliminadas del repositorio en lugar de listarse. La calidad de las precisiones publicadas se mide como fidelidad al float32 mediante similitud coseno sobre entradas reales, además de la métrica propia de la tarea.

## Capacidades

- Previsión de series temporales (forecasting) sobre conjuntos como M4-hourly y Tourism-monthly.
- Ejecución en cualquier programa compatible con ONNX Runtime: Python, C++, C#, transformers.js.
- Dos precisiones disponibles: bf16 (pesos y cómputo en bfloat16) y q8bf16 (pesos de 8 bits con cómputo bfloat16).
- Ejecución en GPU CUDA según las mediciones del autor.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo; el modelo base es de series temporales y la información disponible no atribuye ninguna de estas capacidades.

## Casos de uso

- Previsión de demanda horaria: el modelo reporta un MASE de 0,79 en M4-hourly, por lo que es adecuado para estimar demanda eléctrica, tráfico o carga de servidores con granularidad horaria.
- Previsión de series mensuales de negocio: con MASE de 1,45 en Tourism-monthly, puede emplearse en planificación de ingresos, ocupación hotelera o flujos turísticos a escala mensual.
- Despliegue embebido en aplicaciones .NET o C++: al estar en ONNX con pesos externos, se integra en servicios nativos sin dependencia de frameworks de deep learning de Python.
- Inferencia en el navegador: la compatibilidad con transformers.js permite ejecutar el grafo en cliente para previsiones ligeras sin backend.
- Servicios de forecasting de baja latencia en GPU de consumo: con 273 MB de VRAM en bf16 y 1048,5 ítems/s medidos en una RTX 4070 Ti, encaja en pipelines que procesan muchos ítems por segundo en hardware asequible.
- Reducción de huella en producción con q8bf16: 6 MB de tamaño y 269 MB de VRAM con métricas de calidad idénticas a bf16 según la model card, útil cuando el espacio o el ancho de banda son restrictivos.
- Componente dentro de un sistema mayor de analítica: al cargarse desde ONNX Runtime, puede incrustarse como paso de previsión en un pipeline de datos existente en Python o C#.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA:

| Precisión | Tamaño | Calidad (MASE, menor es mejor) | Velocidad | VRAM |
|---|---|---|---|---|
| bf16 | 11 MB | M4-hourly: 0,79 · Tourism-monthly: 1,45 | 1048,5 ítems/s | 273 MB |
| q8bf16 | 6 MB | M4-hourly: 0,79 · Tourism-monthly: 1,45 | 982,7 ítems/s | 269 MB |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: 273 MB en bf16 y 269 MB en q8bf16, según mediciones del autor sobre RTX 4070 Ti.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; las mediciones de referencia se hicieron en una RTX 4070 Ti de 12 GB.
- Cabe holgadamente en cualquier GPU de consumo: el consumo de VRAM inferior a 300 MB lo permite incluso en tarjetas de gama baja con CUDA.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 1048,5 ítems/s en bf16 y 982,7 ítems/s en q8bf16, medias sobre los conjuntos evaluados.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos de forecasting comparables ni datos que permitan una comparación rigurosa de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El repositorio no incluye los grafos float32 de referencia, por lo que no es posible reproducir la medición de fidelidad por similitud coseno a partir de los artefactos publicados.
- Solo se publican dos precisiones; las variantes descartadas por pérdida de calidad no están disponibles, lo que limita las opciones de despliegue en entornos con restricciones específicas.
- Las métricas de velocidad y VRAM proceden de una única configuración hardware (RTX 4070 Ti, ONNX Runtime 1.29, CUDA) y pueden no extrapolarse a otras GPU o versiones del runtime.
- El modelo base es de series temporales: no debe esperarse generación de texto, razonamiento ni capacidades de lenguaje, pese a la asociación con Mistral AI en el nombre.
- La licencia mistral-modified-mit es la del modelo base; es necesario revisar sus términos en el enlace oficial antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0.0 GB reportado, lo que sugiere que los artefactos podrían no estar completamente subidos o indexados; conviene verificar la integridad de los ficheros antes de usarlos en producción.
- No se dispone de información sobre sesgos, riesgo de alucinación ni cobertura idiomática, al no tratarse de un modelo generativo de lenguaje.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/timestral-5m-ONNX
- Modelo base: https://huggingface.co/mistralai/Timestral-5M
- Licencia (referenciada en la model card): https://huggingface.co/mistralai/Timestral-5M
