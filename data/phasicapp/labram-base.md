# phasicapp/labram-base

## Resumen

LaBraM-base es un codificador fundacional (*foundation encoder*) para señales EEG, empaquetado por phasicapp en formato ONNX dentro del ecosistema Phasic. El modelo original procede de LaBraM (Jiang et al., ICLR 2024), una arquitectura transformer entrenada sobre grandes volúmenes de electroencefalografía para producir representaciones (embeddings) generalistas reutilizables en múltiples tareas de biosignal. Esta versión concreta es un *bundle* de inferencia orientado a su uso directo dentro de la aplicación Phasic, no una reproducción independiente del entrenamiento.

El modelo opera sobre señales muestreadas a 200 Hz y emplea un vocabulario de canales basado en los sistemas internacionales 10-20 y 10-10, lo que le permite aceptar montajes de electrodos heterogéneos sin reentrenamiento. Su relevancia actual radica en la creciente demanda de codificadores fundacionales que reduzcan el coste de poner en producción pipelines de análisis EEG (sueño, BCI, monitorización clínica) sin entrenar desde cero para cada tarea.

El repositorio tiene un tamaño de 0.0 GB y cero descargas en el momento de la consulta, lo que sugiere un artefacto recién publicado o de distribución interna. La información pública disponible es escasa: no se detallan parámetros, contexto ni datos de entrenamiento más allá de lo indicado en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (codificador fundacional EEG, LaBraM) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | no aplica (modelo de señales, no de texto) |
| Licencia | MIT / BSD-3-Clause (campo `license: other` con `license_name: mit-bsd-3-clause`) |
| Formato de pesos | ONNX |
| Frecuencia de muestreo | 200 Hz |
| Vocabulario de canales | 10-20 / 10-10 |
| Tamaño del repositorio | 0.0 GB |

## Arquitectura y entrenamiento

LaBraM es un codificador transformer diseñado específicamente para EEG. El modelo original (Jiang et al., ICLR 2024) se entrena de forma autosupervisada sobre corpus amplios de EEG, aprendiendo representaciones transferibles que después se afinan para tareas concretas como clasificación de sueño, detección de anomalías o decodificación motora. El vocabulario de canales 10-20/10-10 es una innovación clave: permite tokenizar señales de distintos montajes y dispositivos dentro de un mismo espacio de representación.

Esta ficha corresponde al *bundle* de phasicapp, que empaqueta el codificador en ONNX para inferencia dentro de la aplicación Phasic. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de ajuste fino o preferencias. Tampoco se detallan innovaciones adicionales más allá de las propias del trabajo original.

## Capacidades

- Extracción de embeddings de señales EEG a 200 Hz para tareas downstream.
- Aceptación de montajes con canales de los sistemas 10-20 y 10-10.
- Codificación de ventanas de señal en representaciones vectoriales reutilizables.
- Inferencia en formato ONNX, apta para despliegue multiplataforma.
- Integración directa en la aplicación Phasic mediante el catálogo de modelos.
- No es un modelo generativo de texto: no soporta tool calling, agentes ni razonamiento multi-step.
- No dispone de capacidades multilingües, de visión ni de audio.

## Casos de uso

- Clasificación de etapas de sueño: usar los embeddings del codificador como entrada a un clasificador ligero entrenado sobre registros propios, aprovechando la representación generalista para reducir el volumen de datos etiquetados necesario.
- Detección de anomalías epilépticas: extraer embeddings de ventanas EEG y entrenar un detector binario de eventos, reutilizando el codificador como extractor de características congelado.
- Interfaces cerebro-computador (BCI): alimentar un decodificador de intención motora con las representaciones del modelo para tareas de imaginación de movimiento.
- Monitorización clínica continua: integrar el codificador ONNX en un pipeline de adquisición para generar embeddings en tiempo casi real y disparar alertas sobre desviaciones.
- Investigación en neurociencia: comparar representaciones entre sujetos y condiciones experimentales usando un espacio de embeddings común, lo que facilita análisis de similitud entre registros.
- Prototipado rápido dentro de Phasic: instalar el modelo desde el catálogo y validar pipelines de biosignal sin escribir código de carga de pesos.
- Preentrenamiento de clasificadores con pocos datos: usar el codificador como base y afinar solo una cabeza de clasificación cuando el etiquetado sea escaso o costoso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repositorio es 0.0 GB, lo que sugiere un artefacto muy ligero, pero no se confirma).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por el formato ONNX y el tamaño aparente, es plausible su ejecución en CPU, pero no hay datos oficiales.
- Opciones de despliegue: ONNX Runtime; integración nativa en la aplicación Phasic.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| LaBraM-base (phasicapp) | Codificador EEG | EEG 200 Hz, canales 10-20/10-10 | MIT / BSD-3-Clause | ONNX | Hugging Face (phasicapp) |
| LaBraM original (Jiang et al.) | Codificador EEG | EEG, canales 10-20/10-10 | MIT | PyTorch | Repositorio original |
| Braindecode (implementación) | Librería / implementación | EEG | BSD-3-Clause | PyTorch | GitHub |

La comparación se limita a las variantes del propio LaBraM y a su implementación en Braindecode, ya que no se dispone de información sobre otros codificadores EEG fundacionales en el material proporcionado.

## Limitaciones y advertencias

- Información pública muy escasa: no se detallan parámetros, contexto ni datos de entrenamiento, lo que dificulta evaluar su calidad.
- Cero descargas y publicación reciente: no hay evidencia de uso en producción ni validación comunitaria.
- El campo de licencia es `other` con nombre `mit-bsd-3-clause`; conviene revisar el archivo LICENSE antes de uso comercial, ya que la combinación de dos licencias puede implicar condiciones adicionales de atribución.
- Modelo específico de EEG: no sirve para texto, visión ni audio; cualquier uso fuera de biosignal no es aplicable.
- Riesgo de sesgo hacia los montajes y poblaciones presentes en el corpus de entrenamiento original, no documentado en esta ficha.
- La inferencia en ONNX puede degradar ligeramente la precisión respecto a los pesos originales en PyTorch; no se han publicado comparativas.
- No hay garantías de soporte ni mantenimiento por parte de phasicapp.

## Enlaces

- Hugging Face: https://huggingface.co/phasicapp/labram-base
- LaBraM (paper, ICLR 2024): https://arxiv.org/abs/2305.10351
- Repositorio LaBraM: https://github.com/935963004/LaBraM
- Braindecode: https://github.com/braindecode/braindecode
- Phasic: https://github.com/syien/Phasic
- Licencia BSD-3-Clause: https://opensource.org/license/bsd-3-clause
