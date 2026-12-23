# Sec365/sec365-snn-pistas

## Resumen

Sec365 SNN-Pistas es un clasificador binario de recortes de imagen satelital Sentinel-2 (10 m/píxel, 128×128 píxeles, 1,28 km de lado) que determina si el recorte contiene una pista de aterrizaje o no. Lo desarrolla Sec365 y está orientado a la detección de pistas de aterrizaje, registradas o no en el catálogo de la ANAC, en la Amazonía Legal brasileña. La particularidad del modelo es que se trata de una red neuronal de pulsos (Spiking Neural Network, SNN) convolucional implementada en snnTorch, con neuronas LIF de fuga y umbral aprendibles, entrenada con T=4 pasos de tiempo.

El modelo se plantea como una etapa de cribado de bajo consumo computacional dentro de un pipeline de observación de la Tierra: no sustituye a la verificación humana ni constituye evidencia de ilegalidad, sino que prioriza recortes candidatos para revisión posterior. Con 1.173.777 parámetros, alcanza un ROC-AUC de 0,923 en un conjunto de test espacialmente separado (3.504 recortes en bloques de 1°×1° nunca vistos en entrenamiento), a costa de una precisión inferior a la de una CNN de la misma topología (0,948) y de una MobileNetV3-Small (0,945).

Su relevancia actual radica en ser un ejemplo reproducible y bien documentado de SNN aplicada a teledetección real, con código de descarga de datos, partición espacial rigurosa y estimaciones analíticas de energía (840 µJ por recorte en CMOS 45 nm), aunque esas cifras energéticas son estimaciones analíticas, no mediciones de hardware neuromórfico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con neuronas LIF (Spiking Neural Network) en snnTorch; 4 bloques de 2×[Conv 3×3 + BN + LIF] + MaxPool (32/64/128/256 canales), pooling espacial medio, FC(1) |
| Parametros totales | 1.173.777 (metadatos del Hub: 1.175.681) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificación de imagen, no de secuencia de texto) |
| Tipos de cuantizacion | No disponible; pesos en safetensors/PyTorch, entrenamiento en fp32 (la primera versión se entrenó en bf16) |
| Idiomas soportados | No aplica como modelo de lenguaje; la documentación está en portugués e inglés (pt, en) |
| Licencia | La model card declara Apache-2.0 para pesos y código; los metadatos del Hub indican cc-by-nc-4.0 (contradicción sin resolver) |
| Formato de pesos | PyTorch / safetensors (librería pytorch) |

Especificaciones adicionales de entrada y cómputo:

| Parametro | Valor |
|---|---|
| Entrada | Sentinel-2 L2A, 128×128 px a 10 m, bandas B02, B03, B04, B08 |
| Normalización de entrada | Reflectancia = (DN − 1000) / 10000 |
| Pasos de tiempo (T) | 4 (el mismo recorte se presenta 4 veces) |
| Neurona | LIF con fuga (β) y umbral entrenables, gradiente sustituto arctan |
| Salida | Media de logits en los 4 pasos → sigmoide = P(pista) |
| Umbral operativo | 0,32 (elegido por mejor F1 en validación) |
| Tamaño del repo | 0,0 GB (según metadatos del Hub) |

## Arquitectura y entrenamiento

La red es una SNN convolucional de cuatro etapas. En la primera capa la entrada es la reflectancia continua; a partir de ahí las capas intercambian únicamente pulsos binarios (0 o 1). Cada bloque aplica dos convoluciones 3×3 con normalización por lotes y neurona LIF, seguido de MaxPool, con 32, 64, 128 y 256 canales respectivamente. Tras un pooling espacial medio, una capa fully connected de salida única produce un logit por paso de tiempo; la salida final es la media de los cuatro logits y su sigmoide.

La innovación principal es que cada capa LIF aprende su propio β (fuga) y su propio umbral, en lugar de usar parámetros fijos. Según la model card, esto elevó el ROC-AUC de test de 0,875 (LIF fijo, entrenamiento en bf16) a 0,914, y el entrenamiento en fp32 lo llevó hasta 0,923; además redujo la tasa de disparo y la energía estimada de 988 a 840 µJ por recorte. La topología es idéntica a la de la CNN de referencia: sustituyendo LIF por ReLU y eliminando los pasos de tiempo se obtiene esa CNN, de modo que la diferencia de rendimiento atribuible al modelo proviene del neurónio y no de la arquitectura.

Los datos de entrenamiento son exclusivamente públicos de la Amazonía Legal: mapeo de pistas de aterrizaje v2.1 de MapBiomas (CC BY-SA) para pistas registradas y no registradas, puntos de pistas ilegales de 2021 de NYT/The Intercept vía Earth Genome (CC BY 4.0) y el catálogo de aeródromos públicos y privados de la ANAC (datos abiertos), combinados con imágenes Copernicus Sentinel-2 L2A de la estación seca de 2024. Los negativos son puntos aleatorios de la Amazonía Legal a más de 2 km de cualquier pista, más negativos «vecinos» a 3–8 km de una pista. La partición train/validación/test se hace por bloques de 1°×1°, sin bloques compartidos entre conjuntos; el recorte de entrenamiento más cercano a un recorte de test está a 2,6 km. El checkpoint publicado corresponde a la época 43 (mejor validación) y el umbral 0,32 se eligió sin consultar el test.

## Capacidades

- Clasificación binaria de recortes Sentinel-2: presencia o ausencia de pista de aterrizaje, con probabilidad calibrada por sigmoide.
- Procesamiento de imágenes multiespectrales de cuatro bandas (B02 azul, B03 verde, B04 rojo, B08 infrarrojo cercano) a resolución de 10 m.
- Clasificación con cómputo reducido: al operar con pulsos binarios en capas intermedias, sustituye multiplicaciones-acumulaciones por acumulaciones en proporción a la tasa de disparo.
- Inferencia determinista y reproducible: en GPU reproduce exactamente la matriz de confusión del test; en CPU las probabilidades varían en la tercera cifra decimal.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües: es exclusivamente un clasificador de imagen.

## Casos de uso

- Cribado de pistas no registradas en la Amazonía: el modelo puntúa recortes Sentinel-2 y prioriza los de probabilidad alta para verificación humana contra el catálogo de la ANAC, reduciendo el volumen de imágenes a revisar.
- Monitorización periódica de cambios: ejecutando el clasificador sobre mosaicos Sentinel-2 de la estación seca de años sucesivos se detectan recortes que pasan de P(pista) baja a alta, señal de posible apertura de pistas nuevas.
- Integración en pipelines de observación de la Tierra: al ser un modelo PyTorch de 1,17 M de parámetros, se puede encadenar tras un descargador de tiles Sentinel-2 L2A (el repositorio incluye `src/pistasnn/data/` para descargar las fuentes originales) y antes de un módulo de verificación con modelos de mayor coste.
- Despliegue en entornos con recursos limitados: el tamaño reducido y la naturaleza de pulsos lo hacen adecuado para inferencia en CPU o en nodos edge, siempre que se acepte la ligera variación de probabilidades en CPU.
- Investigación en SNN aplicadas a teledetección: sirve como línea base reproducible con partición espacial rigurosa para comparar nuevas neuronas, codificaciones de entrada o estrategias de entrenamiento frente a CNN y MobileNetV3-Small.
- Validación de catálogos de aeródromos: cruzando las predicciones con el registro de la ANAC se pueden señalar discrepancias entre pistas visibles en imagen y pistas registradas, como apoyo a tareas de auditoría.
- Docencia y prototipado de hardware neuromórfico: las estimaciones analíticas de energía por capa (4,6 pJ por MAC y 0,9 pJ por acumulación en CMOS 45 nm) permiten estudiar el impacto del diseño de la red antes de portar el modelo a hardware.

## Benchmarks y rendimiento

Conjunto de test de 3.504 recortes (686 con pista) en bloques geográficos no vistos en entrenamiento:

| Modelo | Parámetros | ROC-AUC | PR-AUC | F1 | Energía estimada |
|---|---|---|---|---|---|
| Esta SNN (T = 4) | 1,17 M | 0,923 | 0,796 | 0,721 | 840 µJ |
| CNN de misma topología | 1,17 M | 0,948 | 0,869 | 0,791 | 3.907 µJ |
| MobileNetV3-Small | 1,52 M | 0,945 | 0,872 | 0,790 | 89 µJ |
| Random Forest | No disponible | 0,890 | 0,662 | 0,611 | No disponible |

Datos adicionales de la SNN:

- F1 en el umbral 0,32: 0,721, con precisión 0,723 y recall 0,719.
- Intervalo de confianza al 95% (bootstrap) del ROC-AUC: 0,910 a 0,934.
- La CNN supera a la SNN en 0,025 de ROC-AUC (intervalo 0,016 a 0,034).
- Tres semillas de entrenamiento dan 0,927 ± 0,008 de ROC-AUC.
- Las cifras de energía son estimaciones analíticas basadas en la contabilización de operaciones por capa con los costes de Horowitz (ISSCC 2014) para CMOS 45 nm, no mediciones reales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 1,17 M de parámetros en fp32 el peso de los pesos es de aproximadamente 4,7 MB, por lo que la huella de memoria es mínima y está dominada por las activaciones de los recortes de 4×128×128.
- GPU recomendadas: no se especifican modelos concretos; la model card indica que la reproducción exacta de las métricas se obtiene ejecutando en GPU.
- GPU de consumo: por el tamaño del modelo cabe con holgura en cualquier GPU de consumo actual, aunque no se publican requisitos mínimos ni tiempos de ejecución medidos.
- Opciones de despliegue: el modelo es PyTorch/snnTorch; no se mencionan exportaciones a ONNX, TensorRT, vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de imagen de este tipo).
- Latencia y throughput: no disponibles; la model card solo señala que en CPU las probabilidades difieren en la tercera cifra decimal respecto a GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | ROC-AUC (test espacial) | F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sec365 SNN-Pistas | 1,17 M | Sentinel-2 128×128, 4 bandas | 0,923 | 0,721 | Apache-2.0 según model card; cc-by-nc-4.0 según metadatos del Hub | Hugging Face (Sec365/sec365-snn-pistas) |
| CNN de misma topología (referencia del autor) | 1,17 M | Igual | 0,948 | 0,791 | No disponible | No disponible como modelo publicado independiente |
| MobileNetV3-Small (referencia del autor) | 1,52 M | Igual | 0,945 | 0,790 | No disponible en esta ficha | No disponible como checkpoint específico de esta tarea |
| Random Forest (referencia del autor) | No disponible | Igual | 0,890 | 0,611 | No disponible | No disponible |

La comparativa se limita a las líneas base evaluadas por el propio autor en el mismo conjunto de test; no se han identificado en la información disponible otros modelos públicos de detección de pistas de aterrizaje en Sentinel-2 con los que comparar.

## Limitaciones y advertencias

- Precisión inferior a alternativas: la CNN de misma topología y MobileNetV3-Small obtienen ROC-AUC y F1 superiores; la SNN solo es ventajosa si se prioriza el modelo de pulsos o la eficiencia energética teórica, y la MobileNetV3-Small presenta además una energía estimada mucho menor (89 µJ frente a 840 µJ).
- Las cifras de energía son estimaciones analíticas, no mediciones en hardware neuromórfico; no deben citarse como consumo real.
- El modelo es una ayuda de cribado, no evidencia de ilegalidad: la propia model card advierte que no debe usarse como prueba de actividades ilícitas.
- Ámbito geográfico y temporal restringido: entrenado solo con datos de la Amazonía Legal y con imágenes Sentinel-2 L2A de la estación seca de 2024; el rendimiento fuera de esa región, estación o sensor no está evaluado.
- Dependencia de la resolución y bandas: la entrada debe ser exactamente 128×128 píxeles a 10 m con las bandas B02, B03, B04 y B08 y la normalización de reflectancia indicada; otras configuraciones invalidan las métricas publicadas.
- Riesgo de falsos positivos y negativos: con precisión y recall en torno a 0,72 en el umbral 0,32, aproximadamente una de cada cuatro predicciones positivas o negativas es errónea en el conjunto de test; los negativos «vecinos» a 3–8 km de una pista son un caso especialmente propenso a confusión.
- Sesgos de los datos de etiquetado: los positivos provienen de MapBiomas, NYT/The Intercept y la ANAC, por lo que el modelo hereda la cobertura y los sesgos de esas fuentes; las pistas ausentes en todas ellas no están representadas como positivos.
- Ambigüedad de licencia: la model card declara Apache-2.0 para pesos y código, mientras que los metadatos del Hub indican cc-by-nc-4.0; antes de un uso comercial debe aclararse cuál prevalece, ya que cc-by-nc-4.0 prohíbe el uso comercial.
- El repositorio no redistribuye imágenes ni etiquetas, solo los dos recortes de demostración; la reproducibilidad completa exige descargar las fuentes originales con el código incluido.
- Variación numérica en CPU: las probabilidades cambian en la tercera cifra decimal respecto a GPU, lo que puede alterar clasificaciones cercanas al umbral 0,32.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento multi-paso; cualquier uso que requiera texto debe combinarse con otro modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sec365/sec365-snn-pistas
- DOI asociado: doi:10.57967/hf/12692
- MapBiomas (mapeo de pistas de aterrizaje): https://brasil.mapbiomas.org
- Earth Genome (datos de NYT/The Intercept): https://www.earthgenome.org
- ANAC (catálogo de aeródromos): https://www.gov.br/anac
- snnTorch (librería de redes de pulsos): no se proporciona URL en la información disponible
- Paper o blog del modelo: no disponible en la información proporcionada
