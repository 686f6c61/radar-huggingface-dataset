# Sec365/sec365-snn-pistas

## Resumen

Sec365 SNN-Pistas es un clasificador binario de recortes de imagen satelital Sentinel-2 que determina si un tile de 128×128 píxeles a 10 m de resolución contiene o no una pista de aterrizaje. Lo desarrolla Sec365 y está pensado como herramienta de triaje de bajo consumo para localizar pistas de aterrizaje no registradas en la Amazonia Legal, cruzando datos públicos de MapBiomas, la ANAC y la investigación de NYT/The Intercept publicada vía Earth Genome.

El modelo es una red neuronal de pulsos (SNN) convolucional implementada en snnTorch, con 1.173.777 parámetros, neuronas LIF con fuga y umbral entrenables y T=4 pasos temporales. Entra en la categoría de modelos ligeros de visión por computador aplicada a observación de la Tierra.

Su relevancia radica en que evalúa explícitamente el compromiso entre precisión y consumo energético frente a una CNN de idéntica topología y a MobileNetV3-Small: obtiene ROC-AUC 0,923 en un conjunto de test con separación espacial estricta por bloques de 1°×1°, con una energía estimada de 840 µJ por recorte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SNN convolucional (snnTorch), neuronas LIF con fuga y umbral entrenables, T=4 pasos temporales |
| Parametros totales | 1.173.777 (metadatos del Hub: 1.175.681) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; entrada fija 4×128×128 píxeles) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Portugués y inglés (etiquetas de la model card; la tarea es de clasificación de imagen) |
| Licencia | CC-BY-NC-4.0 (pesos y código) |
| Formato de pesos | Safetensors / PyTorch (librería `pytorch`) |

Especificaciones de entrada adicionales: Sentinel-2 L2A, 128×128 píxeles a 10 m (1,28 km de lado), bandas B02, B03, B04 y B08. Reflectancia calculada como (DN−1000)/10000. Pipeline declarado: `image-classification`.

## Arquitectura y entrenamiento

La red es una SNN convolucional formada por cuatro etapas de bloques [Conv 3×3 + BatchNorm + LIF]×2 seguidos de MaxPool, con 32, 64, 128 y 256 canales respectivamente. Tras la última etapa se aplica promedio espacial, una capa totalmente conectada de salida de dimensión 1 y el promedio de los logits en los cuatro pasos temporales, seguido de sigmoide para obtener P(pista). El recorte se presenta cuatro veces a la red; en la primera capa la entrada es reflectancia continua y a partir de ahí solo circulan pulsos binarios. Cada neurona LIF aprende su propio β de fuga y su umbral, con gradiente sustituto arctan.

El entrenamiento usó datos públicos de la Amazonia Legal: pistas registradas y no registradas de MapBiomas (mapeo v2.1, CC BY-SA), puntos de pistas ilegales de 2021 de NYT/The Intercept vía Earth Genome (CC BY 4.0), el registro de aeródromos públicos y privados de la ANAC y imágenes Sentinel-2 L2A de la estación seca de 2024. Los negativos son puntos aleatorios a más de 2 km de cualquier pista, más negativos «vecinos» a 3–8 km. La partición tren/val/test se hizo por bloques geográficos de 1°×1°, sin bloques compartidos, con una distancia mínima de 2,6 km entre el tile de entrenamiento más cercano y un tile de test.

Según la model card, pasar de LIF fijo en bf16 a LIF con fuga y umbral aprendidos en fp32 elevó el ROC-AUC de test de 0,875 a 0,923 y redujo la energía estimada de 988 a 840 µJ. La CNN de referencia es la misma topología sustituyendo LIF por ReLU y eliminando los pasos temporales. La energía se calcula analíticamente con los costes de Horowitz (ISSCC 2014) para CMOS 45 nm (4,6 pJ por MAC, 0,9 pJ por acumulación), no medida.

## Capacidades

- Clasificación binaria de recortes Sentinel-2: responde si hay pista de aterrizaje en un tile de 1,28 km de lado.
- Detección de pistas registradas y no registradas en la Amazonia Legal a partir de las fuentes de entrenamiento.
- Inferencia con bajo número de operaciones efectivas gracias a la codificación por pulsos (disparo disperso).
- Procesamiento de cuatro bandas de 10 m (visible e infrarrojo cercano) a nivel de recorte, no de píxel individual.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, soporte de agentes ni capacidades multimodales más allá de la clasificación de imagen indicada.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Triaje previo de grandes superficies selváticas: aplicar el modelo como filtro de primera pasada sobre miles de tiles Sentinel-2 para priorizar los que requieren revisión humana, dado su bajo coste energético estimado (840 µJ por recorte).
- Cruce con el registro de aeródromos de la ANAC: clasificar tiles centrados en aeródromos declarados y en su entorno para detectar discrepancias entre lo registrado y lo observado.
- Monitorización periódica de la deforestación asociada a pistas: ejecutar el clasificador sobre series de la estación seca de distintos años para señalar nuevas pistas en zonas ya analizadas.
- Apoyo a redacciones e investigaciones periodísticas: filtrar candidatos a pista a partir de coordenadas conocidas antes de la verificación visual y documental.
- Despliegue en entornos con restricciones energéticas o de cómputo: el modelo cabe en un repo de tamaño 0,0 GB y 1,17 M de parámetros, apto para inferencia en CPU o GPUs modestas.
- Generación de conjuntos de candidatos para validación experta: usar la probabilidad de salida y el umbral 0,32 como criterio de selección para revisión manual en herramientas SIG.
- Evaluación comparativa de arquitecturas neuromórficas: usar la igualdad de topología con la CNN de referencia para aislar el efecto del neurona LIF en estudios de precisión frente a energía.

## Benchmarks y rendimiento

Conjunto de test de 3.504 recortes (686 con pista) en bloques geográficos no vistos en entrenamiento. Checkpoint de la época 43 (mejor validación) y umbral 0,32 (mejor F1 en validación), elegidos sin consultar el test.

| Modelo | Parámetros | ROC-AUC | PR-AUC | F1 | Energía estimada |
|---|---|---|---|---|---|
| Sec365 SNN-Pistas (T=4) | 1,17 M | 0,923 | 0,796 | 0,721 | 840 µJ |
| CNN de misma topología | 1,17 M | 0,948 | 0,869 | 0,791 | 3.907 µJ |
| MobileNetV3-Small | 1,52 M | 0,945 | 0,872 | 0,790 | 89 µJ |
| Random Forest | — | 0,890 | 0,662 | 0,611 | — |

Precisión 0,723 y recall 0,719 en el umbral 0,32. Intervalo de confianza al 95% (bootstrap) del ROC-AUC de la SNN: 0,910–0,934. La CNN supera a la SNN en 0,025 (intervalo 0,016–0,034). Tres semillas de entrenamiento dan 0,927 ± 0,008. La model card indica que la diferencia con la CNN se debe al neuróno, no a la arquitectura.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 1,17 M de parámetros el peso del modelo en fp32 es del orden de unos pocos MB, por lo que cabe con holgura en cualquier GPU.
- GPU recomendadas: no se especifican; el tamaño del modelo permite ejecución en GPU de consumo (RTX 4090 y similares) e incluso en CPU.
- Cabe en GPU de consumo: sí, por tamaño (1,17 M de parámetros y repo de 0,0 GB).
- Opciones de despliegue: PyTorch y snnTorch, según la librería declarada. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card indica que en CPU las probabilidades cambian en la tercera cifra decimal respecto a la ejecución en GPU, y que el repositorio reproduce exactamente las métricas en GPU.
- Consumo energético estimado: 840 µJ por recorte (CMOS 45 nm, cálculo analítico, no medición).

## Comparativa con modelos similares

| Modelo | Parámetros | ROC-AUC | F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sec365 SNN-Pistas | 1,17 M | 0,923 | 0,721 | CC-BY-NC-4.0 | Hugging Face |
| CNN de misma topología | 1,17 M | 0,948 | 0,791 | No indicada en la información | Referencia interna del autor |
| MobileNetV3-Small | 1,52 M | 0,945 | 0,790 | No indicada en la información | Arquitectura estándar |
| Random Forest | No aplica | 0,890 | 0,611 | No indicada en la información | Línea base del estudio |

La SNN es la menos precisa de los tres modelos neuronales, con una diferencia de 0,022 frente a MobileNetV3-Small y de 0,025 frente a la CNN de referencia. Su ventaja declarada es el coste energético estimado (840 µJ frente a 3.907 µJ de la CNN), aunque MobileNetV3-Small presenta una estimación aún menor (89 µJ) en la misma tabla. No se han publicado comparaciones con otros detectores de pistas o de deforestación en la información disponible.

## Limitaciones y advertencias

- Es una ayuda de triaje, no evidencia de ilegalidad: la model card es explícita en este punto.
- Precisión inferior a la CNN de misma topología (ROC-AUC 0,923 frente a 0,948) y a MobileNetV3-Small (0,945), con F1 0,721 en el umbral 0,32.
- Las cifras de energía son estimaciones analíticas con los costes de Horowitz para CMOS 45 nm, no mediciones en hardware neuromórfico real.
- Sesgos conocidos no documentados en la información disponible; los datos de entrenamiento se limitan a la Amazonia Legal y a la estación seca de 2024, por lo que la generalización a otras regiones, estaciones o sensores no está avalada.
- El rendimiento en CPU difiere ligeramente del obtenido en GPU (cambios en la tercera cifra decimal de las probabilidades).
- Licencia CC-BY-NC-4.0: prohibido el uso comercial sin autorización expresa; require atribución.
- El repositorio no redistribuye etiquetas ni imágenes, solo dos recortes de demostración; el código de `src/pistasnn/data/` descarga los datos de las fuentes originales, que tienen sus propias licencias (MapBiomas CC BY-SA, NYT/The Intercept CC BY 4.0, ANAC datos abiertos, Sentinel-2 con atribución).
- No se documenta robustez frente a nubes, sombras o cambios estacionales fuera del periodo de entrenamiento.
- Al ser un clasificador de recorte completo, no localiza la pista dentro del tile ni devuelve coordenadas ni máscaras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sec365/sec365-snn-pistas
- DOI: https://doi.org/10.57967/hf/12692
- MapBiomas: https://brasil.mapbiomas.org
- Earth Genome: https://www.earthgenome.org
- ANAC: https://www.gov.br/anac
- Copernicus Sentinel-2: no se proporciona URL específica en la información disponible
- Paper, blog o repositorio adicionales: no disponible
