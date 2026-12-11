# RunningHubAI/rh-krea2-turbo-int8-convrot-unet

## Resumen

rh-krea2-turbo-int8-convrot-unet es un checkpoint de pesos de tipo UNet para edición de imágenes, publicado por RunningHubAI en Hugging Face. No se trata de un modelo de lenguaje, sino de un componente de difusión que se carga en ComfyUI o en la plataforma RunningHub para tareas de image-text-to-image y edición de imágenes. El repositorio contiene un único archivo de pesos de 12.540 MiB (aproximadamente 13,2 GB) en formato safetensors, cuantizado a int8 con una variante que el autor denomina "convrot".

El modelo se presenta como un fine-tune de "krea2", un modelo base del que no se ofrece información técnica adicional en la model card. La publicación está orientada a la plataforma comercial RunningHub, que actúa como canal de distribución, entrenamiento y ejecución: el autor indica que los pesos se pueden cargar en RunningHub y enlaza a su API y a su interfaz de entrenamiento. No hay documentación sobre arquitectura interna, datos de entrenamiento ni proceso de ajuste.

La relevancia de esta ficha es limitada desde el punto de vista de la evaluación técnica: el repositorio no incluye benchmarks, no especifica licencia concreta, no declara idiomas soportados y no proporciona información sobre el pipeline de cuantización más allá del nombre del archivo. Cualquier evaluación rigurosa requiere consultar el proyecto original en RunningHub, que no forma parte de la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | UNet de difusión (image edit); detalles internos no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantización | int8 (según nombre del modelo y del archivo); "convrot" no documentado |
| Idiomas soportados | no disponible |
| Licencia | no disponible; la model card remite a la licencia del proyecto original o upstream |
| Formato de pesos | safetensors (`seeKrea2_genesisInt8Convrot.safetensors`, 12.540 MiB) |

## Arquitectura y entrenamiento

La información disponible indica únicamente que se trata de un UNet para edición de imágenes, afinado a partir de un modelo denominado "krea2". No se especifica si la arquitectura subyacente es un UNet clásico de difusión latente, un transformer de difusión (DiT) o un híbrido, ni se detallan el número de bloques, las dimensiones de los canales o el tipo de codificador de texto asociado. El sufijo "int8-convrot" sugiere una cuantización a 8 bits con alguna transformación de rotación aplicada a las convoluciones, pero el autor no publica la receta de cuantización, el error de reconstrucción ni las capas afectadas.

Tampoco hay datos sobre el entrenamiento: no se indica el número de imágenes, la composición del dataset, el uso de RLHF/DPO (no aplicable en difusión en sentido estricto) ni técnicas de destilación o turbo (el nombre incluye "turbo", lo que habitualmente implica pocos pasos de muestreo, pero no se confirma). No se documenta si el fine-tune se realizó sobre el modelo completo o mediante LoRA fusionado, ni qué hiperparámetros se emplearon.

## Capacidades

- Generación y edición de imágenes a partir de texto (pipeline declarado: image-text-to-image).
- Integración con ComfyUI como nodo de carga de UNet.
- Ejecución en la plataforma RunningHub, incluyendo su API.
- Cuantización int8 orientada a reducir el uso de memoria frente a pesos en fp16.
- No se documentan capacidades de vídeo, audio, tool calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües ni de comprensión de texto más allá del prompt de imagen.

## Casos de uso

- Edición de imágenes en flujos ComfyUI: el checkpoint se carga como UNet en un grafo de difusión para modificar imágenes existentes a partir de instrucciones textuales, aprovechando la cuantización int8 para reducir la VRAM necesaria.
- Prototipado rápido en RunningHub: al estar alojado en la plataforma del autor, permite probar el modelo sin descargar los 13,2 GB de pesos, útil para validar prompts antes de un despliegue local.
- Generación de variaciones de producto: en entornos de comercio electrónico se puede usar para producir versiones editadas de fotografías de catálogo, siempre que la licencia upstream lo permita.
- Automatización vía API: el modelo se puede invocar desde la API de RunningHub para integrar edición de imágenes en pipelines de contenido, con la ventaja de no gestionar infraestructura GPU propia.
- Reducción de huella de memoria en GPUs de gama alta de consumo: la cuantización int8 permite cargar el UNet en tarjetas con menos VRAM que la requerida por el checkpoint original en precisión completa, aunque el tamaño de 13,2 GB sigue siendo exigente.
- Investigación sobre cuantización: sirve como caso de estudio para medir la degradación de calidad de un UNet de edición cuantizado a int8 frente al modelo base, comparando resultados visuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El archivo de pesos ocupa 12.540 MiB, por lo que la carga del UNet requiere al menos ese espacio más el overhead del runtime, el codificador de texto y el VAE; en la práctica, se necesita una GPU con 16 GB o más para un flujo ComfyUI completo.
- GPU recomendadas: no especificadas por el autor. Por tamaño de pesos, encajan RTX 4090 (24 GB), RTX 3090 (24 GB), A100 (40/80 GB) y H100; en GPUs de 16 GB el margen es ajustado.
- ¿Cabe en GPU de consumo? Sí, en modelos con 24 GB de VRAM como la RTX 4090 o la RTX 3090; en 16 GB (RTX 4080, 4070 Ti Super) requiere verificar el resto de componentes del grafo.
- Opciones de despliegue: ComfyUI (formato nativo del checkpoint), plataforma RunningHub y su API. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a modelos de difusión de imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no identifica el modelo base "krea2" con suficiente detalle ni ofrece alternativas comparables con parámetros, contexto o licencia verificables.

## Limitaciones y advertencias

- Ausencia total de documentación técnica: no hay arquitectura, número de parámetros, dataset ni proceso de cuantización descritos.
- Licencia no especificada: la model card remite a la licencia del proyecto original o upstream, lo que impide confirmar si el uso comercial está permitido.
- Riesgo de degradación por cuantización int8: al no publicarse métricas de calidad, no se puede cuantificar la pérdida frente al modelo en precisión completa.
- Dependencia de la plataforma: el flujo previsto es RunningHub y ComfyUI; fuera de ese ecosistema la integración no está documentada.
- Sin datos de sesgos: no se describe la composición del dataset de entrenamiento, por lo que no se pueden evaluar sesgos demográficos o culturales en las imágenes generadas.
- Riesgo de alucinación visual: como todo modelo generativo de imagen, puede producir contenido incoherente con el prompt o con la imagen de entrada; no hay evaluación publicada al respecto.
- Repositorio sin descargas ni valoraciones en el momento de la consulta, lo que limita la validación por parte de la comunidad.
- El nombre del archivo (`seeKrea2_genesisInt8Convrot.safetensors`) no coincide con el nombre del repositorio, lo que puede generar confusión en scripts de carga automatizada.

## Enlaces

- Hugging Face: https://huggingface.co/RunningHubAI/rh-krea2-turbo-int8-convrot-unet
- Proyecto original en RunningHub: https://www.runninghub.ai/model/public/2087022053785370625
- Página del autor: https://www.runninghub.ai/user-center/2085048586185814018
- RunningHub International: https://www.runninghub.ai
- RunningHub China: https://www.runninghub.cn
- Documentación de la API (inglés): https://www.runninghub.cn/runninghub-api-doc-en/
- Documentación de la API (chino): https://www.runninghub.cn/runninghub-api-doc-cn/
- Entrenamiento en RunningHub: https://www.runninghub.ai/page-model
