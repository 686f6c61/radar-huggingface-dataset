# radiant-bittensor/rad-testnet-cxr-01-5FRUjvY1AxpK6YxYxTLHjHcEwwYfb4Ah29LFQ7vGbLqFmJLo-s1-bbe80b

## Resumen

RADiant testnet cxr-01 es un modelo de clasificación de radiografías de tórax basado en DenseNet-121, publicado por el proyecto radiant-bittensor dentro de su infraestructura de testnet. No se trata de un modelo de lenguaje, sino de una red convolucional para imagen médica: recibe una radiografía de tórax y devuelve probabilidades sobre 18 hallazgos patológicos (entre ellos neumonía, derrame pleural, cardiomegalia o neumotórax). Con 7.049.682 parámetros, es un modelo compacto pensado para inferencia rápida y despliegue ligero.

El modelo es una conversión de los pesos de `torchxrayvision/densenet121-res224-all` al formato safetensors, sin reentrenamiento. El objetivo declarado es eliminar la necesidad de deserializar módulos pickle de PyTorch, de modo que la carga de pesos no pueda ejecutar código arbitrario. Los resultados de inferencia son idénticos a los del cargador original de TorchXRayVision, según indica la model card.

Su relevancia es doble: por un lado, sirve como referencia reproducible de un modelo clínico ampliamente usado en investigación; por otro, forma parte del mecanismo de minería de la red Bittensor, donde los pesos se distribuyen como artefactos verificables. La licencia es Apache-2.0, aunque los datos de entrenamiento originales incluyen conjuntos restringidos a uso de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (CNN con conexiones densas) |
| Parametros totales | 7.049.682 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp32) |
| Idiomas soportados | no aplica |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Entrada | radiografia de torax (imagen 2D) |
| Salidas | 18 etiquetas de patologia con umbrales de operacion |
| Libreria | torchxrayvision |
| Tamano del repo | 0.0 GB |

## Arquitectura y entrenamiento

La arquitectura es DenseNet-121, una red convolucional en la que cada bloque conecta cada capa con todas las anteriores mediante concatenación de mapas de características. Esta estructura reduce el número de parámetros respecto a alternativas de profundidad similar y favorece la reutilización de características, algo útil en imágenes médicas donde los patrones relevantes aparecen a varias escalas. El modelo produce 18 salidas independientes, una por hallazgo, con umbrales de decisión predefinidos que se incluyen en el `config.json`.

Los pesos no fueron reentrenados en esta publicación: son una conversión directa de `densenet121-res224-all` en el commit `588eadcc6a744da71f8dce768bc974ec629443f5`. El entrenamiento original (Cohen et al., TorchXRayVision) se realizó sobre conjuntos públicos como NIH ChestX-ray14, CheXpert, MIMIC-CXR y PadChest, entre otros. No se detalla en la información disponible el número de imágenes, la composición exacta del dataset ni si hubo ajuste fino diferencial por conjunto. La conversión a safetensors es la innovación práctica: elimina la carga de pickle y permite verificar la integridad mediante el sha256 del fichero origen, registrado en la configuración.

## Capacidades

- Clasificación multi-etiqueta de radiografías de tórax en 18 hallazgos patológicos.
- Detección de patrones como neumonía, derrame pleural, cardiomegalia, neumotórax, consolidación, atelectasia o edema, según las etiquetas de TorchXRayVision.
- Salida con umbrales de operación calibrados incluidos en la configuración, lo que facilita la conversión directa de probabilidades a decisiones binarias.
- Carga segura de pesos sin ejecución de código, gracias al formato safetensors.
- Compatibilidad con el ecosistema torchxrayvision, incluyendo sus utilidades de preprocesado y normalización.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni procesamiento de lenguaje natural.
- No dispone de modo thinking, visión general, audio ni otras modalidades fuera de la radiografía de tórax.

## Casos de uso

- Triaje asistido en radiología: el modelo puede priorizar estudios con alta probabilidad de hallazgos críticos (neumotórax, derrame) antes de la lectura del radiólogo, usando los umbrales incluidos en la configuración para fijar el punto de operación.
- Segunda lectura automatizada: integrado como capa de verificación sobre informes ya emitidos, permite marcar discrepancias entre la etiqueta del modelo y el diagnóstico previo para revisión.
- Investigación en imagen médica: sirve como baseline reproducible y seguro de cargar para comparar nuevas arquitecturas o estrategias de aumento de datos sobre los mismos 18 hallazgos.
- Docencia y simulación: permite generar etiquetas de referencia sobre conjuntos docentes de radiografías y discutir falsos positivos y negativos con los umbrales calibrados.
- Preprocesado de datasets: etiquetado automático de grandes volúmenes de radiografías para construir subconjuntos filtrados por patología antes de un análisis más profundo.
- Minería en la red Bittensor: los pesos funcionan como referencia verificable dentro del testnet de radiant-bittensor, donde los nodos pueden comprobar que la inferencia coincide con la del modelo original.
- Despliegue en entornos con recursos limitados: con unos 7 millones de parámetros, cabe en CPU y en GPUs de gama baja, lo que permite ejecutarlo en equipos de consulta o dispositivos periféricos sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los pesos (unos 28 MB) más el espacio de activaciones, que depende del tamaño de imagen de entrada.
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes se recomiendan A100, H100 o L40S; para inferencia individual basta una RTX 4090, RTX 3090 o incluso GPUs de gama de entrada.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1-2 GB de VRAM; también funciona en CPU.
- Opciones de despliegue: carga directa con torchxrayvision y safetensors; exportación a ONNX o TorchScript para servir con ONNX Runtime o Triton; no aplica vLLM, llama.cpp ni Ollama por no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, cabe esperar latencias de milisegundos por imagen en GPU y decenas de milisegundos en CPU, aunque no se aportan medidas oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Salidas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RADiant cxr-01 (este modelo) | 7,05 M | Radiografia de torax | 18 etiquetas | Apache-2.0 | Hugging Face (radiant-bittensor) |
| torchxrayvision densenet121-res224-all | 7,05 M | Radiografia de torax | 18 etiquetas | Apache-2.0 | Hugging Face (torchxrayvision) |
| torchxrayvision densenet121-res224-nih | no disponible | Radiografia de torax | 14 etiquetas | Apache-2.0 | Hugging Face (torchxrayvision) |
| torchxrayvision resnet50-res512-all | no disponible | Radiografia de torax | 18 etiquetas | Apache-2.0 | Hugging Face (torchxrayvision) |

La comparación con los modelos de torchxrayvision es directa porque este modelo deriva de uno de ellos: misma arquitectura, mismos pesos y mismas salidas que `densenet121-res224-all`, con la única diferencia del formato de serialización. Frente a las variantes especializadas por dataset (por ejemplo, la entrenada solo con NIH), la versión `all` cubre más patologías a costa de un comportamiento potencialmente menos afinado en cada conjunto concreto. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico: no ha pasado validación regulatoria ni está destinado a diagnóstico clínico sin supervisión profesional.
- Los datos de entrenamiento originales incluyen conjuntos con licencia solo para investigación (MIMIC-CXR, CheXpert), lo que puede condicionar el uso comercial aunque la licencia del artefacto sea Apache-2.0.
- Riesgo de sesgo por composición de los datasets: la distribución de patologías, equipos y poblaciones de los conjuntos de origen puede no representar otros entornos clínicos.
- Riesgo de falsos positivos y negativos en hallazgos poco frecuentes o con baja prevalencia en el conjunto de entrenamiento.
- Los umbrales de operación incluidos en la configuración provienen de torchxrayvision y pueden no ser óptimos para una población o un equipo de rayos X distinto.
- El modelo solo acepta radiografías de tórax en las condiciones de preprocesado esperadas por torchxrayvision; otras modalidades o formatos darán resultados sin sentido.
- No procesa texto ni lenguaje natural, por lo que no puede integrarse en flujos conversacionales sin un componente adicional.
- La model card no documenta métricas de calibración, subgrupos demográficos ni análisis de equidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto de testnet sin validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/radiant-bittensor/rad-testnet-cxr-01-5FRUjvY1AxpK6YxYxTLHjHcEwwYfb4Ah29LFQ7vGbLqFmJLo-s1-bbe80b
- Modelo de origen: https://huggingface.co/torchxrayvision/densenet121-res224-all
- Repositorio TorchXRayVision: https://github.com/mlmed/torchxrayvision
- Publicación de TorchXRayVision (Cohen et al.): https://arxiv.org/abs/2111.00595
- Proyecto Bittensor: https://bittensor.com
- Perfil del autor en Hugging Face: https://huggingface.co/radiant-bittensor
