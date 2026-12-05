# udgamlabs/NanoCast-40M

## Resumen

NanoCast-40M es un modelo global de predicción meteorológica desarrollado por Udgam Labs, con 40 millones de parámetros. A partir de dos instantáneas de la atmósfera separadas 6 horas, predice el estado siguiente y repite esa operación 40 veces para generar una previsión de 10 días sobre una rejilla global de 1,5 grados (121 x 240 puntos). Cubre temperatura, viento, presión y humedad a 8 alturas, además de variables de superficie y precipitación (44 canales en total).

El modelo se distribuye como un único fichero ONNX de 80,2 MB en fp16, lo que permite ejecutarlo íntegramente en el navegador mediante WebGPU (Chrome o Edge) o en CPU con ONNX Runtime. En un Mac mini, los 40 pasos tardan aproximadamente 3 segundos en GPU integrada y entre 7 y 12 segundos en CPU. Esto lo convierte en una alternativa ligera y desplegable sin servidor frente a modelos meteorológicos de mayor tamaño.

Es relevante ahora porque demuestra que una previsión global a 10 días puede ejecutarse en hardware de consumo y en el propio navegador, con pesos abiertos bajo licencia Apache 2.0. Está entrenado con datos ERA5 y evaluado contra WeatherBench2, y se orienta a experimentación, visualización interactiva y docencia más que a operación meteorológica crítica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para predicción meteorológica autorregresiva sobre rejilla global; detalles internos de capas no disponibles |
| Parametros totales | 40 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de 2 estados separados 6 h, horizonte autorregresivo de 40 pasos (10 días) |
| Tipos de cuantizacion | fp16 (fichero ONNX principal); no se documentan otras |
| Idiomas soportados | no disponible (modelo numérico de series temporales, sin interfaz de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (nanocast_40m_fp16.onnx, 80,2 MB); safetensors y PyTorch mencionados en tags |
| Rejilla de salida | 1,5 grados, 121 x 240 puntos, 44 canales |
| Paso temporal | 6 horas; 40 pasos = 240 horas (10 días) |
| Entradas | x_prog, x_prev (estado actual y anterior) y x_forc (6 canales de forzamiento) |
| Forzamientos | orografía, máscara tierra-mar, sin/cos de latitud, insolación en t y t+6 h |
| Tamaño del repo | 0,2 GB |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna (tipo de bloques, número de capas, mecanismos de atención). Lo que sí se especifica es el esquema de funcionamiento: un modelo autorregresivo que recibe dos estados atmosféricos consecutivos (t-6 h y t) junto con seis canales de forzamiento estático y dinámico, y produce el estado en t+6 h. La predicción se realimenta 40 veces para alcanzar el horizonte de 10 días. Los datos se normalizan con media y desviación típica por canal almacenadas en `stats.json`.

El entrenamiento se basa en ERA5 (reanálisis del ECMWF) y la evaluación se referencia a WeatherBench2. No se especifican en la información disponible el número de tokens o muestras de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o ajuste fino por preferencias (no procede en un modelo numérico). Tampoco se documentan innovaciones como decodificación especulativa o atención lineal. La innovación principal declarada es la compacidad: un único fichero ONNX de 80,2 MB ejecutable en WebGPU.

## Capacidades

- Predicción meteorológica global determinista a 10 días sobre rejilla de 1,5 grados.
- Predicción de temperatura, viento, presión y humedad a 8 niveles de altura.
- Predicción de variables de superficie (incluida temperatura a 2 m) y precipitación (salida `rain`).
- Ejecución en navegador mediante WebGPU (Chrome/Edge) y en Python con ONNX Runtime.
- Inferencia en CPU y GPU integrada sin servidor.
- Entrada de condiciones iniciales propias (cualquier estado ERA5 compatible con la rejilla).
- No incluye tool calling, function calling, capacidades de agente ni razonamiento multi-paso.
- No es un modelo de lenguaje: no genera texto ni tiene capacidades multilingües.

## Casos de uso

- Visualización meteorológica interactiva en web: cargar el ONNX en el navegador con WebGPU y renderizar previsiones globales a 10 días sin backend, útil para demos y portales divulgativos.
- Docencia y formación: mostrar en tiempo real cómo evoluciona un ciclón (el ejemplo de la model card reproduce el huracán Ian a +72 h) permite explicar dinámica atmosférica con datos reales de ERA5.
- Prototipado rápido de productos meteorológicos: validar ideas de interfaz o de posprocesado antes de invertir en modelos mayores o en infraestructura de servidor.
- Investigación en modelos ligeros: servir de baseline compacto para comparar arquitecturas o estrategias de entrenamiento en predicción meteorológica.
- Aplicaciones offline o de borde: al pesar 80,2 MB y ejecutarse en CPU, puede integrarse en dispositivos con recursos limitados para previsiones aproximadas.
- Análisis de sensibilidad y experimentación con condiciones iniciales: lanzar múltiples previsiones desde estados ERA5 distintos para estudiar la dispersión del modelo.
- Generación de datasets sintéticos de previsiones para entrenar o evaluar otros sistemas.

## Benchmarks y rendimiento

La información disponible incluye una comparación cualitativa y puntual, no una batería de benchmarks estándar (no hay MMLU, HumanEval ni GSM8K, que no aplican a este tipo de modelo). El único dato numérico publicado es la presión mínima del huracán Ian a +72 h:

| Métrica | NanoCast-40M | ERA5 (referencia) |
|---|---|---|
| Presión mínima a +72 h (huracán Ian, 25 sep 2022 00 UTC) | 996,1 hPa | 992,0 hPa |
| Tiempo de inferencia, 40 pasos, Mac mini GPU (WebGPU) | ~3 s | no aplica |
| Tiempo de inferencia, 40 pasos, Mac mini CPU | 7-12 s | no aplica |

No se han publicado resultados sistemáticos de benchmarks (RMSE por variable, ACC, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el fichero ONNX ocupa 80,2 MB en fp16; el repo completo son 0,2 GB. La memoria en ejecución es moderada y cabe en cualquier GPU de consumo actual.
- GPU recomendadas: cualquier GPU con soporte WebGPU (GPU integradas de Apple Silicon, GPUs de escritorio recientes). En servidor, cualquier GPU NVIDIA/AMD con ONNX Runtime.
- Cabe en GPU de consumo: sí, ampliamente; también en CPU.
- Opciones de despliegue: ONNX Runtime (Python), onnxruntime-web con WebGPU (navegador), y potencialmente otros runtimes compatibles con ONNX.
- Latencia y throughput: ~3 s para 40 pasos en Mac mini con WebGPU; 7-12 s en CPU del mismo equipo. Throughput no documentado para GPU de servidor.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución / contexto | Licencia | Despliegue |
|---|---|---|---|---|
| NanoCast-40M | 40 M | 1,5 grados, 10 días | Apache 2.0 | ONNX, navegador, CPU |
| Modelos meteorológicos de gran escala (p. ej. GraphCast, Pangu-Weather) | cientos de millones a miles de millones | mayor resolución, 10 días | varía | GPU de servidor |
| Modelos de reanálisis numérico (IFS) | no aplica (físico) | alta resolución | propietario | HPC |

No se dispone en la información proporcionada de cifras comparativas de rendimiento (RMSE/ACC) frente a GraphCast, Pangu-Weather u otros. La comparación anterior es cualitativa y se basa en conocimiento general de la categoría, no en datos publicados en la model card.

## Limitaciones y advertencias

- Resolución gruesa (1,5 grados): no apta para predicción local o de alta resolución.
- Precisión limitada: el ejemplo del huracán Ian muestra un error de ~4 hPa en presión mínima y un desplazamiento del ciclón respecto a ERA5.
- Modelo determinista: no genera ensembles ni incertidumbre por defecto.
- Deriva autorregresiva: al realimentar 40 pasos, los errores se acumulan con el horizonte.
- Dependencia de condiciones iniciales ERA5 compatibles con la rejilla; no se documentan otras fuentes.
- No es un modelo de lenguaje: no tiene sesgos lingüísticos, pero puede heredar sesgos de ERA5 (p. ej. en regiones con menor calidad de reanálisis).
- Riesgo de alucinación no aplica en sentido lingüístico, pero sí de predicciones plausibles pero incorrectas en eventos extremos.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantía ni soporte; no apta para operación meteorológica crítica sin validación.
- La información sobre arquitectura interna y datos de entrenamiento es escasa; difícil de auditar.

## Enlaces

- Hugging Face: https://huggingface.co/udgamlabs/NanoCast-40M
- Demo en navegador: https://huggingface.co/spaces/udgamlabs/NanoCast
- Código en GitHub: https://github.com/udgamlabs/nanocast
- Página del modelo: https://udgamlabs.com/models/nanocast
