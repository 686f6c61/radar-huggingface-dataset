# OpenSportsLab/OSL-loc-E2ESpot

## Resumen

OSL-loc-E2ESpot es un conjunto de modelos de localización temporal de eventos deportivos (action spotting) publicado por OpenSportsLab dentro de la librería opensportslib. No es un modelo de lenguaje: es una familia de pesos de visión por computador entrenados para detectar y localizar con precisión milimétrica eventos concretos (puntos, canastas, saltos, goles) en secuencias de vídeo deportivo, devolviendo marcas temporales con tolerancias de ±1 y ±2 fotogramas.

El repositorio funciona como catálogo de versiones: la rama `main` contiene el índice y cada experimento (variantes por conjunto de datos, tamaño de backbone y longitud de clip) vive en su propia revisión de Hugging Face con pesos `model.pth`, `config.yaml` y predicciones en formato `.osl.json`. Los pesos se cargan mediante `LocalizationModel.from_pretrained` especificando la revisión del experimento.

Su relevancia es acotada pero clara para el nicho: ofrece resultados medidos y reproducibles (con semilla fijada y predicciones publicadas) sobre conjuntos de referencia como Tennis, FineDiving, FS-Comp, FS-Perf y FineGym, con variantes de backbone 200MF y 800MF. Es material de evaluación para investigación en análisis deportivo automatizado, no un modelo generativo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de action spotting sobre vídeo; backbones referidos como 200MF y 800MF) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa clips de 16, 25 y 50 fotogramas según variante) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | `model.pth` (PyTorch) + `config.yaml`; predicciones en `.osl.json` |
| Librería | opensportslib |
| Tamaño del repo | 0,6 GB |
| Descargas | 8 |
| Fecha de creación | 2026-12-07 |
| Última actualización | 2026-12-09 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la nomenclatura de backbones (200MF y 800MF) y del pipeline de localización con postprocesado NMS por tolerancia. El modelo opera sobre clips de vídeo de longitud fija (16, 25 o 50 fotogramas según la variante) y produce localizaciones temporales de eventos con métricas calculadas a tolerancias de ±1 y ±2 fotogramas.

El entrenamiento se organiza por experimentos con semilla fijada (seed 1 en todas las variantes publicadas) y cada revisión incluye receta, datos, métricas medidas e instrucciones de uso. Se publican tanto métricas en crudo como tras NMS, y las predicciones de test en `.osl.json` para auditoría. No se especifican en la información proporcionada el número de tokens, la composición exacta de los datasets ni si hubo etapas de ajuste fino adicionales.

## Capacidades

- Localización temporal precisa de eventos deportivos en vídeo (action spotting) con tolerancias de ±1 y ±2 fotogramas.
- Detección de eventos en tenis (Tennis), saltos de trampolín (FineDiving) y conjuntos gimnásticos (FineGym, FS-Comp, FS-Perf), según los experimentos publicados.
- Variantes por tamaño de backbone (200MF y 800MF) que permiten intercambiar precisión por coste computacional.
- Variantes por longitud de clip (16, 25 y 50 fotogramas) para ajustar la ventana temporal de análisis.
- Postprocesado NMS configurable por tolerancia, con métricas en crudo y post-NMS publicadas.
- Salida estructurada en formato `.osl.json` con predicciones auditables.
- No dispone de generación de texto, tool calling, capacidades de agente, multilingüismo ni modos de razonamiento: es un modelo puramente visual y discriminativo.

## Casos de uso

- Anotación automática de vídeo deportivo: el modelo localiza eventos (puntos, saltos, ejercicios) en bruto y genera marcas temporales que un humano solo tiene que revisar, reduciendo el coste de etiquetado manual en pipelines de datos deportivos.
- Indexación y búsqueda de highlights: integrado en un sistema de gestión de vídeo, permite segmentar partidos o competiciones por eventos detectados para generar resúmenes o clips automáticos.
- Análisis táctico y estadístico: contar y clasificar eventos por jugador o por periodo a partir de las localizaciones, alimentando paneles de métricas deportivas.
- Evaluación de sistemas de spotting: las predicciones `.osl.json` publicadas sirven como referencia reproducible para comparar nuevos métodos contra los resultados de las tablas 2e y 3e.
- Prototipado en investigación: cargar una revisión concreta con `LocalizationModel.from_pretrained` para reproducir experimentos con semilla fija y comparar variantes de backbone y longitud de clip.
- Despliegue en entornos con recursos limitados: la variante de backbone 200MF y clips de 16 fotogramas reduce el coste de inferencia frente a configuraciones mayores, adecuada para procesamiento por lotes en CPU o GPU modesta.
- Ajuste fino sobre nuevos deportes: usar los pesos como inicialización y adaptarlos a dominios no cubiertos (FS-Comp y FS-Perf aparecen sin resultados en la tabla, lo que sugiere margen de mejora).

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes; tolerancias ±1 y ±2 fotogramas; NMS por tolerancia según tablas 2e y 3e):

| Dataset | 200MF ±1 | 200MF ±2 | 800MF ±1 |
|---|---|---|---|
| Tennis | 93,18 | 95,74 | 94,46 |
| FS-Comp | — | — | — |
| FS-Perf | — | — | — |
| FineDiving | 19,00 | 35,69 | 18,73 |
| FineGym | — | — | — |

Resultados por longitud de clip (tolerancia ±1, semilla 1):

| Variante | Tennis | FS-Comp | FS-Perf | FineDiving | FineGym |
|---|---|---|---|---|---|
| 16 fotogramas | 94,23 | — | — | — | — |
| 25 fotogramas | 94,46 | — | — | 56,72 | — |
| 50 fotogramas | 94,49 | — | — | — | — |

No se han publicado resultados de benchmarks para FS-Comp, FS-Perf ni FineGym en la información disponible. La diferencia entre la variante de 25 fotogramas y las de 16/50 en FineDiving (56,72 frente a valores no publicados) indica que la longitud de clip es un hiperparámetro crítico en ese conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repo (0,6 GB) incluye todos los pesos de todas las revisiones; una revisión individual es sustancialmente menor, pero no se especifica el tamaño por variante.
- GPU recomendadas: no disponible. Por el tamaño de los backbones (200MF y 800MF), es plausible que quepan en GPUs de consumo, pero no hay confirmación en la información proporcionada.
- ¿Cabe en GPU de consumo? No confirmado; probable para las variantes 200MF dado el reducido tamaño del repo, pero debe verificarse.
- Opciones de despliegue: la vía documentada es la librería `opensportslib` con `LocalizationModel.from_pretrained` y revisión explícita. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de action spotting ni datos de terceros para contrastar parámetros, contexto o licencia. Las únicas referencias internas son las propias variantes del catálogo (200MF frente a 800MF, y longitudes de 16, 25 y 50 fotogramas), cuyos resultados se recogen en la sección de benchmarks.

## Limitaciones y advertencias

- Cobertura de datos desigual: FS-Comp, FS-Perf y FineGym no tienen resultados publicados en la model card, por lo que no hay evidencia de rendimiento en esos dominios.
- Rendimiento bajo en FineDiving con la configuración principal (19,00 en ±1 con 200MF), lo que indica que el modelo no es robusto de forma uniforme entre deportes.
- Licencia no disponible: no se puede asumir uso comercial sin verificar los términos del repositorio y de opensportslib.
- Modelo de nicho: no es un modelo generativo ni conversacional; no sirve para texto, código ni razonamiento. Cualquier caso de uso debe ser de visión por computador sobre vídeo deportivo.
- Riesgo de sobreajuste a los conjuntos de evaluación: todas las variantes publicadas usan semilla 1 y los mismos conjuntos de referencia; la generalización a retransmisiones reales no está documentada.
- Sin datos sobre sesgos, alucinación (no aplica en sentido lingüístico) ni limitaciones de idioma.
- El formato de pesos es `.pth` (PyTorch), lo que exige cargar código de la librería; conviene auditar el código de `opensportslib` antes de ejecutarlo en producción.
- Las predicciones `.osl.json` publicadas deben tratarse como referencia de evaluación, no como salida de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenSportsLab/OpenSportsLab/OSL-loc-E2ESpot
- Repositorio del modelo (raíz): https://huggingface.co/OpenSportsLab/OSL-loc-E2ESpot
- Revisión Tennis 200MF (small): https://huggingface.co/OpenSportsLab/OSL-loc-E2ESpot/tree/tennis_small_rgb
- Revisión Tennis 800MF (big): https://huggingface.co/OpenSportsLab/OSL-loc-E2ESpot/tree/tennis_big_rgb
- Revisión FineDiving 200MF (small): https://huggingface.co/OpenSportsLab/OSL-loc-E2ESpot/tree/finediving_small_rgb
- Revisión FineDiving 800MF (big): https://huggingface.co/OpenSportsLab/OSL-loc-E2ESpot/tree/finediving_big_rgb
- Revisión Tennis clip 16: https://huggingface.co/OpenSportsLab/OSL-loc-E2ESpot/tree/tennis_length_16
- Revisión Tennis clip 25: https://huggingface.co/OpenSportsLab/OSL-loc-E2ESpot/tree/tennis_length_25
- Revisión Tennis clip 50: https://huggingface.co/OpenSportsLab/OSL-loc-E2ESpot/tree/tennis_length_50
- Revisión FineDiving clip 25: https://huggingface.co/OpenSportsLab/OSL-loc-E2ESpot/tree/finediving_length_25
