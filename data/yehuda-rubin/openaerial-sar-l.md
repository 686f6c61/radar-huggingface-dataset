# Yehuda-Rubin/OpenAerial-SAR-L

## Resumen

OpenAerial-SAR-L es un extractor de características de imágenes de radar de apertura sintética (SAR) desarrollado por Yehuda Rubin (OpenAerialAI). El modelo recibe un parche de dos canales Sentinel-1 (polarizaciones VV y VH, en dB) y devuelve un vector de 1.344 características de punto flotante destinado a entrenar clasificadores aguas abajo, por ejemplo para cobertura del suelo.

Técnicamente combina dos ramas congeladas en inferencia: un ViT-B/14 de SoftCon como ancla y una rama ConvNeXt-Femto inicializada a partir de OpenAerial-SAR-T, que fue la única actualizada durante el preentrenamiento continuado. El checkpoint suma 90.406.804 parámetros y consume aproximadamente 45,36 GFLOPs por parche de 224 × 224.

Su relevancia es acotada pero clara: publica de forma transparente el protocolo de selección, los registros de entrenamiento y los resultados de sondas lineales sobre EuroSAT-SAR en dos particiones (estándar y espacial), incluidas las limitaciones estadísticas del experimento. Se distribuye bajo CC BY 4.0 con código de inferencia Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Doble rama congelada: ViT-B/14 (SoftCon) + ConvNeXt-Femto (inicializada desde OpenAerial-SAR-T) |
| Parámetros totales | 90.406.804 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de parches redimensionados a 224 × 224) |
| Tipos de cuantización | No disponible (el checkpoint se distribuye en float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | CC BY 4.0 para los pesos; Apache-2.0 para el código de inferencia |
| Formato de pesos | safetensors (repo de 0,4 GB, librería timm) |

## Arquitectura y entrenamiento

La rama ancla, un SoftCon ViT-B/14 congelado, promedia los tokens de parche tras la normalización final. Sus entradas en dB se estandarizan con medias (−12,59, −20,26) y desviaciones típicas (5,26, 5,91), se recortan a ±2 desviaciones típicas y se mapean a [0, 1]. La rama pequeña ConvNeXt-Femto emplea sus propias estadísticas de dB almacenadas y agrupa las dos últimas etapas ConvNeXt. La salida concatena un vector de 768 dimensiones normalizado a longitud unitaria con un vector de 576 dimensiones normalizado y multiplicado por 0,5, dando los 1.344 features finales.

El preentrenamiento continuado usó 2.000.000 recortes sin etiquetar procedentes de 96 shards de entrenamiento S1GRD de SSL4EO-S12 v1.1, durante 62.500 pasos con batch size 32, AdamW y tasa de aprendizaje máxima de 0,00005. SoftCon ViT-B/14 y ViT-S/14 aportaron objetivos de embedding, y la pérdida espacial utilizó tokens de parche de ViT-B. El profesor auxiliar y las proyecciones de entrenamiento se omiten en inferencia. Las etiquetas de EuroSAT-SAR se emplearon para validación, ajuste de sondas y evaluación.

## Capacidades

- Extracción de características de imágenes SAR Sentinel-1 en dos canales (VV, VH) en dB, con salida de 1.344 dimensiones.
- Entrada esperada: tensor float32 finito de forma [batch, 2, alto, ancho]; el cargador redimensiona a 224 × 224 con interpolación bilineal.
- Conversión de potencia lineal a dB responsabilidad del usuario, así como el tratamiento de píxeles ausentes aguas arriba.
- No es un modelo generativo: no produce texto, código ni respuestas conversacionales.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de audio.
- Verificación de integridad: `load_model()` comprueba el SHA-256 del checkpoint antes de la carga estricta; `verify.py` compara frente a un embedding de referencia generado por la implementación original de evaluación.
- Validado únicamente para parches de 64 × 64 origen de Sentinel-1 con resize del harness; otros tamaños, sensores y polarizaciones no han sido validados.

## Casos de uso

- Clasificación de cobertura del suelo a partir de SAR: entrenar una regresión logística u otro clasificador sobre los vectores de 1.344 características extraídos de parches Sentinel-1; el protocolo publicado sobre EuroSAT-SAR sirve como referencia reproducible.
- Etiquetado asistido en zonas con nubosidad persistente: al operar sobre radar, permite extraer representaciones donde la óptica no está disponible, alimentando un clasificador supervisado con anotaciones parciales.
- Búsqueda y recuperación de parches similares: indexar los vectores normalizados y usar similitud coseno para localizar escenas con firmas de retrodispersión parecidas en archivos históricos.
- Construcción de líneas base de investigación: el modelo proporciona un ancla congelada (ViT-B/14 SoftCon) frente a la cual medir el efecto de ramas adicionales o de nuevos esquemas de preentrenamiento.
- Filtrado previo de candidatos en catálogos de imágenes: reducir el volumen de parches a revisar por analistas mediante un clasificador entrenado sobre los features, antes de una inspección manual.
- Experimentos de evaluación geoespacial: integrar el extractor en el harness de torchgeo (geo-eval-harness) para reproducir las particiones estándar y espacial de EuroSAT-SAR con semilla 0.
- Auditoría de reproducibilidad: usar los JSON de selección, bloqueo y estado incluidos en el repositorio para revisar decisiones de ajuste antes de reutilizar la configuración en un trabajo propio.

## Benchmarks y rendimiento

Resultados de sondas lineales ejecutadas por el autor sobre EuroSAT-SAR, con pesos congelados. Cada partición contiene 16.200 escenas de entrenamiento, 5.400 de validación y 5.400 de test. La regresión logística seleccionó C = 27,28333376486764 en validación (búsqueda sobre 40 valores log-espaciados entre 1e-6 y 1e4) y se reajustó con entrenamiento más validación.

| Partición | Aciertos | Precisión | Intervalo 95% | SoftCon ViT-B/14 | Diferencia en aciertos |
|---|---:|---:|---:|---:|---:|
| Estándar | 4.916 / 5.400 | 91,037% | 90,332–91,704% | 91,111% | −4 |
| Espacial | 4.706 / 5.400 | 87,148% | 86,182–88,003% | 87,093% | +3 |

Estos resultados no han sido aceptados en el leaderboard oficial y no se realizó una prueba de significación emparejada. El autor indica que las diferencias no establecen superioridad estadística.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 90,4 millones de parámetros en float32 el peso ocupa aproximadamente 0,36 GB, por lo que el consumo dominante será el de activaciones a 224 × 224.
- GPU recomendadas: no disponibles en la información proporcionada; el modelo es lo bastante pequeño para ejecutarse en GPU de consumo, aunque el autor no publica pruebas por modelo concreto.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del checkpoint y un coste de unos 45,36 GFLOPs por parche; no hay mediciones publicadas por tarjeta.
- Opciones de despliegue: carga mediante `timm`/PyTorch con el `model.py` del repositorio y `hf download`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un extractor de visión.
- Latencia y throughput estimados: no disponibles. El único dato de coste computacional publicado es aproximadamente 45,36 GFLOPs por parche de 224 × 224, contando dos operaciones por multiplicación-suma, medido en un piloto sobre CPU.
- Entorno: Python 3.12 o 3.13 con PyTorch para el dispositivo elegido y las dependencias de `requirements.txt`.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo de salida | Precisión EuroSAT-SAR estándar | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenAerial-SAR-L | 90.406.804 | 1.344 features | 91,037% (sonda lineal) | CC BY 4.0 | Hugging Face, repo de 0,4 GB |
| SoftCon ViT-B/14 | No disponible | Embeddings ViT | 91,111% (sonda lineal) | No disponible | Repositorio wangyi111/softcon |
| OpenAerial-SAR-T | No disponible | Features (rama ConvNeXt-Femto) | No disponible | No disponible | Hugging Face, como modelo base |

La rama ancla SoftCon ViT-B/14 es el control directo: OpenAerial-SAR-L queda 4 aciertos por debajo en la partición estándar y 3 por encima en la espacial. No se dispone de datos de otros extractores SAR comparables en la información facilitada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos geográficos o de sensor, pero los datos de entrenamiento provienen de SSL4EO-S12 v1.1 (Sentinel-1 GRD), lo que limita la generalización a otras misiones.
- Riesgo de alucinación: no aplica en sentido generativo; el riesgo equivalente es una representación poco informativa para escenas fuera de la distribución de entrenamiento.
- Validación restringida: solo se han validado parches Sentinel-1 de 64 × 64 redimensionados por el harness; otros tamaños, sensores y polarizaciones no están comprobados.
- No es un modelo de segmentación ni de detección: el autor declara que no se ha establecido rendimiento en detección, segmentación ni toma de decisiones operativas.
- Requiere un clasificador externo: el checkpoint no predice etiquetas; hay que ajustar una sonda supervisada con datos etiquetados propios.
- Preprocesado obligatorio: entrada en orden VV, VH, en dB, float32 finito, con gestión de píxeles ausentes y conversión desde potencia lineal aguas arriba.
- Caveats estadísticos: las diferencias frente a SoftCon son de 3 y 4 aciertos sobre 5.400 escenas, sin prueba de significación emparejada; la proximidad espacial puede reducir el tamaño de muestra efectivo.
- Sesgo de protocolo: la configuración evaluada no alcanzó el umbral previsto de mejora de +0,5 puntos y se evaluó igualmente mediante una decisión explícita documentada; los splits de test ya se habían usado en experimentos previos de OpenAerial.
- Licencia: CC BY 4.0 exige atribución a Yehuda Rubin / OpenAerialAI y mantener los créditos de los componentes originales (véase NOTICE); el código de inferencia es Apache-2.0.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yehuda-Rubin/OpenAerial-SAR-L
- Modelo base SoftCon: https://huggingface.co/wangyi111/softcon
- Modelo base OpenAerial-SAR-T: https://huggingface.co/Yehuda-Rubin/OpenAerial-SAR-T
- Dataset SSL4EO-S12 v1.1: https://huggingface.co/datasets/embed2scale/SSL4EO-S12-v1.1
- Dataset EuroSAT-SAR: https://huggingface.co/datasets/wangyi111/EuroSAT-SAR
- Harness de evaluación (resultados de referencia): https://github.com/torchgeo/geo-eval-harness/tree/1d58fcefecc38844c2ccc76e4ff0314fc8a7204e/results/models
- Harness de evaluación (funciones): https://github.com/torchgeo/geo-eval-harness/tree/8eba26a478df90a393275782ea2ceb78ea3479e2
