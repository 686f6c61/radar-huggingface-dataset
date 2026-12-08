# udgamlabs/NanoCast-40M

## Resumen

NanoCast-40M es un modelo global de predicción meteorológica desarrollado por Udgam Labs. A partir de dos instantáneas de la atmósfera separadas 6 horas, predice el estado siguiente a 6 horas y repite el proceso 40 veces para generar una predicción de 10 días sobre todo el planeta en una rejilla de 1,5°. Cubre temperatura, viento, presión y humedad en 8 alturas, además de variables de superficie y precipitación.

El modelo tiene 40 millones de parámetros y se distribuye como un único fichero ONNX de 80,2 MB, lo que permite ejecutarlo íntegramente en el navegador mediante WebGPU (Chrome o Edge) o con ONNX Runtime en Python. Según el autor, los 40 pasos de predicción tardan unos 3 segundos en la GPU integrada de un Mac mini y entre 7 y 12 segundos en su CPU, sin necesidad de servidor.

Su relevancia radica en la combinación de tamaño reducido, licencia Apache 2.0 y despliegue sin infraestructura: es un modelo de investigación y demostración que acerca la predicción meteorológica neuronal a entornos de recursos limitados y a aplicaciones web interactivas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo neuronal de predicción meteorológica global; se desconoce la familia concreta) |
| Parámetros totales | 40M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de series temporales; ventana de 2 estados separados 6 h) |
| Tipos de cuantización | FP16 (fichero ONNX `nanocast_40m_fp16.onnx`); no se documentan otras |
| Idiomas soportados | No aplica (modelo numérico, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP16); el repositorio también incluye safetensors y PyTorch según los tags |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna (tipo de transformer, capas, mecanismos de atención ni diseño del bloque de avance temporal). El modelo opera sobre tensores de entrada de forma `[2, 44, 121, 240]`: dos estados atmosféricos consecutivos (t−6 h y t) con 44 canales sobre una rejilla global de 121×240 puntos (1,5° de resolución). Además recibe un tensor de forzamientos de forma `[1, 6, 121, 240]` que incluye orografía, máscara tierra-mar, seno y coseno de la latitud, y radiación solar en la cima de la atmósfera en t y t+6 h.

La salida consta de dos tensores: el estado pronosticado siguiente (`next_prog`) y la precipitación (`rain`). El entrenamiento se realizó presumiblemente con datos ERA5 y evaluación sobre WeatherBench2, según los tags del repositorio, aunque no se especifican el número de tokens, la composición exacta del dataset, ni si hubo ajuste por RLHF/DPO (no aplicable en este dominio). Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Predicción meteorológica global determinista a 10 días en pasos de 6 horas (40 pasos autoregresivos).
- Predicción de 44 variables atmosféricas y de superficie: temperatura, viento, presión y humedad en 8 alturas, más variables de superficie y precipitación.
- Resolución espacial de 1,5° sobre rejilla global de 121×240 puntos.
- Entrada basada en dos estados ERA5 consecutivos y forzamientos físicos (orografía, máscara tierra-mar, latitud, radiación solar).
- Ejecución en navegador con WebGPU (Chrome/Edge) y en Python con ONNX Runtime.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingües, de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Predicción meteorológica interactiva en web: el modelo se ejecuta en el navegador del usuario vía WebGPU, permitiendo visualizar pronósticos globales de 10 días sin backend ni coste de servidor, como demuestra el Space oficial.
- Educación y divulgación científica: su tamaño (80 MB) y licencia permisiva permiten incluirlo en cuadernos didácticos para explicar modelos neuronales de predicción del tiempo y comparar con ERA5.
- Investigación en modelos meteorológicos ligeros: sirve como línea base de bajo coste computacional para estudiar el escalado de modelos neuronales del tiempo y la propagación de errores en predicciones autoregresivas de 40 pasos.
- Prototipado rápido de aplicaciones climáticas: desarrolladores pueden integrar el ONNX en pipelines de Python (ONNX Runtime) para generar pronósticos de variables concretas (p. ej., temperatura a 2 m en una ubicación) sin depender de APIs externas.
- Análisis de eventos extremos: como muestra la model card con el huracán Ian, el modelo reproduce estructuras sinópticas (presión mínima a nivel del mar) con errores acotados, útil para experimentos de seguimiento de ciclones en entornos educativos.
- Despliegue en dispositivos de borde: al ser un único fichero ONNX de 80 MB en FP16, puede ejecutarse en portátiles, mini-PC o navegadores sin GPU dedicada, habilitando demos offline o en redes limitadas.
- Comparación de metodologías: útil como referencia ligera frente a modelos meteorológicos neuronales de mayor tamaño en estudios de compromiso precisión-coste.

## Benchmarks y rendimiento

La model card proporciona un único resultado cualitativo/cuantitativo en el ejemplo de código: para el huracán Ian iniciado el 25 de septiembre de 2022 a las 00 UTC, NanoCast predice una presión mínima a nivel del mar de 996,1 hPa a +72 h, frente a 992,0 hPa de ERA5 en la misma rejilla. No se publican tablas de RMSE, ACC ni comparaciones sistemáticas con otros modelos en la información disponible.

| Métrica | NanoCast-40M | ERA5 (referencia) |
|---|---|---|
| Presión mínima a nivel del mar, huracán Ian, +72 h | 996,1 hPa | 992,0 hPa |

No se han publicado resultados de benchmarks adicionales (RMSE, ACC, WeatherBench2) en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP16 para el modelo (80,2 MB de pesos) más los tensores de activación de la rejilla (44×121×240 en FP16, unos 2,5 MB por estado), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU integrada o dedicada con soporte WebGPU (el autor cita un Mac mini); en Python, cualquier GPU compatible con ONNX Runtime, incluidas RTX 4090, A100 o H100, aunque el modelo está sobredimensionado para ellas.
- Cabe en GPU consumer: sí, en cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (Python), onnxruntime-web con WebGPU (navegador), y presumiblemente cualquier runtime compatible con ONNX.
- Latencia y throughput: 40 pasos en unos 3 segundos en la GPU de un Mac mini vía WebGPU, y entre 7 y 12 segundos en su CPU. No se documenta throughput por lotes.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables (parámetros, contexto, rendimiento, licencia) para establecer una comparativa rigurosa. Los modelos meteorológicos neuronales de referencia (como GraphCast, Pangu-Weather o FourCastNet) no aparecen documentados en la model card, por lo que no es posible comparar cifras sin inventar datos.

| Modelo | Parámetros | Resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| NanoCast-40M | 40M | 1,5° | Apache 2.0 | ONNX en Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo determinista: no genera ensembles ni incertidumbre, lo que limita su uso en predicción probabilística.
- Resolución gruesa (1,5°): no apta para predicción local o de alta resolución; los fenómenos de mesoescala no se resuelven.
- Errores acumulativos: al ser autoregresivo durante 40 pasos, el error crece con el horizonte; el ejemplo del huracán Ian muestra un desplazamiento de la tormenta respecto a ERA5.
- Entrenado presumiblemente con ERA5: puede heredar sesgos del reanálisis y no está validado para condiciones fuera de distribución (p. ej., clima futuro).
- La model card no documenta sesgos específicos, composición del dataset ni procesos de validación independiente.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; es un modelo de investigación, no un servicio operativo certificado.
- No apto para toma de decisiones críticas (aviación, protección civil) sin validación adicional.
- Dependencia de forzamientos externos correctos (radiación solar, orografía, máscara tierra-mar) para un funcionamiento adecuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/NanoCast-40M
- Demo en el navegador (Space): https://huggingface.co/spaces/udgamlabs/NanoCast
- Código en GitHub: https://github.com/udgamlabs/nanocast
- Página del modelo en Udgam Labs: https://udgamlabs.com/models/nanocast
