# Sec365/sec365-snn-pistas

## Resumen

Sec365 SNN-Pistas es un clasificador binario de imágenes Sentinel-2 diseñado para detectar la presencia de pistas de aterrizaje (aeródromos, legales o no) en la Amazonía Legal brasileña. Lo desarrolla Sec365 y se publica bajo licencia Apache-2.0. La tarea es un problema real de observación de la Tierra: identificar pistas de aterrizaje que no figuran en el registro oficial de la ANAC, un indicador habitual de minería ilegal y otras actividades no reguladas en la selva.

La arquitectura es una red neuronal de pulsos (SNN) convolucional implementada con snnTorch, con 1.175.681 parámetros y neuronas LIF (leaky integrate-and-fire) cuyo vazamiento (β) y umbral son entrenables. El modelo procesa recortes de 128×128 píxeles a 10 m de resolución (1,28 km de lado) con las bandas B02, B03, B04 y B08 de Sentinel-2 L2A, y realiza T=4 pasos de tiempo presentando el mismo recorte cuatro veces.

Su interés radica en el compromiso entre precisión y coste energético: con una ROC-AUC de 0,923 en un conjunto de test espacialmente aislado, estima un consumo de 840 µJ por recorte frente a los 3.907 µJ de una CNN de idéntica topología, lo que lo hace atractivo como etapa de cribado de bajo consumo sobre grandes volúmenes de imágenes. La contrapartida es que una CNN equivalente y una MobileNetV3-Small son más precisas, y que las cifras de energía son estimaciones analíticas, no mediciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN de pulsos (SNN) con neuronas LIF, 4 bloques convolucionales 3×3 + BN + LIF + MaxPool |
| Parámetros totales | 1.175.681 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imagen, entrada fija 4×128×128) |
| Tipos de cuantización | no disponible (pesos en safetensors, fp32) |
| Idiomas soportados | pt, en (metadatos y documentación; la tarea es visual) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

La red recibe un tensor de 4 canales (B02, B03, B04, B08) normalizado como reflectancia continua en el primer paso de tiempo; a partir de ahí las capas intercambian únicamente pulsos binarios (0/1). La topología es una pila de cuatro bloques, cada uno con dos convoluciones 3×3 + BatchNorm + LIF seguido de MaxPool, con 32, 64, 128 y 256 canales respectivamente. Tras un promedio espacial y una capa fully connected de salida, los logits se promedian sobre los T=4 pasos y se aplica una sigmoide para obtener P(pista). El gradiente se propaga mediante función de sustitución arctan.

La innovación principal es que cada neurona LIF aprende su propio β de vazamiento y su propio umbral. Según la model card, pasar de LIF fijo (entrenado en bf16) a LIF aprendible (fp32) elevó la ROC-AUC de test de 0,875 a 0,914 y luego a 0,923, además de reducir la tasa de disparo y bajar la energía estimada de 988 a 840 µJ. El entrenamiento usa datos públicos: MapBiomas v2.1 (pistas registradas y no registradas), puntos de pistas ilegales de 2021 de NYT/The Intercept vía Earth Genome, y el registro de aeródromos de la ANAC. Los negativos son puntos aleatorios de la Amazonía Legal a más de 2 km de cualquier pista, más negativos "vecinos" a 3–8 km. La partición train/val/test se hace por bloques de 1°×1°, sin solapamiento entre conjuntos, con una separación mínima de 2,6 km entre el recorte de entrenamiento más cercano y cualquier recorte de test.

## Capacidades

- Clasificación binaria de recortes Sentinel-2: indica si el recorte contiene una pista de aterrizaje.
- Procesamiento de imágenes multiespectrales de 4 bandas (visible e infrarrojo cercano) a 10 m de resolución.
- Inferencia de bajo consumo energético gracias a la naturaleza dispersa de los pulsos.
- Funcionamiento en CPU y GPU (las probabilidades difieren en la tercera cifra decimal entre ambas).
- No soporta tool calling, agentes, generación de texto ni razonamiento multi-paso: es exclusivamente un clasificador de imagen.
- Capacidades multilingües limitadas a la documentación (portugués e inglés); la tarea no es lingüística.

## Casos de uso

- Cribado de pistas ilegales en la Amazonía: el modelo actúa como primer filtro de bajo consumo sobre mosaicos Sentinel-2 de la Amazonía Legal, priorizando recortes con alta P(pista) para revisión humana o verificación con imágenes de mayor resolución.
- Monitorización periódica de cambios: al procesar la misma zona en distintas fechas, permite detectar la aparición de nuevas pistas no registradas y alertar a las autoridades ambientales.
- Apoyo a la fiscalización de la ANAC: cruzar las detecciones del modelo con el registro oficial de aeródromos permite identificar candidatos a pistas no declaradas.
- Investigación en periodismo de datos: organizaciones que documentan minería ilegal pueden usar el modelo para generar mapas de candidatos a partir de grandes volúmenes de imágenes públicas.
- Despliegue en hardware de borde o neuromórfico: su bajo coste energético estimado (840 µJ por recorte) lo hace apto para experimentos de inferencia en plataformas de bajo consumo o en entornos con energía limitada.
- Docencia e investigación en SNN: sirve como referencia reproducible para comparar neuronas LIF aprendibles frente a ReLU en una tarea real de teledetección, con código y métricas publicados.
- Análisis de impacto ambiental: estimar la huella de infraestructura aérea no regulada en áreas protegidas combinando las detecciones con capas de uso del suelo.

## Benchmarks y rendimiento

Conjunto de test de 3.504 recortes (686 con pista) en bloques geográficos nunca vistos durante el entrenamiento. Checkpoint de la época 43 y umbral 0,32 elegidos sobre validación, sin mirar el test.

| Modelo | Parámetros | ROC-AUC | PR-AUC | F1 | Energía estimada |
|---|---|---|---|---|---|
| SNN-Pistas (T=4) | 1,17 M | 0,923 | 0,796 | 0,721 | 840 µJ |
| CNN misma topología | 1,17 M | 0,948 | 0,869 | 0,791 | 3.907 µJ |
| MobileNetV3-Small | 1,52 M | 0,945 | 0,872 | 0,790 | 89 µJ |
| Random Forest | — | 0,890 | 0,662 | 0,611 | — |

El intervalo de confianza del 95% (bootstrap) para la ROC-AUC de la SNN es 0,910–0,934; la CNN supera a la SNN en 0,025 (IC 0,016–0,034). Tres semillas de entrenamiento dan 0,927 ± (dato truncado en la información disponible). En el umbral 0,32 la SNN obtiene precisión 0,723 y recall 0,719.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el modelo (1,17 M de parámetros); el consumo dominante es el tamaño del lote de recortes 4×128×128.
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes conviene una RTX 4090, A100 o H100, aunque el modelo es lo bastante pequeño para ejecutarse en CPU.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: PyTorch nativo y snnTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imagen).
- Latencia y throughput: no disponibles como medición; la model card solo aporta la estimación energética analítica de 840 µJ por recorte en CMOS 45 nm.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | ROC-AUC | Energía estimada | Licencia |
|---|---|---|---|---|---|
| Sec365 SNN-Pistas | 1,17 M | SNN convolucional | 0,923 | 840 µJ | Apache-2.0 |
| CNN misma topología | 1,17 M | CNN con ReLU | 0,948 | 3.907 µJ | no disponible |
| MobileNetV3-Small | 1,52 M | CNN ligera | 0,945 | 89 µJ | no disponible |
| Random Forest | — | Árboles | 0,890 | — | no disponible |

La comparativa se limita a los modelos incluidos en la propia model card; no se dispone de datos de otros clasificadores de pistas de aterrizaje comparables.

## Limitaciones y advertencias

- Precisión inferior a alternativas más simples: la CNN de misma topología y la MobileNetV3-Small superan a la SNN en ROC-AUC y F1.
- Las cifras de energía son estimaciones analíticas basadas en el coste de Horowitz (ISSCC 2014) para CMOS 45 nm, no mediciones sobre hardware real; no deben interpretarse como consumo efectivo.
- El modelo es una ayuda de cribado, no evidencia de ilegalidad: una detección positiva requiere verificación humana y con fuentes adicionales.
- Entrenado solo con datos de la Amazonía Legal brasileña y de la estación seca de 2024; su generalización a otras regiones, estaciones o sensores no está validada.
- Riesgo de falsos positivos en superficies con geometría similar a una pista (carreteras, claros alargados, infraestructura lineal).
- El repositorio no redistribuye imágenes ni etiquetas, solo los dos recortes de demostración; el código descarga los datos de las fuentes originales, lo que puede complicar la reproducibilidad si esas fuentes cambian.
- La información disponible no detalla sesgos demográficos ni geográficos más allá de la partición espacial; no hay análisis de subgrupos por tipo de pista o cobertura nubosa.
- Licencia Apache-2.0 permite uso comercial, pero las fuentes de datos subyacentes tienen sus propias licencias (CC BY-SA, CC BY 4.0, datos abiertos) que deben respetarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sec365/sec365-snn-pistas
- MapBiomas: https://brasil.mapbiomas.org
- Earth Genome: https://www.earthgenome.org
- ANAC (registro de aeródromos): https://www.gov.br/anac
- snnTorch (librería de SNN): no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
- Repositorio de código: no disponible como URL independiente en la información proporcionada
