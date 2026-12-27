# OpenSportsLab/OSL-loc-E2ESpot

## Resumen

OSL-loc-E2ESpot es un modelo de localización de eventos deportivos (action spotting) publicado por OpenSportsLab dentro de su librería opensportslib. Resuelve el problema de detectar con precisión temporal los instantes (frames) en los que ocurre un evento relevante en un vídeo deportivo, mediante una arquitectura end-to-end entrenada sobre conjuntos como Tennis, FS-Comp, FS-Perf, FineDiving y FineGym.

El repositorio actúa como catálogo de versiones: cada versión (etiqueta de revisión) corresponde a un experimento y una semilla concretos, con pesos (`model.pth`), configuración (`config.yaml`) y predicciones de test (`.osl.json`). El entrenamiento se realiza en dos escalas de backbone (200MF y 800MF) y en dos variantes de duración de clip (small/big, y experimentos de longitud como 16 frames).

Es relevante ahora porque ofrece resultados reproducibles y verificables (cada métrica enlaza a sus pesos, config y predicciones) en una tarea de visión por computador aplicada al deporte, con hasta 95,74 % en Tennis a ±2 frames (200MF). Su utilidad principal es la generación automática de índices de eventos, highlights y estadísticas de partido a partir de vídeo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red de localización end-to-end para action spotting (detalles de capas no disponibles; variantes small/big) |
| Parámetros totales | No disponible en número; las variantes se denominan 200MF y 800MF (multiplicadores de MACs/flops relativos) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión sobre clips de vídeo; experimentos con clips de 16 frames y otras longitudes) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (modelo de visión; no procesa texto) |
| Licencia | No disponible |
| Formato de pesos | `.pth` (PyTorch) + `config.yaml`; predicciones en `.osl.json` |

## Arquitectura y entrenamiento

El modelo pertenece a la familia de localización de OpenSportsLib (`LocalizationModel` de la librería opensportslib). Se carga una revisión explícita (experimento y semilla) mediante `LocalizationModel.from_pretrained`. No se detalla en la información disponible la arquitectura interna, el número de capas, el diseño del backbone ni el esquema de entrenamiento (pérdidas, augmentations, RLHF/DPO no aplica).

Sí se documentan dos escalas de modelo (200MF y 800MF) y variantes de clip (`small_rgb`, `big_rgb`, `length_16`), cada una con su config y pesos. Los resultados reportados provienen de la semilla 1 en el split de test, con métricas raw y con postprocesado NMS a distintas tolerancias (±1 y ±2 frames). No se indica el número de tokens ni el volumen de datos de entrenamiento; se mencionan los datasets Tennis, FS-Comp, FS-Perf, FineDiving y FineGym.

## Capacidades

- Action spotting (localización temporal de eventos) en vídeo deportivo con precisión a nivel de frame.
- Entrenado/evaluado en múltiples dominios deportivos: tenis, fútbol (FS-Comp, FS-Perf), saltos (FineDiving) y gimnasia (FineGym).
- Salida de predicciones estructuradas en formato `.osl.json` (instantes y etiquetas de eventos).
- Soporte de postprocesado NMS con tolerancias configurables (±1, ±2 frames).
- Modo de evaluación raw y con NMS, permitiendo reproducir las tablas del paper.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo exclusivamente de visión.

## Casos de uso

- Indexación automática de retransmisiones: detectar en un vídeo de tenis los instantes de puntos, saques o golpes ganadores para generar un índice navegable en plataformas de vídeo.
- Generación de highlights: a partir de las marcas temporales detectadas, recortar automáticamente los segmentos clave de un partido para resúmenes o redes sociales.
- Estadística deportiva automatizada: contar eventos por tipo (p. ej. en FS-Comp/FS-Perf) para alimentar paneles de análisis táctico sin anotación manual.
- Análisis de rendimiento en saltos (FineDiving): localizar fases del salto (impulso, vuelo, entrada) para estudios biomecánicos o de entrenamiento.
- Análisis de gimnasia artística (FineGym): segmentar rutinas y elementos para evaluación de jueces o revisión de competiciones.
- Etiquetado asistido para datasets: usar las predicciones `.osl.json` como preanotación y reducir el coste de anotadores humanos en nuevos vídeos deportivos.
- Integración en pipelines de investigación: cargar versiones concretas (experimento/semilla) con `LocalizationModel.from_pretrained` para reproducir resultados o comparar configuraciones (200MF vs 800MF, small vs big).

## Benchmarks y rendimiento

Resultados reportados en la model card (porcentajes, semilla 1, test):

| Dataset | 200MF ±1 | 200MF ±2 | 800MF ±1 |
|---|---|---|---|
| Tennis | 93,18 | 95,74 | 94,46 |
| FS-Comp | 57,50 | 74,57 | 60,46 |
| FS-Perf | — | — | — |
| FineDiving | 19,00 | 35,69 | 18,73 |
| FineGym | — | — | — |

Tabla 3a (longitud de clip, ±1 frame, ajuste dagger/NMS):

| Variante | Tennis | FS-Comp | FS-Perf | FineDiving | FineGym |
|---|---|---|---|---|---|
| 16 frames | 94,23 | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (p. ej. MMLU, HumanEval, GSM8K) porque no corresponden a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada (variantes 200MF y 800MF, con pesos `.pth`; el repo completo ocupa 0,8 GB incluyendo múltiples versiones).
- GPU recomendadas: no disponibles; modelos de este tamaño (inferior a 1 GB de pesos por variante) son compatibles con GPUs de consumo tipo RTX 3060/4090, pero no hay cifras oficiales.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del repo (0,8 GB para todas las versiones), aunque no se confirma en la documentación.
- Opciones de despliegue: carga vía opensportslib (`LocalizationModel.from_pretrained`) con `model.pth` y `config.yaml`; no se documenta soporte de vLLM, llama.cpp, Ollama o TGI (no aplica al ser PyTorch de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se proporcionan datos de modelos comparables en la información disponible. Puntos de referencia internos del propio repositorio:

| Variante | Parámetros | Contexto | Tennis ±1 | FS-Comp ±1 | Licencia |
|---|---|---|---|---|---|
| 200MF small | 200MF | clip de vídeo | 93,18 | 57,50 | no disponible |
| 200MF big | 200MF | clip de vídeo | 94,46 (800MF) | 60,46 (800MF) | no disponible |
| 800MF | 800MF | clip de vídeo | 94,46 | 60,46 | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse en deportes concretos, el rendimiento puede degradarse fuera de esos dominios.
- Riesgo de alucinación: no aplica en el sentido de texto, pero sí falsos positivos/negativos en la detección temporal de eventos.
- Limitaciones de contexto: depende de la longitud de clip (experimentos con 16 frames y otras longitudes); no se especifica ventana máxima.
- Licencia no disponible: no se indica la licencia, por lo que el uso comercial no está garantizado y debe consultarse con el autor.
- Idiomas: no aplica (sin capacidad de texto).
- Caveats de producción: la carga requiere seleccionar una revisión explícita (experimento/semilla); las métricas de FineDiving y FineGym son bajas o no se reportan en algunas combinaciones; el repo `main` es el catálogo, no un peso listo para inferir.

## Enlaces

- Hugging Face: https://huggingface.co/OpenSportsLab/OSL-loc-E2ESpot
- Versión Tennis (small, seed 1): https://huggingface.co/OpenSportsLab/OSL-loc-E2ESpot/tree/tennis_small_rgb
- Versión Tennis (big, seed 1): https://huggingface.co/OpenSportsLab/OSL-loc-E2ESpot/tree/tennis_big_rgb
- Versión FS-Comp (small, seed 1): https://huggingface.co/OpenSportsLab/OSL-loc-E2ESpot/tree/fs_comp_small_rgb
- Versión FS-Comp (big, seed 1): https://huggingface.co/OpenSportsLab/OSL-loc-E2ESpot/tree/fs_comp_big_rgb
- Versión FineDiving (small, seed 1): https://huggingface.co/OpenSportsLab/OSL-loc-E2ESpot/tree/finediving_small_rgb
- Versión FineDiving (big, seed 1): https://huggingface.co/OpenSportsLab/OSL-loc-E2ESpot/tree/finediving_big_rgb
- Variante de 16 frames (Tennis): https://huggingface.co/OpenSportsLab/OSL-loc-E2ESpot/tree/tennis_length_16
- Repositorio de la librería: no disponible (no se enlaza URL de opensportslib en la información proporcionada).
- Paper: no disponible.
