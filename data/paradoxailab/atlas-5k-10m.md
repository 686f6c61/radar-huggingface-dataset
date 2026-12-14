# paradoxailab/atlas-5k-10m

## Resumen

Atlas-5K 10M es un modelo de predicción espacio-temporal desarrollado por ParadoxAI Lab (Aditya Kumar y Anupam Singh) dentro de su serie Paradox World Model (entrada número 58, modelo 55 de 56 publicados). Su tarea concreta es la predicción de las próximas 24 horas de cinco variables meteorológicas —temperatura, punto de rocío, dirección del viento, velocidad del viento y presión a nivel del mar— en estaciones meteorológicas de todo el mundo.

El modelo se entrena sobre WEATHER-5K (ICML 2026), un conjunto de datos con 5.672 estaciones meteorológicas y registros horarios entre 2014 y 2023. Con 9.639.780 parámetros, es un modelo compacto que genera pronósticos probabilísticos mediante tres cuantiles por variable, lo que permite cuantificar la incertidumbre de la predicción. Se entrenó en una NVIDIA A100-SXM4-80GB y se publica bajo licencia Apache-2.0 con pesos en formato PyTorch.

Su relevancia radica en que, según los resultados registrados por el autor, supera a modelos de forecasting de series temporales de propósito general como TimesFM 2.5/3.0, Chronos-2, Chronos-Bolt, TiRex, Sundial, Time-MoE y TTM en las cinco variables evaluadas, y también a PhysicsFormer (19,3M parámetros) en cuatro de las cinco variables, todo ello con menos de 10 millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal con encoder y dynamics blocks (7 + 7 bloques en esta versión), anchura 392, 8 cabezas de atención |
| Parametros totales | 9.639.780 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de 32 estaciones × 24 horas × 5 variables; horizonte de predicción de 24 horas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch state dict en archivo `.pt` (checkpoint con claves `meta`, `cfg`, `weights`, `results`) |

## Arquitectura y entrenamiento

Atlas-5K 10M es una red neuronal especializada en forecasting espacio-temporal. La versión v2c se amplió hasta 9,64 millones de parámetros: la anchura pasó de 196 a 392, las cabezas de atención de 4 a 8, y tanto los bloques de encoder como los de dynamics pasaron de 2 a 7. Sobre esa base se entrenaron 80.000 pasos adicionales con una tasa de aprendizaje máxima de 3e-4, manteniendo los mismos pronósticos al inicio del entrenamiento ("Grow, Don't Restart", según el preprint asociado).

El modelo procesa entradas construidas a partir de 32 estaciones, 24 horas de historia y 5 variables meteorológicas, junto con variables geográficas y estáticas, y produce una salida de forma `[batch, 32 estaciones, 24 horas, 5 variables, 3 cuantiles]`, donde el cuantil mediano (`q[..., 1]`) constituye el pronóstico. Los datos de entrenamiento provienen de WEATHER-5K (5.672 estaciones, registros horarios 2014-2023); el dataset no se distribuye con el modelo, pero sus fuentes y términos están documentados en `DATA_SOURCES.md` del repositorio. No se detalla en la información disponible si hubo RLHF, DPO u otras técnicas de ajuste.

## Capacidades

- Predicción de las próximas 24 horas de temperatura, punto de rocío, dirección del viento, velocidad del viento y presión a nivel del mar en estaciones meteorológicas.
- Generación de pronósticos probabilísticos mediante tres cuantiles por variable, lo que permite expresar intervalos de incertidumbre.
- Modelado espacio-temporal conjunto de 32 estaciones simultáneamente, aprovechando correlaciones geográficas entre estaciones.
- Incorporación de variables geográficas y estáticas como entrada adicional.
- Evaluación validada tanto en el conjunto de test de 2023 como en datos en vivo de 2024-25.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Predicción meteorológica operativa a corto plazo en redes de estaciones: el modelo genera pronósticos de 24 horas para 32 estaciones a la vez, lo que permite alimentar paneles de monitorización regional con actualizaciones horarias.
- Planificación energética y de renovables: los pronósticos de velocidad del viento y temperatura a 24 horas son insumos directos para estimar generación eólica y demanda eléctrica en una región.
- Aviación y logística: la predicción de dirección y velocidad del viento junto con la presión a nivel del mar permite anticipar condiciones adversas en aeródromos y rutas con 24 horas de antelación.
- Agricultura de precisión: la temperatura y el punto de rocío pronosticados informan decisiones de riego, protección frente a heladas y riesgo de enfermedades fúngicas en cultivos.
- Investigación en forecasting de series temporales: el modelo sirve como baseline compacto (9,6M parámetros) para comparar métodos de predicción espacio-temporal frente a modelos de propósito general como TimesFM o Chronos.
- Integración en pipelines de datos meteorológicos: al cargarse como state dict de PyTorch con una clase `Atlas` propia, puede incrustarse en servicios de inferencia que consuman observaciones horarias y emitan pronósticos cada ciclo.
- Evaluación de incertidumbre en sistemas de alerta: la salida de tres cuantiles permite construir intervalos de confianza para activar alertas cuando el rango previsto supera umbrales críticos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validación E | 0,27592 (-1,95 % frente a v2c) |
| Test 2023 MAE temperatura (T) | 1,429 |
| Test 2023 MAE punto de rocío (Td) | 1,486 |
| Test 2023 MAE dirección del viento (WD) | 53,93 |
| Test 2023 MAE velocidad del viento (WS) | 1,183 |
| Test 2023 MAE presión a nivel del mar (SLP) | 1,477 |

Según el autor, estos resultados son inferiores a los de PhysicsFormer (19,3M parámetros) en 4 de las 5 variables, pero no superan a ECMWF-HRES en presión. En una comparación directa sobre 709 estaciones (test 2023 y datos en vivo 2024-25), el modelo registra victorias significativas en las cinco variables frente a 20 de 20 periodos-oponente contra TimesFM 2.5/3.0, Chronos-2, Chronos-Bolt, TiRex, Sundial, Time-MoE, TTM y persistencia. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 9,64M parámetros en precisión completa (float32), los pesos ocupan aproximadamente 38,6 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el entrenamiento se realizó en una NVIDIA A100-SXM4-80GB, pero la inferencia no requiere hardware de datacenter.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para lotes pequeños.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` + clase `Atlas` del repositorio GitHub); no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlas-5K 10M | 9,64M | 24 h de pronóstico, 32 estaciones | Supera a PhysicsFormer en 4/5 variables; no supera a ECMWF-HRES en presión | Apache-2.0 | Hugging Face (PyTorch) |
| Atlas-5K 25M (#59) | 25M | 24 h de pronóstico | Sustituye a este modelo como entrada WB1 de la serie | Apache-2.0 | Hugging Face |
| PhysicsFormer | 19,3M | 24 h de pronóstico | Mejor que Atlas-5K 10M en 1 de 5 variables | no disponible | no disponible |
| ECMWF-HRES | no disponible | no disponible | Mejor en presión que Atlas-5K 10M | no disponible | Servicio operativo |

Frente a los modelos de forecasting de series temporales de propósito general (TimesFM 2.5/3.0, Chronos-2, Chronos-Bolt, TiRex, Sundial, Time-MoE, TTM), el autor reporta victorias significativas en las cinco variables en 20 de 20 comparaciones periodo-oponente. No se dispone de los tamaños ni licencias de esos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de dominio muy específico: solo predice cinco variables meteorológicas en estaciones; no es aplicable a otras tareas de series temporales sin reentrenamiento.
- El propio autor indica que ha sido superado como entrada WB1 de la serie por el modelo #59 (Atlas-5K 25M), por lo que se recomienda evaluar esa versión para nuevos desarrollos.
- No supera a ECMWF-HRES en presión a nivel del mar, según los resultados registrados.
- Los datos de entrenamiento (WEATHER-5K) no se incluyen con el modelo; es necesario obtenerlos por separado respetando sus términos.
- Requiere clonar el repositorio GitHub de ParadoxAI Lab para construir la clase `Atlas`; el checkpoint no es autocontenido para inferencia.
- La carga del checkpoint usa `weights_only=False`, lo que implica ejecutar código pickle y requiere confiar en la procedencia del archivo.
- No hay información sobre sesgos, cobertura geográfica desigual de las estaciones o comportamiento fuera de las regiones representadas en WEATHER-5K.
- La licencia Apache-2.0 permite uso comercial, pero no se ofrecen garantías sobre la precisión operativa de los pronósticos en producción.
- El repositorio de Hugging Face figura con 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es 0,0 GB, lo que puede indicar que los archivos no están subidos o que la métrica no se ha actualizado.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/atlas-5k-10m
- Serie completa: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Versión anterior (#57 Atlas-5K v2c): https://huggingface.co/PARADOXAIlabs/atlas-5k-v2c
- Versión siguiente (#59 Atlas-5K 25M): https://huggingface.co/PARADOXAIlabs/atlas-5k-25m
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- README del proyecto Atlas: https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/README.md
- Índice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Preprint "Grow, Don't Restart": https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/paper4/Atlas5K_growth_preprint.pdf
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citación: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Sitio web: https://paradoxailab.com
