# Younicorn/timestral-209m-ONNX

## Resumen

Timestral-209M-ONNX es la exportación a formato ONNX del modelo base mistralai/Timestral-209M, un modelo de 209 millones de parámetros orientado a forecasting de series temporales. Lo publica el usuario Younicorn en Hugging Face como un repositorio que agrupa distintas precisiones (fp16 y q8f16) en grafos ONNX con pesos externos, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlos directamente.

El modelo resuelve tareas de predicción de series temporales, como se deduce de las métricas MASE reportadas sobre los conjuntos m4-hourly y tourism-monthly. Su relevancia práctica radica en que ofrece una versión cuantizada (q8f16, 224 MB) que reduce el peso a la mitad respecto a fp16 (420 MB) sin pérdida medible de calidad en las métricas reportadas, lo que facilita el despliegue en entornos con recursos limitados, incluyendo CPU, WASM y WebGPU.

El repositorio tiene un tamaño total de 1,5 GB, incluye pesos externos (*.onnx_data) junto a los grafos y se distribuye bajo licencia mistral-modified-mit, heredada del modelo base. No se dispone de información sobre arquitectura interna, datos de entrenamiento ni idiomas soportados en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: mistralai/Timestral-209M) |
| Parametros totales | 209 millones (según nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (float16 pesos y cómputo), q8f16 (pesos 8 bits, cómputo float16) |
| Idiomas soportados | no disponible |
| Licencia | mistral-modified-mit |
| Formato de pesos | ONNX con pesos externos (*.onnx_data) |
| Libreria | onnx |
| Tamano del repo | 1,5 GB |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

No se ha proporcionado información sobre la arquitectura interna del modelo base mistralai/Timestral-209M más allá de su nombre y tamaño (209M parámetros). El repositorio es una exportación a ONNX: los grafos se organizan como `onnx/{component}_{precision}.onnx` con pesos externos adyacentes (`*.onnx_data`). Se ofrecen dos precisiones: fp16 (pesos y cómputo en float16) y q8f16 (pesos de 8 bits con cómputo en float16). Los grafos en float32 se usan como referencia para construir las demás precisiones pero no se publican. Las variantes que perdían calidad o no aportaban ganancia fueron eliminadas.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo técnicas de alineación como RLHF o DPO. Tampoco se detallan innovaciones técnicas específicas más allá de la propia exportación a ONNX y la cuantización.

## Capacidades

- Predicción de series temporales (forecasting), según las métricas MASE reportadas sobre los conjuntos m4-hourly y tourism-monthly.
- Ejecución en múltiples runtimes de ONNX Runtime: Python, C++, C#, transformers.js.
- Compatibilidad con GPU, CPU, WebGPU y WASM (según la tabla de precisiones del autor).
- No se dispone de información sobre generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes, capacidades multilingües ni modos especiales como thinking mode.

## Casos de uso

- Predicción de demanda horaria: el modelo puede generar pronósticos sobre series con frecuencia horaria, como demuestra su evaluación en m4-hourly (MASE 0,67), integrándose en pipelines de planificación de capacidad.
- Forecasting turístico mensual: adecuado para predecir series mensuales del sector turístico, según la evaluación en tourism-monthly (MASE 1,35), útil para planificación de recursos estacionales.
- Despliegue en navegador o entornos web: la precisión fp16 es compatible con WebGPU y WASM, lo que permite ejecutar el modelo directamente en el cliente sin backend dedicado.
- Inferencia en CPU sin GPU: la precisión q8f16 (224 MB) está pensada para CPU y WASM, permitiendo forecasting en servidores sin acelerador gráfico.
- Integración en aplicaciones .NET o C++: al ser grafos ONNX estándar, se pueden cargar desde C# o C++ mediante ONNX Runtime en aplicaciones de escritorio o servicios empresariales.
- Prototipado rápido en Python: cualquier programa de ONNX Runtime en Python puede cargar los grafos directamente, facilitando la evaluación y comparación con otros modelos de forecasting.
- Despliegue con memoria limitada: la versión q8f16 ocupa 463 MB de memoria en carga ligera frente a 695 MB de fp16, lo que la hace adecuada para entornos con restricciones de RAM.

## Benchmarks y rendimiento

Datos de rendimiento reportados por el autor (medidos en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29). La fidelidad es la similitud coseno de las salidas respecto al grafo float32 sobre entradas reales (1 = idéntico). Menor es mejor para MASE.

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 420 MB | GPU, CPU, WebGPU, WASM | forecast m4-hourly: MASE 0,67 · forecast tourism-monthly: MASE 1,35 | 481,6 series/s (GPU) | 695 MB |
| q8f16 | 224 MB | GPU, CPU, WASM | forecast m4-hourly: MASE 0,67 · forecast tourism-monthly: MASE 1,35 | 447,6 series/s (GPU) | 463 MB |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no se proporciona VRAM específica; el autor reporta memoria de proceso en carga ligera de 695 MB (fp16) y 463 MB (q8f16).
- GPU recomendadas: el autor midió con una NVIDIA RTX 4070 Ti (12 GB); no se especifican otras GPU.
- Compatibilidad con consumer GPU: sí; con 420 MB (fp16) o 224 MB (q8f16) de pesos, cabe en cualquier GPU consumer moderna.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), con soporte para GPU (CUDA), CPU, WebGPU y WASM.
- Latencia y throughput: 481,6 series/s en GPU para fp16 y 447,6 series/s en GPU para q8f16 (medido en RTX 4070 Ti con ONNX Runtime 1.29).
- Nota del autor: un batch mayor o el pool de memoria por defecto de ONNX Runtime consumen más memoria.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base mistralai/Timestral-209M sería la referencia natural, pero no se han aportado datos de otros modelos de forecasting de tamaño similar para establecer una comparativa.

## Limitaciones y advertencias

- No se dispone de información sobre sesgos conocidos del modelo.
- Riesgo de alucinación: no aplica de forma directa al tratarse de un modelo de forecasting, pero no se han documentado límites de fiabilidad en las predicciones.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: licencia mistral-modified-mit (heredada del modelo base); deben revisarse los términos concretos en el enlace de licencia antes de uso comercial.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la fidelidad reportada sin acceso al modelo base.
- Las métricas de velocidad y memoria se midieron en un hardware concreto (RTX 4070 Ti, i7-8700K) y con ONNX Runtime 1.29; el rendimiento puede variar en otros entornos.
- La memoria reportada corresponde a carga ligera; batches mayores o la configuración por defecto del pool de memoria de ONNX Runtime incrementan el consumo.
- El repositorio tiene 48 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/timestral-209m-ONNX
- Modelo base: https://huggingface.co/mistralai/Timestral-209M
- Licencia (enlace indicado en la model card): https://huggingface.co/mistralai/Timestral-209M
