# RISEUP-Lab/pat-large-29k

## Resumen

PAT-L (29k) es la versión grande del Pretrained Actigraphy Transformer (PAT), un modelo fundacional para datos de movimiento wearable (actigrafía y acelerometría) orientado a investigación en salud mental. Lo desarrollan Franklin Y. Ruan, Aiwei Zhang, Jenny Y. Oh, SouYoung Jin y Nicholas C. Jacobson (laboratorio de Nicholas Jacobson), y esta ficha corresponde a la conversión a safetensors publicada por RISEUP-Lab, que traslada los pesos originales en Keras/HDF5 a PyTorch sin modificar ningún valor.

El modelo resuelve el problema de obtener representaciones genéricas de series temporales de actividad física registradas minuto a minuto con dispositivos como ActiGraph, de modo que puedan reutilizarse en tareas posteriores (clasificación de estados de ánimo, predicción de depresión, fenotipado del sueño) sin entrenar desde cero. Se preentrenó con un autoencoder enmascarado sobre 29.307 series semanales de NHANES.

Arquitectura transformer de 4 bloques con 1.984.192 parámetros en el encoder, ventana máxima de una semana (10.080 minutos, 1.120 parches de 9 minutos) y salida de un vector de 96 dimensiones por parche. Es relevante porque es uno de los pocos modelos fundacionales abiertos para datos de wearables en salud mental y porque la conversión a safetensors permite usarlo en ecosistemas PyTorch sin dependencia de TensorFlow.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder post-norm, 4 bloques, 12 cabezas de atención de 96 dimensiones, feed-forward ReLU de 256, layer norm con epsilon 1e-6; proyección lineal de parches de 9 minutos y posiciones seno-coseno fijas |
| Parametros totales | 1.984.192 (solo el encoder; las cifras del paper incluyen la cabeza de clasificación) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta una semana: 10.080 minutos = 1.120 parches de 9 minutos; la longitud debe ser múltiplo entero de 9 minutos |
| Tipos de cuantizacion | no disponible (pesos float32 originales, sin cuantización publicada) |
| Idiomas soportados | no disponible (modelo de series temporales, no lingüístico) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (model.safetensors), convertido desde el H5 original PAT-L_29k_weights.h5 |

## Arquitectura y entrenamiento

El encoder proyecta cada parche de 9 minutos a un vector de 96 números mediante una capa lineal, suma una tabla de posiciones seno-coseno fijas (los primeros 48 números son senos y los últimos 48 cosenos) y pasa la secuencia por 4 bloques transformer post-norm con 12 cabezas de atención de 96 dimensiones cada una y una capa feed-forward ReLU de 256 unidades. La salida es un vector de 96 números por parche; el embedding global del paper es su media (global average pooling), sin token de clase.

El preentrenamiento es un autoencoder enmascarado: se ocultan el 90 % de los parches de cada semana y se reconstruyen, con error cuadrático medio sobre todos los minutos (sección III.D y tabla suplementaria 1 del paper). Los datos son 29.307 series semanales de actigrafía de NHANES (ciclos 2003-2004, 2005-2006, 2011-2012 y 2013-2014), con cuentas de actividad ActiGraph en cadera y unidades MIMS en muñeca. La entrada debe estandarizarse por minuto entre personas (z-score con StandardScaler sobre una matriz personas x minutos); el modelo no reescala su entrada.

La conversión de RISEUP-Lab lee el H5 como datos con h5py y escribe los tensores sin cambios bit a bit, transponiendo solo los kernels de las capas densas al layout (out, in) de PyTorch. La tabla de posiciones se calcula en float64 y se redondea una vez a float32, mientras que el original la calcula en float32. La concordancia verificada con TensorFlow 2.15.1 sobre entradas sembradas de 1.440, 4.320, 4.338 y 10.080 minutos da una diferencia absoluta máxima de 5,2e-4 por parche y de 3,5e-6 en la media de los vectores.

## Capacidades

- Extracción de características (feature extraction) de series de actigrafía y acelerometría con una resolución de un valor por minuto.
- Generación de embeddings por parche de 9 minutos (96 dimensiones) y embedding global semanal por media de parches.
- Manejo de series de hasta una semana completa (10.080 minutos) con relleno de ceros al final si la longitud no es múltiplo de 9 minutos.
- Exclusión de parches con minutos faltantes tanto de la atención como de la media, coherente con el preentrenamiento.
- Base para fine-tuning en tareas de salud mental: clasificación de depresión, ansiedad, estado de ánimo o fenotipos de sueño.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un encoder de series temporales, no un modelo de lenguaje.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Detección de depresión a partir de actigrafía: se extraen embeddings semanales con PAT-L y se entrena un clasificador ligero encima; el modelo captura patrones de actividad circadianos que correlacionan con síntomas depresivos en cohorts NHANES.
- Fenotipado del sueño y ritmos circadianos: los vectores por parche permiten analizar la distribución de actividad a lo largo del día y detectar alteraciones del ciclo sueño-vigilia.
- Predicción de estados de ánimo en estudios ecológicos momentáneos: se alinean las series de actigrafía con autoinformes y se usa el embedding semanal como covariable en modelos longitudinales.
- Segmentación y limpieza de datos de wearables: los parches con minutos faltantes se excluyen de la atención, lo que permite procesar registros reales incompletos sin imputación agresiva.
- Investigación clínica multicohorte: al ser un encoder congelado de 1,98 M de parámetros, se puede aplicar a cohorts nuevas con muy poco coste computacional y comparar representaciones entre estudios.
- Desarrollo de pipelines de salud digital en producción: integrado como embedder en PyTorch, se puede servir con un simple forward pass en CPU para lotes moderados, sin necesidad de GPU dedicada.
- Reproducibilidad académica: la conversión bit a bit a safetensors permite replicar los resultados del paper en entornos PyTorch y verificar la equivalencia numérica con la implementación Keras original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la concordancia numérica entre la implementación PyTorch de RISEUP-Lab y la implementación Keras original de los autores:

| Salida | Diferencia absoluta máxima |
|---|---|
| Cada uno de los 96 números por parche | 5,2e-4 (3,5e-5 del valor máximo) |
| Media de los vectores de parche (embedding publicado) | 3,5e-6 |
| Con la tabla de posiciones float32 de TensorFlow: por parche / media | 1,2e-5 / 8,3e-7 |
| Subconjunto de parches (70 % retenido) frente a la ruta del notebook de preentrenamiento | 5,2e-4 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en float32 para los 1.984.192 parámetros del encoder, más el espacio de activaciones de la secuencia de hasta 1.120 parches, que es el factor dominante; en la práctica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquiera con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo es lo bastante pequeño para ejecutarse en CPU.
- Cabe en GPU consumer: sí, en todas las GPU consumer modernas e incluso en placas integradas para lotes pequeños.
- Opciones de despliegue: el paquete riseup (riseup.models.foundation.pat.PatLargeEmbedder) sobre PyTorch y safetensors; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponible; al tratarse de un encoder de 4 bloques con 1.120 tokens como máximo, el coste por serie es del orden de milisegundos en GPU y de decenas de milisegundos en CPU, aunque no se han publicado medidas oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PAT-L (29k) | 1.984.192 (encoder) | 10.080 minutos (1 semana) | Actigrafía/acelerometría | CC BY 4.0 | Hugging Face (RISEUP-Lab) y GitHub del autor |
| PAT-B (versión base del mismo paper) | no disponible en la información proporcionada | no disponible | Actigrafía/acelerometría | CC BY 4.0 | GitHub del autor |
| Otros modelos fundacionales de wearables | no disponible | no disponible | Series temporales | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Modelo de dominio muy específico: solo acepta una serie de un valor por minuto, una serie a la vez, y no procesa texto, imagen ni audio.
- Requiere estandarización por minuto entre personas con estadísticas ajustadas sobre la población; pasar valores en bruto produce representaciones fuera de distribución.
- La longitud de entrada debe ser múltiplo entero de 9 minutos; en caso contrario hay que rellenar con ceros al final, lo que puede sesgar los últimos parches.
- Entrenado con datos NHANES de EE. UU. (2003-2014) y con dispositivos ActiGraph (cadera) y MIMS (muñeca); puede generalizar mal a otras marcas, colocaciones o poblaciones.
- Riesgo de sesgo demográfico y de medición heredado de la cohorte de preentrenamiento; no se documentan análisis de sesgo en la información disponible.
- No es un modelo generativo de texto, por lo que el riesgo de alucinación en el sentido habitual no aplica; sin embargo, los embeddings pueden no reflejar fielmente condiciones clínicas minoritarias.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero obliga a citar el paper y a indicar cambios; la conversión de RISEUP-Lab debe atribuirse igualmente.
- La model card advierte de que el código y la propia card se redactaron con ayuda de IA generativa (Claude Code), lo que conviene tener en cuenta al auditar la documentación.
- No sustituye la validación clínica: cualquier uso en salud mental requiere evaluación regulatoria y estudio prospectivo independiente.

## Enlaces

- Hugging Face: https://huggingface.co/RISEUP-Lab/pat-large-29k
- Repositorio de RISEUP-Lab: https://github.com/RISEUP-Lab/riseup
- Nota sobre uso de IA en RISEUP: https://github.com/RISEUP-Lab/riseup#use-of-ai
- Paper (IEEE JBHI): https://doi.org/10.1109/JBHI.2026.3694809
- Preprint (arXiv): https://arxiv.org/abs/2411.15240
- Código y pesos originales: https://github.com/njacobsonlab/Pretrained-Actigraphy-Transformer
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
