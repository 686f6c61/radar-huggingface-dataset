# RISEUP-Lab/pat-medium-29k

## Resumen

PAT-M (29k) son los pesos del codificador del Pretrained Actigraphy Transformer en su variante media, un modelo fundacional para datos de movimiento wearable orientado a investigación en salud mental. Lo desarrollaron Franklin Y. Ruan, Aiwei Zhang, Jenny Y. Oh, SouYoung Jin y Nicholas C. Jacobson, y esta versión concreta es una conversión a safetensors/PyTorch realizada por el proyecto RISE UP, que no ha reentrenado ni modificado los valores: solo ha traducido los tensores del fichero Keras original.

El modelo resuelve el problema de obtener representaciones útiles a partir de series temporales de actigrafía y acelerometría (un valor por minuto de movimiento, típicamente conteos ActiGraph en cadera o unidades MIMS en muñeca). En lugar de entrenar un modelo desde cero para cada estudio clínico, PAT-M actúa como extractor de características congelado que produce un vector de 96 dimensiones por cada parche de 18 minutos, agregable a una representación semanal mediante promedio.

Es relevante porque aplica el paradigma de los modelos fundacionales (preentrenamiento auto-supervisado masivo y reutilización mediante fine-tuning o extracción de features) a un dominio con datos escasos y costosos como es el movimiento humano monitorizado, y lo publica con licencia CC BY 4.0. Con 993.440 parámetros en el codificador, es un modelo muy pequeño que puede ejecutarse en CPU, lo que facilita su adopción en entornos clínicos y de investigación sin infraestructura de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (post-norm) sobre parches temporales; proyección lineal de parches de 18 minutos a 96 dimensiones, posiciones seno-coseno, 2 bloques transformer con 12 cabezas de atención de 96 dimensiones y feed-forward ReLU de 256 |
| Parametros totales | 993.440 (solo el codificador; las cifras del paper incluyen la cabeza de clasificación) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 10.080 minutos (una semana, 560 parches de 18 minutos); la longitud debe ser múltiplo entero de 18 |
| Tipos de cuantizacion | No disponible (los pesos publicados son float32 sin cuantizar) |
| Idiomas soportados | No aplica (modelo sobre series temporales, no texto) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (model.safetensors) y config.json; original en Keras H5 |

## Arquitectura y entrenamiento

PAT-M es un transformer encoder de tipo ViT adaptado a series temporales unidimensionales. Cada serie de minutos se divide en parches de 18 valores que se proyectan linealmente a 96 dimensiones; se añade una codificación posicional seno-coseno fija (los primeros 48 números son senos y los últimos 48 cosenos) y se pasa por dos bloques transformer post-norm con 12 cabezas de atención de 96 dimensiones cada una, feed-forward ReLU de 256 unidades y layer norms con epsilon 1e-6. La salida es un vector de 96 números por parche; el embedding global del paper es su media (global average pooling), sin token de clase.

El preentrenamiento es un autoencoder enmascarado: se oculta el 90 % de los parches de cada semana y se reconstruyen, con error cuadrático medio sobre todos los minutos. Los datos de preentrenamiento son actigrafía de NHANES de los ciclos 2003-2004, 2005-2006, 2011-2012 y 2013-2014, con N=29.307 participantes (de ahí el sufijo "29k"). La conversión de RISE UP preserva los valores float32 bit a bit: solo cambian los nombres de tensores y se transponen los kernels de las capas densas al layout (out, in) de PyTorch. La tabla posicional se calcula en float64 y se redondea una vez a float32, lo que introduce diferencias mínimas frente al original. La concordancia verificada con TensorFlow 2.15.1 sobre entradas sembradas de 1.440, 4.320, 4.338 y 10.080 minutos muestra una diferencia absoluta máxima de 5,4e-5 por parche y de 1,5e-6 en la media de los vectores.

## Capacidades

- Extracción de características de series temporales de movimiento: genera un vector de 96 dimensiones por cada parche de 18 minutos.
- Embedding semanal agregado: la media de los vectores de parche produce una representación global de hasta una semana de datos.
- Manejo de datos faltantes: los parches con algún minuto ausente se excluyen de la atención y del promedio, replicando el comportamiento del preentrenamiento.
- Entrada estandarizada por minuto: espera z-scores calculados por minuto sobre una matriz personas x minutos (StandardScaler de scikit-learn); no reescala la entrada por sí mismo.
- Base para fine-tuning: al ser un codificador congelable, sirve como tronco para tareas posteriores de clasificación o regresión en salud mental.
- Sin capacidades de texto, visión, audio, tool calling ni razonamiento multi-paso: es exclusivamente un modelo de representación de series temporales.

## Casos de uso

- Clasificación de trastornos del estado de ánimo a partir de actigrafía: usar el embedding semanal medio como entrada a un clasificador ligero (regresión logística o MLP) para distinguir patrones de actividad asociados a depresión o bipolaridad, aprovechando que el modelo ya captura estructura temporal de una semana completa.
- Fenotipado de cohorts en estudios epidemiológicos: extraer embeddings para los 29.307 participantes de NHANES o cohortes nuevas y usarlos en análisis de clustering o asociación genética, reduciendo la dimensionalidad de series de 10.080 minutos a un vector manejable.
- Monitorización pasiva con wearables en ensayos clínicos: procesar datos de muñeca (MIMS) o cadera (ActiGraph) de forma semanal para generar variables de actividad objetivas que complementen escalas subjetivas, con inferencia en CPU por el reducido tamaño del modelo.
- Detección de anomalías en patrones de sueño-vigilia: comparar el embedding de una semana frente a la distribución de referencia de la cohorte para identificar semanas atípicas que justifiquen revisión clínica.
- Preentrenamiento transferido para nuevos dispositivos: congelar el codificador y entrenar solo una cabeza sobre datos de un sensor distinto, aprovechando que el modelo se preentrenó con dos modalidades (conteos de cadera y MIMS de muñeca).
- Investigación reproducible en salud digital: al estar en safetensors y PyTorch, integrarlo en pipelines de análisis existentes sin dependencia de TensorFlow, facilitando la replicación de resultados del paper en entornos Python estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta la concordancia numérica entre la conversión a PyTorch y la implementación original en TensorFlow (diferencias máximas de 5,4e-5 por parche y 1,5e-6 en la media), no métricas de tareas downstream como AUC de clasificación o MAE de regresión.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 10 MB para los pesos en float32 (993.440 parámetros), más el espacio de activaciones de la serie de entrada; cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo es tan pequeño que la latencia vendrá dominada por el preprocesado de la serie, no por el cómputo. Una RTX 4090 o A100 están sobredimensionadas para este modelo.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM, y también en CPU sin problema.
- Opciones de despliegue: PyTorch nativo con la librería riseup (riseup.models.foundation.pat.PatMediumEmbedder) y safetensors.torch.load_file; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dado el tamaño, se espera procesamiento de series semanales en milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PAT-M (29k) | 993.440 (codificador) | 10.080 minutos (1 semana) | Actigrafía/acelerometría | CC BY 4.0 | Hugging Face y GitHub |
| PAT-S / PAT-L (variantes del mismo paper) | No disponible en la información | No disponible | Actigrafía/acelerometría | CC BY 4.0 | GitHub del autor original |
| Otros modelos fundacionales de series temporales (p. ej. Chronos, TimesFM) | No disponible | No disponible | Series temporales genéricas | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre PAT-M y alternativas en la información proporcionada; la comparación se limita a parámetros, contexto y licencia. Las variantes small y large del propio PAT se mencionan en el paper original, pero sus especificaciones no están detalladas en la model card consultada.

## Limitaciones y advertencias

- Sesgos de la cohorte de preentrenamiento: los datos NHANES tienen composición demográfica específica (población estadounidense); el modelo puede representar peor patrones de actividad de otras poblaciones o dispositivos.
- Dependencia del preprocesado: el modelo no normaliza su entrada; usar valores crudos en lugar de z-scores por minuto produce representaciones fuera de distribución.
- Restricción de longitud: la serie debe ser múltiplo entero de 18 minutos y no superar una semana; el autor original rellena con ceros al final, lo que puede introducir artefactos si no se gestiona.
- Sin cabeza de clasificación incluida: esta versión solo contiene el codificador; para tareas predictivas hay que añadir y entrenar una cabeza.
- Riesgo de interpretación clínica indebida: es una herramienta de investigación; sus embeddings no constituyen un diagnóstico ni deben usarse como tal en producción sanitaria sin validación prospectiva.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero obliga a citar el paper y a indicar cambios si se modifica; la conversión de RISE UP está sujeta a la misma licencia.
- Documentación de IA generativa: la model card indica que el código de conversión y la propia card se redactaron con ayuda de IA (Claude Code), lo que conviene tener en cuenta al auditar el proyecto.
- Sin datos de benchmarks downstream publicados en esta ficha: no hay evidencia numérica de rendimiento en tareas clínicas concretas más allá de lo que reporte el paper original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RISEUP-Lab/pat-medium-29k
- Repositorio del proyecto RISE UP: https://github.com/RISEUP-Lab/riseup
- Paper (IEEE JBHI): https://doi.org/10.1109/JBHI.2026.3694809
- Preprint (arXiv): https://arxiv.org/abs/2411.15240
- Código y pesos originales: https://github.com/njacobsonlab/Pretrained-Actigraphy-Transformer
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Nota sobre uso de IA en RISE UP: https://github.com/RISEUP-Lab/riseup#use-of-ai
