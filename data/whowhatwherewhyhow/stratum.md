# whowhatwherewhyhow/stratum

## Resumen

Stratum es un modelo de clasificación tabular basado en una red de atención sobre grafo espacio-temporal (spatio-temporal graph attention network) desarrollado por el autor independiente whowhatwherewhyhow. Su tarea es puntuar los 65.615 segmentos de calle de la ciudad de Nueva York con una probabilidad calibrada (Platt scaling) de que se reporte y repare un bache en ese segmento durante los 90 días siguientes a la fecha de pronóstico. El resultado se plantea como una herramienta de priorización para la planificación de inspecciones de pavimento.

El modelo no procesa texto ni imágenes: consume exclusivamente datos públicos tabulares y geoespaciales (partes de trabajo del NYC DOT, quejas 311, el grafo de calles de OpenStreetMap, reanálisis meteorológico ERA5 y datos de elevación). Con solo 127.714 parámetros y un entrenamiento de unos 4 minutos en una GPU T4, es un ejemplo de modelo pequeño y ligero orientado a un dominio muy concreto de ingeniería civil.

Es relevante ahora porque demuestra cómo una arquitectura GNN compacta puede convertir registros administrativos abiertos en una señal predictiva útil para mantenimiento de infraestructura, un caso de uso poco habitual en los repositorios de Hugging Face. Todos los resultados proceden de una única ejecución de backtest del autor (2026-12-07) y no han sido reproducidos de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de atención sobre grafo espacio-temporal (GAT) con codificador temporal CNN 1-D y codificador estático MLP |
| Parametros totales | 127.714 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada de 730 días x 8 canales y 56 columnas estáticas por segmento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`nyc_potholes.pt`) |
| Pipeline | tabular-classification |
| Unidad de predicción | 65.615 segmentos de calle (ways de OpenStreetMap) y 287.370 aristas dirigidas |
| Ventana de pronóstico | 90 días, con ventanas que comienzan cada 30 días |

## Arquitectura y entrenamiento

El modelo combina tres codificadores. El temporal es una CNN 1-D sobre 8 canales por 730 días (seis series meteorológicas, una rampa de recencia y la tasa de reparación del área), ejecutada una vez por celda meteorológica, con kernels Conv1d de 7, 5 y 3 y strides 2, 2 y 1, canales 32, 64 y 128, cada uno con ReLU y BatchNorm, seguido de average pooling global. El estático es un MLP de dos capas con ReLU y 32 unidades de salida sobre 56 columnas por segmento. Sobre ambos se aplican dos capas de graph attention con 4 cabezas y 64 unidades, cada una con la forma `ELU(GAT(x) + skip(x))`. La cabeza de riesgo es una secuencia lineal 64 a 128 a 64 a 1 con ReLU y dropout 0,3 y 0,2.

El entrenamiento usa focal loss (gamma 2, alpha 0,25) más una cabeza auxiliar con peso 0,1, optimizador AdamW (learning rate 1e-3, weight decay 1e-4), schedule coseno y early stopping con paciencia 15. Se detuvo en la época 37 y conservó la 22, con unas 4 minutos de cómputo en una T4. La partición es temporal: 143 ventanas de entrenamiento (tasa positiva 8,16%, etiquetas hasta 2023-12-31), 15 de validación (5,88%, de 2024-01-01 a 2025-06-30) y 13 de test (7,04%, ventanas desde 2025-07-22 a 2026-07-17). El control de fuga de información limita las variables meteorológicas a los 730 días previos a t y las de historial de partes a registros anteriores a t menos 30 días. No se ha ejecutado ninguna ablación por característica.

## Capacidades

- Predicción de riesgo de bache a 90 días por segmento de calle, expresada como probabilidad calibrada mediante Platt scaling.
- Ranking de segmentos para priorizar inspecciones sobre el total de 65.615 segmentos de la ciudad.
- Integración de señales meteorológicas (ciclos de congelación-descongelación, lluvia, temperaturas mínima y máxima) en una representación temporal de 730 días.
- Uso de atributos de la vía (clase, carriles, límite de velocidad, sentido único, rutas de autobús, densidad de cruces, superficie, puentes y túneles) y de terreno (elevación, elevación relativa, pendiente).
- Incorporación del historial de reparaciones en 24 bins de 30 días y de quejas 311 en tres rangos temporales.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es un clasificador tabular.
- No dispone de capacidades de visión, audio ni modo de razonamiento.

## Casos de uso

- Planificación de inspecciones de pavimento: el modelo genera un ranking de segmentos por riesgo a 90 días que un departamento de obras públicas puede usar para decidir dónde enviar primero a los inspectores, en lugar de depender solo de encuestas periódicas o de quejas ciudadanas.
- Priorización de mantenimiento preventivo: al identificar segmentos con alta probabilidad de fallo antes de que aparezca el bache, permite adelantar tratamientos de sellado de grietas en las zonas de mayor riesgo.
- Complemento a los sistemas de gestión de pavimento existentes: se usa como tercera fuente de entrada junto a las encuestas de condición y las quejas 311, sin sustituir la calificación de estado ni la estimación de vida útil remanente.
- Análisis de recurrencia de defectos: el historial en 24 bins de 30 días y las ventanas a uno y dos años permiten estudiar qué segmentos vuelven a fallar tras un parche, útil para evaluar la calidad de las reparaciones.
- Investigación en mantenimiento urbano basado en datos abiertos: sirve como referencia reproducible de un pipeline completo (etiquetado, control de fuga, partición temporal) para equipos que quieran replicar el enfoque en otras ciudades.
- Evaluación de impacto de factores meteorológicos y de tráfico: al integrar ciclos de congelación-descongelación, lluvia y rutas de autobús, permite analizar qué condiciones se asocian con mayor deterioro en distintas zonas de la ciudad.
- Prototipado rápido en ingeniería civil: con 127.714 parámetros y 4 minutos de entrenamiento en una T4, es viable reentrenarlo con datos de otra ciudad o actualizarlo con nuevos registros sin infraestructura costosa.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo en el model-index, no verificados de forma independiente:

| Tarea | Conjunto de datos | Métrica | Valor |
|---|---|---|---|
| Ranking de riesgo de bache a 90 días por segmento | NYC DOT Street Pothole Work Orders, Closed (holdout temporal desde 2025-07-01) | ROC AUC | 0,847 |
| Ranking de riesgo de bache a 90 días por segmento | NYC DOT Street Pothole Work Orders, Closed (holdout temporal desde 2025-07-01) | Precision at top 1% | 0,576 |

La model card indica que existen dos líneas base de comparación, pero el texto proporcionado se interrumpe antes de detallarlas, por lo que sus resultados no están disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene 127.714 parámetros y el repositorio ocupa 0,0 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento se completó en una NVIDIA T4 en unos 4 minutos.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia.
- Opciones de despliegue: inferencia directa con PyTorch cargando `nyc_potholes.pt`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (predicción de riesgo de baches a nivel de segmento de calle con GNN espacio-temporal) en la documentación facilitada. La model card menciona dos líneas base internas, pero sus especificaciones y resultados no están disponibles en el texto proporcionado.

| Modelo | Parámetros | Contexto | ROC AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stratum | 127.714 | no aplica | 0,847 | MIT | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados proceden de una única ejecución de backtest del autor (2026-12-07) y no han sido reproducidos de forma independiente; el propio autor lo advierte.
- El modelo es específico de Nueva York: el grafo, las etiquetas y las features están construidos sobre los 65.615 segmentos de la ciudad y no se ha validado su transferencia a otras ciudades.
- No es una herramienta de calificación de estado del pavimento ni estima vida útil remanente; tampoco informa sobre tratamientos de repavimentación o rehabilitación.
- No se ha ejecutado ninguna ablación por característica, por lo que no hay evidencia sobre qué variables aportan más señal predictiva.
- Las quejas 311 solo cubren datos desde 2020, lo que introduce un sesgo de cobertura que el modelo intenta mitigar con un indicador de cobertura, pero que puede afectar a la equidad entre zonas.
- El emparejamiento de partes de trabajo a segmentos usa una heurística de proximidad (100 m, o 10 m de diferencia con el segundo más cercano), lo que puede introducir ruido en las etiquetas.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de falsos positivos y negativos en el ranking; la precisión en el top 1% es de 0,576, por lo que algo menos de la mitad de los segmentos priorizados no tendrán un bache en la ventana.
- Licencia MIT: permite uso comercial y modificación, pero conviene verificar las licencias de las fuentes de datos subyacentes (NYC Open Data, OpenStreetMap, ERA5) para un despliegue en producción.
- El modelo solo está documentado en inglés y su ámbito es exclusivamente tabular y geoespacial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/whowhatwherewhyhow/stratum
- NYC DOT Street Pothole Work Orders, Closed (NYC Open Data, `x9wy-ing4`): https://data.cityofnewyork.us/d/x9wy-ing4
- NYC 311 Service Requests (NYC Open Data, `erm2-nwe9`): https://data.cityofnewyork.us/d/erm2-nwe9
- OpenStreetMap: https://www.openstreetmap.org
- ERA5 reanalysis a través de Open-Meteo: https://open-meteo.com
- Terrain Tiles on AWS: https://registry.opendata.aws/terrain-tiles
