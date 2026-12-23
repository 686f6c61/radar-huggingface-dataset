# wearewaiv/phaet

## Resumen

Phaet es un modelo de visión por computador especializado en patología computacional, desarrollado por el equipo de wearewaiv. Se trata de un encoder afinado (finetuned encoder) a partir del modelo base owkin/phikon-v2, orientado a la extracción de características de imágenes histológicas. Su pipeline declarado en Hugging Face es `image-feature-extraction`, lo que lo sitúa como un backbone para tareas downstream de análisis de tejidos, como clasificación de subtipos tumorales, detección de regiones de interés o búsqueda por similitud en bases de datos de imágenes patológicas.

El modelo cuenta con aproximadamente 303 millones de parámetros en pesos completos, un tamaño de repositorio de 1,2 GB y se distribuye en formato safetensors con código personalizado (`custom_code`) y compatibilidad con la librería transformers. Está asociado a la referencia arXiv:2607.22861 y su acceso está restringido (gated), requiriendo la aceptación de condiciones en Hugging Face antes de su descarga.

Su relevancia actual radica en la creciente demanda de modelos fundacionales especializados en dominios médicos, donde los encoders genéricos de visión rinden por debajo de modelos preentrenados específicamente con datos histopatológicos. Phaet se posiciona como una alternativa afinada sobre Phikon-v2 para equipos que necesitan representaciones de alta calidad en flujos de patología digital.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de visión (finetuned encoder, basado en owkin/phikon-v2) |
| Parametros totales | 303.351.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades de texto) |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Phaet es un encoder de visión afinado a partir de owkin/phikon-v2, un modelo fundacional de patología desarrollado por Owkin. La arquitectura subyacente corresponde a un transformer de visión (ViT) adaptado al dominio histopatológico, aunque los detalles específicos de la arquitectura interna, el número de capas, la dimensión de los embeddings o el tamaño de parche no están disponibles en la información proporcionada.

El modelo se ha afinado sobre el checkpoint de Phikon-v2, lo que implica que hereda el preentrenamiento en grandes volúmenes de imágenes de patología y añade un ajuste adicional orientado a la extracción de características. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de afinado, ni si se emplearon técnicas de alineación como RLHF o DPO (poco habituales en encoders de visión). Tampoco se detallan innovaciones técnicas específicas como atención lineal o decodificación especulativa, que no aplican a este tipo de modelo.

## Capacidades

- Extracción de características (embeddings) de imágenes histopatológicas para tareas downstream.
- Generación de representaciones vectoriales aptas para clasificación, clustering y búsqueda por similitud.
- Procesamiento de imágenes de patología digital (whole-slide images por parches).
- Integración con la librería transformers mediante código personalizado (`custom_code`).
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo, al ser un encoder de visión puro.
- No se ha documentado soporte de visión general fuera del dominio patológico.

## Casos de uso

- Clasificación de subtipos tumorales: el modelo genera embeddings de parches histológicos que alimentan un clasificador ligero entrenado con datos etiquetados, permitiendo distinguir subtipos de cáncer con menos datos anotados que entrenando desde cero.
- Búsqueda por similitud en archivos de patología: los embeddings permiten construir índices vectoriales para recuperar imágenes morfológicamente similares en bases de datos hospitalarias, facilitando la revisión de casos análogos.
- Detección de regiones de interés en whole-slide images: al procesar parches, el encoder ayuda a identificar áreas con alta densidad celular o anomalías morfológicas para priorizar la revisión del patólogo.
- Control de calidad de preparaciones histológicas: los embeddings pueden detectar parches con artefactos, tejido necrótico o mala tinción, automatizando el filtrado previo al análisis.
- Análisis de biomarcadores morfológicos: el modelo sirve como extractor de características para modelos que predicen la expresión de biomarcadores (por ejemplo, receptores hormonales) a partir de la morfología tisular.
- Investigación traslacional y descubrimiento de patrones: los embeddings permiten agrupar cohortes de pacientes por similitud morfológica, apoyando estudios de asociación entre fenotipo histológico y desenlaces clínicos.
- Integración en pipelines de patología digital: al ser compatible con transformers y endpoints, puede desplegarse como servicio de extracción de características dentro de infraestructuras de análisis de imágenes médicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 303 millones de parámetros en precisión FP32 se requieren aproximadamente 1,2 GB solo para pesos, más memoria para activaciones; en FP16/BF16 el peso ronda los 600 MB, y en cuantizaciones de 8 bits podría situarse en torno a 300 MB. No se dispone de datos oficiales de cuantización.
- GPU recomendadas: el modelo cabe con holgura en GPUs de consumo como RTX 3090, RTX 4090 o RTX 4080 para inferencia por lotes moderados; para procesamiento masivo de whole-slide images se recomiendan A100, H100 o L40S.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en FP16, siempre que el tamaño de lote se ajuste.
- Opciones de despliegue: transformers (con `trust_remote_code=True` por el `custom_code`), endpoints de Hugging Face; no se ha documentado soporte en vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wearewaiv/phaet | 303 M | no aplica (visión) | no disponible | other (gated) | Hugging Face, acceso restringido |
| owkin/phikon-v2 | no disponible | no aplica (visión) | no disponible | no disponible | Hugging Face (modelo base) |
| Modelos fundacionales de patología comparables | no disponible | no aplica (visión) | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base declarado (owkin/phikon-v2), del que Phaet es un afinado. No se dispone de datos suficientes para comparar con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al tratarse de un modelo médico, es esperable que herede sesgos de los datasets histopatológicos de origen (variabilidad entre laboratorios, tinciones y poblaciones), pero no se documentan.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero los embeddings pueden producir representaciones poco fiables en dominios fuera de la patología para los que fue entrenado.
- Limitaciones de contexto o idioma: al ser un encoder de visión, no tiene contexto textual ni capacidades multilingües; su dominio se restringe a imágenes histopatológicas.
- Restricciones de licencia: la licencia es "other" y el acceso está restringido (gated), requiriendo aceptar condiciones en Hugging Face; es imprescindible revisar los términos antes de cualquier uso comercial o clínico.
- Caveats para producción: el modelo requiere `trust_remote_code=True` por el uso de código personalizado, lo que implica auditar el código antes de desplegarlo; no se han publicado benchmarks que permitan validar su rendimiento clínico; su uso en entornos sanitarios exige validación regulatoria adicional.
- El número de descargas (104) y likes (2) es bajo, lo que sugiere una adopción limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/wearewaiv/phaet
- Modelo base: https://huggingface.co/owkin/phikon-v2
- Referencia arXiv: 2607.22861 (enlace directo no proporcionado en la información disponible)
