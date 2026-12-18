# tysirai/Midnight-12k

## Resumen

Midnight-12k es un modelo de embedding para patología computacional desarrollado por TysirAI, que empaqueta como modelo "hosted" el encoder de la familia Midnight de Kaiko AI (paper de Karasikov et al., arXiv:2504.05186). Su tarea es convertir parches de imágenes histopatológicas teñidas con H&E en vectores de 3072 dimensiones (el class token de la última capa concatenado con la media de los patch tokens), pensados para alimentar clasificadores lineales o pipelines de análisis de tejido.

El modelo deriva de los pesos originales de `kaiko-ai/midnight` (commit `adc6b156`) y fue entrenado sobre aproximadamente 12.000 imágenes de portaobjetos completos (WSI) FFPE del dataset TCGA, un volumen de datos muy inferior al habitual en modelos fundacionales de patología, lo que constituye la principal aportación del trabajo citado. Con 1.136.480.768 parámetros y un repositorio de 4,5 GB en formato safetensors, la ficha se publica bajo licencia MIT para los pesos y Apache-2.0 para el código.

Su relevancia radica en ofrecer una alternativa reproducible y verificada (fidelidad declarada de 3,8e-06 frente al modelo original) para tareas de extracción de características en histopatología, un dominio donde los modelos fundacionales suelen requerir recursos de entrenamiento muy elevados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de visión tipo transformer (no se detalla la variante exacta en la información disponible) |
| Parametros totales | 1.136.480.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de embedding de imágenes; entrada de parches de 224x224 píxeles) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT (pesos); Apache-2.0 (código); datos de entrenamiento: desconocida |
| Formato de pesos | safetensors |
| Dimension de salida | 3072 (class token + media de patch tokens, concatenados) |
| Tarea | medical/histopathology/embedding |
| Entrada | Parches H&E redimensionados (bilineal) y recortados al centro a 224, normalizados con media y desviación 0,5 |

## Arquitectura y entrenamiento

Midnight-12k es un encoder de visión que procesa parches de imagen histopatológica y devuelve un vector de características de 3072 valores. La salida se construye concatenando el class token de la última capa con la media de los patch tokens, que es la receta de embedding descrita en el README del modelo original `kaiko-ai/midnight`. El preprocesado de entrada replica el del modelo de referencia: redimensionado bilineal, recorte central a 224 píxeles y normalización con media y desviación estándar de 0,5.

El entrenamiento se realizó sobre aproximadamente 12.000 imágenes de portaobjetos completos FFPE procedentes de TCGA, según el paper de Karasikov et al. (arXiv:2504.05186), cuyo título indica explícitamente el entrenamiento de modelos fundacionales de patología con órdenes de magnitud menos datos. No se dispone de información sobre el número de tokens o parches vistos, la composición detallada del dataset, ni sobre si se aplicaron etapas de ajuste supervisado o preferencias. La fidelidad declarada frente al modelo original es de 3,8e-06 sobre el conjunto de fidelidad, con tolerancia `atol=0.001` y `rtol=0` para la salida `features`.

## Capacidades

- Extracción de características de parches histopatológicos H&E: produce un vector de 3072 dimensiones por parche.
- Generación de embeddings listos para clasificación con un linear probe (receta `probe/1`), que añade un clasificador sobre las características.
- Procesamiento por lotes: la interfaz declara una salida `Tensor(B, F)`, con dimensión de lote B y F=3072.
- Integración como modelo "hosted" mediante la librería `tysirai` (`tysirai.load("hf://tysirai/Midnight-12k@v1")`).
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, multilingüismo, visión general fuera de histopatología, audio ni modo de razonamiento explícito.

## Casos de uso

- Clasificación de subtipos tumorales a partir de WSI: dividir cada portaobjetos en parches, extraer embeddings de 3072 dimensiones con Midnight-12k y entrenar un clasificador lineal (linear probe) sobre ellos para distinguir tipos de cáncer del conjunto TCGA.
- Detección de regiones de interés en patología digital: usar la similitud entre embeddings de parches para agrupar tejido morfológicamente homogéneo y localizar áreas tumorales frente a estroma o tejido sano.
- Búsqueda por similitud de casos histológicos: indexar los embeddings de una colección de biopsias y recuperar los parches o portaobjetos más parecidos a una consulta, útil para revisión de casos análogos.
- Control de calidad y agrupamiento no supervisado: aplicar clustering sobre los embeddings para detectar artefactos de tinción, tejido mal procesado o lotes anómalos antes de análisis posteriores.
- Construcción de features para modelos predictivos de supervivencia o respuesta a tratamiento: alimentar modelos de regresión o clasificación clínica con los vectores agregados por portaobjetos.
- Evaluación comparativa de pipelines de patología computacional: al replicar fielmente el encoder original (fidelidad 3,8e-06), sirve como referencia para validar implementaciones propias de extracción de características.
- Prototipado rápido en investigación médica: la licencia MIT de los pesos y la interfaz simple de la librería `tysirai` facilitan experimentos académicos sin necesidad de reproducir el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.136 millones de parámetros en safetensors (precisión no especificada, probablemente fp32 o fp16), se estiman entre 4,5 GB (fp32) y 2,3 GB (fp16) solo para los pesos, más el coste de activaciones por lote de parches de 224x224.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cabría en GPUs de consumo como RTX 3090, RTX 4090 o RTX A5000 en fp16, y en GPUs de datacenter como A100 o H100 para lotes grandes.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más en fp16, aunque no se confirma en la documentación.
- Opciones de despliegue: la interfaz documentada es la librería `tysirai` con carga desde el Hub (`tysirai.load("hf://tysirai/Midnight-12k@v1")`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un encoder de visión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Midnight-12k | 1.136.480.768 | Parches 224x224, salida 3072 | Embedding histopatológico | MIT (pesos), Apache-2.0 (código) | Hugging Face (tysirai) |
| kaiko-ai/midnight | No disponible en la información | Parches 224x224, salida 3072 | Embedding histopatológico | No disponible en la información | Hugging Face (kaiko-ai) |
| Otros modelos fundacionales de patología | No disponible | No disponible | Embedding histopatológico | No disponible | No disponible |

El modelo comparativo directo es `kaiko-ai/midnight`, del que Midnight-12k deriva: comparte arquitectura, preprocesado y salida de 3072 dimensiones, y la ficha declara una fidelidad de 3,8e-06 frente a él. No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el entrenamiento se limita a TCGA, lo que puede introducir sesgos de dominio (tipos de tejido, tinciones y protocolos de escaneo representados en ese dataset).
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir clasificaciones erróneas si el linear probe se entrena con pocos datos o con distribuciones distintas a las de TCGA.
- Limitaciones de contexto o idioma: el modelo no procesa texto; no se declaran idiomas. La entrada está restringida a parches H&E de 224x224 con el preprocesado específico descrito.
- Restricciones de licencia: pesos bajo MIT y código bajo Apache-2.0, lo que permite uso comercial; sin embargo, la licencia de los datos de entrenamiento (TCGA) figura como "unknown", por lo que conviene revisar las condiciones de uso de TCGA antes de aplicaciones comerciales.
- Caveats para producción: el modelo es un encoder sin cabeza de clasificación; requiere un linear probe o un pipeline posterior. La ficha declara fidelidad solo frente al modelo original en un conjunto de fidelidad concreto, no en datos clínicos externos. No se han publicado benchmarks ni evaluaciones clínicas en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria nula.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/Midnight-12k
- Modelo original: https://huggingface.co/kaiko-ai/midnight
- Pesos originales: https://huggingface.co/kaiko-ai/midnight/resolve/adc6b15679c981cce6f9b018bbad09d16eeeda9f/model.safetensors
- Paper: https://arxiv.org/abs/2504.05186
