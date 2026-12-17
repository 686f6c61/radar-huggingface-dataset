# radiant-bittensor/rad-testnet-cxr-001-5FRUjvY1AxpK6YxYxTLHjHcEwwYfb4Ah29LFQ7vGbLqFmJLo-s30-8f9de4

## Resumen

RADiant testnet cxr 001 es un modelo de clasificación de radiografías de tórax basado en DenseNet-121, publicado por radiant-bittensor. No es un modelo de lenguaje: es una red convolucional de visión artificial entrenada para detectar 18 hallazgos patológicos en imágenes de rayos X de pecho. El repositorio contiene una conversión a safetensors de los pesos originales de torchxrayvision (`densenet121-res224-all`), realizada para que la carga del modelo no ejecute código arbitrario (pickle).

El modelo conserva exactamente el comportamiento del loader original de torchxrayvision: no se ha reentrenado ni modificado. El `config.json` incluido documenta las 18 etiquetas de salida en orden, los umbrales de operación que aplica torchxrayvision y el hash sha256 del fichero fuente. Los pesos originales provienen de Cohen et al. (TorchXRayVision, Apache-2.0) y fueron entrenados con datasets públicos como NIH, CheXpert, MIMIC-CXR y PadChest.

Con 7.049.682 parámetros, es un modelo ligero pensado para inferencia rápida en entornos clínicos o de investigación, y su relevancia radica en ofrecer una versión segura (sin pickle) de un modelo de referencia ampliamente usado en clasificación de radiografías de tórax.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (red convolucional) |
| Parametros totales | 7.049.682 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DenseNet-121 es una red convolucional profunda con conexiones densas entre capas, diseñada originalmente para clasificación de imágenes. En este caso, el modelo se corresponde con la variante `densenet121-res224-all` de torchxrayvision, que produce 18 salidas correspondientes a hallazgos radiológicos en radiografías de tórax. El modelo original fue entrenado por Cohen et al. sobre datasets públicos de radiología (NIH, CheXpert, MIMIC-CXR, PadChest y otros), algunos con licencias restringidas a uso de investigación.

La única intervención realizada por radiant-bittensor es la conversión del módulo pickle de torchxrayvision a safetensors, con el objetivo de eliminar el riesgo de ejecución de código al cargar el modelo. No hubo reentrenamiento ni ajuste fino: según la model card, las salidas coinciden exactamente con las del loader original. El `config.json` almacena las 18 etiquetas en orden, los umbrales de operación y el sha256 del fichero fuente.

## Capacidades

- Clasificación de radiografías de tórax en 18 hallazgos patológicos (salidas multiclase/multietiqueta según el formato de torchxrayvision).
- Inferencia sobre imágenes de rayos X de pecho (entrada de imagen, no texto).
- Carga segura mediante safetensors, sin ejecución de pickle.
- Integración directa con la librería torchxrayvision.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo thinking, visión general fuera del dominio radiológico, ni audio.

## Casos de uso

- Triaje automatizado en radiología: el modelo puede puntuar radiografías de tórax para priorizar estudios con hallazgos anómalos, aprovechando sus 18 salidas y los umbrales de operación incluidos en `config.json`.
- Investigación en clasificación torácica: sirve como baseline reproducible para comparar métodos de clasificación de rayos X, gracias a que las salidas coinciden con el loader oficial de torchxrayvision.
- Pipelines de análisis retrospectivo: procesar grandes cohortes de imágenes públicas (NIH, CheXpert, etc.) para estudiar prevalencia de hallazgos, con carga segura vía safetensors.
- Despliegue en entornos con requisitos de seguridad: la conversión a safetensors evita el riesgo de ejecución de código de los ficheros pickle, lo que facilita su uso en infraestructuras clínicas o de investigación con controles estrictos.
- Herramienta de segunda lectura: generar puntuaciones auxiliares para que un radiólogo revise casos con mayor probabilidad de patología, usando los umbrales de operación como referencia.
- Integración en aplicaciones de visión médica: al ser una DenseNet-121 de ~7 M de parámetros, puede ejecutarse en GPU de consumo o incluso CPU para prototipos y demos.
- Validación de conversiones: usar el modelo como referencia para verificar que una pipeline de conversión de pesos preserva exactamente las salidas del original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de una DenseNet-121 de ~7 M de parámetros, el modelo es muy ligero; la VRAM necesaria es de unos pocos cientos de MB para pesos e inferencia por lotes pequeños (estimación orientativa, no confirmada en la información disponible).
- GPU recomendadas: cualquier GPU moderna es suficiente; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer (por ejemplo, RTX 3060 o superiores) e incluso en CPU para inferencia individual.
- Opciones de despliegue: carga mediante la librería torchxrayvision y safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RADiant testnet cxr 001 (este) | 7.049.682 | no aplica (visión) | no disponible | Apache-2.0 | Hugging Face (repo radiant-bittensor) |
| torchxrayvision/densenet121-res224-all | ~7 M (DenseNet-121) | no aplica (visión) | no disponible en la información | Apache-2.0 (pesos originales) | Hugging Face (torchxrayvision) |
| Otras DenseNet-121 de clasificación torácica | no disponible | no aplica | no disponible | variable | no disponible |

La comparativa principal es con el modelo original `torchxrayvision/densenet121-res224-all`: este repositorio es una conversión a safetensors de esos mismos pesos, sin reentrenamiento, por lo que el rendimiento es idéntico al del original. No se dispone de datos de benchmarks para comparar con otras alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: los pesos originales se entrenaron con datasets públicos (NIH, CheXpert, MIMIC-CXR, PadChest y otros), algunos con licencia solo para investigación; pueden existir sesgos de población y de adquisición propios de esos conjuntos.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación de hallazgos; no es un dispositivo médico validado.
- Limitaciones de contexto o idioma: no aplica (modelo de visión sin capacidades lingüísticas); limitado al dominio de radiografías de tórax.
- Restricciones de licencia: el repositorio es Apache-2.0, pero los datasets de entrenamiento originales incluyen algunos de solo investigación, lo que puede condicionar el uso comercial de los pesos derivados.
- Caveats para producción: no se ha validado clínicamente; las salidas deben interpretarse con los umbrales de operación de `config.json`; no se especifican requisitos de preprocesado más allá de los de torchxrayvision; el repositorio tiene 0 descargas y 0 likes, lo que sugiere que es un artefacto de testnet sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/radiant-bittensor/rad-testnet-cxr-001-5FRUjvY1AxpK6YxYxTLHjHcEwwYfb4Ah29LFQ7vGbLqFmJLo-s30-8f9de4
- Modelo original: https://huggingface.co/torchxrayvision/densenet121-res224-all
- Repositorio torchxrayvision (referencia en la model card): no disponible como enlace directo en la información proporcionada.
