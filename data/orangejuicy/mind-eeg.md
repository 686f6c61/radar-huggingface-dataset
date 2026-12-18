# OrangeJuicy/mind-eeg

## Resumen

MIND-EEG es un modelo fundacional de electroencefalografía (EEG) desarrollado por el usuario OrangeJuicy y publicado bajo licencia MIT. Se presenta como un encoder transformer preentrenado sobre aproximadamente 800.000 horas de registros EEG procedentes de 353 conjuntos de datos distintos, lo que lo convierte en uno de los modelos de su categoría con mayor volumen de datos de entrenamiento documentado. El modelo resuelve el problema de obtener representaciones generalizables de señales EEG heterogéneas, que varían en montaje de electrodos, frecuencia de muestreo y protocolo de adquisición entre estudios.

La innovación principal es la normalización de la geometría de los electrodos: el encoder representa cada electrodo en un sistema de coordenadas craneal compartido y codifica el instante temporal de cada parche en segundos, en lugar de depender de índices de canal específicos de cada montaje. Esto permite alimentar tanto nombres de electrodo individuales (por ejemplo, C3, Cz, C4) como pares bipolares, facilitando la transferencia entre conjuntos de datos con configuraciones distintas.

El repositorio incluye cuatro variantes (Tiny, Small, Base y Large) con tamaños que van de 384 a 640 dimensiones ocultas y entre 10 y 22 capas. Cada fichero de pesos contiene el encoder completo, la consulta de attention pooling, el decoder y el token de máscara, lo que permite tanto la extracción de características como la reconstrucción enmascarada. El pipeline declarado en Hugging Face es `feature-extraction`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder con attention pooling y decoder; representación de electrodos en coordenadas craneales compartidas y codificación temporal en segundos |
| Parametros totales | No disponible (el repositorio ocupa 1,2 GB en total para las cuatro variantes) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (el ejemplo de la model card usa ventanas de 4 segundos a 200 Hz, es decir, 800 muestras) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors, presumiblemente en float32 o float16) |
| Idiomas soportados | No aplica (modelo de señales, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (un fichero por variante: `mind-tiny.safetensors`, `mind-small.safetensors`, `mind-base.safetensors`, `mind-large.safetensors`) |

Variantes publicadas:

| Variante | Hidden size | Cabezas de atencion | Capas |
|---|---:|---:|---:|
| Tiny | 384 | 6 | 10 |
| Small | 384 | 6 | 22 |
| Base | 512 | 8 | 22 |
| Large | 640 | 10 | 22 |

## Arquitectura y entrenamiento

MIND-EEG es un transformer encoder diseñado para señales EEG. El modelo procesa la señal como una secuencia de parches temporales y proyecta cada electrodo a una representación compartida en un sistema de coordenadas craneal, de modo que el mismo electrodo físico ocupa la misma posición conceptual independientemente del conjunto de datos de origen. La información temporal de cada parche se codifica en segundos, lo que desacopla la representación de la frecuencia de muestreo original. Sobre el encoder se añade un mecanismo de attention pooling con una consulta aprendida y un decoder, junto con un token de máscara, lo que sugiere un objetivo de preentrenamiento de reconstrucción enmascarada (masked reconstruction) propio de los modelos fundacionales de señales.

El preentrenamiento se realizó sobre aproximadamente 800.000 horas de grabaciones EEG agregadas de 353 conjuntos de datos, una escala que supera ampliamente la de la mayoría de modelos EEG publicados. La model card no detalla la composición del dataset, el número exacto de tokens de entrenamiento, ni si se emplearon técnicas de ajuste como RLHF o DPO (poco habituales en modelos de señales). Tampoco se especifica el esquema de enmascaramiento ni la función de pérdida exacta.

La entrada esperada son señales EEG preprocesadas en float32, muestreadas a 200 Hz, con forma `[batch, channels, samples]`, acompañadas de la lista de nombres de canal en el mismo orden. La salida puede ser un vector de características por ventana (`extract_features`, por ejemplo `[1, 512]` para la variante Base) o la secuencia completa de tokens por parche (`[1, 12, 512]` en el ejemplo de la model card para una ventana de 4 segundos).

## Capacidades

- Extracción de características EEG: produce representaciones vectoriales por ventana temporal, útiles como entrada para clasificadores o modelos posteriores.
- Generación de tokens por parche: devuelve la secuencia de representaciones temporales, lo que permite tareas densas como detección de eventos o segmentación.
- Soporte de montajes heterogéneos: acepta nombres de electrodo individuales (C3, Cz, C4) y pares bipolares, gracias a la representación en coordenadas craneales compartidas.
- Codificación temporal en segundos: independiente de la frecuencia de muestreo original tras el preprocesamiento a 200 Hz.
- Reconstrucción enmascarada: la inclusión de un token de máscara y un decoder sugiere capacidad de reconstruir parches ocultos, útil para preentrenamiento o imputación.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes: es un modelo exclusivamente de señales.

## Casos de uso

- Clasificación de estados mentales o cognitivos en investigación: las características extraídas por `extract_features` pueden alimentar un clasificador lineal o una cabeza específica para tareas como detección de carga cognitiva, somnolencia o atención, aprovechando que el encoder ya ha visto 800.000 horas de señal heterogénea.
- Detección de eventos epilépticos: los tokens por parche permiten localizar en el tiempo descargas o crisis, y la normalización por coordenadas craneales facilita aplicar el modelo a registros de distintos hospitales con montajes diferentes.
- Interfaz cerebro-computadora (BCI): el modelo sirve como extractor congelado en pipelines de decodificación de intención motora, reduciendo la necesidad de entrenar redes desde cero con pocos sujetos.
- Análisis de sueño y polisomnografía: clasificación de fases de sueño a partir de ventanas de 4 segundos, con la ventaja de que el modelo acepta canales bipolares habituales en montajes de sueño.
- Investigación clínica multicéntrica: al soportar nombres de canal individuales y bipolares y estar entrenado sobre 353 datasets, es adecuado para armonizar características entre cohortes con protocolos distintos antes de un análisis estadístico.
- Preentrenamiento y ajuste fino en nuevos dominios EEG: el decoder y el token de máscara permiten continuar el preentrenamiento enmascarado sobre datos propios (por ejemplo, registros de un laboratorio concreto) antes de añadir una cabeza de clasificación.
- Monitorización neurofisiológica en entornos de investigación con hardware modesto: las variantes Tiny y Small (384 dimensiones, 10 y 22 capas) permiten inferencia en GPU de consumo para procesar ventanas de 4 segundos a 200 Hz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa a partir del tamaño del repositorio (1,2 GB para las cuatro variantes en safetensors), cada checkpoint individual ocupa previsiblemente entre 100 y 500 MB, por lo que la inferencia cabe holgadamente en GPU de consumo.
- GPU recomendadas: no disponibles en la documentación. Por tamaño, las variantes Tiny y Small son aptas para GPU de consumo (RTX 3060, RTX 4090); Base y Large también deberían caber en cualquier GPU con 8 GB o más de VRAM.
- Cabe en GPU de consumo: sí, previsiblemente en todas las variantes, dado el tamaño reducido de los checkpoints.
- Opciones de despliegue: el código de ejemplo usa PyTorch (`torch.inference_mode()`) y la clase `MIND` del directorio fuente del proyecto, con carga desde safetensors mediante `MIND.from_pretrained`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a modelos de señales.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia cualitativa, MIND-EEG se sitúa en la categoría de modelos fundacionales de EEG (junto a propuestas como LaBraM, EEGPT o BIOT, aunque no se han aportado datos de estos modelos en la información disponible para comparar parámetros, contexto o rendimiento). La comparativa cuantitativa queda por tanto como no disponible.

## Limitaciones y advertencias

- No es un modelo de propósito general: no genera texto ni código, y no debe evaluarse con benchmarks de lenguaje.
- Requiere una cabeza de predicción específica de tarea para clasificación; los checkpoints solo producen características y tokens.
- La entrada debe estar preprocesada en float32 a 200 Hz y con forma `[batch, channels, samples]`; no se documenta el comportamiento con otras frecuencias de muestreo.
- La model card no detalla la composición de los 353 datasets, por lo que se desconocen posibles sesgos de población, patología o montaje en los datos de preentrenamiento.
- No se han publicado resultados de benchmarks, lo que impide verificar empíricamente la calidad de las representaciones frente a alternativas.
- La licencia MIT permite uso comercial sin restricciones, pero al tratarse de un modelo de investigación sobre señales médicas, cualquier aplicación clínica requeriría validación regulatoria adicional ajena al modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (18 de diciembre de 2026), lo que sugiere una publicación reciente sin validación comunitaria todavía.
- No se documentan requisitos de memoria ni latencias, por lo que el dimensionamiento en producción debe medirse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OrangeJuicy/mind-eeg
- Paper: https://arxiv.org/abs/2612.24072
- Página del proyecto: https://mind.eeg.fm/
- Checkpoint Tiny: https://huggingface.co/OrangeJuicy/mind-eeg/resolve/main/mind-tiny.safetensors
- Checkpoint Small: https://huggingface.co/OrangeJuicy/mind-eeg/resolve/main/mind-small.safetensors
- Checkpoint Base: https://huggingface.co/OrangeJuicy/mind-eeg/resolve/main/mind-base.safetensors
- Checkpoint Large: https://huggingface.co/OrangeJuicy/mind-eeg/resolve/main/mind-large.safetensors
- Documentación de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
