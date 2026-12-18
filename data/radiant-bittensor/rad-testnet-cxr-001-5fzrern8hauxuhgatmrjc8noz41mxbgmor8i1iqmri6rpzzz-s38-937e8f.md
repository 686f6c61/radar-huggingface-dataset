# radiant-bittensor/rad-testnet-cxr-001-5FZReRn8haUXuhGAtMRJc8Noz41mxBgMor8i1iQmri6rpZZz-s38-937e8f

## Resumen

RADiant testnet CXR 001 es un modelo de clasificación de radiografías de tórax basado en DenseNet-121, publicado por el usuario `radiant-bittensor` en Hugging Face. No es un modelo de lenguaje: se trata de una conversión a formato safetensors de los pesos de `torchxrayvision/densenet121-res224-all`, la conocida red DenseNet-121 de TorchXRayVision entrenada para detectar 18 hallazgos patológicos en radiografías de tórax (atelectasia, cardiomegalia, derrame pleural, neumotórax, consolidación, etc.).

El modelo tiene 7.049.682 parámetros y se distribuye con licencia Apache-2.0. Su principal aportación práctica es de seguridad: los pesos originales de TorchXRayVision se empaquetan como módulo pickle de PyTorch, lo que implica ejecución de código arbitrario al cargarlos; esta conversión a safetensors elimina ese riesgo sin reentrenar nada, de modo que las salidas coinciden exactamente con las del cargador original. El `config.json` incluye las 18 etiquetas de salida en orden, los umbrales operativos que aplica TorchXRayVision y el sha256 del fichero fuente.

Es relevante en el contexto de la minería de referencia de la red Bittensor (RADiant) y, en general, para cualquiera que necesite desplegar un clasificador de radiografía de tórax en producción con carga de pesos segura y reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (CNN con conexiones densas) |
| Parametros totales | 7.049.682 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp32) |
| Idiomas soportados | no disponible (no aplica; entrada de imagen) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | torchxrayvision |
| Etiquetas de salida | 18 (definidas en `config.json`) |
| Tamano del repo | 0.0 GB (reportado por el Hub) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura es DenseNet-121, una red convolucional en la que cada capa recibe como entrada las salidas de todas las capas anteriores dentro de un bloque denso. Se trata de la implementación de TorchXRayVision (`densenet121-res224-all`), orientada a clasificación multi-etiqueta de radiografías de tórax en resolución 224x224. La salida son 18 logits/probabilidades correspondientes a hallazgos radiológicos, con umbrales operativos predefinidos en `config.json`.

No hubo reentrenamiento en esta publicación: es una conversión directa de un módulo pickle de PyTorch a safetensors, verificada para que las salidas coincidan exactamente con las del cargador de TorchXRayVision. Según la model card, los pesos originales (Cohen et al., TorchXRayVision, Apache-2.0) se entrenaron sobre datasets públicos como NIH, CheXpert, MIMIC-CXR y PadChest, entre otros. No se especifican en la información disponible el número de tokens, la composición exacta del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO (no aplicables a un clasificador de visión).

## Capacidades

- Clasificación multi-etiqueta de radiografías de tórax en 18 hallazgos patológicos.
- Detección de patologías frecuentes: atelectasia, cardiomegalia, derrame pleural, infiltración, masa, nódulo, neumonía, neumotórax, consolidación, edema, enfisema, fibrosis, hernia, fractura, lesión focal, opacidad, engrosamiento pleural y otros según las etiquetas de `config.json`.
- Carga segura de pesos mediante safetensors (sin ejecución de código arbitrario).
- Compatible con el ecosistema `torchxrayvision` y con los umbrales operativos predefinidos.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión.
- No dispone de modo de razonamiento ni de capacidades de audio.

## Casos de uso

- Triaje automatizado en servicios de radiología: el modelo puede preclasificar radiografías de tórax entrantes y priorizar estudios con hallazgos de alta gravedad (neumotórax, derrame pleural, cardiomegalia) para revisión humana temprana.
- Sistemas de soporte a la decisión clínica: integrado como componente de un pipeline de imagen médica, aporta probabilidades por hallazgo que el clínico puede contrastar con su lectura.
- Investigación retrospectiva sobre cohortes: permite etiquetar grandes volúmenes de radiografías de datasets públicos (NIH, CheXpert, MIMIC-CXR, PadChest) de forma reproducible y sin riesgo de ejecución de código.
- Validación de pipelines de minería en Bittensor/RADiant: sirve como modelo de referencia para verificar que las implementaciones de mineros producen salidas equivalentes a las de TorchXRayVision.
- Despliegue en entornos con requisitos de seguridad estrictos: al cargarse con safetensors, se elimina el vector de ataque de los módulos pickle, lo que facilita su uso en infraestructura hospitalaria o en sandboxes.
- Benchmarking de modelos médicos: como baseline público y bien documentado para comparar clasificadores de radiografía de tórax propios frente a una referencia consolidada.
- Educación y demos: ejemplo didáctico de conversión segura de pesos y de clasificación multi-etiqueta en imagen médica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente que las salidas coinciden exactamente con las del cargador original de TorchXRayVision, sin cifras de AUC, sensibilidad o especificidad.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 30-60 MB en fp32 para los 7,05 M de parámetros, más el overhead de activaciones (del orden de cientos de MB según el tamaño de lote y la resolución de entrada 224x224).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; funciona en GPU de consumo como GTX 1650, RTX 3060, RTX 4090, así como en A100/H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo y también en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: carga directa con `torchxrayvision` o PyTorch; exportación a ONNX o TorchScript para servir con ONNX Runtime o Triton; no aplica vLLM, llama.cpp ni Ollama (no es un modelo de lenguaje).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera inferencia en milisegundos por imagen en GPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RADiant testnet CXR 001 (este) | 7,05 M | no aplica | Clasificación CXR (18 etiquetas) | Apache-2.0 | Hugging Face (safetensors) |
| torchxrayvision/densenet121-res224-all | 7,05 M | no aplica | Clasificación CXR (18 etiquetas) | Apache-2.0 | Hugging Face (pickle PyTorch) |
| torchxrayvision DenseNet-121 (otras variantes res224) | ~7 M | no aplica | Clasificación CXR (subconjuntos de etiquetas) | Apache-2.0 | Hugging Face / librería |
| Otros clasificadores CXR públicos (p. ej. CheXpert baselines) | no disponible | no aplica | Clasificación CXR | variable | variable |

La diferencia clave frente al modelo original de TorchXRayVision es el formato de pesos: safetensors en lugar de pickle, con salidas idénticas. Frente a otros clasificadores públicos de radiografía de tórax, este modelo destaca por su licencia permisiva y su reproducibilidad verificada (sha256 del fichero fuente en `config.json`).

## Limitaciones y advertencias

- Sesgos conocidos: los pesos originales se entrenaron con datasets públicos (NIH, CheXpert, MIMIC-CXR, PadChest, entre otros) con posibles sesgos demográficos, de equipamiento y de protocolo de adquisición; no se documentan análisis de sesgo en la información disponible.
- Riesgo de alucinación: al ser un clasificador multi-etiqueta, puede producir falsos positivos y falsos negativos; no debe usarse como diagnóstico autónomo sin validación clínica.
- Limitaciones de contexto o idioma: no aplica entrada de texto; el modelo está limitado a radiografías de tórax en resolución 224x224 y a las 18 etiquetas definidas.
- Restricciones de licencia: el modelo se publica como Apache-2.0, pero los datasets de entrenamiento originales incluyen algunos con licencia solo para investigación (según advierte la propia model card); el uso comercial debe evaluarse con cautela.
- Caveat para producción: es una conversión no reentrenada; cualquier mejora o ajuste requiere trabajar sobre los pesos originales de TorchXRayVision. El repositorio reporta 0 descargas y 0 likes, y el tamaño del repo figura como 0.0 GB, lo que sugiere una publicación reciente o de testnet sin validación comunitaria extensa.
- No sustituye el juicio de un radiólogo; su uso en entornos clínicos debe ir acompañado de supervisión humana y de validación local.

## Enlaces

- Hugging Face: https://huggingface.co/radiant-bittensor/rad-testnet-cxr-001-5FZReRn8haUXuhGAtMRJc8Noz41mxBgMor8i1iQmri6rpZZz-s38-937e8f
- Modelo original: https://huggingface.co/torchxrayvision/densenet121-res224-all
- TorchXRayVision (paper de Cohen et al.): no disponible en la información proporcionada
- Repositorio de TorchXRayVision: no disponible en la información proporcionada
