# RISEUP-Lab/pat-small-29k

## Resumen

PAT-S (29k) son los pesos del codificador del Pretrained Actigraphy Transformer en su variante pequeña, un modelo fundacional para datos de movimiento de wearables orientado a investigación en salud mental. Lo desarrollaron Franklin Y. Ruan, Aiwei Zhang, Jenny Y. Oh, SouYoung Jin y Nicholas C. Jacobson, y esta versión concreta la publica el proyecto RISE UP como conversión a PyTorch safetensors de los pesos originales en Keras, sin reentrenar, podar ni cuantizar.

El modelo resuelve un problema específico: convertir series temporales de actigrafía y acelerometría (un valor por minuto de movimiento) en representaciones vectoriales reutilizables para tareas posteriores de clasificación o análisis. Su arquitectura es un transformer pequeño de 274.720 parámetros que proyecta parches de 18 minutos a vectores de 96 dimensiones, con una única capa transformer y seis cabezas de atención.

Es relevante porque ofrece una alternativa ligera y ejecutable en PyTorch a un modelo originalmente distribuido en TensorFlow/Keras, con verificación numérica de equivalencia frente al original. Su tamaño reducido y su ventana de hasta una semana de datos lo hacen adecuado para pipelines de investigación con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (encoder) con proyección lineal de parches de 18 minutos, posiciones seno-coseno, 1 bloque post-norm, 6 cabezas de atención de 96 dimensiones, feed-forward ReLU de 256 |
| Parámetros totales | 274.720 (solo el codificador) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 10.080 minutos (una semana, 560 parches de 18 minutos); la longitud debe ser múltiplo entero de 18 |
| Tipos de cuantización | No disponible (pesos distribuidos en float32) |
| Idiomas soportados | No aplica (modelo de series temporales, no de texto) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (convertido desde H5 de Keras) |

## Arquitectura y entrenamiento

El codificador recibe una serie de un valor por minuto, la divide en parches de 18 minutos y proyecta cada parche linealmente a 96 números. A esa representación se le suma una tabla fija de posiciones seno-coseno (los primeros 48 números son senos y los últimos 48 cosenos), tras lo cual pasa por un único bloque transformer post-norm con seis cabezas de atención de 96 dimensiones cada una, una capa feed-forward ReLU de 256 unidades y layer norms con epsilon 1e-6. La salida es un vector de 96 números por parche; el embedding publicado es su media (global average pooling), sin token de clase.

El preentrenamiento siguió un esquema de autoencoder enmascarado: se ocultó el 90 % de los parches de cada semana y se reconstruyeron, con error cuadrático medio sobre todos los minutos. Los datos de preentrenamiento son actigrafía de NHANES de los ciclos 2003-2004, 2005-2006, 2011-2012 y 2013-2014, con N=29.307 participantes (de ahí el sufijo 29k). Las entradas eran recuentos de actividad ActiGraph (cadera) y unidades MIMS (muñeca), estandarizadas por minuto con un z-score ajustado sobre una matriz personas x minutos. La conversión a PyTorch conserva los valores float32 bit a bit; solo cambian los nombres de tensores y se transponen los kernels de las capas densas al formato (out, in) de PyTorch.

## Capacidades

- Extracción de características (feature extraction) de series temporales de actigrafía y acelerometría, un valor por minuto.
- Generación de embeddings de 96 dimensiones por parche de 18 minutos, agregables mediante media para obtener un vector por serie.
- Procesamiento de series de hasta una semana completa (10.080 minutos, 560 parches).
- Manejo de minutos ausentes: los parches con algún minuto faltante se excluyen de la atención y de la media.
- Uso como embedder congelado para alimentar clasificadores posteriores en tareas de salud mental y actividad física.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación en salud mental: usar los embeddings semanales como entrada de modelos de clasificación de depresión, ansiedad o trastornos del sueño a partir de datos de wearables, aprovechando que el modelo ya captura patrones de actividad a escala semanal.
- Análisis de actividad física en cohortes: extraer representaciones de series de acelerometría de estudios poblacionales (por ejemplo, NHANES) para agrupar perfiles de movimiento sin entrenar un modelo desde cero.
- Pipelines de investigación con recursos limitados: al tener 274.720 parámetros, el modelo se ejecuta en CPU y en GPU de consumo, lo que facilita su integración en entornos académicos sin infraestructura dedicada.
- Extracción de características en producción ligera: servir embeddings de series de wearables en un servicio Python con PyTorch, con latencia baja gracias al tamaño reducido del codificador.
- Preprocesamiento para modelos supervisados: congelar el codificador y entrenar solo una cabeza de clasificación sobre los embeddings, reduciendo el coste de anotación y de cómputo.
- Reproducibilidad de resultados: al conservar los pesos originales bit a bit y verificar la equivalencia numérica con TensorFlow, permite replicar experimentos del paper en un stack PyTorch.
- Análisis de adherencia y patrones circadianos: representar semanas completas de datos de muñeca o cadera para estudiar regularidad del sueño y ritmos de actividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta la equivalencia numérica entre la conversión a PyTorch y el original en TensorFlow 2.15.1 (Keras 2.15.0):

| Salida | Diferencia absoluta máxima |
|---|---|
| Cada uno de los 96 números por parche | 5,5e-4 (3,0e-5 del valor máximo) |
| Media de los vectores de parche (embedding publicado) | 2,4e-6 |
| Con la tabla de posiciones float32 de TensorFlow: por parche / media | 1,0e-5 / 7,2e-7 |
| Subconjunto de parches (70 % retenido) frente a la ruta del cuaderno de preentrenamiento | 5,5e-4 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32, dado que el modelo tiene 274.720 parámetros (aproximadamente 1,1 MB de pesos).
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; el modelo cabe holgadamente en tarjetas de consumo como RTX 3060, RTX 4060 o superiores, e incluso en iGPU.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna e incluso en CPU sin problemas.
- Opciones de despliegue: PyTorch nativo con safetensors; el proyecto RISE UP proporciona `riseup.models.foundation.pat.PatSmallEmbedder`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia muy baja en CPU y GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia cualitativa, el propio ecosistema PAT incluye variantes de mayor tamaño (el paper describe una versión base además de la small), pero no se detallan sus parámetros ni resultados en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PAT-S (29k) | 274.720 | Hasta 10.080 minutos | CC BY 4.0 | Hugging Face y GitHub |
| Otras variantes PAT | No disponible | No disponible | CC BY 4.0 | GitHub del autor |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- Requiere entrada preprocesada: un valor por minuto estandarizado con z-score ajustado sobre personas; el modelo no reescala la entrada por sí mismo y los valores en bruto no son lo que se usó en entrenamiento.
- La longitud de la serie debe ser múltiplo entero de 18 minutos; en caso contrario, el autor original rellena con ceros al final.
- Los parches con minutos faltantes se excluyen de la atención y de la media, lo que puede sesgar el embedding si hay muchos huecos.
- Entrenado con actigrafía de NHANES (población estadounidense, recuentos ActiGraph y MIMS); puede no generalizar bien a otros dispositivos, escalas de medida o poblaciones.
- Riesgo de alucinación no aplica en el sentido habitual, pero los embeddings pueden reflejar sesgos de la cohorte de preentrenamiento.
- Licencia CC BY 4.0: permite uso comercial con atribución; es obligatorio citar el paper de los autores y, al ser una conversión, indicar los cambios realizados.
- Esta conversión no fue entrenada, afinada, podada ni cuantizada por RISE UP; la responsabilidad sobre el comportamiento del modelo recae en los pesos originales.
- La model card y el código de conversión se escribieron con ayuda de IA generativa (Claude Code), según declara el proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/RISEUP-Lab/pat-small-29k
- Repositorio de RISE UP: https://github.com/RISEUP-Lab/riseup
- Nota sobre uso de IA en RISE UP: https://github.com/RISEUP-Lab/riseup#use-of-ai
- Paper (IEEE JBHI): https://doi.org/10.1109/JBHI.2026.3694809
- Preprint (arXiv): https://arxiv.org/abs/2411.15240
- Código y pesos originales: https://github.com/njacobsonlab/Pretrained-Actigraphy-Transformer
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
